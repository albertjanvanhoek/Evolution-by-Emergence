"""Direct distance checks, counterfactual histories and published count checks."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from math import ceil, comb, cos, inf, pi
from pathlib import Path
import unittest

import count105
import parts105
import rebuild as rb
from polygons import classes, cyclotomic, divide, primes, turns

HERE = Path(__file__).parent


class Replacement(unittest.TestCase):
    def test_shortest_and_triples(self):
        # Exhaust the small shapes without using the chord formula for delivery.
        for n in range(5, 46, 2):
            for x in classes(n):
                t = turns(x, n)
                cost = rb.travel(x, n)
                self.assertAlmostEqual(min(cost[i][j] for i in range(n)
                                           for j in range(i)), 1)
                for j in range(n):
                    lost = {(j-1) % n, j, (j+1) % n}
                    m = max(t[j-1], t[(j+1) % n])
                    expected = 2 + 4*cos(m*pi/(2*n))**2
                    self.assertAlmostEqual(rb.required(cost, lost, 1), expected)
                self.assertTrue(any(max(t[i], t[i-2]) <= 2 for i in range(n)))

    def test_composite_construction(self):
        for n in range(9, 106, 2):
            p = min(primes(n))
            if p == n:
                continue
            x = rb.grouped_flip(n, p)
            t = turns(x, n)
            self.assertEqual(t.count(4), p)
            self.assertEqual(t.count(1), 2*p)
            for power in (1, 2):
                regular = rb.thresholds(0, n, 3, 1, True, power)
                changed = rb.thresholds(x, n, 3, 1, True, power)
                self.assertEqual(sum(a < b-1e-10 for a, b in zip(changed, regular)), 2*p)
                self.assertEqual(sum(a > b+1e-10 for a, b in zip(changed, regular)),
                                 3 if n == 9 else 0)

    def test_exact_cost_profiles(self):
        for x in (0, 73):
            for k in (1, 2, 3):
                self.assertEqual(rb.profile(rb.thresholds(x, 9, k, 2)),
                                 [(float(k), comb(9, k))])
                if k < 3:
                    self.assertEqual(rb.profile(rb.thresholds(x, 9, k, 1)),
                                     [(float(k), comb(9, k))])
        regular = rb.thresholds(0, 9, 3, 1)
        other = rb.thresholds(73, 9, 3, 1)
        self.assertAlmostEqual(rb.survival(regular, 5, 10), (75/84)**10)
        self.assertAlmostEqual(rb.survival(other, 5, 10), (81/84)**10)
        self.assertEqual(rb.survival(regular, 5.7, 10), 1)
        self.assertAlmostEqual(rb.survival(other, 5.7, 10), (81/84)**10)
        for x, counts in [(148617, [9, 12]), (313747, [12, 6, 3])]:
            self.assertEqual([k for w, k in rb.profile(rb.thresholds(x, 21, 3, 1, True))],
                             counts)
            self.assertEqual(rb.profile(rb.thresholds(x, 21, 3, 2)), [(3, 1330)])

    def test_histories_and_ledger(self):
        s = rb.side(15)
        # One unit per body, one per unit length, transport coefficient one.
        h = (15 + 15*s + 5.5*s*s) / 12
        self.assertAlmostEqual(rb.budget(15, 3, h, 1, 1), 5.5)
        for x, successes in ((0, 0), (1057, 6)):
            costs = rb.thresholds(x, 15, 3, 1, True)
            self.assertAlmostEqual(rb.survival(costs, 5.5, 10), (successes/15)**10)
            self.assertAlmostEqual(rb.survival(costs, 5.5, 10, fixed=True), successes/15)
            blocks = [tuple((i+j) % 15 for j in range(3)) for i in range(15)]
            self.assertEqual(sum(rb.survives(x, 15, [d]*10, 1, h, 1, 1)
                                 for d in blocks), successes)
            self.assertTrue(rb.survives(x, 15, blocks, 2, h, 1, 1))
            self.assertFalse(rb.survives(x, 15, [(), (2, 3, 4)], 1, h, 1, 1))
            self.assertFalse(rb.survives(x, 15, [()], 2, 1, 1, 1))
            self.assertEqual(rb.required(rb.travel(x, 15), range(15), 2), inf)

    def test_movement_table_and_savings(self):
        doc = (HERE / "MOTION.md").read_text()
        pairs = rb.move_pairs()
        self.assertEqual(len(pairs), 10)
        self.assertEqual(pairs[0][1:], (0, 4681, 5))
        for w, x, y, d in pairs:
            self.assertIn(f"| {x} ↔ {y} | {d} | {w:.6f} |", doc)
            self.assertAlmostEqual(w, rb.movement(y, x, 15))
        self.assertAlmostEqual(rb.movement(1057, 1057, 15), 0)
        for block, cycles in [(True, 3), (False, 84)]:
            a = rb.thresholds(0, 15, 3, 1, block)
            b = rb.thresholds(1057, 15, 3, 1, block)
            self.assertTrue(all(y <= x+1e-10 for x, y in zip(a, b)))
            saving = (sum(a) - sum(b)) / len(a)
            self.assertEqual(ceil(rb.movement(0, 1057, 15) / saving), cycles)

    def test_reproduce_table(self):
        f = StringIO()
        with redirect_stdout(f):
            rb.report()
        self.assertEqual(f.getvalue(), (HERE / "rebuild.csv").read_text())


class PolynomialCrossCheck(unittest.TestCase):
    def test_larger_counts(self):
        f = StringIO()
        with redirect_stdout(f):
            count105.family()
        self.assertEqual(f.getvalue(), (HERE / "family.csv").read_text())
        previous = (1, 0)
        doc = (HERE / "LARGER.md").read_text()
        for row in f.getvalue().splitlines()[1:]:
            n, r, total, three, five, missed = map(int, row.split(","))
            self.assertEqual(total - five, missed)
            self.assertLess(three / total, previous[0])
            self.assertGreater(five / total, previous[1])
            previous = (three / total, five / total)
            if r in (7, 11, 13, 17, 23, 31):
                self.assertIn(f"| {n} | {r} | {three/total:.5%} | {five/total:.5%} |", doc)
        with self.assertRaises(ValueError):
            count105.report(9)

    def test_largest_parts(self):
        # Hare and Mossinghoff, arXiv:1203.4107, Table 2, E_1(105,m) for m >= 20.
        words, tail = parts105.tail()
        self.assertEqual(words, 107885)
        self.assertEqual(tail, Counter({20: 20234, 21: 16580, 22: 5609, 23: 2144,
                                        24: 788, 25: 242, 26: 80, 27: 36}))

    def test_alternating_polynomial(self):
        # Check the transformation into the original polynomial convention.
        for n in range(3, 46, 2):
            for x in classes(n):
                h = [(-1)**j * (1-2*((x >> ((j*((n+1)//2)) % n)) & 1))
                     for j in range(n)]
                jumps = [(a-b)//2 for a, b in zip(h, [-h[-1]]+h[:-1])]
                self.assertEqual(sum(v != 0 for v in jumps) % 2, 1)
                divide(jumps, cyclotomic(2*n))


if __name__ == "__main__":
    unittest.main()
