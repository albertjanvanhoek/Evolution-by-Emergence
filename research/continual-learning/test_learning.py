"""Mechanism and identity checks. No assertion requires a favourable effect."""
import unittest
from dataclasses import replace
from fractions import Fraction as F

from learning import (ARMS, State, World, chain, direct, history,
                      renewal, start, stationary, step, worlds)


class Timing(unittest.TestCase):
    def test_move_after_act_before_check(self):
        w = World(m=F(1), absence_only=True)
        ledger, row = step(w, "keep", start(w, "keep"))
        self.assertEqual(ledger.correct, 1)
        self.assertEqual(row, {State(w.L, False, True): w.p,
                               State(1, False, True): 1 - w.p})
        full = replace(w, absence_only=False)
        self.assertEqual(step(full, "keep", start(full, "keep"))[1],
                         {State(0, True, True): w.p, State(1, False, True): 1 - w.p})

    def test_truth_does_not_change_action_or_access(self):
        w = World(absence_only=True)
        for arm in ARMS:
            for up in (True, False):
                entries = [step(w, arm, State(1, truth, up))[0] for truth in (True, False)]
                self.assertEqual([x.correct + x.stale for x in entries], [1, 1])
                self.assertEqual(entries[0].checks, entries[1].checks)
                self.assertEqual(entries[0].attempts, entries[1].attempts)

    def test_new_damage_keeps_the_observation(self):
        w = World()
        ledger, row = step(w, "repair", start(w, "repair"))
        self.assertEqual(ledger.attempts, 0)
        self.assertEqual(row[State(0, True, False)], w.p * w.d)

    def test_repair_charged_before_outcome_and_use_deferred(self):
        w = World()
        s = State(w.L, False, False)
        ledger, row = step(w, "repair", s)
        self.assertEqual(ledger.value(w), -w.c)
        self.assertEqual(row, {State(w.L, False, True): w.r, s: 1 - w.r})
        ledger, row = step(w, "abandon", s)
        self.assertEqual((ledger.value(w), row), (0, {s: 1}))

    def test_untargeted_observation_finds_a_location(self):
        w = World(absence_only=True)
        ledger, row = step(w, "erase", start(w, "erase"))
        self.assertEqual(ledger.value(w), -w.q * w.k)
        self.assertEqual(row[State(0, True, True)], w.q)

    def test_freeze_retains_record_but_refunds_checks(self):
        w = World()
        path = history(w, "freeze", 10)
        for h, val in enumerate(path):
            self.assertEqual(val, sum(2 * (1 - w.m)**j - 1 for j in range(min(h, w.L))))


class ExactChecks(unittest.TestCase):
    def test_all_reachable_states(self):
        for _, w in worlds():
            for arm in ARMS:
                rows, _ = chain(w, arm)
                for s in rows:
                    self.assertTrue(0 <= s.age <= w.L)
                    if s.age == 0:
                        self.assertTrue(s.correct)
                    if s.age == w.L:
                        self.assertFalse(s.correct)
                    self.assertTrue(all(isinstance(x, F) for x in rows[s].values()))

    def test_balance_against_renewal_including_absences(self):
        cases = [w for _, w in worlds()]
        cases += [World(L=1, m=F(0)), World(L=2, p=F(1, 3), m=F(1), absence_only=True)]
        for w in cases:
            for arm in ARMS:
                actual = stationary(w, arm)
                self.assertTrue(all(isinstance(x, F) for x in actual))
                if arm in ("freeze", "abandon"):
                    self.assertEqual(actual, (0, 0, 0, 0))
                else:
                    self.assertEqual(actual, renewal(w, arm == "repair")[0])

    def test_replay_by_first_observation(self):
        for _, w in worlds():
            n = 2 * w.L + 3
            k, y = [history(w, a, n) for a in ("keep", "replay")]
            self.assertEqual([a - b for a, b in zip(k, y)],
                             [direct(w, h) for h in range(n + 1)])

    def test_equal_access_removes_the_replay_difference(self):
        for name, w in worlds():
            if name == "equal_access":
                self.assertEqual(history(w, "replay", 60), history(w, "erase", 60))

    def test_erasure_recursion(self):
        for _, w in worlds():
            k, e = [history(w, arm, 16) for arm in ("keep", "erase")]
            for h in range(16):
                self.assertEqual(e[h+1], w.q * (k[h] - w.k) + (1 - w.q) * e[h])

    def test_repair_threshold_and_two_prices(self):
        for _, w in worlds():
            ledger = stationary(w, "repair")
            free = ledger.value(replace(w, c=F(0)))
            threshold = free * (w.d + w.r) / w.d
            self.assertEqual(ledger.value(replace(w, c=threshold)), 0)
            for price in (F(0), F(2)):
                other = replace(w, c=price)
                self.assertEqual(ledger, stationary(other, "repair"))
                self.assertEqual(ledger.value(other), free - price * w.d / (w.d + w.r))


if __name__ == "__main__":
    unittest.main()
