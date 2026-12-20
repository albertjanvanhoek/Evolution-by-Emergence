"""Small independent checks and exact regression tests for D89."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import unittest

import allocation
import follow
import matched
import proposals
from pair import PRIMARY, Case, World, amounts, census, scores
from walk import accessible, adjacency, probabilities


class LedgerTests(unittest.TestCase):
    def test_receipt_cannot_fund_payment(self):
        with self.assertRaises(ValueError):
            amounts(2, 8, 2, 1, 5, 8, "mutual")
        self.assertEqual(amounts(1, 1, 0, 0, 5, 8, "mutual"), ((0, 0), 0))
        self.assertEqual(amounts(3, 8, 2, 1, 5, 8, "mutual"), ((2, 8), 3))

    def test_tiny_world_by_all_weather_sequences(self):
        """Four equiprobable faces. Independent coordinates and literal histories."""
        world = World(2)
        case = Case(2, denominator=4)
        counts, _ = census(world, case, (4,))
        for i, rule in enumerate(world.rules):
            good = 0
            for weather in product("--AB", repeat=4):
                x, y = 3, 4
                for event in weather:
                    x -= event == "A"
                    y -= event == "B"
                    if not x or not y:
                        break
                    a = rule[x-2] if x >= 2 else 0
                    b = rule[y] if y >= 2 else 0
                    x = min(3, x-1-a+2*b)
                    y = min(4, y-1-b+3*a-int(a > 0))
                    if not x or not y:
                        break
                else:
                    good += 1
            self.assertEqual(counts[4][i], good)
        self.assertGreaterEqual(world.oracle(case, 4), max(counts[4]))

    def test_small_graph_is_exact_hamming_one(self):
        world = World(2)
        graph = adjacency(world.bases)
        for i, rule in enumerate(world.rules):
            neighbors = {j for j, r in enumerate(world.rules)
                         if sum(x != y for x, y in zip(rule, r)) == 1}
            self.assertEqual(set(graph[i]), neighbors)
            self.assertEqual(len(graph[i]), len(neighbors))

    def test_exact_tie_but_not_near_tie(self):
        graph = [(1,), (0, 2), (1,)]
        for d, length in ((0, 3), (-1, 1)):
            values = [10**80, 10**80+d, 10**80+1]
            self.assertEqual(accessible(graph, values, 0, "strict")[0], {0})
            self.assertEqual(len(accessible(graph, values, 0, "ties")[0]), length)

    def test_random_walk_by_literal_proposals(self):
        graph = adjacency((2, 3))
        for t, mass, total in probabilities(graph, [0]*6, 0, "random", (0, 1, 4)):
            actual = Counter()
            for history in product(range(3), repeat=t):
                i = 0
                for j in history:
                    i = graph[i][j]
                actual[i] += 1
            self.assertEqual(mass, actual)
            self.assertEqual(sum(mass.values()), total)

    def test_no_loss_and_repeated_losses(self):
        for q in range(2, 8):
            w = World(q, fixed_b=True)
            policy = w.policy(w.rules[w.old])
            self.assertEqual(w.calm(policy)[:2], (q, F(q-1, q)))
            self.assertEqual(scores(w.chain(policy), 1, (96,)), {96: 1})
            stress = allocation.stress(w)
            self.assertLessEqual(stress["first_unavoidable_failure_from_full"], stress["lethal_by"])
            if q == 4:
                self.assertEqual(stress["first_unavoidable_failure_from_full"], 8)
        with self.assertRaises(ValueError):
            World(5)


class PrimaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.w = World(4)
        cls.graph = adjacency(cls.w.bases)
        counts, cls.calm = census(cls.w, PRIMARY, (48,))
        cls.scores = counts[48]
        cls.ids = [follow.who(cls.w, d) for d in follow.RULES]

    def test_census_and_reachable_path(self):
        self.assertEqual(len(self.scores), 15360)
        self.assertEqual(self.scores.count(max(self.scores)), 1)
        self.assertEqual(self.scores.index(max(self.scores)), self.ids[3])
        self.assertLess(max(self.scores), self.w.oracle(PRIMARY, 48))
        for regime in ("strict", "ties"):
            nodes, path = accessible(self.graph, self.scores, self.w.ancestor, regime)
            self.assertEqual(nodes, set(self.ids[:3]))
            self.assertEqual(path, self.ids[:3])
        self.assertEqual([self.calm[i][0] for i in self.ids], [1, 1, 1, 2])

    def test_barrier_by_excluding_all_strictly_better_paths(self):
        start, end = self.ids[2:]
        middle = follow.who(self.w, "0212")
        self.assertIn(middle, self.graph[start])
        self.assertIn(end, self.graph[middle])
        limit = self.scores[start]-self.scores[middle]
        for cost, size in (("floor", 3), ("drop", 4)):
            barrier, _ = follow.minimax(self.graph, self.scores, start, end, cost)
            self.assertEqual(barrier, limit)
            seen = {start}
            queue = [start]
            for i in queue:
                source = start if cost == "floor" else i
                for j in self.graph[i]:
                    if j not in seen and self.scores[source]-self.scores[j] < limit:
                        queue.append(j)
                        seen.add(j)
            self.assertNotIn(end, seen)
            self.assertEqual(len(seen), size)

    def test_fixed_b_survey_is_exact_subset(self):
        frozen = World(4, fixed_b=True)
        counts, calm = census(frozen, PRIMARY, (48,))
        indices = {r: i for i, r in enumerate(self.w.rules)}
        self.assertEqual(len(frozen.rules), 120)
        for i, rule in enumerate(frozen.rules):
            self.assertEqual(counts[48][i], self.scores[indices[rule]])
            self.assertEqual(calm[i], self.calm[indices[rule]])

    def test_no_reset_identity(self):
        for digits, i in zip(follow.RULES, self.ids):
            rows = {(r["t"], r["branch"]): r for r in follow.forks(self.w, digits)}
            surv = rows[48, "actual"]["survival"]
            self.assertEqual(surv, F(self.scores[i], 8**48))
            self.assertEqual(rows[48, "refill"]["next_48_risky_given_alive"], surv)
            self.assertEqual(rows[48, "actual"]["next_48_risky_given_alive"]*surv,
                             rows[96, "actual"]["survival"])
            _, groups = allocation.comparison(self.w, digits)
            self.assertEqual(groups[0]["survival_at_96"], rows[96, "actual"]["survival"])
            self.assertTrue(all(g["survival_at_96"] <= groups[-1]["survival_at_96"]
                                for g in groups))

    def test_two_impulses(self):
        rows = list(follow.impulses(self.w, "0211"))
        self.assertEqual([(r["next_x"], r["next_y"]) for r in rows[:4]],
                         [(4, 8), (2, 8), (3, 6), (2, 8)])
        self.assertEqual({r["period_if_calm"] for r in rows[1:10]}, {2})
        self.assertEqual({r["period_if_calm"] for r in rows[10:]}, {1})
        r = list(follow.forks(self.w, "0211"))
        self.assertEqual(next(x for x in r if x["t"] == 2 and x["branch"] == "actual")
                         ["longer_all"], F(1, 64))

    def test_paired_transfer_marginals(self):
        for digits, i in zip(follow.RULES, self.ids):
            p = self.w.policy(self.w.rules[i])
            n = allocation.prospects(self.w, p, 48)
            for die in (32, 8, 4):
                for r in matched.compare(digits, die):
                    if die == 8 and r["rounds"] == 48:
                        self.assertEqual(r["four_six"], F(n[self.w.index(4, 6)], 8**48))
                        self.assertEqual(r["five_five"], F(n[self.w.index(5, 5)], 8**48))
                    self.assertEqual(r["saved"]-r["lost"], r["five_five"]-r["four_six"])
                    if digits == "0211":
                        self.assertLess(r["delta"], 0)
                    if digits == "0202":
                        self.assertGreater(r["delta"], 0)

    def test_block_draws_and_rejections(self):
        bases = self.w.bases
        rule = self.w.rules[self.ids[2]]
        target = self.w.rules[self.ids[3]]
        def edits(s, t, mode):
            return list(proposals.overwrites(rule, bases, s, t, mode))
        self.assertEqual(edits(0, 2, "copy"), [target])
        self.assertEqual(edits(2, 0, "copy"), [self.w.rules[self.w.ancestor]])
        self.assertEqual(list(proposals.overwrites(target, bases, 2, 0, "reverse")), [])
        self.assertEqual(list(proposals.overwrites(target, bases, 2, 0, "copy")), [])
        self.assertEqual(edits(0, 2, "reverse")[0][:4], (0, 2, 2, 0))
        self.assertEqual(len(set(edits(0, 2, "fresh"))), 12)
        self.assertIn(target, edits(0, 2, "fresh"))
        for mode in ("copy", "fresh", "reverse"):
            plans = proposals.plans(bases, 4, mode)
            self.assertEqual(sum(F(n, k) for s, t, n, k in plans if s < 4), F(1, 8))
            self.assertEqual(sum(F(n, k) for s, t, n, k in plans if s >= 4), F(1, 8))

    def test_exact_block_probabilities(self):
        start = self.ids[2]
        for mode, chance in (("single", 0), ("copy", F(1, 16)), ("fresh", F(1, 192)),
                             ("reverse", 0)):
            rows, die = proposals.kernel(self.w, self.graph, self.scores, mode)
            self.assertEqual(F(rows[start].get(self.ids[-1], 0), die), chance)
            self.assertTrue(all(sum(row.values()) == die for row in rows.values()))
            if mode == "single":
                for t, mass, total in probabilities(self.graph, self.scores, self.w.ancestor,
                                                     "strict", (1, 64)):
                    self.assertEqual(total, die**t)
                    self.assertEqual(mass, proposals.distribution(rows, die, self.w.ancestor, t))


if __name__ == "__main__":
    unittest.main()
