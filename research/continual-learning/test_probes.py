"""Independent counts and invariance checks for the #182 comparison."""
from fractions import Fraction as F
from itertools import combinations, permutations
import unittest

from probe_control import ALL, HITS, TERMINALS, multiplicity
from probe_replay import ORDERS, orbit, orbit_scores, relabel, replace_probe, solved, unrank


class Probes(unittest.TestCase):
    def test_first_pair_reply(self):
        yes = HITS[(0, 1)]
        self.assertEqual((yes.bit_count(), (ALL ^ yes).bit_count()), (21, 45))

    def test_placement_weights_by_direct_enumeration(self):
        regions = [set(subset) for subset in combinations(TERMINALS, 6)]
        for s in (3, 4):
            used = set(range(s))
            for x in range(3):
                plate = set(range(s-x, s-x+2))
                possible = [r for r in regions if plate <= r]
                self.assertEqual(multiplicity(s, x),
                                 (sum(used <= r for r in possible), len(possible),
                                  sum(used.isdisjoint(r) for r in possible)))

    def test_unrank_boundaries(self):
        self.assertEqual(unrank(0), tuple(TERMINALS))
        self.assertEqual(unrank(ORDERS - 1), tuple(reversed(TERMINALS)))
        self.assertEqual(len({unrank(k) for k in range(120)}), 120)

    def test_priority_does_not_change_physical_menu(self):
        menu = ((0, 1), (2, 3))
        self.assertEqual(replace_probe(menu, (0, 1)), ((2, 3), (0, 1)))
        self.assertEqual(replace_probe(menu, (1, 2)), ((2, 3), (1, 2)))
        for ranks in (unrank(813), unrank(583452)):
            mapped = tuple(relabel(pair, ranks) for pair in menu)
            self.assertEqual(solved(menu, (5, 6), ranks), solved(mapped, relabel((5, 6), ranks)))

    def test_orbit_average_against_distinct_priority_assignments(self):
        scores = orbit_scores()
        # Assign distinct ranks to only the terminals in the two probes
        # and the plate. Unused ranks can be completed in equally many ways.
        for menu, plate in [((), (0, 1)), (((0, 1),), (1, 2)),
                            (((0, 1), (0, 2)), (0, 3)),
                            (((0, 1), (0, 2)), (1, 2)),
                            (((0, 1), (2, 3)), (0, 1)),
                            (((0, 1), (2, 3)), (0, 2))]:
            size = max((*plate, *(i for p in menu for i in p))) + 1
            hits = [solved(menu, plate, ranks) for ranks in permutations(TERMINALS, size)]
            self.assertEqual(F(sum(hits), len(hits)), scores[orbit(menu, plate)])


if __name__ == "__main__":
    unittest.main()
