"""Chargement et simulation de tirages 6/49.

Format CSV attendu (data/tirages.csv), un tirage par ligne, du plus ancien au plus récent :
    date,n1,n2,n3,n4,n5,n6[,bonus]
"""
import csv
import random
from pathlib import Path

POOL = 49
PICK = 6


def load_csv(path, with_dates=False):
    draws, dates = [], []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            nums = sorted(int(row[f"n{i}"]) for i in range(1, PICK + 1))
            if len(set(nums)) != PICK or not all(1 <= n <= POOL for n in nums):
                raise ValueError(f"Tirage invalide: {row}")
            draws.append(nums)
            dates.append(row["date"])
    return (draws, dates) if with_dates else draws


def simulate(n_draws, seed=None):
    """Tirages purement aléatoires : l'hypothèse nulle (aucune prédiction possible)."""
    rng = random.Random(seed)
    return [sorted(rng.sample(range(1, POOL + 1), PICK)) for _ in range(n_draws)]


def simulate_biased(n_draws, seed=None, boost=1.5, favored=(7, 14, 21)):
    """Loterie truquée : certains numéros sortent plus. Sert à vérifier que le banc
    d'essai DÉTECTE un vrai signal quand il y en a un (contrôle positif)."""
    rng = random.Random(seed)
    weights = [boost if n in favored else 1.0 for n in range(1, POOL + 1)]
    draws = []
    for _ in range(n_draws):
        chosen = set()
        while len(chosen) < PICK:
            chosen.add(rng.choices(range(1, POOL + 1), weights)[0])
        draws.append(sorted(chosen))
    return draws


def simulate_sticky(n_draws, seed=None, boost=1.6):
    """Loterie AVEC mémoire : les numéros du tirage précédent ont plus de chances de ressortir.
    Contrôle positif des tests d'indépendance."""
    rng = random.Random(seed)
    prev, draws = set(), []
    for _ in range(n_draws):
        weights = [boost if n in prev else 1.0 for n in range(1, POOL + 1)]
        chosen = set()
        while len(chosen) < PICK:
            chosen.add(rng.choices(range(1, POOL + 1), weights)[0])
        draws.append(sorted(chosen))
        prev = chosen
    return draws
