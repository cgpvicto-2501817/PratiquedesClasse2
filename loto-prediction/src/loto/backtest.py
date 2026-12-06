"""Backtest 'walk-forward' : à chaque tirage t, la stratégie ne voit que les tirages < t.

Métrique : nombre moyen de bons numéros par combinaison. Sous le hasard pur, la moyenne
théorique est 6*6/49 = 0.7347. Test : écart de la stratégie à cette valeur théorique
(z-score), avec la variance hypergéométrique exacte.
"""
import math
import random

from .data import POOL, PICK

MEAN = PICK * PICK / POOL
VAR = PICK * (PICK / POOL) * (1 - PICK / POOL) * (POOL - PICK) / (POOL - 1)


def run(draws, strategy, warmup=50, seed=0, lines_per_draw=1):
    rng = random.Random(seed)
    hits = []
    for t in range(warmup, len(draws)):
        target = set(draws[t])
        for _ in range(lines_per_draw):
            guess = strategy(draws[:t], rng)
            hits.append(len(target & set(guess)))
    n = len(hits)
    avg = sum(hits) / n
    z = (avg - MEAN) / math.sqrt(VAR / n)
    p_two_sided = math.erfc(abs(z) / math.sqrt(2))
    return {"n": n, "moyenne": avg, "attendu_hasard": MEAN, "z": z, "p_value": p_two_sided}


def evaluate_all(draws, strategies, warmup=50, seed=0):
    """Compare toutes les stratégies, avec correction de Bonferroni (k tests simultanés)."""
    k = len(strategies)
    rows = []
    for name, fn in strategies.items():
        r = run(draws, fn, warmup, seed)
        r["strategie"] = name
        r["p_bonferroni"] = min(1.0, r["p_value"] * k)
        rows.append(r)
    return rows
