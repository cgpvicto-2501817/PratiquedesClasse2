"""Tests statistiques en bibliothèque standard seulement."""
import math
from collections import Counter

from .data import POOL, PICK


def _gammainc_upper(a, x):
    """Gamma incomplète régularisée Q(a, x) (Numerical Recipes)."""
    if x <= 0:
        return 1.0
    if x < a + 1:  # série
        ap, s, d = a, 1.0 / a, 1.0 / a
        for _ in range(1000):
            ap += 1
            d *= x / ap
            s += d
            if abs(d) < abs(s) * 1e-12:
                break
        return 1.0 - s * math.exp(-x + a * math.log(x) - math.lgamma(a))
    b = x + 1 - a  # fraction continue
    c, d = 1e300, 1.0 / b
    h = d
    for i in range(1, 1000):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = 1e-300 if abs(d) < 1e-300 else d
        c = b + an / c
        c = 1e-300 if abs(c) < 1e-300 else c
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1) < 1e-12:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi2_pvalue(stat, dof):
    return _gammainc_upper(dof / 2.0, stat / 2.0)


def uniformity(draws, pool, pick):
    """Khi carré : les numéros sortent-ils à fréquence égale ?

    Les numéros d'un même tirage sont tirés SANS remise, donc leurs effectifs sont négativement
    corrélés : le khi carré de Pearson brut a pour espérance pool - pick (43 au 6/49) et non
    pool - 1 (48). On le multiplie par (pool - 1) / (pool - pick) avant de le comparer à la loi
    du khi carré à pool - 1 degrés de liberté (Joe, 1993 ; Genest et coll., 2002 — à valider).
    Sans cette correction, la p-valeur est trop grande et le test trop indulgent."""
    counts = Counter(n for d in draws for n in d)
    expected = len(draws) * pick / pool
    raw = sum((counts.get(n, 0) - expected) ** 2 / expected for n in range(1, pool + 1))
    stat = raw * (pool - 1) / (pool - pick)
    return {"chi2": stat, "chi2_brut": raw, "dof": pool - 1, "p_value": chi2_pvalue(stat, pool - 1)}


def uniformity_test(draws):
    return uniformity(draws, POOL, PICK)


def binom_sf(k, n, p):
    """P(X >= k) pour X ~ Binomiale(n, p), exact."""
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))
