"""Independent truth tables, age updates and intervention checks."""
from itertools import product
import unittest

from hidden import (ABC, DORMANT, MENU, blocked, challenges, compatible_alternatives,
                    domain, group_data, product_count, visible)
from probes import examples, family, short_witness
from renewal import (antichains, canonical, cover_time, maps, orbit, overlap, persists,
                     ring, table, test_route as route_results, without)
from run import audit, example_rows


def truth_tables(n, own):
    """No route enumeration. Filter Boolean vectors on the subset lattice."""
    full = (1 << n)-1
    choices = []
    for i in range(n):
        bits = [1 << j for j in range(n) if own or j != i]
        domain_size = 1 << len(bits)
        levels = [sum(1 << j for j, b in enumerate(bits) if x & b)
                  for x in range(full+1)]
        rows = []
        for middle in product((0, 1), repeat=domain_size-2):
            values = (0, *middle, 1)
            if all(values[x] <= values[x | (1 << j)]
                   for x in range(domain_size) for j in range(len(bits))):
                rows.append([values[idx] << i for idx in levels])
        choices.append(rows)
    for combination in product(*choices):
        yield tuple(map(sum, zip(*combination)))


def block_all_one_at_a_time(f):
    full = len(f)-1
    for i in range(full.bit_length()):
        allowed = full ^ (1 << i)
        state = allowed
        for _ in range(full.bit_length()-1):
            state = f[state] & allowed
        if state:
            return False
    return True


def age_check(f, initial):
    """Saturate each newborn's remaining lifetime at two, decrement all others."""
    full = len(f)-1
    life = tuple(2 if initial & (1 << i) else 0 for i in range(full.bit_length()))
    visited = set()
    while life not in visited:
        visited.add(life)
        state = sum(1 << i for i, t in enumerate(life) if t)
        if state == full:
            return len(visited)-1
        life = tuple(2 if f[state] & (1 << i) else max(t-1, 0) for i, t in enumerate(life))
    return None


class RenewalTest(unittest.TestCase):
    def test_map_counts_without_routes(self):
        for n, own, size, expected in ((2, True, 16, 4), (3, True, 5832, 536),
                                       (4, False, 104976, 18317)):
            actual = {f for f in truth_tables(n, own) if block_all_one_at_a_time(f)}
            self.assertEqual(len(actual), expected)
            count = 0
            for item in maps(n, own):
                count += 1
                if item:
                    actual.remove(item[1])
            self.assertFalse(actual)
            self.assertEqual(count, size)
        self.assertEqual(len(list(antichains(7))), 18)

    def test_n3_previous_census(self):
        summary, starts, routes, *_ = audit(3, True)
        self.assertEqual(summary["with_cycles"], 94)
        self.assertEqual(summary["with_substitution"], 89)
        self.assertEqual(starts[1]["starts"], 276)
        self.assertEqual(routes[1]["permanent_fatal"], 216)

    def test_all_three_role_age_updates(self):
        for f in truth_tables(3, True):
            for seed in range(1, 8):
                self.assertEqual(overlap(f, seed, "twice")[0], age_check(f, seed))

    def test_rings_and_sharpness(self):
        for n in range(2, 13):
            f = ring(n)
            self.assertEqual(cover_time(f, 1), n)
            self.assertEqual(overlap(f, 1, "twice")[0], 2*n-3)
            self.assertEqual(overlap(f, 1, "retain")[0], n-1)
            self.assertEqual(overlap(f, 1, "founders")[0], 1 if n == 2 else None)

    def test_dying_start_can_escape(self):
        f = table(((2,), (3,)))
        self.assertFalse(persists(f, 2))
        self.assertEqual(overlap(f, 2, "founders"), (1, (2, 3)))

    def test_unlimited_retention_can_do_more(self):
        f = table(((2,), (4,), (5,)))
        self.assertTrue(block_all_one_at_a_time(f))
        self.assertIsNone(overlap(f, 4, "twice")[0])
        self.assertEqual(overlap(f, 4, "retain")[0], 2)

    def test_nonminimal_ring_bound_need_not_hold(self):
        f = table(((1,), (2,)))
        self.assertTrue(persists(f, 1))
        self.assertFalse(block_all_one_at_a_time(f))
        self.assertIsNone(overlap(f, 1, "twice")[0])

    def test_phase_specific_active_pulse(self):
        rules = ((2,), (4,), (8,), (3, 5))
        f = table(rules)
        cycle = canonical(orbit(f, 7)[1])
        self.assertEqual(cycle, (7, 11, 13, 14))
        g = without(rules, 0, 2)
        self.assertTrue(persists(f, g[7]))   # miss at ABC
        self.assertFalse(persists(f, g[11]))  # miss at ABD
        self.assertTrue(all(not persists(g, x) for x in cycle))
        self.assertEqual(route_results(f, rules, cycle, 0, 2)["mixed_active"], 1)

    def test_three_roles(self):
        f = table(ABC)
        self.assertEqual(orbit(f, 3), ((), (3, 5)))
        g = without(ABC, 0, 2)
        self.assertEqual(orbit(g, 3), ((3, 4, 1), (0,)))
        self.assertEqual(g[7], 7)
        demo = {r["history"]:r for r in example_rows()}
        self.assertEqual(demo["overlap_then_permanent"]["t6"], "ABC")
        self.assertEqual(demo["overlap_then_no_A"]["t6"], "-")


class ObservationTest(unittest.TestCase):
    def test_all_losses_of_shared_routes_are_identical_on_the_observed_domain(self):
        accessible = domain((3, 5), 7)
        self.assertEqual(accessible, (0, 1, 2, 3, 4, 5))
        for loss in range(1 << len(MENU)):
            f, g = (table(blocked(r, loss)) for r in (ABC, DORMANT))
            for x in accessible:
                self.assertEqual(f[x], g[x])
                self.assertIn(f[x], accessible)
        self.assertEqual((table(ABC)[6], table(DORMANT)[6]), (1, 3))

    def test_reconstruct_and_expose_alternative(self):
        record = {x:table(ABC)[x] for x in domain((3, 5), 7)}
        base = visible(record, 3)
        self.assertEqual(base, ABC)
        self.assertIn(6, compatible_alternatives(base, 1, record, True))
        self.assertEqual(short_witness(base, record, 1, 6), 6)
        self.assertFalse(persists(without(ABC, 1, 5), 7))
        self.assertTrue(persists(without(DORMANT, 1, 5), 7))

    def test_challenge_counts(self):
        rows = list(challenges())
        self.assertEqual(len(rows), 32)
        self.assertEqual(sum(r["AB"] for r in rows), 2)
        for group, rules, expected in ((rows[:16], ABC, 3), (rows[16:], DORMANT, 6)):
            self.assertEqual(sum(r["ABC"] for r in group), expected)
            self.assertEqual(product_count(rules), expected)

    def test_records(self):
        counts, *_ = group_data(3, True)
        self.assertEqual((counts["groups"], counts["ambiguous_groups"]), (57, 12))
        self.assertEqual(counts["disagreements"], 0)

    def test_one_probe_does_not_identify_a_particular_pair(self):
        cases = list(examples())
        self.assertEqual([x["additions"] for x in cases], [1, 2, 1, 4, 1, 6, 1, 8])
        pairs, rules, _, large = family(3)
        f = table(rules)
        g = table(((pairs[-1], large),)+rules[1:])
        for phase in pairs:
            for x in range(len(f)):
                if (x & ~phase).bit_count() < 2:
                    self.assertEqual(f[x], g[x])


if __name__ == "__main__":
    unittest.main()
