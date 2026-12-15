"""Replay #182's primary world. Change only terminal priority on ties.

Work with the solved masks at the applicable seven-pulse deadline. No code
or data imports from the other branch. See PROBES.md for the two contrasts.
"""
from collections import Counter
import csv
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import factorial, sqrt
import sys

from probe_control import PAIRS, TERMINALS, solved_mask

INDEX = {p: i for i, p in enumerate(PAIRS)}
REGIONS = [tuple(combinations(region, 2)) for region in combinations(TERMINALS, 6)]
N = 4096
ORDERS = factorial(12)
NATURAL = tuple(TERMINALS)


def draw(key, size):
    """Match #182's key, rejection rule and byte order."""
    limit = 2**256 - 2**256 % size
    attempt = 0
    while True:
        number = int.from_bytes(sha256(f"{key}/{attempt}".encode()).digest(), "big")
        if number < limit:
            return number % size
        attempt += 1


def plates(seed):
    prefix = f"D77/6/0.05/{seed}"  # D77 is #182's stream, not the dialogue ID here.
    for t in range(1, 81):
        move = sha256(f"{prefix}/move/{t}".encode()).digest()[:8]
        if t == 1 or int.from_bytes(move, "big") < .05 * 2**64:
            region = REGIONS[draw(f"{prefix}/region/{t}", len(REGIONS))]
        yield region[draw(f"{prefix}/plate/{t}", 15)]


def unrank(n):
    """Bijection from [0,12!) to permutations, by factorial digits."""
    free = list(TERMINALS)
    order = []
    for left in range(11, -1, -1):
        choice, n = divmod(n, factorial(left))
        order.append(free.pop(choice))
    return tuple(order)


def relabel(pair, ranks):
    a, b = ranks[pair[0]], ranks[pair[1]]
    return (a, b) if a < b else (b, a)


@cache
def mask(menu):
    return solved_mask(menu)


def solved(menu, plate, ranks=NATURAL):
    mapped = tuple(sorted(relabel(pair, ranks) for pair in menu))
    return (mask(mapped) >> INDEX[relabel(plate, ranks)]) & 1


def replace_probe(menu, plate):
    return (tuple(pair for pair in menu if pair != plate) + (plate,))[-2:]


def orbit(menu, plate):
    """Complete incidence type of an unordered menu with a marked plate.

    For two probes the two hit counts and membership of their shared
    terminal distinguish all orbits, up to swapping the probes.
    """
    hits = tuple(sorted(len(set(p).intersection(plate)) for p in menu))
    shared = set(menu[0]).intersection(menu[1]) if len(menu) == 2 else set()
    return hits, len(shared), len(shared.intersection(plate))


def orbit_scores():
    total, wins = Counter(), Counter()
    for size in range(3):
        for menu in combinations(PAIRS, size):
            result = mask(menu)
            for i, plate in enumerate(PAIRS):
                key = orbit(menu, plate)
                total[key] += 1
                wins[key] += (result >> i) & 1
    return {key: F(wins[key], n) for key, n in total.items()}


def history(seed, scores):
    # Each entry contains an updating menu and a fork-frozen one. Before
    # the fork they are identical. Only the updating menu changes afterwards.
    menus = [[(), ()] for _ in range(3)]
    totals = [[0, 0], [F(0), F(0)], [0, 0], [0, 0]]
    fixed = unrank(draw(f"D85/fixed/{seed}", ORDERS))
    for t, plate in enumerate(plates(seed), 1):
        fresh = unrank(draw(f"D85/priority/{seed}/{t}", ORDERS))
        for path, ranks in enumerate((NATURAL, fresh, fixed)):
            keep, frozen = menus[path]
            ok = solved(keep, plate, ranks)
            # Score the incoming menus, never a menu that already knows
            # this round's solution. Rescoring has no effect on acquisition.
            if t > 60:
                bucket = totals[(0, 2, 3)[path]]
                bucket[0] += ok
                bucket[1] += solved(frozen, plate, ranks)
                if path == 0:
                    totals[1][0] += scores[orbit(keep, plate)]
                    totals[1][1] += scores[orbit(frozen, plate)]
            if ok:
                keep = replace_probe(keep, plate)
            menus[path] = [keep, keep if t <= 20 else frozen]
    return totals


def interval(xs):
    n = len(xs)
    mean = F(sum(xs), n)
    variance = sum((x - mean)**2 for x in xs) / (n - 1)
    half = 1.96 * sqrt(variance / n)
    return mean, float(mean) - half, float(mean) + half


def results():
    scores = orbit_scores()
    outcomes = [history(seed, scores) for seed in range(N)]
    baseline = None
    variants = ("original", "rescore_only", "fresh_each_round", "fixed_per_history")
    for i, name in enumerate(variants):
        keep, freeze = zip(*(row[i] for row in outcomes))
        per_round = [F(a - b, 20) for a, b in zip(keep, freeze)]
        if i == 0:
            baseline = per_round
            if (sum(keep), sum(freeze)) != (30773, 32845):
                raise ArithmeticError("Original late solve counts differ from #182")
        change = [a - b for a, b in zip(per_round, baseline)]
        yield (name, F(sum(keep), N * 20), F(sum(freeze), N * 20),
               *interval(per_round), *interval(change))


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["priority", "keep", "freeze", "difference", "lo", "hi",
                     "change_vs_original", "change_lo", "change_hi"])
    for name, *numbers in results():
        writer.writerow([name, *(f"{float(x):.12f}" for x in numbers)])


if __name__ == "__main__":
    main()
