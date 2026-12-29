"""Tests de l'étape 9 : chances officielles, répartition des lignes, fusion des données."""
import csv
import os
import sys
import tempfile
import unittest
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from loto import comparaison, data, scrape_lots, stats

try:
    import numpy as np
    from loto import modele, portefeuille
except ImportError:  # numpy absent
    np = None


class TestChancesOfficielles(unittest.TestCase):
    def test_tableau_officiel_lotto_max(self):
        # Page « Explications des jeux » de Loto-Québec, par participation de 4 lignes.
        t = comparaison.tiers(52, 7)
        officiel = {(7, False): 33_446_140, (6, True): 4_778_020, (6, False): 108_591, (5, True): 36_197,
                    (5, False): 1_684, (4, True): 1_010, (4, False): 72.2, (3, True): 72.2, (3, False): 7.0}
        for k, v in officiel.items():
            self.assertAlmostEqual(1 / (4 * t[k]) / v, 1, delta=0.01, msg=str(k))   # la page arrondit (7,0 ; 72,2)
        self.assertAlmostEqual(1 / (4 * sum(p for (k, _), p in t.items() if k >= 3)), 5.8, delta=0.05)

    def test_probabilites_completes(self):
        self.assertAlmostEqual(sum(comparaison.tiers(49, 6).values()), 1.0)
        self.assertAlmostEqual(sum(comparaison.tiers(52, 7).values()), 1.0)

    def test_quebec_max_un_million(self):
        # « 1 M$ ou plus » = gros lot + 10 lots de 1 M$ ; les 10 lots seuls : 1 sur 3 344 614 (page officielle)
        self.assertAlmostEqual(1 / (comparaison.quebec_max()["m1"] - 4 / comparaison.C52), 3_344_614, delta=1)


class TestKhiCarreCorrige(unittest.TestCase):
    def test_facteur_de_correction(self):
        u = stats.uniformity_test(data.simulate(500, seed=1))
        self.assertAlmostEqual(u["chi2"], u["chi2_brut"] * 48 / 43)

    def test_taux_de_faux_positifs(self):
        faux = sum(stats.uniformity_test(data.simulate(400, seed=s))["p_value"] < 0.05 for s in range(300))
        self.assertLess(faux, 30)      # attendu : 15 sur 300 (5 %)
        self.assertGreater(faux, 4)    # sans correction, le test n'en signalerait presque aucun


class TestFusion(unittest.TestCase):
    def test_une_mise_a_jour_partielle_garde_l_historique(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "lots.csv")
            h = ["date", "x"]
            scrape_lots.merge_write(p, h, {"2026-01-01": ["2026-01-01", 1], "2026-01-04": ["2026-01-04", 2]})
            total, nouveaux = scrape_lots.merge_write(p, h, {"2026-01-04": ["2026-01-04", 2], "2026-01-08": ["2026-01-08", 3]})
            self.assertEqual((total, nouveaux), (3, 1))
            with open(p, newline="", encoding="utf-8") as f:
                self.assertEqual([r[0] for r in csv.reader(f)], ["date", "2026-01-01", "2026-01-04", "2026-01-08"])


@unittest.skipIf(np is None, "numpy absent")
class TestRepartition(unittest.TestCase):
    def test_deux_lignes(self):
        p = portefeuille.p_line(7, 52, 3)
        self.assertAlmostEqual(portefeuille.p_both(7, 7, 52, 3), p)      # lignes identiques
        self.assertLess(portefeuille.p_both(0, 7, 52, 3), portefeuille.p_both(1, 7, 52, 3))
        self.assertLess(portefeuille.p_both(1, 7, 52, 3), p * p)         # 0 ou 1 numéro commun : mieux qu'au hasard
        self.assertGreater(portefeuille.p_both(2, 7, 52, 3), p * p)      # 2 numéros communs : pire

    def test_structure_des_lignes(self):
        key = {n: n / 1000 for n in range(1, 53)}    # popularité fictive : les petits numéros sont pris d'abord
        lines = portefeuille.build("max", 12, np.random.default_rng(0), key)
        self.assertEqual(len(lines), 12)
        for l in lines:
            self.assertEqual(len(set(l)), 7)
            self.assertTrue(all(1 <= n <= 52 for n in l))
        self.assertEqual(sorted(n for l in lines[:4] for n in l), list(range(1, 29)))   # bloc 1 : les 28 premiers
        self.assertEqual(set(portefeuille.overlaps(lines)) - {0, 1}, set())             # jamais 2 numéros communs
        use = Counter(n for l in lines for n in l)
        self.assertEqual(len(use), 52)
        self.assertLessEqual(max(use.values()) - min(use.values()), 1)                  # usage équilibré

    def test_simulation_contre_calcul_exact(self):
        lines = [[1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12, 13, 14]]
        p = portefeuille.p_line(7, 52, 3)
        p_any, p_cash, freq = portefeuille.evaluate(lines, 52, 7, 3, n=400_000, seed=5)
        self.assertAlmostEqual(freq, p, delta=0.001)
        self.assertAlmostEqual(p_any[1], 2 * p - portefeuille.p_both(0, 7, 52, 3), delta=0.002)
        self.assertLess(p_cash[1], p_any[1])

    def test_argent_superieur_a_la_mise(self):
        # Une ligne du 6/49 à 3 $ : tout lot en argent (5 $ ou plus) dépasse la mise.
        t = comparaison.tiers(49, 6)
        exact = t[(2, True)] + sum(v for (k, _), v in t.items() if k >= 3)
        self.assertAlmostEqual(portefeuille.net_gain([[1, 2, 3, 4, 5, 6]], "649", n=400_000)[0], exact, delta=0.001)
        # Quatre lignes du Lotto Max à 6 $ : tout lot en argent (20 $ ou plus) dépasse la mise.
        lines = [list(range(1 + 7 * i, 8 + 7 * i)) for i in range(4)]
        _, p_cash, _ = portefeuille.evaluate(lines, 52, 7, 3, n=400_000, seed=2)
        self.assertAlmostEqual(portefeuille.net_gain(lines, "max", n=400_000)[3], p_cash[3], delta=0.001)

    def test_motifs_reguliers(self):
        self.assertEqual(portefeuille.regular([4, 8, 12, 16, 30, 41, 50]), 1)    # écart constant
        self.assertEqual(portefeuille.regular([10, 11, 12, 30, 41, 45, 50]), 1)  # trois numéros qui se suivent
        self.assertEqual(portefeuille.regular([10, 11, 25, 30, 41, 45, 50]), 0)  # une simple paire voisine

    def test_coefficients_du_modele(self):
        self.assertEqual(modele.coefs("any", 3, 6, 49), (3 / 6 - 3 / 43, 0.0))
        b, c = modele.coefs("avec", 3, 7, 52)
        self.assertAlmostEqual(b, 3 / 7 - 3 / 44)
        self.assertAlmostEqual(c, 1 - 3 / 44)


if __name__ == "__main__":
    unittest.main()
