"""Local arithmetic, geometric, resource and reconfiguration regressions."""
import csv
from cmath import exp
from collections import Counter
from itertools import combinations, product
from math import cos, pi, sin
from pathlib import Path
from random import Random
import unittest

import check105
import count105
from polygons import (census, classes, cyclotomic, distances, divide, masks, orbit,
                      primes, reachable, turns, vertices)
from reconfigure import box, path_to_zero


def price(v):
    return sum(abs(z - v[i-1]) for i, z in enumerate(v)) / 2


def repair(v, removed):
    # Reconnect survivors in cyclic order. Keep half-capacity old edges intact.
    n = len(v)
    keep = [i for i in range(n) if i not in removed]
    return sum(abs(v[i] - v[keep[k-1]]) / 2 for k, i in enumerate(keep)
               if (i - keep[k-1]) % n != 1)


class Geometry(unittest.TestCase):
    def test_extrema(self):
        for n in range(3, 46, 2):
            s = 2*sin(pi/(2*n))
            for x in classes(n):
                v = vertices(x, n)
                self.assertAlmostEqual(max(abs(a-b) for a, b in combinations(v, 2)), 1)
                self.assertAlmostEqual(price(v), n*s/2)
                self.assertTrue(all(0 < t < n for t in turns(x, n)))
                costs = [repair(v, {i}) for i in range(n)]
                for i, t in enumerate(turns(x, n)):
                    self.assertAlmostEqual(costs[i], s*cos(t*pi/(2*n)))
                    self.assertAlmostEqual(price(v[:i] + v[i+1:]),
                                           price(v) - s + costs[i])
                self.assertAlmostEqual(max(costs), s*cos(pi/n) if x == 0 else sin(pi/n))
                if x:
                    self.assertLess(sum(costs)/n, s*cos(pi/n))

    def test_near_optimal_prime_shapes(self):
        for n in (3, 5, 13, 17):
            v = vertices(0, n)
            diameter = v[n//2] - v[0]
            self.assertAlmostEqual(abs(diameter), 1)
            aligned = [(z-v[0]) / diameter for z in v]
            previous = 0
            for scale in (.9, .99, .99999):
                w = [complex(z.real, z.imag * scale) for z in aligned]
                self.assertAlmostEqual(max(abs(a-b) for a, b in combinations(w, 2)), 1)
                self.assertLess(previous, price(w))
                self.assertLess(price(w), price(v))
                self.assertGreaterEqual(price(w), scale * price(v))
                previous = price(w)

    def test_all_nine_site_deletions(self):
        for x in classes(9):
            v = vertices(x, 9)
            for k in range(1, 8):
                for lost in combinations(range(9), k):
                    left = [z for i, z in enumerate(v) if i not in lost]
                    kept = sum(abs(v[i]-v[i-1])/2 for i in range(9)
                               if i not in lost and (i-1) % 9 not in lost)
                    self.assertAlmostEqual(repair(v, lost) + kept, price(left))
            costs = [repair(v, {i}) for i in range(9)]
            self.assertEqual([sum(c <= b for c in costs) for b in (.30, .33)],
                             [3, 3] if x else [0, 9])

    def test_twenty_one(self):
        a, b = 148617, 313747
        self.assertNotIn(b, orbit(a, 21))
        self.assertEqual(Counter(turns(a, 21)), Counter(turns(b, 21)))
        for x, word, count in [(a, '3231221', 0), (b, '3321212', 3)]:
            v = vertices(x, 21)
            self.assertEqual(turns(x, 21), tuple(map(int, word))*3)
            costs = [repair(v, {i, (i+1) % 21}) for i in range(21)]
            self.assertEqual(sum(c <= .21 for c in costs), count)


class Arithmetic(unittest.TestCase):
    def test_small_direct_enumeration(self):
        # Direct root sums have a large numerical separation here only.
        for n in (3, 5, 7, 9, 15):
            values = [0j]
            for j in range(n):
                values += [v + exp(2j*pi*j/n) for v in values]
            self.assertEqual(set(masks(n)), {i for i, z in enumerate(values)
                                              if abs(z) < 1e-10})
            self.assertFalse(any(1e-10 <= abs(z) < 1e-5 for z in values))

    def test_census(self):
        with Path(__file__).with_name("census.csv").open() as file:
            table = list(csv.reader(file))[1:]
        self.assertEqual([int(row[0]) for row in table], list(range(3, 46, 2)))
        results = {}
        for row in table:
            n = int(row[0])
            result = results[n] = census(n)
            self.assertEqual(list(map(str, result)), row)
            f = primes(n)
            if result[3] == 1:
                self.assertEqual(f, [n])
                self.assertEqual(result[-1], 0)
            else:
                self.assertEqual((result[6], result[-1]), (min(f), max(f)))
                self.assertEqual(result[7], count105.bracelets(n // min(f)))
        self.assertEqual(results[21][3], 10)    # Hare and Mossinghoff, Fig. 1
        self.assertEqual(results[45][4], 144)   # their Table 1

    def test_fifteen(self):
        graph = distances(classes(15))
        self.assertEqual(reachable(graph, 2), {0})
        self.assertEqual(reachable(graph, 4), {0, 1057, 3171, 5285})
        self.assertEqual(reachable(graph, 5), {0, 1057, 3171, 4681, 5285})

    def test_published_tables(self):
        base = Path(__file__).parent
        c, f = count105.layer_counts()
        proof = (base / "COUNT105.md").read_text()
        for size, quantity in Counter(c.values()).items():
            fixed = sum(f[key] for key, value in c.items() if value == size)
            self.assertIn(f"| {size} | {quantity:,} | {fixed} |", proof)
        with (base / "census.csv").open() as file:
            table = {int(row[0]): row for row in list(csv.reader(file))[1:]}
        for line in (base / "README.md").read_text().splitlines():
            if not line.startswith("| ") or not line[2].isdigit():
                continue
            fields = [v.strip().replace(",", "") for v in line.split("|")[1:-1]]
            n = int(fields[0])
            self.assertEqual(fields[1], f"{n*sin(pi/(2*n)):.6f}")
            if n == 105:
                counts = count105.report()
                self.assertEqual(list(map(int, fields[2:])),
                                 [counts["shapes"], counts["at_3"], 7])
            else:
                row = table[n]
                self.assertEqual(fields[2:], [row[3], row[7] if n % 3 == 0 else "1",
                                              row[-1]])

    def test_two_counts(self):
        report = count105.report()
        raw, fixed, _, _, e1 = check105.second_count()
        self.assertEqual((raw, fixed, e1), tuple(report[k] for k in
                                                 ("aligned", "reflection", "sporadic")))
        self.assertEqual(raw, 166093023482)  # OEIS A103314
        self.assertEqual(report["periodic"], 245518324)  # Hare and Mossinghoff
        self.assertEqual([report[k] for k in ("at_3", "at_5", "at_7")],
                         [245492244, 436193013, 559285120])


class ThreePrimes(unittest.TestCase):
    def check_path(self, a, dims, exact=False):
        for line in path_to_zero(a, *dims):
            varying = [i for i in range(3) if len({c[i] for c in line}) > 1]
            self.assertEqual(len(varying), 1)
            self.assertEqual(len(set(line)), dims[varying[0]])
            self.assertEqual(len({a[c] for c in line}), 1)
            for c in line:
                a[c] ^= 1
            if exact:
                # Translate back to actual exponents and recheck every endpoint.
                poly = [a[j % 3, j % 5, j % 7] for j in range(105)]
                divide(poly, cyclotomic(105))
        self.assertFalse(any(a.values()))

    def test_detour(self):
        a = {(i, j, k): int((i != 0 and j != 0 and k == 0) or
                         (i == j == 0 and k != 0)) for i, j, k in box(3, 5, 7)}
        self.assertEqual(sum(a.values()), 14)
        self.check_path(a, (3, 5, 7), exact=True)

    def test_layer_descent(self):
        rng = Random(105)
        # Discrete samples from every 3 x 5 layer class with multiple members.
        buckets = {}
        for m in product((0, 1), repeat=15):
            buckets.setdefault(count105.signature(m, 3, 5), []).append(m)
        for group in buckets.values():
            if len(group) < 2:
                continue
            layers = [group[0], group[-1]] + rng.choices(group, k=5)
            a = {(i, j, k): layers[k][5*i+j] for i, j, k in box(3, 5, 7)}
            self.check_path(a, (3, 5, 7))


if __name__ == "__main__":
    unittest.main()
