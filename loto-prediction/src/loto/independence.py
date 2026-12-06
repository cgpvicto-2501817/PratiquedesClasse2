"""Étape 3 : les tirages sont-ils indépendants les uns des autres ?

Sept statistiques, chacune comparée à sa distribution sous l'hypothèse nulle obtenue par
simulation Monte-Carlo de loteries honnêtes de même longueur (p-valeur exacte, sans
approximation asymptotique). Correction de Bonferroni sur l'ensemble des tests.

    python -m loto.independence --csv data/tirages.csv --sims 1000 --split 2019-05-14
"""
import argparse
import random
from itertools import combinations

from .data import POOL, PICK, load_csv

LAGS = 10
GAP_MAX = 25
P = PICK / POOL


def _stats(draws):
    n = len(draws)
    masks = [sum(1 << x for x in d) for d in draws]
    out = {}

    # 1-2. Répétitions : numéros communs entre le tirage t et le tirage t-k
    mean_ov = PICK * P
    var_ov = PICK * P * (1 - P) * (POOL - PICK) / (POOL - 1)
    z2 = 0.0
    for k in range(1, LAGS + 1):
        m = n - k
        avg = sum((masks[t] & masks[t - k]).bit_count() for t in range(k, n)) / m
        z = (avg - mean_ov) / (var_ov / m) ** 0.5
        if k == 1:
            out["repetitions_lag1"] = avg
        z2 += z * z
    out["repetitions_lags1a10"] = z2

    # 3. Ljung-Box sur la somme des 6 numéros (lags 1 à 10)
    sums = [sum(d) for d in draws]
    mu = sum(sums) / n
    dev = [s - mu for s in sums]
    c0 = sum(x * x for x in dev)
    q = 0.0
    for k in range(1, LAGS + 1):
        r = sum(dev[t] * dev[t - k] for t in range(k, n)) / c0
        q += r * r / (n - k)
    out["ljung_box_somme"] = n * (n + 2) * q

    # 4. Test des suites (Wald-Wolfowitz) : somme au-dessus / au-dessous de la médiane
    med = sorted(sums)[n // 2]
    signs = [s > med for s in sums if s != med]
    out["suites_somme"] = 1 + sum(a != b for a, b in zip(signs, signs[1:]))

    # 5. Paires : khi carré des 1176 co-occurrences
    pc = {}
    for d in draws:
        for pair in combinations(d, 2):
            pc[pair] = pc.get(pair, 0) + 1
    e = n * PICK * (PICK - 1) / (POOL * (POOL - 1))
    npairs = POOL * (POOL - 1) // 2
    out["paires_khi2"] = sum((c - e) ** 2 for c in pc.values()) / e + (npairs - len(pc)) * e

    # 6. Écarts : délai entre deux sorties d'un même numéro vs loi géométrique(6/49)
    # 7. Autocorrélation par numéro (lag 1), maximum en valeur absolue sur les 49 numéros
    gaps = [0] * (GAP_MAX + 1)
    last = [None] * (POOL + 1)
    cnt = [0] * (POOL + 1)
    rep = [0] * (POOL + 1)
    for t, d in enumerate(draws):
        for x in d:
            cnt[x] += 1
            if last[x] is not None:
                g = t - last[x]
                gaps[min(g, GAP_MAX) - 1 if g < GAP_MAX else GAP_MAX] += 1
                if g == 1:
                    rep[x] += 1
            last[x] = t
    total = sum(gaps)
    chi = 0.0
    for g in range(1, GAP_MAX):
        eg = total * P * (1 - P) ** (g - 1)
        chi += (gaps[g - 1] - eg) ** 2 / eg
    eg = total * (1 - P) ** (GAP_MAX - 1)
    chi += (gaps[GAP_MAX] - eg) ** 2 / eg
    out["ecarts_khi2"] = chi
    rmax = 0.0
    for x in range(1, POOL + 1):
        px = cnt[x] / n
        if 0 < px < 1:
            r = (rep[x] / (n - 1) - px * px) / (px * (1 - px))
            rmax = max(rmax, abs(r))
    out["autocorr_max_par_numero"] = rmax
    return out


LABELS = {
    "repetitions_lag1": "Répétitions d'un tirage au suivant (moyenne)",
    "repetitions_lags1a10": "Répétitions, décalages 1 à 10 (somme des z²)",
    "ljung_box_somme": "Autocorrélation de la somme (Ljung-Box, 10 décalages)",
    "suites_somme": "Test des suites sur la somme (nombre de suites)",
    "paires_khi2": "Paires : khi carré des 1176 co-occurrences",
    "ecarts_khi2": "Écarts entre sorties vs loi géométrique (khi carré)",
    "autocorr_max_par_numero": "Autocorrélation max par numéro (décalage 1)",
}


def test(draws, sims=1000, seed=0):
    """Rend {stat: (observé, moyenne sous H0, p bilatérale Monte-Carlo)}."""
    rng = random.Random(seed)
    obs = _stats(draws)
    n = len(draws)
    pool = range(1, POOL + 1)
    sim = {k: [] for k in obs}
    for _ in range(sims):
        s = _stats([sorted(rng.sample(pool, PICK)) for _ in range(n)])
        for k, v in s.items():
            sim[k].append(v)
    res = {}
    for k, o in obs.items():
        m = sum(sim[k]) / sims
        extreme = sum(abs(v - m) >= abs(o - m) for v in sim[k])
        res[k] = (o, m, (1 + extreme) / (sims + 1))
    return res


def report(name, draws, sims, seed, k_total):
    res = test(draws, sims, seed)
    print(f"\n{name} — {len(draws)} tirages, {sims} simulations")
    print(f"{'test':<56}{'observé':>10}{'attendu':>10}{'p':>8}{'p Bonf.':>9}")
    for k, (o, m, p) in res.items():
        print(f"{LABELS[k]:<56}{o:>10.3f}{m:>10.3f}{p:>8.3f}{min(1, p * k_total):>9.3f}")
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--sims", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--split", help="date AAAA-MM-JJ : teste aussi avant / depuis cette date")
    a = ap.parse_args()
    draws, dates = load_csv(a.csv, with_dates=True)
    sets = [("Tous les tirages", draws)]
    if a.split:
        sets.append((f"Avant {a.split}", [d for d, t in zip(draws, dates) if t < a.split]))
        sets.append((f"Depuis {a.split}", [d for d, t in zip(draws, dates) if t >= a.split]))
    k_total = len(LABELS) * len(sets)
    print(f"Correction de Bonferroni sur {k_total} tests")
    for i, (name, d) in enumerate(sets):
        report(name, d, a.sims, a.seed + i, k_total)


if __name__ == "__main__":
    main()
