"""Simule la loterie elle-même : 6 numéros + complémentaire tirés sans remise parmi 49,
pour chaque tirage, et compte ce que gagnent des lignes données. Demande numpy.

    python -m loto.simuler --mois 10000000
"""
import argparse
import time

import numpy as np

LIGNES = [
    [28, 32, 38, 41, 43, 48], [16, 25, 29, 40, 46, 48], [28, 34, 41, 44, 47, 49], [10, 30, 33, 37, 43, 48],
    [10, 23, 34, 36, 41, 48], [16, 32, 37, 40, 43, 49], [14, 30, 36, 40, 42, 48], [10, 29, 37, 39, 41, 47],
]
CATS = ["6/6", "5/6+C", "5/6", "4/6", "3/6", "2/6+C", "2/6"]


def tirer(rng, n):
    """n tirages : colonnes 0-5 = numéros principaux, colonne 6 = complémentaire (0..48)."""
    keys = rng.random((n, 49), dtype=np.float32)
    idx = np.argpartition(keys, (5, 6), axis=1)[:, :7]
    return idx


def jouer(rng, ligne, n, chunk=500_000):
    mask = np.zeros(49, dtype=bool)
    mask[[x - 1 for x in ligne]] = True
    res = np.zeros(7, dtype=np.int64)
    done = 0
    while done < n:
        m = min(chunk, n - done)
        t = tirer(rng, m)
        k = mask[t[:, :6]].sum(axis=1)
        b = mask[t[:, 6]]
        res += [np.sum(k == 6), np.sum((k == 5) & b), np.sum((k == 5) & ~b), np.sum(k == 4),
                np.sum(k == 3), np.sum((k == 2) & b), np.sum((k == 2) & ~b)]
        done += m
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mois", type=int, default=1_000_000)
    ap.add_argument("--seed", type=int, default=2026)
    a = ap.parse_args()
    rng = np.random.default_rng(a.seed)
    t0 = time.time()
    tot = np.zeros(7, dtype=np.int64)
    for l in LIGNES:  # une ligne par tirage, 8 tirages par mois
        tot += jouer(rng, l, a.mois)
    print(f"{a.mois:,} mois simulés ({a.mois / 12:,.0f} ans), {8 * a.mois:,} tirages, {time.time() - t0:.0f} s".replace(",", " "))
    for c, v in zip(CATS, tot):
        chaque = f"1 mois sur {a.mois / v:,.0f}".replace(",", " ") if v else "jamais"
        print(f"  {c:6} {v:>12,}  ({chaque})".replace(",", " "))


if __name__ == "__main__":
    main()
