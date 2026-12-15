"""Cross-checks for the model and the published tables, without external inputs."""
from collections import Counter
import csv
from fractions import Fraction as F
from itertools import permutations, product
from pathlib import Path
import unittest

from choice import diagnostic, policy
from network import COMMON, Experiment, N, TEMP, distances, menu
from observations import ORDERS, degree_sequence, generated, selection
from run import introduction


def records(name):
    with (Path(__file__).parent / "data" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def floyd(mask):
    """Independent distance oracle. Initialise the ring at its known distances."""
    d = [[min(abs(i-j), N-abs(i-j)) for j in range(N)] for i in range(N)]
    for i in range(N // 2):
        if mask >> i & 1:
            d[i][i+N//2] = d[i+N//2][i] = 1
    for via in range(N):
        for row in d:
            for j in range(N):
                row[j] = min(row[j], row[via] + d[via][j])
    return tuple(map(tuple, d))


class Access(unittest.TestCase):
    def test_all_graphs(self):
        for mask in range(256):
            self.assertEqual(distances(mask), floyd(mask))
            self.assertEqual(menu(mask, 32).bit_count(), N * (N-1))
            self.assertEqual(menu(mask, 3), 0)

    def test_slack_identity(self):
        for mask in range(256):
            got = Experiment().area(mask)
            expected = sum(menu(mask, b - 4 - mask.bit_count()).bit_count() for b in range(23))
            self.assertEqual(got, expected)

    def test_openings_can_coexist_with_a_net_loss(self):
        r = introduction(Experiment(20))
        self.assertEqual((r["opened"], r["lost"], r["before"], r["during"]), (26, 32, 128, 122))
        self.assertEqual(r["intro_delta_per_origin"], F(-3, 8))
        self.assertEqual(r["slack_change_per_origin"], F(15, 8))

    def test_undefined_ratios(self):
        e = Experiment(36, 1)
        dist = next(e.distributions((8,), False))[1]
        contrast = e.contrast(dist, "use_only")
        self.assertIsNone(contrast["R_net"])
        self.assertIsNone(contrast["R_new"])
        self.assertLess(contrast["delta_per_origin"], 0)
        self.assertIsNone(introduction(Experiment(6))["intro_relative_change"])
        with self.assertRaises(ValueError):
            next(Experiment(4, 1).distributions())

    def test_first_build(self):
        e = Experiment()
        # Towns 2 and 10 are beyond four hops until site 1 has been built.
        self.assertEqual([distances(m)[2][10] for m in (0, TEMP, 2)], [8, 5, 3])
        self.assertEqual(e.advance((0, 0, 0), 1), (2, 0, 0))
        self.assertEqual(Experiment(18).advance((0, 0, 0), 1), (0, 0, 0))
        self.assertEqual(Experiment(19).advance((0, 0, 0), 1), (2, 0, 0))
        self.assertEqual(Experiment(38).advance((0, 0, 0), 1), (2, 0, 2))
        self.assertEqual(Experiment(39).advance((0, 0, 0), 1), (2, 2, 2))
        for site in [0, 4]:
            with self.assertRaises(ValueError):
                Experiment(background=COMMON).advance((COMMON,)*3, site)


class Histories(unittest.TestCase):
    def test_exact_paired_offers(self):
        for bg in (0, COMMON):
            e = Experiment(background=bg)
            states = Counter()
            for sequence in product(e.offers, repeat=4):
                state = (bg,) * 3
                for offer in sequence:
                    state = e.advance(state, offer)
                states[state] += 1
            computed = next(e.distributions((4,), False))[1]
            self.assertEqual(computed, {s: F(n, len(e.offers)**4) for s, n in states.items()})

    def test_one_round_and_absorption(self):
        e = Experiment()
        (_, first), (_, limit) = e.distributions((1,))
        self.assertEqual(first, {(2, 0, 0): F(1, 7), (0, 0, 0): F(5, 7), (128, 0, 0): F(1, 7)})
        self.assertEqual(e.contrast(first, "use_only")["outside"], 4)
        self.assertEqual(sorted(limit.values()), [F(n, 32) for n in (1, 1, 5, 5, 10, 10)])
        self.assertEqual(e.contrast(limit, "use_only")["R_net"], F(347, 400))
        for s in limit:
            self.assertTrue(all(e.advance(s, i) == s for i in e.offers))

    def test_equal_intro_opposite_effects(self):
        for bg, sign in ((0, 1), (COMMON, -1)):
            e = Experiment(background=bg)
            self.assertEqual(introduction(e)["opened"], 50)
            dist = next(e.distributions((8,), False))[1]
            x = e.contrast(dist, "use_only")
            route, upkeep = diagnostic(e, dist, "use_only")
            self.assertEqual(route + upkeep, x["reuse_pairs"] - x["control_pairs"])
            self.assertGreater(sign * x["R_net"], 0)
            self.assertGreater(route, 0)
            self.assertLess(upkeep, 0)
            self.assertGreater(policy(e, "reuse")(bg, 8), policy(e, "use_only")(bg, 8))

    def test_option_to_pass_without_foresight(self):
        e = Experiment(background=COMMON)
        # One period, evaluate each available build from the initial state by hand.
        self.assertEqual(policy(e, "reuse")(COMMON, 1), F(590, 3))
        self.assertEqual(policy(e, "use_only")(COMMON, 1), F(548, 3))
        # Two rounds. The next offer is averaged before deciding on the first.
        for idx, arm in enumerate(("reuse", "use_only", "absent")):
            def build(mask, offer):
                return e.advance((mask,)*3, offer)[idx]

            def end(mask):
                return e.access(mask).bit_count()

            def remaining(m):
                return sum(max(end(m), end(build(m, j))) for j in e.offers)

            total = sum(max(remaining(COMMON), remaining(build(COMMON, i))) for i in e.offers)
            self.assertEqual(policy(e, arm)(COMMON, 2), F(total, len(e.offers)**2))


class Controls(unittest.TestCase):
    def test_cutoff_ties(self):
        for b in range(5):
            p = selection(dict(a=2, b=2, c=2, d=0), b)
            for x in p:
                self.assertEqual(p[x], F(sum(x in (order + ("d",))[:b]
                                             for order in permutations("abc")), 6))

    def test_ranking_tails(self):
        rows = records("ranking.csv")
        self.assertEqual([int(r["distinct_tools"]) for r in rows], list(range(19)))
        self.assertEqual([sum(F(r["matches"])-F(r[k]) for r in rows) for k in ORDERS],
                         [1182359, 1078109, 1087541, 1067622])
        self.assertEqual(F(rows[5]["lagged"]) - F(rows[5]["frozen"]), 17144)

    def test_extremes(self):
        degrees = degree_sequence([dict(nodes=7, links=7), dict(nodes=10, links=15)], 3)
        low = list(generated(degrees, 3, "roots"))
        high = list(generated(degrees, 3, "chain"))
        self.assertEqual(low, degrees)
        self.assertEqual(high, [min(i, sum(degrees[:i+1])) for i in range(10)])
        for k in range(12):
            sizes = list(generated(degrees, 3, "random", seed=k))
            self.assertTrue(all(a <= b <= c for a, b, c in zip(low, sizes, high)))

    def test_complete_grid(self):
        rows = records("budgets.csv")
        self.assertEqual(len({(r["background"], r["budget"], r["fee"]) for r in rows}), 360)
        self.assertEqual(sum(r["feasible"] == "0" for r in rows), 21)
        defined = [r for r in rows if r["control"] == "use_only" and r["R_new"]]
        self.assertEqual(len(defined), 210)
        self.assertEqual(sum(float(r["R_net"]) > 1 for r in defined), 41)
        self.assertLess(max(float(r["R_new"]) for r in defined), 1)


if __name__ == "__main__":
    unittest.main()
