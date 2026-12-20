"""Exploratory equal-cost comparison, including the decision to abstain."""
from dataclasses import replace
from fractions import Fraction as F
import unittest

from learning import World, renewal, stationary
from schedule import age_gain, comparisons, uniform_world


class MatchedSchedule(unittest.TestCase):
    def test_equal_bills_and_age_identity(self):
        cases = list(comparisons())  # Also checks stationary gain against age sum.
        self.assertEqual(len(cases), 12)
        for name, w, _, a, other, b, diff, optional in cases:
            self.assertEqual((a.checks, a.attempts), (b.checks, b.attempts))
            self.assertLessEqual(other.p, w.p)
            self.assertGreaterEqual(optional, 0)
            if name == "fast_moves":
                self.assertEqual(optional, 0)
            if name == "equal_access":
                self.assertEqual((diff, optional), (0, 0))
            if name == "primary" and w.L == 3:
                self.assertEqual(optional, diff)

    def test_three_round_crossover(self):
        for m in (F(0), F(1, 8), F(3698, 10000), F(3699, 10000), F(3, 4), F(1)):
            w = World(m=m)
            a = stationary(w, "keep")
            other = uniform_world(w, a.checks, False)
            b = stationary(other, "keep")
            self.assertEqual(a.checks, F(4, 17))
            self.assertEqual(b.value(other) - a.value(w),
                             F(4, 17) * F(9, 34**2) * (86*m*m - 240*m + 77))
            if m == F(3698, 10000):
                self.assertGreater(b.value(other), a.value(w))
            elif m == F(3699, 10000):
                self.assertLess(b.value(other), a.value(w))

    def test_declining_matches_shorter_scoring_window(self):
        # Lower L only for the reward sum. Keep the original observation
        # clock and number of checks. In full feedback, an action at age j
        # earns its mean score exactly when the record survived j misses.
        for repair in (False, True):
            for m in (F(0), F(1, 8), F(3, 8), F(3, 4)):
                w = World(L=12, m=m)
                original = renewal(w, repair)[0]
                u = uniform_world(w, original.checks, repair)
                length = sum(2 * (1 - m)**j > 1 for j in range(w.L))

                def per_check(world):
                    short = renewal(replace(world, L=length), repair)[0]
                    return (short.correct - short.stale) / short.checks

                self.assertEqual(age_gain(w, u.p, original.checks, repair, can_decline=True),
                                 original.checks * (per_check(u) - per_check(w)))

    def test_absence_only_does_not_supply_full_feedback(self):
        with self.assertRaises(ValueError):
            uniform_world(World(absence_only=True), F(1, 4), False)


if __name__ == "__main__":
    unittest.main()
