"""Popularité des numéros auprès des joueurs, estimée à partir du nombre réel de gagnants.

Idée : si les joueurs choisissent certains numéros plus souvent, un tirage qui contient ces
numéros produit plus de gagnants. Modèle au premier ordre : le nombre de gagnants à k bons
numéros vaut N_t * p_k * exp((k/6) * B_t), où N_t = mises du tirage (inconnu) et
B_t = somme des popularités b_n des 6 numéros tirés. Le rapport de deux catégories élimine N_t :

    6 * log(g3 / g2) = constante + B_t

On estime les 49 b_n par régression ridge, validée par validation croisée. Aucune hypothèse
sur les ventes n'est nécessaire.

    python -m loto.popularite --lots data/lots.csv --out data/popularite.csv
"""
import argparse
import csv
import math
import random

POOL = 49


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = {k: (v if k == "date" else float(v)) for k, v in r.items()}
            d["nums"] = [int(d[f"n{i}"]) for i in range(1, 7)]
            rows.append(d)
    return rows


def solve(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            if f:
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    x = [0.0] * n
    for c in range(n - 1, -1, -1):
        x[c] = (M[c][n] - sum(M[c][k] * x[k] for k in range(c + 1, n))) / M[c][c]
    return x


def fit(rows, y, lam):
    """Ridge : y_t = c + somme des b_n des numéros tirés. Rend (c, b[1..49]) avec somme(b)=0."""
    ybar = sum(y) / len(y)
    A = [[0.0] * POOL for _ in range(POOL)]
    v = [0.0] * POOL
    for r, yt in zip(rows, y):
        idx = [n - 1 for n in r["nums"]]
        for i in idx:
            v[i] += yt - ybar
            for j in idx:
                A[i][j] += 1.0
    for i in range(POOL):
        A[i][i] += lam
    b = solve(A, v)  # les colonnes somment à 6 : la constante est absorbée par le centrage
    m = sum(b) / POOL
    b = [x - m for x in b]
    c = ybar - sum(sum(b[n - 1] for n in r["nums"]) for r in rows) / len(rows)
    return c, [None] + b


def predict(c, b, nums):
    return c + sum(b[n] for n in nums)


def target(r):
    return 6 * math.log(r["g3"] / r["g2"])


def cross_validate(rows, lam, folds=10, seed=0):
    idx = list(range(len(rows)))
    random.Random(seed).shuffle(idx)
    pred = [None] * len(rows)
    for f in range(folds):
        test = set(idx[f::folds])
        tr = [rows[i] for i in idx if i not in test]
        c, b = fit(tr, [target(r) for r in tr], lam)
        for i in test:
            pred[i] = predict(c, b, rows[i]["nums"])
    return pred


def r2(y, p):
    m = sum(y) / len(y)
    return 1 - sum((a - q) ** 2 for a, q in zip(y, p)) / sum((a - m) ** 2 for a in y)


def slope(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    return sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lots", default="data/lots.csv")
    ap.add_argument("--out", default="data/popularite.csv")
    a = ap.parse_args()
    rows = load(a.lots)
    y = [target(r) for r in rows]
    print(f"{len(rows)} tirages")
    best = None
    for lam in (0.1, 0.3, 1, 3, 10, 30):
        p = cross_validate(rows, lam)
        score = r2(y, p)
        print(f"  ridge lambda={lam:<5} R² hors échantillon = {score:.3f}")
        if best is None or score > best[0]:
            best = (score, lam, p)
    score, lam, p = best
    # Vérifications hors échantillon sur des grandeurs NON utilisées pour l'ajustement
    y4 = [3 * math.log(r["g4"] / r["g2"]) for r in rows]
    lot4 = [math.log(r["lot4"]) for r in rows]
    print(f"lambda retenu = {lam}")
    print(f"  pente de 3*log(g4/g2) sur B prédit : {slope(p, y4):.2f} (modèle : 1,00), R² = {r2(y4, [q - sum(p)/len(p) + sum(y4)/len(y4) for q in p]):.3f}")
    print(f"  pente de log(lot 4/6) sur B prédit : {slope(p, lot4):.2f} (modèle : -0,67)")
    c, b = fit(rows, y, lam)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["numero", "popularite"])
        for n in range(1, POOL + 1):
            w.writerow([n, f"{b[n]:.4f}"])
    order = sorted(range(1, POOL + 1), key=lambda n: b[n])
    print("moins populaires :", [(n, round(b[n], 2)) for n in order[:12]])
    print("plus populaires  :", [(n, round(b[n], 2)) for n in order[-12:]])


if __name__ == "__main__":
    main()
