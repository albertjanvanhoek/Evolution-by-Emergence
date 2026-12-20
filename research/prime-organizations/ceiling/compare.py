"""Compare two output folders of ceiling.run within a numerical tolerance.

The equilibrium mixes come from nearly singular linear systems, so the last digits
differ between machines. From research/prime-organizations:
    python3 -B -m ceiling.compare ceiling/data OTHER_DIR
"""
import csv
import json
import math
import sys
from pathlib import Path

REL = 1e-5


def close(a, b):
    try:
        x, y = float(a), float(b)
    except ValueError:
        return a == b
    if math.isnan(x) or math.isnan(y):
        return math.isnan(x) and math.isnan(y)
    return abs(x - y) <= REL * max(1.0, abs(x), abs(y))


def same(a, b):
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b))
    if isinstance(a, bool) or isinstance(a, str):
        return a == b
    return close(a, b)


def main(one, two):
    bad = []
    for name in ("primary.csv", "caps.csv", "equal.csv", "sizes.csv"):
        ra = list(csv.reader(open(Path(one) / name)))
        rb = list(csv.reader(open(Path(two) / name)))
        if len(ra) != len(rb) or any(len(x) != len(y) or not all(close(u, v) for u, v in zip(x, y))
                                     for x, y in zip(ra, rb)):
            bad.append(name)
    ja = json.loads((Path(one) / "results.json").read_text())
    jb = json.loads((Path(two) / "results.json").read_text())
    if not same(ja, jb):
        bad.append("results.json")
    if bad:
        print("differ beyond tolerance:", ", ".join(bad))
        sys.exit(1)
    print(f"all outputs agree within relative {REL}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
