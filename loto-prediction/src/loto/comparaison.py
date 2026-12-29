"""Compare, par participation et par dollar, ce qu'offrent un tirage du Lotto Max, du Québec Max
et du Lotto 6/49. Les probabilités viennent de la combinatoire ; la structure des lots vient de la
page officielle « Explications des jeux » de Loto-Québec (consultée le 2026-12-28) ; les ventes
sont des scénarios (estimées à partir des tirages passés, `data/*lots.csv`).

    python -m loto.comparaison --gros-lot 90 --maxmillions 18 --boule-or 18 --boules 26
"""
import argparse
import csv
import math

C52 = math.comb(52, 7)   # 133 784 560 lignes possibles au Lotto Max et au Québec Max
C49 = math.comb(49, 6)   # 13 983 816 au Lotto 6/49


def p_win(lam):
    """P(au moins un gagnant) quand le nombre de lignes gagnantes suit une loi de Poisson(lam)."""
    return 1 - math.exp(-lam)


def tiers(pool, pick):
    """Probabilité par ligne de (k bons numéros, avec ou sans le complémentaire)."""
    C, nd, out = math.comb(pool, pick), pool - pick, {}
    for k in range(pick + 1):
        pk = math.comb(pick, k) * math.comb(nd, pick - k) / C
        out[(k, True)] = pk * (pick - k) / nd
        out[(k, False)] = pk * (1 - (pick - k) / nd)
    return out


def frac_at_least(path, col, winners, seuil=100_000, cond=lambda r: True):
    """Part des tirages observés où le lot de la catégorie a atteint le seuil."""
    with open(path, newline="", encoding="utf-8") as f:
        v = [float(r[col]) for r in csv.DictReader(f) if cond(r) and float(r[winners]) > 0]
    return sum(x >= seuil for x in v) / len(v)


def lotto_max(gros_lot, maxmillions, maxplus, lignes):
    """Par participation de 6 $ (4 lignes). gros_lot en M$, lignes vendues en millions."""
    f = frac_at_least("data/lottomax_lots.csv", "lot6b", "g6b", cond=lambda r: r["date"] >= "2026-04-14")
    exact = 1 + maxmillions + maxplus          # tirages où il faut les 7 numéros
    top = (gros_lot + maxmillions + 0.1 * maxplus) * 1e6
    ventes = lignes * 1e6 / 4 * 6
    return dict(nom="Lotto Max", prix=6, gros=4 / C52, m1=4 * (1 + maxmillions) / C52,
                k100=4 * (exact + 7 * f) / C52, lot=1 / 5.8,
                # retour = fonds des lots (19,83 % des ventes, officiel) + lots de tête x P(gagnés) / ventes
                retour=0.1983 + top * p_win(lignes * 1e6 / C52) / ventes, f=f)


def quebec_max():
    """Par participation de 3 $ (4 lignes). Lots fixes de la page officielle."""
    t = tiers(52, 7)
    lots = {(7, False): 2e6, (6, True): 2e5, (6, False): 4000, (5, True): 850, (5, False): 125,
            (4, True): 50, (4, False): 15, (3, True): 15}
    argent = 4 * (sum(t[k] * v for k, v in lots.items()) + (10 * 1e6 + 30 * 1e5) / C52)
    gratuit = 4 * (t[(3, False)] + t[(2, True)])       # participations gratuites gagnées
    return dict(nom="Québec Max", prix=3, gros=4 / C52, m1=4 * 11 / C52, k100=4 * (41 + 7) / C52, lot=1 / 3.9,
                # une participation gratuite vaut le retour d'une participation : R = argent + gratuit x R
                retour=argent / (1 - gratuit) / 3)


def lotto_649(boule_or, boules, mises):
    """Par participation de 3 $ (1 ligne). boule_or en M$, mises vendues en millions."""
    t = tiers(49, 6)
    f = frac_at_least("data/lots.csv", "lot5b", "g5b")
    n = mises * 1e6
    or_ = boule_or * 1e6 / boules + 1e6 * (boules - 1) / boules   # lot espéré du tirage Boule d'or
    m1 = 1 / C49 + 1 / n
    return dict(nom="Lotto 6/49", prix=3, gros=1 / C49, m1=m1, k100=m1 + t[(5, True)] * f, lot=1 / 6.6,
                # retour = fonds des lots (18,33 %, officiel) + (5 M$ x P(gagné) + Boule d'or) / ventes
                retour=0.1833 + (5e6 * p_win(n / C49) + or_) / (3 * n), f=f, or_=or_)


def objectifs(maxmillions, maxplus, budgets=(24, 10_000)):
    """Lotto Max : ce qu'il faut pour atteindre un montant donné. Seul le nombre de lignes compte.
    Combinaisons gagnantes par ligne : 1 pour le gros lot ; 1 + Maxmillions pour 1 M$ ou plus ;
    on ajoute les Maxplus (100 000 $) et les 7 combinaisons 6/7+C pour 10 000 $ ou plus (le lot
    6/7+C a toujours dépassé 10 000 $ dans les tirages observés)."""
    with open("data/lottomax_lots.csv", newline="", encoding="utf-8") as f:
        mini = min(float(r["lot6b"]) for r in csv.DictReader(f) if float(r["g6b"]) > 0)
    cibles = [("au moins 10 000 $", 1 + maxmillions + maxplus + 7), ("au moins 1 M$", 1 + maxmillions),
              ("au moins 10 M$ (gros lot)", 1)]
    fr = lambda x: f"{x:,.0f}".replace(",", " ")
    print(f"\nLotto Max, par objectif (plus petit lot 6/7+C observé : {fr(mini)} $)")
    print(f"{'objectif':28}{'par participation':>20}" + "".join(f"{'avec ' + fr(b) + ' $':>20}" for b in budgets)
          + f"{'mise pour 1 %':>18}{'mise pour 50 %':>18}")
    for nom, k in cibles:
        # n lignes différentes : P = 1 - (1 - n / C)^k (exact pour k tirages indépendants à 7 numéros,
        # très bonne approximation quand les 7 combinaisons 6/7+C sont comptées)
        chance = lambda n: 1 - (1 - n / C52) ** k
        mise = lambda q: C52 * (1 - (1 - q) ** (1 / k)) / 4 * 6
        cells = "".join(f"{'1 sur ' + fr(1 / chance((b // 6) * 4)):>20}" for b in budgets)
        print(f"{nom:28}{'1 sur ' + fr(1 / chance(4)):>20}{cells}{fr(mise(0.01)) + ' $':>18}{fr(mise(0.5)) + ' $':>18}")
    # petits lots (page officielle, par participation) : ce qui revient le plus couramment
    argent = 20 / 72.2 + 20 / 72.2 + 53 / 1010 + 105 / 1684
    print(f"Petits lots courants (4/7, 3/7+C, 4/7+C, 5/7) : {argent:.2f} $ par participation de 6 $, plus 1 participation gratuite sur 7,0.")
    for b in budgets:
        print(f"  avec {fr(b)} $ ({b // 6} participations) : environ {fr((b // 6) * argent)} $ en argent et {(b // 6) / 7.04:.0f} participations gratuites.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gros-lot", type=float, default=90, help="gros lot du Lotto Max, en M$")
    ap.add_argument("--maxmillions", type=int, default=18)
    ap.add_argument("--maxplus", type=int, help="défaut : un par million de gros lot (règle officielle)")
    ap.add_argument("--lignes-max", type=float, nargs=3, default=[45, 55, 67], help="lignes vendues, M (bas, central, haut)")
    ap.add_argument("--boule-or", type=float, default=18, help="gros lot de la Boule d'or, en M$")
    ap.add_argument("--boules", type=int, default=26, help="boules restantes au tirage du gros lot de la Boule d'or")
    ap.add_argument("--mises-649", type=float, nargs=3, default=[4, 5, 6], help="participations vendues, M")
    a = ap.parse_args()
    mp = a.maxplus if a.maxplus is not None else int(a.gros_lot)
    jeux = [[lotto_max(a.gros_lot, a.maxmillions, mp, l) for l in a.lignes_max], [quebec_max()] * 3,
            [lotto_649(a.boule_or, a.boules, m) for m in a.mises_649]]
    one = lambda x: f"1 sur {1 / x:,.0f}".replace(",", " ")
    rng = lambda xs, f: f(xs[1]) if xs[0] == xs[2] else f"{f(xs[2])} à {f(xs[0])}"
    print(f"{'':34}" + "".join(f"{j[1]['nom']:>30}" for j in jeux))
    rows = [("prix d'une participation", lambda j: f"{j[1]['prix']} $"),
            ("gros lot, par participation", lambda j: one(j[1]["gros"])),
            ("1 M$ ou plus, par participation", lambda j: rng([x["m1"] for x in j], one)),
            ("1 M$ ou plus, par dollar", lambda j: rng([x["m1"] / x["prix"] for x in j], one)),
            ("100 000 $ ou plus, par dollar", lambda j: rng([x["k100"] / x["prix"] for x in j], one)),
            ("un lot quelconque, par particip.", lambda j: f"1 sur {1 / j[1]['lot']:.1f}"),
            ("un lot quelconque, par dollar", lambda j: f"{j[1]['lot'] / j[1]['prix']:.3f}"),
            ("retour espéré par dollar misé", lambda j: rng([x["retour"] for x in j], lambda r: f"{r:.0%}"))]
    for name, fn in rows:
        print(f"{name:34}" + "".join(f"{fn(j):>30}" for j in jeux))
    print(f"\nHypothèses : Lotto Max {a.gros_lot:.0f} M$, {a.maxmillions} Maxmillions, {mp} Maxplus, {a.lignes_max} M de lignes vendues ;"
          f" 6/49 : Boule d'or {a.boule_or:.0f} M$ avec {a.boules} boules (lot espéré {jeux[2][1]['or_'] / 1e6:.2f} M$), {a.mises_649} M de participations.")
    print(f"6/7+C du Lotto Max à 100 000 $ ou plus : {jeux[0][1]['f']:.0%} des tirages observés ; 5/6+C du 6/49 : {jeux[2][1]['f']:.0%}.")
    objectifs(a.maxmillions, mp)


if __name__ == "__main__":
    main()
