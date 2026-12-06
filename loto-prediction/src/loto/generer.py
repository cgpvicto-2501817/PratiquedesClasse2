"""Génère des combinaisons « à faible partage » pour les prochains tirages.

NE PRÉDIT RIEN : chaque combinaison a 1 chance sur 13 983 816 de gagner le gros lot, comme
toutes les autres. Le but est seulement de toucher un lot plus élevé au 4/6, 5/6 et 5/6+C
si on gagne, en évitant les numéros que les autres joueurs choisissent le plus.

    python -m loto.generer --depuis 2026-12-06 --jours 30 --lignes 1
"""
import argparse
import csv
import datetime as dt
import random

POOL, PICK = 49, 6


def load_pop(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {int(r["numero"]): float(r["popularite"]) for r in csv.DictReader(f)}


def score(combo, pop):
    return sum(pop[n] for n in combo)


def threshold(pop, rng, quantile=0.02, n=100_000):
    s = sorted(score(rng.sample(range(1, POOL + 1), PICK), pop) for _ in range(n))
    return s[int(quantile * n)]


def acceptable(combo):
    c = sorted(combo)
    if any(b - a == 1 for a, b in zip(c, c[1:])):  # pas de numéros consécutifs
        return False
    steps = {b - a for a, b in zip(c, c[1:])}
    return len(steps) > 2  # pas de suite régulière (ex. 5-10-15-20-25-30)


def generate(pop, n_lines, rng, max_overlap=2):
    """Tire au hasard parmi les 2 % de combinaisons les moins populaires, avec peu de
    numéros communs entre les lignes. Le hasard évite que deux utilisateurs de l'outil
    jouent les mêmes lignes."""
    thr = threshold(pop, rng)
    weights = [2.718281828 ** (-8 * pop[n]) for n in range(1, POOL + 1)]
    lines, tries = [], 0
    while len(lines) < n_lines:
        tries += 1
        combo = set()
        while len(combo) < PICK:
            combo.add(rng.choices(range(1, POOL + 1), weights)[0])
        if score(combo, pop) > thr or not acceptable(combo):
            continue
        limit = max_overlap + tries // 20000  # se relâche si trop contraint
        if all(len(combo & set(l)) <= limit for l in lines):
            lines.append(sorted(combo))
    return lines


def draw_dates(start, days):
    d0 = dt.date.fromisoformat(start)
    return [d0 + dt.timedelta(i) for i in range(1, days + 1) if (d0 + dt.timedelta(i)).weekday() in (2, 5)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pop", default="data/popularite.csv")
    ap.add_argument("--depuis", default=dt.date.today().isoformat())
    ap.add_argument("--jours", type=int, default=30)
    ap.add_argument("--lignes", type=int, default=1, help="lignes par tirage")
    ap.add_argument("--seed", type=int, help="omis = hasard du système (recommandé)")
    a = ap.parse_args()
    rng = random.Random(a.seed) if a.seed is not None else random.SystemRandom()
    pop = load_pop(a.pop)
    dates = draw_dates(a.depuis, a.jours)
    lines = generate(pop, len(dates) * a.lignes, rng)
    for i, d in enumerate(dates):
        for l in lines[i * a.lignes:(i + 1) * a.lignes]:
            print(d.isoformat(), d.strftime("%a"), " ".join(f"{n:02d}" for n in l), f"  popularité {score(l, pop):+.2f}")
    total = len(lines)
    print(f"{total} lignes ({3 * total} $) | chance de gros lot sur l'ensemble : 1 sur {13_983_816 // total:,}".replace(",", " "))


if __name__ == "__main__":
    main()
