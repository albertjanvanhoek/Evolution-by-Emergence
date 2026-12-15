"""Checks added after the initial run. Use sets and count first hits backwards."""
import csv
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import unittest

from exact import graph
from machine import PAIRS, PINS, COUNT, ALL, HARVEST, PRICE, bits, coverage
from forks import compare, depths_paid, examples, grid

ROOT = Path(__file__).parent


def slow_coverage(menu):
    """Reference controller on explicit sets, with no imported balance/bit logic."""
    tests = PINS + tuple(sorted(PAIRS[t] for t in menu))
    yes_sets = [frozenset(i for i, x in enumerate(PAIRS) if set(t).intersection(x))
                for t in tests]

    def leaves(options, ticks):
        if len(options) == 1:
            return options
        if not ticks:
            return set()
        buckets = [options & hit for hit in yes_sets]
        pick = min(buckets, key=lambda a: abs(len(options) - 2 * len(a)))
        return leaves(pick, ticks - 1) | leaves(options - pick, ticks - 1)

    return leaves(set(range(COUNT)), 7)


class CheckResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.states, cls.edges, cls.common, cls.targets = graph()

    def test_graph_against_explicit_sets(self):
        for state, row in zip(self.states, self.edges):
            self.assertEqual({x for x, _ in row}, slow_coverage(state))
            for x, dest in row:
                if not state or state[-1] == x:
                    expected = state or (x,)
                else:
                    expected = (state[-1], x)
                self.assertEqual(self.states[dest], expected)

    def test_newest_two_and_reset(self):
        self.assertEqual(len(self.states), 1282)
        self.assertEqual(set(bits(self.targets)), {i for i, x in enumerate(PAIRS)
                                                  if max(x) < 9})
        self.assertEqual(self.common.bit_count(), 10)
        for i in range(len(self.states)):
            self.assertTrue(all(j in dict(self.edges[i]) for j in bits(self.common)))

    def test_forks_without_bit_operations(self):
        row = examples()["primary"]
        counts = [0] * 8
        empty = slow_coverage(())
        single = [slow_coverage((k,)) for k in range(COUNT)]
        for a in empty:
            for b in set(range(COUNT)) - {a}:
                counts[0] += 1
                counts[1] += b in single[a] - empty
                counts[2] += b in empty - single[a]
                if b not in single[a] - empty:
                    continue
                self.assertTrue(set(PAIRS[a]).isdisjoint(PAIRS[b]))
                both = slow_coverage((a, b))
                for c in set(range(COUNT)) - {a, b}:
                    counts[3] += c in both - single[a]
                    counts[4] += c in single[a] - both
                    counts[5] += c in single[b] - empty
                    counts[6] += c in empty - single[b]
                    counts[7] += c in (both - single[a]) & (single[b] - empty)
        keys = ("first", "win_B", "lose_B", "win_C", "lose_C", "solo_win_C",
                "solo_lose_C", "chains")
        self.assertEqual(counts, [row[k] for k in keys])
        self.assertEqual(counts[-1], 175)

    def test_price_frontier(self):
        for row in grid():
            q = row["q0"]
            predicted = q == row["q1"] == row["q2"] and 4 <= q <= 10
            self.assertEqual(row["P1"], int(predicted), row)
        self.assertFalse(compare(*depths_paid(HARVEST, PRICE * 2))[0]["P1"])

    def test_reverse_first_hit_count(self):
        # Directly count successes, including all suffixes after a first hit.
        # This is the opposite direction from the signed forward recurrence.
        with (ROOT / "data/bound.csv").open(encoding="utf-8") as file:
            table = list(csv.DictReader(file))
        totals = [0] * len(table)
        for z in bits(self.targets):
            starts = [k for a, k in self.edges[0] if a != z]
            trans = [(COUNT - len(row), [k for x, k in row if x != z],
                      int(z in dict(row))) for row in self.edges]
            hits = [0] * len(trans)
            suffixes = 1
            for t in range(1, len(table)):
                hits = [miss * hits[i] + sum(hits[k] for k in dst) + success * suffixes
                        for i, (miss, dst, success) in enumerate(trans)]
                totals[t] += sum(hits[k] - hits[0] for k in starts)
                suffixes *= COUNT
        for t, (expected, row) in enumerate(zip(totals, table)):
            self.assertEqual(int(row["numerator"]), expected)
            self.assertEqual(int(row["denominator"]), 21 * 66 ** t)
        peak = Fraction(totals[12], 21 * 66 ** 12)
        self.assertTrue(all(Fraction(x, 21 * 66 ** t) < peak
                            for t, x in enumerate(totals) if t != 12))
        self.assertLess(Fraction(int(table[-1]["positive"]), 21 * 66 ** 32), peak)

    def test_label_order_control(self):
        # Each possible pair can be the first two single tests under some order.
        for pair in combinations(range(12), 2):
            self.assertEqual([x for x in PAIRS if set(pair) <= set(x)], [pair])
        self.assertEqual(coverage((), 7).bit_count(), 21)
        self.assertNotEqual(self.targets, ALL)


if __name__ == "__main__":
    unittest.main()
