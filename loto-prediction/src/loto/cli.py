"""Usage :
    python -m loto.cli --simulate 2000          # contrôle négatif : loterie honnête
    python -m loto.cli --simulate-biased 2000   # contrôle positif : loterie truquée
    python -m loto.cli --csv data/tirages.csv   # vrais tirages
"""
import argparse

from . import data, stats, backtest
from .strategies import STRATEGIES


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--csv")
    g.add_argument("--simulate", type=int)
    g.add_argument("--simulate-biased", type=int)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()

    if a.csv:
        draws = data.load_csv(a.csv)
    elif a.simulate:
        draws = data.simulate(a.simulate, a.seed)
    else:
        draws = data.simulate_biased(a.simulate_biased, a.seed)

    u = stats.uniformity_test(draws)
    print(f"{len(draws)} tirages | khi carré={u['chi2']:.1f} (ddl={u['dof']}) p={u['p_value']:.3f}")
    print(f"{'stratégie':<18}{'moy.':>8}{'attendu':>9}{'z':>7}{'p':>8}{'p Bonf.':>9}")
    for r in backtest.evaluate_all(draws, STRATEGIES):
        print(f"{r['strategie']:<18}{r['moyenne']:>8.3f}{r['attendu_hasard']:>9.3f}"
              f"{r['z']:>7.2f}{r['p_value']:>8.3f}{r['p_bonferroni']:>9.3f}")


if __name__ == "__main__":
    main()
