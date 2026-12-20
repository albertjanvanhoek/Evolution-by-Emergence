"""Post-run analysis. Bound the mean P2 contrast at every horizon by integers."""
import csv
from fractions import Fraction
from pathlib import Path
import json
import argparse

from machine import (COUNT, PAIRS, ALL, DESIGNED, Machine, allowance, bits,
                     coverage, renew)
from histories import usefulness

CUTOFF = 32


def graph(start=()):
    """Close the set of reachable menus. A failed trial produces a self-loop."""
    queue = [start]
    index = {start: 0}
    edges = []
    common, possible = ALL, 0
    for menu in queue:
        hits = coverage(tuple(sorted(menu)), allowance(len(menu)))
        common &= hits
        possible |= hits
        row = []
        for j in bits(hits):
            successor, found, _, _ = renew(Machine(0, menu), j)
            assert found == j
            dest = successor.menu
            if dest not in index:
                index[dest] = len(queue)
                queue.append(dest)
            row.append((j, index[dest]))
        edges.append(row)
    return queue, edges, common, possible


def unseen_difference(edges, target, stop):
    """Signed counts of histories that have not yet produced this target.

    Start with one erased history minus one retained history per eligible
    founder. If that founder was the target, neither arm can count it.
    """
    mass = [0] * len(edges)
    for founder, state in edges[0]:
        if founder != target:
            mass[0] += 1
            mass[state] -= 1
    # Failed identification of the target is still an unseen history.
    moves = [(COUNT - len(row), [k for j, k in row if j != target])
             for row in edges]
    for t in range(stop + 1):
        yield sum(mass), sum(x for x in mass if x > 0)
        if t == stop:
            break
        new = [0] * len(edges)
        for i, x in enumerate(mass):
            if x:
                fail, destinations = moves[i]
                new[i] += x * fail
                for dest in destinations:
                    new[dest] += x
        mass = new


def bound(edges, targets, stop):
    numerators = [0] * (stop + 1)
    positive = [0] * (stop + 1)
    for target in targets:
        for t, (num, plus) in enumerate(unseen_difference(edges, target, stop)):
            numerators[t] += num
            positive[t] += plus
    for t, (num, pos) in enumerate(zip(numerators, positive)):
        den = len(edges[0]) * COUNT ** t
        yield dict(rounds=t, numerator=num, denominator=den, positive=pos,
                   mean=f"{num / den:.10f}", future_upper=f"{pos / den:.10f}")


def analyse():
    states, edges, common, possible = graph()
    from_reset, _, _, after = graph(DESIGNED)
    useful = {u["probe"] for u in usefulness() if u["useful"]}
    assert possible == after
    assert set(bits(possible)) <= useful
    assert all(j in set(bits(common)) for j in DESIGNED)
    assert all(len(menu) == 2 for menu in from_reset)
    assert all(set(row) <= set(range(COUNT)) for row in states)
    # Verify a common two-plate sequence sends every live menu to DESIGNED.
    for i in range(len(edges)):
        for probe in DESIGNED:
            i = dict(edges[i])[probe]
        assert states[i] == DESIGNED

    table = list(bound(edges, bits(possible), CUTOFF))
    means = [Fraction(r["numerator"], r["denominator"]) for r in table]
    upper = [Fraction(r["positive"], r["denominator"]) for r in table]
    assert all(a >= b for a, b in zip(upper, upper[1:]))
    assert upper[-1] < max(means) < 1
    best, = [r for r, value in zip(table, means) if value == max(means)]
    fixed = coverage(DESIGNED, allowance(2))
    stats = dict(states=len(states), full_states=len(from_reset),
                 initial=len(edges[0]), manufactured=fixed.bit_count(),
                 reachable=possible.bit_count(), also_from_reset=after.bit_count(),
                 beyond_fixed=[PAIRS[i] for i in bits(possible & ~fixed)],
                 reachable_pins=sorted({v for i in bits(possible) for v in PAIRS[i]}),
                 common=[PAIRS[i] for i in bits(common)], useful=len(useful),
                 peak=best, tail=table[-1])
    return stats, table


def main(out):
    stats, table = analyse()
    out.mkdir(parents=True, exist_ok=True)
    (out / "reach.json").write_text(json.dumps(stats, indent=2, sort_keys=True) + "\n",
                                    encoding="utf-8")
    with (out / "bound.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(table[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    main(parser.parse_args().out)
