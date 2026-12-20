"""Checks of geometry, energy accounting and the branching calculation."""
import csv
from math import fsum
from pathlib import Path
import unittest

import rebuild
from . import certificate as c
from . import diagnostics as d
from . import model as m

DATA = Path(__file__).parent / "data"


def read_rows(name):
    with (DATA / name).open(newline="") as stream:
        return list(csv.DictReader(stream))


class PopulationGeometry(unittest.TestCase):
    def test_exact_catalogue_and_scale(self):
        states = m.catalogue("exact")
        self.assertEqual([len(g) for g in m.size_groups(states).values()],
                         [1, 2, 1, 1, 5, 1, 1, 10, 1, 4, 23, 1])
        for x in states + m.catalogue("templates"):
            self.assertAlmostEqual(abs(sum(x.sites)), 0)
            self.assertAlmostEqual(x.sites[0].imag, 0)
            self.assertGreater(x.sites[0].real, 0)
            diameter = max(abs(a-b) for a in x.sites for b in x.sites)
            self.assertAlmostEqual(diameter, m.DIAMETER)
        for x in states:
            self.assertAlmostEqual(x.perimeter, x.n*rebuild.side(x.n)*m.DIAMETER)
        for x in m.catalogue("exact", "side"):
            self.assertAlmostEqual(x.perimeter, x.n)

    def test_template_cutoffs_keep_three_slots(self):
        gaps = d.shortfalls()
        self.assertEqual({key for key, v in gaps.items() if v <= 1e-12},
                         {(9, 3), (15, 3), (15, 5), (21, 3), (25, 5), (27, 3)})
        strict = d.filtered(0)
        self.assertEqual(d.filtered(max(gaps.values())), m.catalogue("templates"))
        self.assertEqual(m.proposals(strict), m.proposals(m.catalogue("templates")))
        for indices in m.size_groups(strict).values():
            self.assertEqual(len(indices), 3)
            for i in indices:
                x = strict[i]
                self.assertAlmostEqual(x.perimeter, strict[indices[0]].perimeter)
                if x.code and gaps[x.n, x.code] > 1e-12:
                    self.assertEqual(x.sites, strict[indices[0]].sites)

    def test_pay_for_every_role_and_link(self):
        # Compare with an exhaustive search over every surviving source.
        for menu in ("exact", "templates"):
            states = m.catalogue(menu)
            x = next(s for s in states if s.n == 15 and s.code)
            targets = tuple(s for s in states if s.n in (13, 15, 17))
            row = m.bills((x, *targets))[0]
            for j, y in enumerate(targets, 1):
                for i, cost in enumerate(row[j]):
                    live = [a for k, a in enumerate(x.sites) if (k-i) % x.n >= 3]
                    work = fsum(min(abs(a-b)**2 for a in live) for b in y.sites)
                    self.assertAlmostEqual(cost, y.n + y.perimeter + work)

    def test_fixed_role_correspondence(self):
        for x in m.catalogue("exact", "side"):
            expected = rebuild.thresholds(x.code, x.n, 3, 1, block=True)
            for a, b in zip(m.deliveries(x, x), expected):
                self.assertAlmostEqual(a, b)


class Branching(unittest.TestCase):
    def test_proposal_balance(self):
        states = m.catalogue("exact")
        for bias, start in ((False, "balanced"), (True, "layouts")):
            weights = m.founders(states, start)
            prob = [dict(row) for row in m.proposals(states, bias=bias)]
            self.assertAlmostEqual(sum(weights), 1)
            for i, row in enumerate(prob):
                self.assertAlmostEqual(sum(row.values()), 1)
                for j, w in row.items():
                    self.assertGreater(w, 0)
                    self.assertAlmostEqual(weights[i]*w, weights[j]*prob[j][i])
                if not bias:
                    for n in m.SIZES:
                        mass = sum(w for j, w in row.items() if states[j].n == n)
                        here = states[i].n
                        if n == here:
                            self.assertAlmostEqual(mass, .95 if n in (7, 29) else .90)
                        else:
                            self.assertAlmostEqual(mass, .05 if abs(n-here) == 2 else 0)

    def test_harvest_thresholds(self):
        # Equal probability shocks. In the first: 1/4 none, 1/4 one, 1/2 two.
        # In the second: 3/4 none, 1/4 one. Jointly E[N]=3/4 and P[N=2]=1/4.
        self.assertEqual(m.birth_moments((2, 6), 8), (.75, .25))
        self.assertEqual(m.birth_moments((4,), 8), (.5, 0))
        self.assertEqual(m.birth_moments((8, 10), 8), (0, 0))
        self.assertEqual(m.birth_moments((1,), 0), (0, 0))

    def test_affordability_after_one_proposal(self):
        x, y = m.catalogue("regular")[:2]
        q = (((0, .5), (1, .5)), ((1, 1),))
        # Cap at three harvesters, 4 units each. A change to y always fails.
        matrix = m.kernel((x, y), q, ({0: (3,), 1: (14,)}, {1: (14,)}), 3, 4)
        counts, alive = m.run(matrix, [1, 0], 1)
        self.assertEqual(counts, [.625, 0])
        self.assertEqual(alive, .375)

    def test_siblings_share_blueprint_then_face_independent_futures(self):
        # A produces either two B (1/2) or none. B makes one A with chance 1/4.
        matrix = (((1, 1., .5),), ((0, .25, 0.),))
        counts, alive = m.run(matrix, [1, 0], 2)
        self.assertEqual(counts, [.25, 0])
        self.assertEqual(alive, .5*(1-.75**2))
        self.assertEqual(m.run(matrix, [0, 1], 0), ([0, 1], 1))
        self.assertEqual(m.run(((),), [1], 3), ([0], 0))
        with self.assertRaises(ValueError):
            m.aggregate(m.catalogue("regular")[:1], [0])

    def test_zero_transport_by_size(self):
        for cap in m.CAPS:
            base = m.experiment("regular", cap, rate=0)
            exact = m.experiment("exact", cap, rate=0)
            for n in m.SIZES:
                self.assertAlmostEqual(base[0][n], exact[0][n], places=12)
            self.assertAlmostEqual(exact[1]/base[1], 1, places=12)
            self.assertAlmostEqual(exact[2], base[2], places=12)


class Evidence(unittest.TestCase):
    def test_outcomes_and_contrasts(self):
        rows = read_rows("outcomes.csv")
        keys = {(r["comparison"], int(r["cap"]), r["arm"]): r for r in rows}
        self.assertEqual(len(keys), len(rows))
        self.assertEqual(len(keys), 8*len(m.CAPS)*2)
        for r in rows:
            shares = {n: float(r[f"share_{n}"]) for n in m.SIZES}
            self.assertAlmostEqual(sum(shares.values()), 1)
            self.assertEqual(max(shares, key=shares.get), int(r["mode"]))
            self.assertAlmostEqual(m.fraction(shares), float(r["composite_share"]))
            expected = float(r["expected_networks"])
            # Survival cannot exceed the mean number of descendants.
            self.assertTrue(0 < float(r["survival"]) <= min(1, expected))
            self.assertAlmostEqual(expected**(1/100), float(r["growth_factor"]))
        for summary in read_rows("summary.csv"):
            case = summary["comparison"]
            deltas = []
            for cap in m.CAPS:
                a, b = [keys[case, cap, arm] for arm in ("regular", "variant")]
                deltas.append(100*(float(b["composite_share"])-float(a["composite_share"])))
            self.assertAlmostEqual(fsum(deltas)/len(deltas), float(summary["change_pp"]))
            if case == "exact":
                self.assertEqual(sum(v > 0 for v in deltas), 16)
            if case == "equal_menu":
                self.assertLess(max(deltas), 0)

    def test_neutral_and_tolerance_endpoints(self):
        neutral = read_rows("neutral.csv")
        for r in neutral:
            if r["biased"] == "0" or r["generation"] == "0":
                self.assertAlmostEqual(float(r["composite_share"]), 5/12)
        grid = read_rows("tolerance.csv")
        gap = d.shortfalls()
        self.assertEqual(len(grid), 1+sum(v > 1e-12 for v in gap.values()))
        for r in grid[1:]:
            slot = int(r["admitted_size"]), int(r["curve_corners"])
            self.assertAlmostEqual(float(r["max_price_shortfall"]), gap[slot])
        self.assertGreater(float(grid[0]["change_pp"]), 0)
        full = next(r for r in read_rows("summary.csv") if r["comparison"] == "equal_menu")
        self.assertEqual(grid[-1]["change_pp"], full["change_pp"])


class SurvivalBounds(unittest.TestCase):
    def test_exact_certificates(self):
        for menu in ("rings", "three", "five", "all"):
            ratio, start = c.check(menu)
            if menu in c.UPPER:
                self.assertLess(ratio, 1)
            else:
                self.assertGreater(ratio, 1)
                self.assertGreaterEqual(start, c.F(28 if menu == "five" else 27, 100000))

    def test_geometric_enclosures(self):
        # The certificate has its own cost calculation with no floating point.
        states = m.catalogue("exact")
        self.assertEqual([(x.n, x.code) for x in states], c.states("all"))
        for x, row in zip(states, m.cost_rows("exact", "diameter", 1)):
            for j, bills in row.items():
                y = states[j]
                bounds = c.costs((x.n, x.code), (y.n, y.code))
                for value, box in zip(bills, bounds):
                    self.assertLessEqual(box.lo/c.S, value)
                    self.assertLessEqual(value, box.hi/c.S)
                    self.assertLess((box.hi-box.lo)/c.S, 1e-6)

    def test_matched_proposals_and_founders(self):
        cases = []
        for menu in ("three", "five"):
            allowed = set(c.states(menu))
            states = [x for x in m.catalogue("exact") if (x.n, x.code) in allowed]
            cases.append((m.proposals(states), m.founders(states, "one17")))
            only = [x for x in states if x.code]
            self.assertEqual(len(only), 1)
            self.assertEqual(only[0].n, 15)
            self.assertAlmostEqual(only[0].perimeter, 15)
        self.assertEqual(cases[0], cases[1])
