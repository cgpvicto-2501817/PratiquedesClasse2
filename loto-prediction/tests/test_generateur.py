import datetime as dt, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
try:
    import numpy as np
    from loto import generateur as G
except ImportError:
    np = None


@unittest.skipIf(np is None, "numpy absent")
class T(unittest.TestCase):
    def setUp(self):
        d0 = dt.date(2019, 5, 15)
        self.dates = [(d0 + dt.timedelta(i)).isoformat() for i in range(1500) if (d0 + dt.timedelta(i)).weekday() in (2, 5)]
        self.cal = G.calendar(self.dates)
        self.n = len(self.dates)
        self.null = G.null_distribution(self.n, self.cal, 150, 1)

    def test_all_statistics_present(self):
        s = G.stats(*G.honest(np.random.default_rng(0), self.n), self.cal)
        self.assertEqual(set(s), set(G.LABELS))

    def test_short_cycle_generator_detected(self):
        m, b = G.honest(np.random.default_rng(3), 40)
        reps = self.n // 40 + 1
        main, bonus = np.tile(m, (reps, 1))[: self.n], np.tile(b, reps)[: self.n]
        res = G.pvalues(G.stats(main, bonus, self.cal), self.null)
        self.assertLess(res["quasi_doublons"][2], 0.02)

    def test_rank_is_uniform_scale(self):
        first = np.array([[0, 1, 2, 3, 4, 5]])
        last = np.array([[43, 44, 45, 46, 47, 48]])
        r = lambda x: int(G.COMB[x, np.arange(1, 7)].sum())
        self.assertEqual(r(first), 0)
        self.assertEqual(r(last), G.TOTAL - 1)


if __name__ == "__main__":
    unittest.main()
