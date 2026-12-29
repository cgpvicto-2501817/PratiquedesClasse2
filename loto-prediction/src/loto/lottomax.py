"""Tests de base sur les tirages du Lotto Max (7 numéros sur 50, du 2019-05-14 au 2026-04-10 ;
la période à 52 numéros est trop courte pour être testée seule).

    python -m loto.lottomax --csv data/lottomax_2019_2026.csv
"""
import argparse
import csv
import math
import random
from collections import Counter

from . import stats

PICK = 7
CHANGE = "2026-04-14"  # premier tirage à 52 numéros


def load(path):
    out = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.append((r["date"], sorted(int(r[f"n{i}"]) for i in range(1, PICK + 1)), int(r["bonus"])))
    return out


def hot(history, rng, pool, window=36):
    c = Counter(n for d in history[-window:] for n in d)
    return sorted(range(1, pool + 1), key=lambda n: (-c[n], rng.random()))[:PICK]


def overdue(history, rng, pool):
    last = {n: -1 for n in range(1, pool + 1)}
    for i, d in enumerate(history):
        for n in d:
            last[n] = i
    return sorted(range(1, pool + 1), key=lambda n: (last[n], rng.random()))[:PICK]


def frequency(history, rng, pool):
    c = Counter(n for d in history for n in d)
    return sorted(range(1, pool + 1), key=lambda n: (-c[n], rng.random()))[:PICK]


def rand(history, rng, pool):
    return rng.sample(range(1, pool + 1), PICK)


STRATEGIES = {"hasard": rand, "chauds": hot, "en_retard": overdue, "frequence_totale": frequency}


def backtest(draws, pool, warmup=50, seed=0):
    mean = PICK * PICK / pool
    var = PICK * (PICK / pool) * (1 - PICK / pool) * (pool - PICK) / (pool - 1)
    rows = []
    for name, fn in STRATEGIES.items():
        rng = random.Random(seed)
        hits = [len(set(draws[t]) & set(fn(draws[:t], rng, pool))) for t in range(warmup, len(draws))]
        avg = sum(hits) / len(hits)
        z = (avg - mean) / math.sqrt(var / len(hits))
        p = math.erfc(abs(z) / math.sqrt(2))
        rows.append((name, avg, mean, z, p, min(1.0, p * len(STRATEGIES))))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="data/lottomax_2019_2026.csv")
    a = ap.parse_args()
    draws = [m for d, m, b in load(a.csv) if d < CHANGE]
    u = stats.uniformity(draws, 50, PICK)
    print(f"Lotto Max 7/50 : {len(draws)} tirages | khi carré corrigé={u['chi2']:.1f} (ddl={u['dof']}) p={u['p_value']:.3f}")
    print(f"{'stratégie':<18}{'moy.':>8}{'attendu':>9}{'z':>7}{'p':>8}{'p Bonf.':>9}")
    for name, avg, mean, z, p, pb in backtest(draws, 50):
        print(f"{name:<18}{avg:>8.3f}{mean:>9.3f}{z:>7.2f}{p:>8.3f}{pb:>9.3f}")


if __name__ == "__main__":
    main()
