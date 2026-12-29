"""Popularité des numéros, version 2 : valable pour le 6/49 et le Lotto Max. Demande numpy.

Chaque tirage fournit deux mesures, toutes deux indépendantes du volume de ventes :
  - rapport « k+1 bons numéros / k bons numéros »  -> popularité de l'ensemble des numéros tirés ;
  - rapport « k bons numéros + complémentaire / k bons numéros » -> popularité du complémentaire.

Modèle au premier ordre : le nombre de lignes vendues contenant un ensemble S de numéros est
proportionnel à exp(somme des beta_n pour n dans S). On en déduit, pour chaque rapport, un
coefficient sur B = somme des beta des numéros tirés et un coefficient sur beta du complémentaire
(fonction `coefs`). Les 49 ou 52 beta sont estimés par moindres carrés pondérés avec pénalité
ridge, et validés par validation croisée (tirages jamais vus).

    python -m loto.modele --jeu max
    python -m loto.modele --jeu 649
"""
import argparse
import csv

import numpy as np

JEUX = {
    "649": dict(pick=6, pool=lambda d: 49, lots="data/lots.csv", out="data/popularite_v2_649.csv",
                main=(("any", 3, "g3"), ("sans", 2, "g2")), bonus=(("avec", 2, "g2b"), ("sans", 2, "g2")),
                paliers=[("4/6", "lot4", "g4"), ("5/6", "lot5", "g5"), ("5/6+C", "lot5b", "g5b")]),
    "max": dict(pick=7, pool=lambda d: 50 if d < "2026-04-14" else 52, lots="data/lottomax_lots.csv",
                out="data/popularite_v2_max.csv",
                main=(("sans", 4, "g4"), ("sans", 3, "g3")), bonus=(("avec", 3, "g3b"), ("sans", 3, "g3")),
                paliers=[("4/7+C", "lot4b", "g4b"), ("5/7", "lot5", "g5"), ("5/7+C", "lot5b", "g5b"),
                         ("6/7", "lot6", "g6"), ("6/7+C", "lot6b", "g6b")]),
}


def coefs(kind, k, pick, pool):
    """Coefficients (sur B, sur beta du complémentaire) du log du nombre de lignes ayant exactement
    k bons numéros : 'sans' complémentaire, 'avec' complémentaire, ou 'any' (peu importe)."""
    nd = pool - pick          # numéros non tirés, complémentaire compris
    nd1 = nd - 1              # non tirés hors complémentaire
    if kind == "sans":
        return k / pick - (pick - k) / nd1, -(pick - k) / nd1
    if kind == "avec":
        return k / pick - (pick - k - 1) / nd1, 1 - (pick - k - 1) / nd1
    return k / pick - (pick - k) / nd, 0.0


def load(jeu):
    cfg = JEUX[jeu]
    rows = []
    with open(cfg["lots"], newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            d = {k: (v if k == "date" else float(v)) for k, v in r.items()}
            d["nums"] = [int(d[f"n{i}"]) for i in range(1, cfg["pick"] + 1)]
            d["bonus"] = int(d["bonus"])
            d["pool"] = cfg["pool"](d["date"])
            rows.append(d)
    return rows


def design(rows, jeu):
    """Deux lignes par tirage : (mesure 'main', mesure 'bonus')."""
    cfg = JEUX[jeu]
    pick = cfg["pick"]
    pmax = max(r["pool"] for r in rows)
    eras = sorted({r["pool"] for r in rows})
    ncol = pmax + 2 * len(eras)
    X = np.zeros((2 * len(rows), ncol))
    y = np.zeros(2 * len(rows))
    typ = np.zeros(2 * len(rows), dtype=int)
    for i, r in enumerate(rows):
        e = eras.index(r["pool"])
        for t, spec in enumerate((cfg["main"], cfg["bonus"])):
            (kn, k1, c1), (kd, k0, c0) = spec
            b1, c1b = coefs(kn, k1, pick, r["pool"])
            b0, c0b = coefs(kd, k0, pick, r["pool"])
            row = 2 * i + t
            X[row, [n - 1 for n in r["nums"]]] = b1 - b0
            X[row, r["bonus"] - 1] = c1b - c0b
            X[row, pmax + 2 * e + t] = 1.0
            y[row] = np.log(r[c1] / r[c0])
            typ[row] = t
    return X, y, typ, pmax


def fit(X, y, typ, pmax, lam, weights=None):
    w = np.ones(len(y)) if weights is None else weights[typ]
    pen = np.zeros(X.shape[1])
    pen[:pmax] = lam
    A = (X * w[:, None]).T @ X + np.diag(pen) + 1e-9 * np.eye(X.shape[1])
    return np.linalg.solve(A, (X * w[:, None]).T @ y)


def fit_two_step(X, y, typ, pmax, lam):
    th = fit(X, y, typ, pmax, lam)
    res = y - X @ th
    wt = np.array([1.0 / max(res[typ == t].var(), 1e-12) for t in (0, 1)])
    wt = wt / wt.max()
    return fit(X, y, typ, pmax, lam, wt)


def cross_validate(rows, jeu, lam, folds=10, seed=0):
    """Rend, pour chaque tirage, la prédiction hors échantillon des deux mesures et de B."""
    X, y, typ, pmax = design(rows, jeu)
    n = len(rows)
    idx = np.random.default_rng(seed).permutation(n)
    pred = np.zeros(2 * n)
    B = np.zeros(n)
    for f in range(folds):
        test = idx[f::folds]
        mask = np.ones(2 * n, dtype=bool)
        mask[2 * test] = False
        mask[2 * test + 1] = False
        th = fit_two_step(X[mask], y[mask], typ[mask], pmax, lam)
        pred[~mask] = X[~mask] @ th
        beta = th[:pmax]
        for i in test:
            B[i] = sum(beta[m - 1] for m in rows[i]["nums"])
    return y, pred, typ, B


def r2_by_type(rows, y, pred, typ):
    out = []
    era = np.repeat([r["pool"] for r in rows], 2)
    for t in (0, 1):
        sse = sst = 0.0
        for e in set(era):
            m = (typ == t) & (era == e)
            sse += ((y[m] - pred[m]) ** 2).sum()
            sst += ((y[m] - y[m].mean()) ** 2).sum()
        out.append(1 - sse / sst)
    return out


def estimate(jeu, lam=None, verbose=True):
    rows = load(jeu)
    best = None
    grid = (0.003, 0.01, 0.03, 0.1, 0.3, 1, 3) if lam is None else (lam,)
    for l in grid:
        y, pred, typ, B = cross_validate(rows, jeu, l)
        r = r2_by_type(rows, y, pred, typ)
        if verbose:
            print(f"  ridge {l:<5} R² hors échantillon : numéros tirés {r[0]:.3f} | complémentaire {r[1]:.3f}")
        if best is None or sum(r) > sum(best[1]):
            best = (l, r, B)
    lam, r, B = best
    X, y, typ, pmax = design(rows, jeu)
    th = fit_two_step(X, y, typ, pmax, lam)
    pool_now = rows[-1]["pool"]
    beta = th[:pool_now] - th[:pool_now].mean()
    return dict(rows=rows, lam=lam, r2=r, B_cv=B, beta={n + 1: float(beta[n]) for n in range(pool_now)})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jeu", choices=sorted(JEUX), required=True)
    a = ap.parse_args()
    cfg = JEUX[a.jeu]
    m = estimate(a.jeu)
    rows, B, beta = m["rows"], m["B_cv"], m["beta"]
    print(f"{len(rows)} tirages ({rows[0]['date']} → {rows[-1]['date']}), ridge retenu = {m['lam']}")
    order = np.argsort(B)
    n3 = len(rows) // 3
    groups = [("peu joués", order[:n3]), ("moyens", order[n3:-n3]), ("très joués", order[-n3:])]
    print("Lot moyen selon la popularité (prédite hors échantillon) des numéros tirés :")
    for name, lot, g in cfg["paliers"]:
        cells = []
        for gname, sel in groups:
            v = [rows[i][lot] for i in sel if rows[i][g] > 0]
            cells.append(f"{gname} {np.mean(v):>10,.0f} $".replace(",", " "))
        print(f"  {name:6} " + " | ".join(cells))
    with open(cfg["out"], "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["numero", "popularite"])
        for n in sorted(beta):
            w.writerow([n, f"{beta[n]:.4f}"])
    s = sorted(beta, key=beta.get)
    print("moins joués :", [(n, round(beta[n], 2)) for n in s[:12]])
    print("plus joués  :", [(n, round(beta[n], 2)) for n in s[-12:]])
    print("écrit :", cfg["out"])


if __name__ == "__main__":
    main()
