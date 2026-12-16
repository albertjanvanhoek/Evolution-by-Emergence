"""Cross-check the formulas, certificates, timing, witnesses and cash histories."""
from fractions import Fraction as F
import unittest

from boundary import audit, commitments, damage, retirement
from expansion import FEES, RULES, history, summaries, sustainable
from optimizer import living_graph, shortest_cycle, solve
from renewal import Design, MODES, MAX_BATCH, bound, cycle, minimal
from run import designs
from transfer import START, funded_horizon, one_transfer, rescue
from service import COSTS, protected_rows, with_service


def viable(x, y):
    """Derived after the sweep. Applies to mutual routing with both caps >= 2."""
    return min(x, y) >= 2 or (min(x, y) == 1 and max(x, y) >= 4)


def direct_cycles(design):
    """All simple cycles in very small graphs. No pruning or potentials."""
    def walk(start, state, seen, work):
        for act in design.actions(state):
            target, reward = design.step(state, act)
            if target == start:
                yield F(work+reward, len(seen)), -len(seen)
            elif min(target) > 0 and target > start and target not in seen:
                yield from walk(start, target, seen | {target}, work+reward)

    candidates = (result for s in design.states() for result in walk(s, s, {s}, 0))
    return max(candidates, default=(None, 0))


class Timing(unittest.TestCase):
    def test_bill_precedes_receipt(self):
        d = minimal(4)
        for act in [(1, 1), (2, 0)]:
            with self.assertRaises(ValueError):
                d.step((1, 5), act)
        with self.assertRaises(ValueError):
            d.step((0, 5), (0, 0))
        self.assertEqual(d.step((1, 4), (0, 1)), ((2, 2), 0))
        self.assertEqual(d.step((4, 1), (1, 0)), ((2, 2), 0))

    def test_conservation_and_destinations(self):
        for mode in MODES:
            d = minimal(6, mode)
            for x, y in d.states():
                for a, b in d.actions((x, y)):
                    (left, right), work = d.step((x, y), (a, b))
                    gross = 3*(a+b)
                    lost = a+b if mode == "linear" else int(a > 0)+b
                    if mode == "cut":
                        lost += 3*a-int(a > 0)
                    self.assertEqual(x+y+gross, 2+a+b+lost+left+right+work)
                    self.assertGreaterEqual(work, 0)
        self.assertEqual(minimal(3).step((4, 2), (3, 1)), ((2, 6), 2))
        self.assertEqual(minimal(3, "own").step((4, 2), (3, 1)), ((4, 2), 4))

    def test_local_clockless_witness(self):
        for q in range(1, MAX_BATCH+1):
            steps = list(cycle(q))
            self.assertEqual([row[3] for row in steps], [q-1]+[0]*(q-1))
            self.assertEqual(len(set(row[0] for row in steps)), q)
            self.assertEqual(sum(row[1][0] for row in steps), q)
            self.assertEqual(steps[-1][2], steps[0][0])


class Graph(unittest.TestCase):
    def test_exhaustive_small_graphs(self):
        for mode in MODES:
            for u, v in [(2, 2), (2, 3), (3, 3), (3, 4), (4, 3)]:
                d = Design(u, v, mode)
                s = solve(d)
                self.assertEqual(direct_cycles(d), (s.rate, -len(s.witness)))

    def test_both_endpoints_restricted(self):
        d = Design(4, 6)
        for permitted in [set(), {(2, 2)}, {(1, 2), (1, 1), (4, 6)}]:
            s = solve(d, permitted)
            self.assertTrue(s.viable <= permitted)
            for x, _, y, _ in s.witness:
                self.assertTrue({x, y} <= permitted)
        self.assertEqual(solve(d, {(2, 2)}).rate, 0)
        self.assertIsNone(solve(d, {(1, 2)}).rate)

    def test_all_capacities_and_controls(self):
        checked = 0
        for d in designs():
            s = solve(d)
            if d.mode == "cut":
                self.assertFalse(s.viable)
                self.assertIsNone(s.rate)
                continue
            if d.mode == "mutual":
                checked += 1
                self.assertEqual(s.viable, {state for state in d.states() if viable(*state)})
                self.assertEqual(bound(d), (len(s.witness), s.rate))
            else:
                self.assertEqual(len(s.witness), 1)
                self.assertEqual(s.rate, 0 if d.mode == "linear" else 2*d.u-4)
            self.assertEqual(s.witness[-1][2], s.witness[0][0])
            self.assertEqual(s.rate*len(s.witness), sum(step[3] for step in s.witness))
            for i, (start, move, end, work) in enumerate(s.witness):
                self.assertEqual(s.witness[i-1][2], start)
                self.assertEqual(d.step(start, move), (end, work))
        self.assertEqual(checked, 195)

    def test_safety_frontier(self):
        for row in protected_rows():
            q, loss = row["q"], row["loss"]
            k = min(q, q+1-loss) if not (q == 2 and loss == 1) else 1
            self.assertEqual(row["work"], F(k-1, k))
            self.assertEqual(row["period"], k)
            self.assertEqual(row["full_margin"], 0 if q == 1 else q)
            self.assertEqual(row["ordinary_cycle_margin"], int(q >= 3))
            for entry in row["witness"].split():
                x, y = map(int, entry.split(":")[0].split("/"))
                self.assertTrue(viable(x-loss, y) and viable(x, y-loss))


class JointService(unittest.TestCase):
    def test_viability_and_minimum_period(self):
        # Also probe asymmetric capacities and demands outside the planned grid.
        for u, v in [(7, 12), (2, 6), (5, 5), (4, 8)]:
            d = Design(u, v)
            pair = living_graph(d)
            for cost in (*COSTS, F(1, 3), F(3, 5), F(7, 10)):
                for h in range(7):
                    graph = with_service(pair, cost, h)
                    k = min(u-1, v//2, MAX_BATCH, h+1)
                    possible = cost <= F(k-1, k)
                    self.assertEqual(bool(graph), possible, (u, v, cost, h))
                    self.assertEqual((u, v, 0) in graph, possible)
                    if possible:
                        steps = shortest_cycle(graph)
                        period = -(-cost.denominator // (cost.denominator-cost.numerator))
                        self.assertEqual(len(steps), period)
                        for i, (start, act, target, spill) in enumerate(steps):
                            self.assertEqual(steps[i-1][2], start)
                            stores, work = d.step(start[:2], act)
                            self.assertEqual(stores, target[:2])
                            cash = start[2] + cost.denominator*work - cost.numerator
                            self.assertEqual(target[2]+spill, cash)
                            self.assertTrue(0 <= target[2] <= h*cost.numerator)

    def test_equal_average_different_timing(self):
        p = living_graph(minimal(6))
        self.assertFalse(with_service(p, F(5, 6), 4))
        self.assertIn((7, 12, 0), with_service(p, F(5, 6), 5))


class Investment(unittest.TestCase):
    def test_all_histories_balance(self):
        for seed in (1, 2):
            for price in FEES:
                for rule in RULES:
                    for r in history(seed, price, rule):
                        self.assertEqual(r["exported"], r["fees_paid"] + r["savings"]
                                         + 4*(r["q"]-seed))
                        self.assertEqual(r["replacement"], 2*r["round"])
                        if seed == 1:
                            self.assertEqual(r["q"], 1)
                            self.assertEqual(r["savings"], 0)
                        if r["event"] == "unpaid":
                            self.assertLess(r["savings"], r["unpaid_bill"])

    def test_expansion_and_consequences(self):
        cases = {(r["seed"], r["price"], r["rule"]): r for r in summaries()}
        self.assertEqual(len(cases), 36)
        for price, t in [(F(1, 16), 125), (F(1, 10), 84)]:
            row = cases[2, price, "expand"]
            self.assertEqual((row["round"], row["event"]), (t, "unpaid"))
            self.assertLess(row["final_net_rate"], 0)
            self.assertTrue(cases[2, price, "improve"]["sustainable_if_frozen"])
        row = cases[2, F(1, 24), "expand"]
        self.assertEqual((row["q"], row["final_net_rate"]), (8, 0))
        self.assertEqual(cases[2, F(0), "expand"]["upgrade_rounds"].split()[-1], "78")

    def test_price_boundary(self):
        for price in FEES:
            for q in range(1, MAX_BATCH):
                self.assertEqual(sustainable(q+1, price)-sustainable(q, price),
                                 F(1, q*(q+1))-3*price)


class CriticalBill(unittest.TestCase):
    def test_weight_identity_and_phase_losses(self):
        for q in range(2, 13):
            checked = audit(q)
            self.assertEqual(checked["phase_losses"], 2*q)
            self.assertEqual(checked["actions_checked"], (q+1)*(q+2)//2*(4*q-1))

    def test_round_94_counterfactual(self):
        hazards = list(damage())
        self.assertEqual(len(hazards), 16)
        self.assertEqual(hazards[0]["max_paid_rounds"], 15)
        self.assertEqual(max(r["max_paid_rounds"] for r in hazards), 54)
        for row in hazards:
            state, cash = (row["x"], row["y"]), row["savings"]
            for move in row["schedule"].split():
                state, out = minimal(8).step(state, tuple(map(int, move.split("/"))))
                cash += out - F(7, 8)
                self.assertGreaterEqual(cash, 0)
            for act in minimal(8).actions(state):
                self.assertLess(cash+minimal(8).step(state, act)[1], F(7, 8))
        renewed = list(retirement())[-1]
        self.assertEqual((renewed["x"], renewed["y"], renewed["savings"]), (8, 2, F(3, 4)))

    def test_paid_duty_at_each_level(self):
        for r in commitments():
            d = minimal(r["q"])
            k = r["shortest_at_fixed_bill"]
            # Use a bounded account with space for k-1 payments.
            possible = with_service(living_graph(d), r["bill"], k-1)
            self.assertTrue(possible)
            self.assertEqual(len(shortest_cycle(possible)), k)
            self.assertFalse(with_service(living_graph(d), r["bill"], k-2))


class Transfer(unittest.TestCase):
    def test_second_enumeration(self):
        for row in damage():
            start = row["x"], row["y"], int(row["savings"]*8)
            self.assertEqual(funded_horizon(start)[0], row["max_paid_rounds"])
        self.assertEqual(funded_horizon(START)[1], {(0, 16): 7})

    def test_transfer_threshold(self):
        self.assertEqual(one_transfer(0), (False, 15))
        self.assertEqual(one_transfer(1), (False, 44))
        self.assertEqual(one_transfer(2), (True, None))
        self.assertEqual(one_transfer(3), (True, None))

    def test_replay_rescue_in_original_ledger(self):
        x, y, balance = START
        moved = 0
        for row in rescue():
            r = row["from_b_to_a"]
            moved += r
            (x, y), w = minimal(8).step((x+r, y-r), (row["a"], row["b"]))
            balance += w-F(7, 8)
            self.assertGreaterEqual(balance, 0)
            self.assertEqual((x, y, balance), (row["x"], row["y"], row["balance"]))
        self.assertEqual((x, y, balance, moved), (9, 2, F(1, 8), 2))


if __name__ == "__main__":
    unittest.main()
