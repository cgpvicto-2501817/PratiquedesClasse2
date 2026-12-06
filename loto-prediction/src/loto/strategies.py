"""Stratégies de prédiction. Chaque stratégie reçoit UNIQUEMENT le passé (liste de tirages)
et rend une combinaison de 6 numéros. Aucune fuite du futur possible par construction."""
import random
from collections import Counter

from .data import POOL, PICK


def random_pick(history, rng):
    return sorted(rng.sample(range(1, POOL + 1), PICK))


def hot(history, rng, window=36):
    c = Counter(n for d in history[-window:] for n in d)
    ranked = sorted(range(1, POOL + 1), key=lambda n: (-c[n], rng.random()))
    return sorted(ranked[:PICK])


def overdue(history, rng):
    last = {n: -1 for n in range(1, POOL + 1)}
    for i, d in enumerate(history):
        for n in d:
            last[n] = i
    ranked = sorted(range(1, POOL + 1), key=lambda n: (last[n], rng.random()))
    return sorted(ranked[:PICK])


def frequency_all_time(history, rng):
    c = Counter(n for d in history for n in d)
    ranked = sorted(range(1, POOL + 1), key=lambda n: (-c[n], rng.random()))
    return sorted(ranked[:PICK])


def unpopular(history, rng):
    """N'améliore PAS la probabilité de gagner ; vise à réduire le partage du gros lot :
    nombres > 31 (hors dates de naissance), pas de suites."""
    while True:
        pick = sorted(rng.sample(range(32, POOL + 1), PICK))
        if all(b - a > 1 for a, b in zip(pick, pick[1:])):
            return pick


STRATEGIES = {
    "hasard": random_pick,
    "chauds": hot,
    "en_retard": overdue,
    "frequence_totale": frequency_all_time,
    "impopulaires": unpopular,
}
