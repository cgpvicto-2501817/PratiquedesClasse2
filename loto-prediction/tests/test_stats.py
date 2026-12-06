import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from loto import data, stats, backtest
from loto.strategies import STRATEGIES, hot


class T(unittest.TestCase):
    def test_chi2_known_value(self):
        # P(chi2_1 > 3.841) ~ 0.05
        self.assertAlmostEqual(stats.chi2_pvalue(3.841, 1), 0.05, places=3)

    def test_no_future_leak(self):
        draws = data.simulate(200, 3)
        seen = []
        def spy(history, rng):
            seen.append(len(history)); return [1, 2, 3, 4, 5, 6]
        backtest.run(draws, spy, warmup=50)
        self.assertEqual(seen, list(range(50, 200)))

    def test_null_lottery_not_flagged(self):
        draws = data.simulate(3000, 11)
        self.assertGreater(stats.uniformity_test(draws)["p_value"], 0.01)

    def test_biased_lottery_detected(self):
        draws = data.simulate_biased(3000, 5, boost=2.0)
        self.assertLess(stats.uniformity_test(draws)["p_value"], 0.001)

    def test_strategies_valid(self):
        draws = data.simulate(100, 2)
        import random
        for fn in STRATEGIES.values():
            p = fn(draws, random.Random(0))
            self.assertEqual(len(set(p)), 6)
            self.assertTrue(all(1 <= n <= 49 for n in p))


if __name__ == "__main__":
    unittest.main()
