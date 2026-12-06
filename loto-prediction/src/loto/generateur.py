"""Étape 7 : tests de qualité du générateur, adaptés de NIST SP 800-22 aux tirages de loto.

Les numéros sont connus triés, donc l'ordre de sortie est perdu. Chaque tirage est converti
en son rang parmi les 13 983 816 combinaisons (uniforme si le tirage est honnête), puis en
20 bits. Sept tests portent sur la suite de bits, huit sur les tirages eux-mêmes (doublons,
calendrier, complémentaire). Toutes les p-valeurs viennent de simulations de loteries
honnêtes passées dans le même traitement. Demande numpy.

    python -m loto.generateur --csv data/tirages.csv --sims 2000 --split 2019-05-14
"""
import argparse
import csv
import datetime as dt
import math

import numpy as np

POOL, PICK, BITS = 49, 6, 20
TOTAL = math.comb(POOL, PICK)
COMB = np.array([[math.comb(c, k) for k in range(PICK + 1)] for c in range(POOL)], dtype=np.int64)
LR_EDGES = np.array([4, 5, 6, 7, 8])  # classes NIST pour blocs de 128 bits : <=4,5,6,7,8,>=9
LR_PROBS = np.array([0.1174, 0.2430, 0.2493, 0.1752, 0.1027, 0.1124])

LABELS = {
    "bits_frequence": "Bits : fréquence (monobit)",
    "bits_blocs": "Bits : fréquence par blocs de 128",
    "bits_suites": "Bits : nombre de suites",
    "bits_plus_longue_suite": "Bits : plus longue suite de 1 par bloc",
    "bits_entropie_approx": "Bits : entropie approchée (m=4)",
    "bits_sommes_cumulees": "Bits : sommes cumulées (excursion max)",
    "bits_spectre": "Bits : test spectral (transformée de Fourier)",
    "rang_ks": "Rang de la combinaison : Kolmogorov-Smirnov",
    "rang_autocorr": "Rang : autocorrélation d'un tirage au suivant",
    "quasi_doublons": "Paires de tirages avec 5 ou 6 numéros communs",
    "meme_date": "Numéros communs entre tirages de même jour-mois",
    "mercredi_samedi": "Fréquences : mercredi contre samedi (khi carré)",
    "mois": "Fréquences : par mois de l'année (khi carré)",
    "parite": "Nombre de numéros impairs par tirage (khi carré)",
    "complementaire": "Complémentaire : uniformité (khi carré)",
}


def calendar(dates):
    d = [dt.date.fromisoformat(x) for x in dates]
    dow = np.array([x.weekday() == 5 for x in d])
    month = np.array([x.month - 1 for x in d])
    md = np.array([x.month * 100 + x.day for x in d])
    same = np.triu(md[:, None] == md[None, :], 1)
    return {"dow": dow, "month": month, "same": same, "n_same": int(same.sum())}


def stats(main, bonus, cal):
    """main : (n,6) entiers 0..48 triés ; bonus : (n,) 0..48."""
    n = len(main)
    out = {}
    rank = COMB[main, np.arange(1, PICK + 1)].sum(axis=1)
    v = (rank << BITS) // TOTAL
    bits = ((v[:, None] >> np.arange(BITS - 1, -1, -1)) & 1).astype(np.int8).ravel()
    nb = len(bits)
    pm = 2 * bits.astype(np.int64) - 1

    out["bits_frequence"] = pm.sum() / math.sqrt(nb)
    m = 128
    blocks = bits[: nb // m * m].reshape(-1, m)
    out["bits_blocs"] = 4 * m * ((blocks.mean(axis=1) - 0.5) ** 2).sum()
    out["bits_suites"] = 1 + int((bits[1:] != bits[:-1]).sum())
    padded = np.concatenate([blocks, np.zeros((len(blocks), 1), np.int8)], axis=1).ravel()
    zeros = np.flatnonzero(padded == 0)
    runs = np.diff(np.concatenate([[-1], zeros])) - 1
    longest = np.zeros(len(blocks), dtype=np.int64)
    np.maximum.at(longest, zeros // (m + 1), runs)
    counts = np.bincount(np.searchsorted(LR_EDGES, longest), minlength=6)
    exp = LR_PROBS * len(blocks)
    out["bits_plus_longue_suite"] = ((counts - exp) ** 2 / exp).sum()

    def phi(mm):
        ext = np.concatenate([bits, bits[: mm - 1]]).astype(np.int64)
        idx = np.zeros(nb, dtype=np.int64)
        for j in range(mm):
            idx = (idx << 1) | ext[j: j + nb]
        c = np.bincount(idx, minlength=1 << mm) / nb
        c = c[c > 0]
        return (c * np.log(c)).sum()

    out["bits_entropie_approx"] = 2 * nb * (math.log(2) - (phi(4) - phi(5)))
    out["bits_sommes_cumulees"] = np.abs(np.cumsum(pm)).max() / math.sqrt(nb)
    spec = np.abs(np.fft.rfft(pm))[: nb // 2]
    out["bits_spectre"] = int((spec < math.sqrt(math.log(1 / 0.05) * nb)).sum()) / (nb / 2)

    u = np.sort((rank + 0.5) / TOTAL)
    i = np.arange(1, n + 1)
    out["rang_ks"] = max((i / n - u).max(), (u - (i - 1) / n).max()) * math.sqrt(n)
    r = rank - rank.mean()
    out["rang_autocorr"] = (r[1:] * r[:-1]).sum() / (r * r).sum()

    X = np.zeros((n, POOL), dtype=np.float32)
    X[np.arange(n)[:, None], main] = 1
    ov = X @ X.T
    out["quasi_doublons"] = int(np.triu(ov >= 5, 1).sum())
    out["meme_date"] = float(ov[cal["same"]].sum()) / cal["n_same"]

    def homog(groups, k):
        tab = np.zeros((k, POOL))
        np.add.at(tab, groups, X)
        e = tab.sum(axis=1, keepdims=True) * tab.sum(axis=0, keepdims=True) / tab.sum()
        return ((tab - e) ** 2 / e).sum()

    out["mercredi_samedi"] = homog(cal["dow"].astype(int), 2)
    out["mois"] = homog(cal["month"], 12)
    odd = (main % 2 == 0).sum(axis=1)  # index pair = numéro impair
    po = np.array([math.comb(25, k) * math.comb(24, 6 - k) for k in range(7)]) / TOTAL
    out["parite"] = ((np.bincount(odd, minlength=7) - po * n) ** 2 / (po * n)).sum()
    cb = np.bincount(bonus, minlength=POOL)
    out["complementaire"] = ((cb - n / POOL) ** 2 / (n / POOL)).sum()
    return out


def honest(rng, n):
    idx = np.argpartition(rng.random((n, POOL), dtype=np.float32), (5, 6), axis=1)[:, :7]
    return np.sort(idx[:, :6], axis=1), idx[:, 6]


def null_distribution(n, cal, sims, seed):
    rng = np.random.default_rng(seed)
    acc = {k: [] for k in LABELS}
    for _ in range(sims):
        s = stats(*honest(rng, n), cal)
        for k in LABELS:
            acc[k].append(s[k])
    return {k: np.sort(np.array(v, dtype=float)) for k, v in acc.items()}


def pvalues(obs, null):
    res = {}
    for k, o in obs.items():
        s = null[k]
        B = len(s)
        lo = (1 + np.searchsorted(s, o, side="right")) / (B + 1)
        hi = (1 + B - np.searchsorted(s, o, side="left")) / (B + 1)
        res[k] = (float(o), float(np.median(s)), min(1.0, 2 * min(lo, hi)))
    return res


def load(path):
    main, bonus, dates = [], [], []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            m = sorted(int(r[f"n{i}"]) - 1 for i in range(1, 7))
            b = int(r["bonus"]) - 1
            if b in m:
                raise ValueError(f"complémentaire parmi les numéros principaux : {r}")
            main.append(m)
            bonus.append(b)
            dates.append(r["date"])
    return np.array(main), np.array(bonus), dates


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--sims", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--split")
    a = ap.parse_args()
    M, Bn, D = load(a.csv)
    sets = [("Tous les tirages", np.ones(len(D), bool))]
    if a.split:
        before = np.array([d < a.split for d in D])
        sets += [(f"Avant {a.split}", before), (f"Depuis {a.split}", ~before)]
    k_total = len(LABELS) * len(sets)
    print(f"Correction de Bonferroni sur {k_total} tests")
    for i, (name, sel) in enumerate(sets):
        dates = [d for d, s in zip(D, sel) if s]
        cal = calendar(dates)
        res = pvalues(stats(M[sel], Bn[sel], cal), null_distribution(len(dates), cal, a.sims, a.seed + i))
        print(f"\n{name} — {len(dates)} tirages ({len(dates) * BITS} bits), {a.sims} simulations")
        print(f"{'test':<52}{'observé':>10}{'médiane H0':>12}{'p':>8}{'p Bonf.':>9}")
        for k, (o, m, p) in res.items():
            print(f"{LABELS[k]:<52}{o:>10.3f}{m:>12.3f}{p:>8.3f}{min(1, p * k_total):>9.3f}")


if __name__ == "__main__":
    main()
