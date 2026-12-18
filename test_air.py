import unittest
from air import leakage, annual


class AirTests(unittest.TestCase):
    def test_examples(self):
        self.assertAlmostEqual(leakage(6, 18, 42), 1.8)
        energy, cost = annual(0.5, 0.12, 4000, 0.4)
        self.assertAlmostEqual(energy, 14400)
        self.assertAlmostEqual(cost, 5760)

    def test_limits(self):
        self.assertEqual(leakage(6, 0, 60), 0)
        self.assertEqual(leakage(6, 60, 0), 6)
        self.assertEqual(annual(0, 0.12, 8000, 0.4), (0, 0))

    def test_invalid(self):
        for inputs in [(0, 1, 1), (6, 0, 0), (6, -1, 2), (float("nan"), 1, 2)]:
            self.assertRaises(ValueError, leakage, *inputs)
        for inputs in [(1, 1, 8785, 1), (1, 0, 12, 1), (1, 1, 12, float("inf"))]:
            self.assertRaises(ValueError, annual, *inputs)

