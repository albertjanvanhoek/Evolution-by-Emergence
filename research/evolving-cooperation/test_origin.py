"""Small exhaustive checks for ORIGIN.md. Independent of the reserve experiment."""
from fractions import Fraction
from itertools import product
import unittest


def subsets(n):
    return [frozenset(i for i, flag in enumerate(flags) if flag)
            for flags in product((False, True), repeat=n)]


def local_rules(states):
    """All monotone Boolean tables that are off at empty and on at full."""
    middle = states[1:-1]
    for values in product((False, True), repeat=len(middle)):
        active = {states[-1]} | {x for x, bit in zip(middle, values) if bit}
        if all(y in active for x in active for y in states if x <= y):
            yield active


def collapses(step, allowed):
    """Block every absent role permanently. Begin with all allowed roles."""
    x = allowed
    for _ in range(len(allowed)):
        x = step[x] & allowed
    return not x


def audit(n):
    states = subsets(n)
    full = states[-1]
    roles = tuple(range(n))
    count = minimal_count = cycles = 0
    for rules in product(local_rules(states), repeat=n):
        count += 1
        step = {x: frozenset(i for i in roles if x in rules[i]) for x in states}
        minimal = all(not (x <= step[x]) for x in states[1:-1])
        all_collapse = all(collapses(step, full-{i}) for i in roles)
        if minimal != all_collapse:
            raise AssertionError(("permanent block", step))
        if not minimal:
            continue
        minimal_count += 1
        persists = False
        for start in states[:-1]:
            x = start
            seen = set()
            while x and x not in seen:
                seen.add(x)
                x = step[x]
                if x == full:
                    raise AssertionError(("reached full", start, step))
            persists |= bool(x)
        cycles += int(persists)
    return count, minimal_count, cycles


class OriginTests(unittest.TestCase):
    def test_all_monotone_rules_through_three_roles(self):
        self.assertEqual(audit(1), (1, 1, 0))
        self.assertEqual(audit(2), (16, 4, 1))
        self.assertEqual(audit(3), (5832, 536, 94))

    def test_turnover_and_timing(self):
        def replace(s):
            return frozenset(1-i for i in s)

        a, b = frozenset({0}), frozenset({1})
        self.assertEqual(replace(a | b), a | b)
        self.assertEqual(replace(a), b)
        self.assertEqual(replace(b), a)
        # One round of overlap at founding. No further carryover.
        s = a | replace(a)
        self.assertEqual(s, a | b)
        self.assertEqual(replace(s), s)

    def test_an_extra_route_changes_minimality(self):
        # A can renew itself and make B. B can renew A.
        def step(s):
            return ({0} if 1 in s else set()) | ({0, 1} if 0 in s else set())

        self.assertEqual(step({0}), {0, 1})
        self.assertEqual(step({0, 1}), {0, 1})
        self.assertEqual(step({0}) & {0}, {0})  # A remains after B is blocked

    def test_multiplication_and_the_first_exchange(self):
        def advance(x, y):
            return y*Fraction(1, 2), 2*x

        self.assertEqual(advance(1, 2), (1, 2))
        self.assertEqual(advance(*advance(1, 1)), (1, 1))
        self.assertLess(advance(1, 1)[0], 1)  # a floor of one prevents round two


if __name__ == "__main__":
    for n in (1, 2, 3):
        print(n, *audit(n))
