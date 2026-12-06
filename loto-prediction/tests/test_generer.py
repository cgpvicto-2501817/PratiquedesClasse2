import random, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from loto import generer, popularite


class T(unittest.TestCase):
    def test_lines_valid_and_unpopular(self):
        rng = random.Random(1)
        pop = {n: (0.2 if n <= 31 else -0.2) for n in range(1, 50)}
        lines = generer.generate(pop, 8, rng)
        self.assertEqual(len(lines), 8)
        for l in lines:
            self.assertEqual(len(set(l)), 6)
            self.assertTrue(generer.acceptable(l))
            self.assertLess(generer.score(l, pop), 0)

    def test_draw_dates(self):
        d = generer.draw_dates("2026-12-06", 30)
        self.assertEqual(len(d), 8)
        self.assertEqual(d[0].isoformat(), "2026-12-09")

    def test_ridge_recovers_popularity(self):
        rng = random.Random(0)
        true = [None] + [rng.gauss(0, 0.1) for _ in range(49)]
        rows = [{"nums": sorted(rng.sample(range(1, 50), 6))} for _ in range(400)]
        y = [-11 + sum(true[n] for n in r["nums"]) + rng.gauss(0, 0.02) for r in rows]
        _, b = popularite.fit(rows, y, 0.1)
        m = sum(true[1:]) / 49
        self.assertLess(max(abs(b[n] - (true[n] - m)) for n in range(1, 50)), 0.03)


if __name__ == "__main__":
    unittest.main()
