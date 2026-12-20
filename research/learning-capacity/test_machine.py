"""Audit physical, informational and numerical boundaries with small cases."""
import unittest
from itertools import combinations

import machine as m
from histories import interval, target, history
from forks import depths_paid


class CheckMachine(unittest.TestCase):
    def test_expiry_and_no_revival(self):
        old = m.Machine(49, (3, 10))
        new, _, bill, _ = m.renew(old, 0, m.CORE - 1)
        self.assertIsNone(new)
        self.assertEqual(bill.unused, m.CORE - 1)
        self.assertEqual(m.renew(new, 0, 100000), (None, None, m.Bill(), ()))
        alive, _, bill, _ = m.renew(old, 0, m.CORE)
        self.assertEqual(alive, m.Machine(50))
        self.assertTrue(set(old.parts).isdisjoint(alive.parts))
        self.assertEqual(bill.core, m.CORE)

    def test_ledger(self):
        with self.assertRaises(ValueError):
            m.Bill(intake=4, trials=8, unused=-4)
        with self.assertRaises(ValueError):
            m.Bill(intake=4, core=1)
        with self.assertRaises(ValueError):
            m.renew(m.Machine(), 9, -1)

    def test_refund_can_buy_whole_pulse(self):
        self.assertEqual(depths_paid(m.CORE + 9, 1), (2, 1, 1))
        self.assertEqual(depths_paid(m.CORE + 11, 1), (2, 2, 2))
        old = m.Machine(0, (6, 8))
        new, found, bill, trail = m.renew(old, 12, 14, 2, trace=True)
        self.assertIsNone(found)
        self.assertEqual(trail, ())
        self.assertEqual(new.menu, (8,))
        self.assertEqual(bill.copies, 2)

    def test_timing_and_copy_charges(self):
        old = m.Machine(9, (1, 15))
        for plate, final in [(4, (15, 4)), (1, (15, 1)), (15, (1, 15))]:
            new, found, bill, log = m.renew(old, plate, 100, 2, trace=True)
            self.assertEqual(new.menu, final)
            self.assertEqual(new.generation, 10)
            self.assertEqual((bill.core, bill.copies, bill.issue), (12, 4, 2))
            self.assertEqual(found, plate)
            self.assertEqual(log[-1][-1], 1)
            self.assertTrue(all(t in m.menu_tests(old.menu) for t, _, _ in log))
            fixed, answer, same, _ = m.renew(old, plate, 100, 2, fixed=True)
            self.assertEqual((fixed.menu, answer, same), (old.menu, found, bill))

    def test_no_guessing_or_early_reuse(self):
        old = m.Machine()
        _, found, b, trail = m.renew(old, 0, m.CORE + m.PULSE + 1, trace=True)
        self.assertIsNone(found)
        self.assertEqual(trail, (((0,), 1, 11),))
        self.assertEqual(b.issue, 0)
        new, answer, _, log = m.renew(old, 0, 99, trace=True)
        self.assertEqual(log, (((0,), 1, 11), ((1,), 1, 1)))
        self.assertEqual((new.menu, answer), ((0,), 0))

    def test_prefix_independence(self):
        # A world can enter the controller only through the answer bit.
        for menu in [(), (2,), (6, 19)]:
            for yes in (True, False):
                seen = []
                def observe(test):
                    seen.append(test)
                    return yes
                got, _ = m.interrogate(menu, 1, observe)
                self.assertIsNone(got)
                self.assertEqual(seen, [m.choose(m.ALL, menu)])

    def test_slow_fast_and_independent_candidate_lists(self):
        for menu in [(), (48,), (5, 0), (12, 51)]:
            for hidden, actual in enumerate(m.PAIRS):
                states = list(combinations(range(12), 2))
                answer, trace = m.interrogate(menu, 20, lambda t: bool(set(t) & set(actual)))
                self.assertEqual(answer, hidden)
                self.assertEqual(len(trace), m.depths(tuple(sorted(menu)))[hidden])
                for test, yes, left in trace:
                    def score(t):
                        k = sum(bool(set(p) & set(t)) for p in states)
                        return min(k, len(states) - k)
                    self.assertEqual(test, max(m.menu_tests(menu), key=score))
                    states = [p for p in states if bool(set(test) & set(p)) == yes]
                    self.assertEqual(len(states), left)
                self.assertEqual(states, [actual])
                for w in (12, 18, 30, 72):
                    arg = m.Machine(2, menu), hidden, w, 2
                    self.assertEqual(m.renew(*arg, trace=True)[:3], m.renew(*arg)[:3])

    def test_pair_is_two_singles(self):
        for pair in m.PAIRS:
            self.assertEqual(m.YES[pair], m.YES[pair[:1]] | m.YES[pair[1:]])

    def test_optimal_two_questions(self):
        # Only the two positive single-pin responses can specify one pair.
        self.assertEqual(m.optimal_counts((), 2), (0, 0, 1))

    def test_sampling_and_moments(self):
        self.assertEqual(interval(2, 0, 2), (0.0, -1.96, 1.96))
        self.assertEqual(interval(3, 6, 12), (2.0, 2.0, 2.0))
        self.assertEqual(target(5000, 5), target(5000, 5))
        self.assertLess(target(5000, 5), m.COUNT)
        self.assertEqual(len(set(m.bits(m.ALL))), 66)

    def test_credits_distinct_and_exclude_founder(self):
        # The fixed single switches can always identify the two lowest pins.
        x = tuple(history(m.Machine(1), 0, [0] * 4, {0}, True))
        y = tuple(history(m.Machine(1), 3, [0] * 4, {0}, True))
        self.assertEqual(x[-1][:4], (4, 0, 0, 0))
        self.assertEqual(y[-1][:4], (4, 1, 0, 0))


if __name__ == "__main__":
    unittest.main()
