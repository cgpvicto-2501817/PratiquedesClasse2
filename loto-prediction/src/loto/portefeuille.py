"""Répartit N lignes pour maximiser la probabilité de gagner AU MOINS UN lot, puis, sans rien
perdre sur ce critère, pour utiliser les numéros les moins joués par les autres. Demande numpy.

NE CHANGE PAS la probabilité du gros lot : N lignes distinctes donnent N chances sur le nombre
total de combinaisons, quelles que soient les lignes.

Logique (aucune boîte noire)
  1. Le nombre moyen de lignes gagnantes par tirage est fixe : N x p, quelles que soient les lignes.
     On gagne donc « au moins une fois » plus souvent quand les lignes gagnent rarement ensemble,
     c'est-à-dire quand elles se recoupent le moins possible (`p_both` donne le calcul exact pour
     deux lignes). Règle appliquée : chaque numéro sert aussi souvent que les autres, et deux
     lignes n'ont jamais plus d'un numéro en commun.
  2. Les lignes sont construites par blocs (une participation de 4 lignes au Lotto Max), voir
     `build_block`. On peut s'arrêter après n'importe quel bloc : ce qui précède reste bien réparti.
  3. À répartition égale, le bloc prend les numéros les moins joués par les autres joueurs
     (`data/popularite_v2_*.csv`) ; la répartition des numéros entre les lignes est tirée au hasard,
     en écartant seulement les motifs réguliers (`regular`).
  4. Mesure : simulation de tirages honnêtes (`evaluate`).

    python -m loto.portefeuille --jeu max --lignes 16
    python -m loto.portefeuille --jeu 649 --lignes 5 --date 2026-12-30 --pistes
"""
import argparse
import csv
import itertools
import math
import secrets

import numpy as np

JEUX = {
    "649": dict(pick=6, pool=49, seuil=2, bloc=4, pop="data/popularite_v2_649.csv",
                tirages="data/tirages.csv", debut="2019-05-14"),
    "max": dict(pick=7, pool=52, seuil=3, bloc=4, pop="data/popularite_v2_max.csv",
                tirages="data/lottomax_2019_2026.csv", debut="2019-05-14", pool_avant=("2026-04-14", 50)),
}
POIDS_PISTES = 0.005  # petit devant les écarts de popularité : les pistes ne font que départager


def p_line(pick, pool, seuil):
    """P(une ligne a au moins `seuil` bons numéros) = P(un lot quelconque)."""
    C = math.comb(pool, pick)
    return sum(math.comb(pick, k) * math.comb(pool - pick, pick - k) for k in range(seuil, pick + 1)) / C


def p_both(s, pick, pool, seuil):
    """P(deux lignes ayant s numéros communs gagnent toutes les deux), calcul exact.
    a = bons numéros parmi les s communs, b et c = parmi les numéros propres à chaque ligne."""
    C = math.comb(pool, pick)
    u = pick - s
    rest = pool - 2 * pick + s
    tot = 0
    for a in range(s + 1):
        for b in range(u + 1):
            for c in range(u + 1):
                d = pick - a - b - c
                if 0 <= d <= rest and a + b >= seuil and a + c >= seuil:
                    tot += math.comb(s, a) * math.comb(u, b) * math.comb(u, c) * math.comb(rest, d)
    return tot / C


def sample(rng, n, pool, pick):
    """n tirages honnêtes : matrice 0/1 des numéros principaux et indice du complémentaire."""
    idx = np.argpartition(rng.random((n, pool), dtype=np.float32), (pick - 1, pick), axis=1)[:, :pick + 1]
    X = np.zeros((n, pool), dtype=np.float32)
    np.put_along_axis(X, idx[:, :pick], 1, axis=1)
    return X, idx[:, pick]


def evaluate(lines, pool, pick, seuil, n=2_000_000, seed=1, chunk=250_000):
    """Pour chaque préfixe (les k premières lignes, k = 1..N) : P(au moins un lot) et
    P(au moins un lot en argent). Rend aussi la fréquence de gain par ligne (contrôle : p_line)."""
    rng = np.random.default_rng(seed)
    L = np.zeros((len(lines), pool), dtype=np.float32)
    for i, l in enumerate(lines):
        L[i, [x - 1 for x in l]] = 1
    any_ = np.zeros(len(lines))
    cash = np.zeros(len(lines))
    count, done = 0, 0
    while done < n:
        m = min(chunk, n - done)
        X, bonus = sample(rng, m, pool, pick)
        M = X @ L.T                                   # (m, N) bons numéros par ligne
        hasb = L[:, bonus].T > 0.5                    # (m, N) complémentaire dans la ligne
        win = M > seuil - 0.5
        wcash = (M > seuil + 0.5) | (win & hasb)
        any_ += np.logical_or.accumulate(win, axis=1).sum(axis=0)
        cash += np.logical_or.accumulate(wcash, axis=1).sum(axis=0)
        count += int(win.sum())
        done += m
    return any_ / n, cash / n, count / n / len(lines)


# Lots en argent par (bons numéros, complémentaire) : lots fixes et lots moyens de la page officielle
# « Explications des jeux » de Loto-Québec (2026-12-28). Les participations gratuites valent 0 ici.
LOTS = {
    "max": {(3, True): 20, (4, False): 20, (4, True): 53, (5, False): 105, (5, True): 1041,
            (6, False): 4683, (6, True): 206034, (7, False): 9e7},
    "649": {(2, True): 5, (3, False): 10, (3, True): 10, (4, False): 78, (4, True): 78,
            (5, False): 1042, (5, True): 104177, (6, False): 5e6},
}
PRIX_LIGNE = {"max": 1.5, "649": 3.0}   # 6 $ pour 4 lignes ; 3 $ la ligne


def net_gain(lines, jeu, n=2_000_000, seed=2, chunk=250_000):
    """Pour chaque préfixe des lignes : P(l'argent gagné au tirage principal dépasse la mise).
    Simplifications : lots variables pris à leur moyenne officielle ; participations gratuites,
    Maxplus, Maxmillions et Boule d'or non comptés (leur effet sur cette probabilité est infime)."""
    cfg = JEUX[jeu]
    pick, pool = cfg["pick"], cfg["pool"]
    rng = np.random.default_rng(seed)
    L = np.zeros((len(lines), pool), dtype=np.float32)
    for i, l in enumerate(lines):
        L[i, [x - 1 for x in l]] = 1
    mise = PRIX_LIGNE[jeu] * np.arange(1, len(lines) + 1)
    wins = np.zeros(len(lines))
    done = 0
    while done < n:
        m = min(chunk, n - done)
        X, bonus = sample(rng, m, pool, pick)
        M = np.rint(X @ L.T).astype(np.int8)
        hasb = L[:, bonus].T > 0.5
        gain = np.zeros(M.shape)
        for (k, b), v in LOTS[jeu].items():
            gain[(M == k) & (hasb == b)] = v
        wins += (np.cumsum(gain, axis=1) > mise).sum(axis=0)
        done += m
    return wins / n


def _mask(line):
    m = 0
    for n in line:
        m |= 1 << n
    return m


def regular(line):
    """Compte les motifs réguliers que des joueurs choisissent exprès : trois numéros qui se
    suivent, ou quatre numéros à écart constant (4, 8, 12, 16...). Une paire de numéros voisins
    n'est PAS comptée : elle est fréquente dans une ligne tirée au hasard."""
    s = set(line)
    runs = sum(1 for n in s if n + 1 in s and n + 2 in s)
    prog = sum(1 for n in s for d in range(2, 18) if all(n + k * d in s for k in (1, 2, 3)))
    return runs + prog


def build_block(b, pick, pool, use, prev, key, rng, iters=20000, restarts=5):
    """Construit b lignes sans numéro commun entre elles. Coût à minimiser, par ordre de priorité :
      1. numéros communs en trop avec une ligne précédente (au-delà d'un seul) ;
      2. usage antérieur des numéros choisis (on prend les moins utilisés) ;
      3. popularité des numéros choisis (on prend les moins joués) ;
      4. motifs réguliers dans une ligne (`regular`).
    Recherche locale : échanges entre deux lignes, ou remplacement par un numéro hors du bloc ;
    un mouvement est gardé s'il ne dégrade pas le coût (les mouvements neutres mélangent)."""
    def cost(l):
        m = _mask(l)
        c1 = sum(max(0, bin(m & p).count("1") - 1) for p in prev)
        return 1e6 * c1 + 1e3 * sum(use[n] for n in l) + sum(key[n] for n in l) + 0.01 * regular(l)

    start = sorted(range(1, pool + 1), key=lambda n: (use[n], key[n]))[:b * pick]
    best = None
    for _ in range(restarts):
        perm = [int(x) for x in rng.permutation(start)]
        lines = [perm[i:i + pick] for i in range(0, len(perm), pick)]
        costs = [cost(l) for l in lines]
        inside = set(perm)
        for _ in range(iters):
            i, a = int(rng.integers(b)), int(rng.integers(pick))
            if b > 1 and rng.random() < 0.5:
                j, c = int(rng.integers(b)), int(rng.integers(pick))
                if j == i:
                    continue
                li, lj = lines[i][:], lines[j][:]
                li[a], lj[c] = lj[c], li[a]
                ci, cj = cost(li), cost(lj)
                if ci + cj <= costs[i] + costs[j]:
                    lines[i], lines[j], costs[i], costs[j] = li, lj, ci, cj
            else:
                n = int(rng.integers(1, pool + 1))
                if n in inside:
                    continue
                li = lines[i][:]
                old, li[a] = li[a], n
                ci = cost(li)
                if ci <= costs[i]:
                    inside.discard(old)
                    inside.add(n)
                    lines[i], costs[i] = li, ci
        total = sum(costs)
        if best is None or total < best[0]:
            best = (total, [sorted(l) for l in lines])
    return best[1]


def build(jeu, n_lines, rng, key):
    """key : numéro -> score, le plus petit étant pris en premier (popularité, pistes comprises)."""
    cfg = JEUX[jeu]
    pick, pool = cfg["pick"], cfg["pool"]
    use = [0] * (pool + 1)
    prev, lines = [], []
    while len(lines) < n_lines:
        b = min(cfg["bloc"], n_lines - len(lines))
        for l in build_block(b, pick, pool, use, prev, key, rng):
            for n in l:
                use[n] += 1
            prev.append(_mask(l))
            lines.append(l)
    return lines


def overlaps(lines):
    """Nombre de paires de lignes ayant 0, 1, 2... numéros communs."""
    out = {}
    for a, b in itertools.combinations(lines, 2):
        k = len(set(a) & set(b))
        out[k] = out.get(k, 0) + 1
    return dict(sorted(out.items()))


def load_pop(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {int(r["numero"]): float(r["popularite"]) for r in csv.DictReader(f)}


def hints(jeu, date):
    """Pistes NON PROUVÉES (aucune ne passe le seuil après correction pour tests multiples).
    Elles ne servent qu'à départager des numéros de popularité quasi égale ; si le tirage est
    honnête, elles ne changent rien.
      1. « moins sortis depuis 2019 » (les fréquences sont un peu plus égales qu'attendu) ;
      2. « même date du calendrier » (6/49 seulement ; non reproduite sur le Lotto Max).
    Rend un score par numéro (positif = pris plus tard) et les numéros de la piste 2."""
    cfg = JEUX[jeu]
    pick, pool = cfg["pick"], cfg["pool"]
    obs = {n: 0 for n in range(1, pool + 1)}
    exp = {n: 0.0 for n in range(1, pool + 1)}
    same = set()
    with open(cfg["tirages"], newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["date"] < cfg["debut"]:
                continue
            p = pool
            if "pool_avant" in cfg and r["date"] < cfg["pool_avant"][0]:
                p = cfg["pool_avant"][1]
            nums = [int(r[f"n{i}"]) for i in range(1, pick + 1)]
            for n in range(1, p + 1):
                exp[n] += pick / p
            for n in nums:
                obs[n] += 1
            if date and jeu == "649" and r["date"][5:] == date[5:]:
                same.update(nums)
    score = {}
    for n in range(1, pool + 1):
        z = (obs[n] - exp[n]) / math.sqrt(exp[n] * (1 - pick / pool))
        score[n] = max(-1.0, min(1.0, z / 2)) + (1.0 if n in same else 0.0)
    return score, sorted(same)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jeu", choices=sorted(JEUX), required=True)
    ap.add_argument("--lignes", type=int, required=True)
    ap.add_argument("--date", help="date du tirage visé AAAA-MM-JJ (piste « même date », 6/49)")
    ap.add_argument("--pistes", action="store_true", help="départager avec les pistes non prouvées")
    ap.add_argument("--seed", type=int, help="omis = hasard du système")
    a = ap.parse_args()
    cfg = JEUX[a.jeu]
    pick, pool, seuil, bloc = cfg["pick"], cfg["pool"], cfg["seuil"], cfg["bloc"]
    pop = load_pop(cfg["pop"])
    key = dict(pop)
    if a.pistes:
        h, same = hints(a.jeu, a.date)
        key = {n: pop[n] + POIDS_PISTES * h[n] for n in pop}
        if same:
            print(f"piste « même date » : numéros sortis un {a.date[8:]}/{a.date[5:7]} depuis 2019, pris en dernier à popularité égale : {same}")
    seed = a.seed if a.seed is not None else secrets.randbits(32)
    print(f"graine du hasard : {seed}")
    lines = build(a.jeu, a.lignes, np.random.default_rng(seed), key)
    p_any, p_cash, freq = evaluate(lines, pool, pick, seuil)
    p1 = p_line(pick, pool, seuil)
    C = math.comb(pool, pick)
    print(f"{len(lines)} lignes | paires de lignes selon le nombre de numéros communs : {overlaps(lines)}")
    print(f"contrôle de la simulation : gain par ligne {freq:.5f} (exact {p1:.5f})")
    for i, l in enumerate(lines):
        if a.jeu == "max" and i % bloc == 0:
            print(f"Participation {i // bloc + 1}")
        print("  " + " ".join(f"{n:02d}" for n in l) + f"   popularité {sum(pop[n] for n in l):+.2f}")
    net = net_gain(lines, a.jeu)
    print(f"{'lignes':>6} {'au moins un lot':>16} {'(au hasard)':>12} {'lot en argent':>14} {'argent > mise':>14} {'gros lot : 1 sur':>18}")
    for k in range(1, len(lines) + 1):
        if k % bloc == 0 or k == len(lines) or a.jeu == "649":
            print(f"{k:>6} {p_any[k - 1]:>15.1%} {1 - (1 - p1) ** k:>12.1%} {p_cash[k - 1]:>14.1%} {net[k - 1]:>14.1%} {C / k:>18,.0f}".replace(",", " "))


if __name__ == "__main__":
    main()
