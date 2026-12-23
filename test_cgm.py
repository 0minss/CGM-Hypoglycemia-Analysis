import unittest
from cgm import summarize, episodes


class TestCGM(unittest.TestCase):
    def test_cutoffs(self):
        r = summarize([54, 70])
        self.assertEqual((r["tbr54_pct"], r["tbr70_pct"]), (0, 50))

    def test_risk_boundaries(self):
        self.assertTrue(summarize([60] * 4 + [100] * 96)["risk"])
        self.assertTrue(summarize([50] + [100] * 99)["risk"])
        self.assertFalse(summarize([60] * 3 + [100] * 97)["risk"])

    def test_gap(self):
        r = summarize([50, 50, None, 50])
        self.assertEqual((r["events70"], r["tbr54_pct"]), (0, 100))

    def test_end_of_grid(self):
        self.assertEqual(list(episodes([100] * 24 + [50] * 3, 54)), [(2, 15)])

    def test_long_run(self):
        self.assertEqual(list(episodes([50] * 100, 70)), [(0, 500)])
        self.assertFalse(list(episodes([50] * 101, 70)))

    def test_invalid(self):
        for grid in ([], [None], [float("nan")], [-1]):
            with self.assertRaises(ValueError):
                summarize(grid)
