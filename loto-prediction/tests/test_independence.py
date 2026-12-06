import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from loto import data, independence


class T(unittest.TestCase):
    def test_honest_lottery_passes(self):
        res = independence.test(data.simulate(800, 42), sims=150, seed=1)
        self.assertTrue(all(p * len(res) > 0.05 for _, _, p in res.values()))

    def test_sticky_lottery_detected(self):
        res = independence.test(data.simulate_sticky(800, 7, boost=2.0), sims=150, seed=1)
        self.assertLess(res["repetitions_lag1"][2], 0.01)
        self.assertLess(res["ecarts_khi2"][2], 0.01)

    def test_expected_repeats(self):
        res = independence.test(data.simulate(800, 3), sims=150, seed=2)
        self.assertAlmostEqual(res["repetitions_lag1"][1], 36 / 49, places=2)


if __name__ == "__main__":
    unittest.main()
