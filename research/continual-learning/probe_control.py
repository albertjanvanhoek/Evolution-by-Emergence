"""One-round placement control for EbE #182, independent of its Python code.

Average over every unordered two-probe menu, every compatible six-terminal
region and every plate there. Separate the two possible overlap geometries.
"""
import csv
from fractions import Fraction
from itertools import combinations
from math import comb
import sys

TERMINALS = range(12)
SINGLES = tuple((i,) for i in TERMINALS)
PAIRS = tuple(combinations(TERMINALS, 2))
HITS = {test: sum(1 << i for i, plate in enumerate(PAIRS)
                  if set(test).intersection(plate)) for test in SINGLES + PAIRS}
ALL = (1 << len(PAIRS)) - 1
SHAPES = {3: "touching", 4: "disjoint"}
POSITIONS = ("inside", "unrestricted", "outside")


def solved_mask(menu):
    """All leaves solved within seven pulses. Ties follow #181's test order."""
    masks = [HITS[t] for t in SINGLES + tuple(sorted(menu))]

    def leaves(pool, left):
        n = pool.bit_count()
        if n == 1:
            return pool
        if not left:
            return 0
        # Minimising the distance between branch sizes maximises the
        # smaller branch. min() retains the first split among ties.
        split = min((pool & mask for mask in masks),
                    key=lambda yes: abs(n - 2 * yes.bit_count()))
        if split == 0 or split == pool:
            raise ArithmeticError("No informative test")
        return leaves(split, left - 1) | leaves(pool ^ split, left - 1)

    return leaves(ALL, 7)


def multiplicity(s, overlap):
    """Number of regions containing this plate for each placement condition."""
    union = s + 2 - overlap
    return (comb(12 - union, 6 - union),
            comb(10, 4),
            0 if overlap else comb(10 - s, 4))


def counts():
    # Cache counts by overlap to avoid a loop over regions.
    weights = {(s, x): multiplicity(s, x) for s in SHAPES for x in range(3)}
    totals = {(s, pos): [0, 0] for s in SHAPES for pos in POSITIONS}
    for menu in combinations(PAIRS, 2):
        used = set(menu[0] + menu[1])
        s = len(used)
        solved = solved_mask(menu)
        for i, plate in enumerate(PAIRS):
            overlap = len(used.intersection(plate))
            for pos, weight in zip(POSITIONS, weights[s, overlap]):
                entry = totals[s, pos]
                entry[0] += weight * ((solved >> i) & 1)
                entry[1] += weight
    for (s, pos), (wins, cases) in totals.items():
        menus = 3 * comb(12, s)
        regions = comb(12, 6) if pos == "unrestricted" else comb(12 - s, 6)
        if cases != menus * regions * comb(6, 2):
            raise ArithmeticError("Incorrect number of eligible triples")
        yield SHAPES[s], pos, wins, cases, Fraction(wins, cases)


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["shape", "placement", "solved", "triples", "fraction", "rate"])
    for shape, pos, wins, cases, value in counts():
        writer.writerow([shape, pos, wins, cases, value, f"{float(value):.9f}"])


if __name__ == "__main__":
    main()
