"""Fast checks for drift/run.py. From research/learning-capacity: python3 -B -m unittest drift.test_drift"""
import unittest

from drift import run as dr
from machine import PAIRS


class Drift(unittest.TestCase):
    def test_plates_inside_region(self):
        regions, plates = dr.world(6, 0.05, 7)
        self.assertEqual(len(plates), dr.WARM + dr.POST)
        for s, p in zip(regions, plates):
            self.assertEqual(len(s), 6)
            self.assertTrue(set(PAIRS[p]) <= s)

    def test_no_drift_keeps_region(self):
        regions, _ = dr.world(6, 0.0, 3)
        self.assertEqual(len(set(regions)), 1)

    def test_full_drift_changes_region(self):
        regions, _ = dr.world(6, 1.0, 3)
        self.assertGreater(len(set(regions)), 40)

    def test_whole_world_region(self):
        regions, plates = dr.world(12, 0.2, 5)
        self.assertTrue(all(len(s) == 12 for s in regions))

    def test_arms_share_warm_up_and_ledger(self):
        h = dr.history(6, 0.05, 11)
        for arm in dr.ARMS:
            self.assertEqual(len(h[arm]["solved"]), dr.POST)
            self.assertEqual(sum(h[arm]["ledger"].values()), dr.POST * 43)
        # Freeze and keep start from the same machine: their first round must agree.
        self.assertEqual(h["keep"]["solved"][0], h["freeze"]["solved"][0])

    def test_designer_and_singles_never_learn(self):
        h = dr.history(6, 0.1, 2)
        self.assertEqual(h["singles"]["held"], 0)
        self.assertEqual(h["designer"]["held"], 2 * len(dr.BLOCKS["late"]))

    def test_interval(self):
        m, lo, hi = dr.interval([0, 1, 0, 1])
        self.assertAlmostEqual(m, 0.5)
        self.assertLess(lo, m)
        self.assertGreater(hi, m)


if __name__ == "__main__":
    unittest.main()
