"""Post-hoc cross-check of one transfer using identical future losses in both arms.

Independent coordinate calculation for the four focal rules with ancestral B.
No state indices, action lookup code or transition matrix from the main study.
"""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F
from pathlib import Path


def step(stocks, a_table, event):
    if stocks is None:
        return None
    x, y = stocks
    x -= event == "A"
    y -= event == "B"
    if min(x, y) < 1:
        return None
    a = a_table[x-1]  # includes the forced entry at stock one
    b = int(y > 1)
    x -= a+1
    y -= b+1
    x += 2*b
    if a:
        y += 2*a+(a-1)
    if min(x, y) < 1:
        return None
    return min(x, 5), min(y, 8)


def compare(digits, die, times=(24, 48, 96)):
    table = (0, *map(int, digits))
    mass = Counter({((4, 6), (5, 5)): 1})
    for t in range(1, max(times)+1):
        next_mass = Counter()
        for (one, two), n in mass.items():
            for event, k in (("-", die-2), ("A", 1), ("B", 1)):
                next_mass[step(one, table, event), step(two, table, event)] += k*n
        mass = next_mass
        if t in times:
            outcomes = Counter()
            for (one, two), n in mass.items():
                outcomes[bool(one), bool(two)] += n
            both, neither = outcomes[True, True], outcomes[False, False]
            lost, saved = outcomes[True, False], outcomes[False, True]
            total = die**t
            assert both+neither+lost+saved == total
            yield dict(a=digits, die=die, rounds=t, four_six=F(both+lost, total),
                       five_five=F(both+saved, total), saved=F(saved, total),
                       lost=F(lost, total), delta=F(saved-lost, total),
                       both_count=both, neither_count=neither,
                       saved_count=saved, lost_count=lost, total=total)


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    with (out / "matched.csv").open("w", newline="", encoding="utf-8") as file:
        writer = None
        for digits in ("1111", "1211", "0211", "0202"):
            for die in (32, 8, 4):
                for row in compare(digits, die):
                    if writer is None:
                        writer = csv.DictWriter(file, fieldnames=row, lineterminator="\n")
                        writer.writeheader()
                    writer.writerow({k: format(float(v), ".12g") if isinstance(v, F) else v
                                     for k, v in row.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    run(parser.parse_args().out)
