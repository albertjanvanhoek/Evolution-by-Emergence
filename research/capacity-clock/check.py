"""Reproduce the capacity clock examples (Python 3.10+, standard library).

Run python3 check.py --check to test all examples and the saved outputs.
Use --write to regenerate the two tables and the vector figure.
Without a flag, enter four pairs of zero-based service numbers.
"""
from __future__ import annotations

import argparse
import csv
import io
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALL = frozenset(range(18))
SERVICES = frozenset(range(10, 18))
A = ((0, 1), (0, 2), (1, 5), (3, 4))
B = ((0, 1), (0, 4), (1, 3), (2, 5))


def restricted(spread, shift=0):
    """Four addresses are identical or all distinct. Each selects one pair."""
    groups = [shift ^ (i if spread else 0) for i in range(4)]
    return tuple((2*j, 2*j+1) for j in groups)


def redirect(rows):
    """A local permutation within each early/late pair of methods."""
    return tuple(tuple(sorted(x ^ (2*i) for x in row)) for i, row in enumerate(rows))


def graph(rows):
    if len(rows) != 4 or any(len(set(r)) != 2 or not set(r) <= set(range(8)) for r in rows):
        raise ValueError("Four pairs of distinct services from 0 to 7 required")
    g = {i: set() for i in ALL}
    g[0].update(range(1, 5))
    g[1].add(5)
    g[5].update(range(6, 10))
    for i, row in enumerate(rows):
        early = {10+x for x in row}
        g[i+1].update(early)
        g[i+6].update(SERVICES - early)
    return g


def degrees(g):
    return [(sum(i in g[j] for j in ALL), len(g[i])) for i in range(18)]


def offered(g, stock):
    return set().union(*(g[i] for i in stock)) - stock


def run(rows, budget=9):
    """Retain functions and take up to k offers. Break ties by lower label."""
    if budget < 1:
        raise ValueError("Budget must be positive")
    g = graph(rows)
    states = [frozenset({0})]
    for _ in range(18):
        current = states[-1]
        old = offered(g, current)
        batch = set(sorted(old)[:budget])
        after = current | batch
        new = offered(g, after)
        opened = new - old
        assert new == (old - batch) | opened
        v, w = len(batch), min(budget, len(new))
        assert (v < w) == (v < budget and v < len(opened))
        assert (w < v) == (len(old) + len(opened) < 2*v)
        states.append(after)
    assert states[-1] == ALL
    for target in (ALL, SERVICES):
        waits = sum(next(t for t, s in enumerate(states) if f in s) for f in target)
        assert waits + sum(len(s & target) for s in states) == len(target)*len(states)
    return states


def completion(rows):
    return next(t for t, s in enumerate(run(rows)) if SERVICES <= s)


def examples():
    return {"overlap": restricted(False), "spread": restricted(True),
            "A": A, "B": B, "A_redirected": redirect(A), "B_redirected": redirect(B)}


def test_paths():
    profiles = [degrees(graph(rows)) for rows in examples().values()]
    assert all(p == profiles[0] for p in profiles)
    assert sum(o for _, o in profiles[0]) == 41
    assert run(A) == run(B)
    for name, rows in examples().items():
        states = run(rows)
        assert [len(s) for s in states[:5]] == {
            "overlap": [1, 5, 8, 12, 18], "spread": [1, 5, 14, 18, 18],
            "A": [1, 5, 12, 16, 18], "B": [1, 5, 12, 16, 18],
            "A_redirected": [1, 5, 10, 14, 18], "B_redirected": [1, 5, 14, 18, 18],
        }[name]
        for k in range(1, 19):
            run(rows, k)
    for w, z in product((False, True), range(4)):
        rows = restricted(w, z)
        assert redirect(rows) == restricted(not w, z)
        assert completion(rows) == (2 if w else 4)
        assert len(run(rows, 4)[2]) == (9 if w else 8)
    # Grid check. Newly reached cells cannot reproduce until the next round.
    stock = {(0, 0)}
    for t in range(30):
        new = {(i+dx, j+dy) for i, j in stock for dx, dy in [(1, 0), (0, 1)]} - stock
        assert len(stock)*2 == (t+1)*(t+2)
        assert len(new) == t+2 <= len(stock)+1
        stock |= new


def ledger(n, reverse, setup=12, upkeep=2, unit=10):
    """Run both histories. The same pilot cost cancels from the comparison."""
    learned = fixed = 0
    for initial in (False, True):
        bit = len(run(restricted(initial))[2] & SERVICES) < 8
        learned += setup + n*upkeep
        for i in range(n):
            task = restricted(initial ^ (i < reverse), 1+i % 3)
            learned += unit*completion(redirect(task) if bit else task)
            fixed += unit*completion(redirect(task) if i % 2 else task)
    assert fixed - learned == 2*(unit*n - setup - upkeep*n - 2*unit*reverse)
    return fixed, learned


def exhaustive():
    """Enumerate all 28^4 ordered incidence matrices with two services per team.

    A row mask keeps only the two services available via an early method.
    The late method supplies the complement. Direct union gives the exact
    service count at t=2. Check these counts against inclusion-exclusion.
    """
    pairs = list(combinations(range(8), 2))
    options = [[(sum(1 << x for x in pair), sum(1 << (x ^ (2*i)) for x in pair))
                for pair in pairs] for i in range(4)]
    counts = Counter()
    for (a, u), (b, v), (c, w), (d, x) in product(*options):
        counts[(a | b | c | d).bit_count(), (u | v | w | x).bit_count()] += 1
    assert sum(counts.values()) == 28**4
    for i in range(2, 9):
        # Count assignments covering a particular i-set, then choose that set.
        by_formula = comb(8, i)*sum((-1)**(i-j)*comb(i, j)*comb(j, 2)**4
                                   for j in range(2, i+1))
        assert sum(counts[i, j] for j in range(2, 9)) == by_formula
        assert all(counts[i, j] == counts[j, i] for j in range(2, 9))
    return counts


def summary(counts, choose):
    changes = Counter()
    for (i, j), n in counts.items():
        changes[(j-i) if choose(i, j) else 0] += n
    return (sum(v for k, v in changes.items() if k > 0),
            changes[0], sum(v for k, v in changes.items() if k < 0),
            sum(k*v for k, v in changes.items()))


def table(rows):
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(rows)
    return f.getvalue()


def trace(case, rows, budget=9):
    previous, last = frozenset({0}), 0
    for t, state in enumerate(run(rows, budget)):
        gain = len(state - previous)
        yield (case, t, len(state), gain if t else "",
               gain-last if t >= 2 else "", len(state & SERVICES),
               " ".join(str(i) for i in sorted(state)))
        if ALL == state and t >= 4:
            break
        previous, last = state, gain


def figure():
    """A matrix shows the actual links. Each marked column counts once."""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="510" viewBox="0 0 1040 510" role="img" aria-labelledby="title desc">',
             '<title id="title">Identical histories, opposite effects of one change</title>',
             '<desc id="desc">The two sets of four methods deliver the same six services. A local permutation drops network A to four and raises B to eight. Each matrix row connects a method to two services.</desc>',
             '<rect width="1040" height="510" fill="#faf9f5"/>',
             '<g font-family="system-ui,sans-serif" fill="#173346">']
    def label(x, y, string, size=16, color="#173346", weight=450, anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{color}" font-weight="{weight}">{string}</text>')
    label(27, 38, "The same change takes two services away in A and adds two in B", 25, weight=650)
    label(27, 68, "Every method reaches two services. Count the distinct columns reached by the end of round two.", 17)
    for col, (name, original, color) in enumerate([("A", A, "#a33e22"), ("B", B, "#006a60")]):
        left = 28+510*col
        label(left+128, 113, "Network "+name+" · Before", 18, "#304d70", 620, "middle")
        label(left+368, 113, "Network "+name+" · After", 18, color, 620, "middle")
        for idx, rows in enumerate([original, redirect(original)]):
            x0 = left+29+240*idx
            reached = {x for row in rows for x in row}
            ink = color if idx else "#304d70"
            for j in range(8):
                x = x0+25*j
                label(x+11, 150, str(j), 14, anchor="middle")
                for i, pair in enumerate(rows):
                    y = 164+i*34
                    fill = ink if j in pair else "#e2e7e5"
                    parts.append(f'<rect x="{x}" y="{y}" width="22" height="28" rx="3" fill="{fill}"/>')
                    if j == 0:
                        label(x-7, y+19, str(i), 14, anchor="end")
                if j in reached:
                    parts.append(f'<rect x="{x}" y="309" width="22" height="7" rx="2" fill="{ink}"/>')
            label(x0+98, 354, f"{len(reached)} of 8", 23, ink, 680, "middle")
        parts.append(f'<path d="M{left+234} 225h20m-6 -6l6 6 -6 6" stroke="#647578" stroke-width="2" fill="none"/>')
        before, after = (len(run(m)[2] & SERVICES) for m in [original, redirect(original)])
        label(left+239, 395, f"{after-before:+} services available early", 18, color, 620, "middle")
    parts.append('<path d="M520 93V410M26 424H1014" stroke="#c3cfca"/>')
    label(27, 456, "Rows are methods 0–3. Columns are services 0–7. The short bars show coverage.", 16)
    label(27, 482, "The reorganization permutes destinations within each row. Late methods still cover the remaining services.", 16)
    return "\n".join(parts+["</g></svg>", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    parser.add_argument("--rows", nargs=4, type=str, default=["01", "02", "15", "34"],
                        help="two digits per early method, e.g. 01 04 13 25")
    parser.add_argument("--slots", type=int, default=9)
    args = parser.parse_args()
    header = ("layout", "round", "stock", "arrivals", "acceleration", "services", "held_labels")
    if not (args.check or args.write):
        rows = tuple(tuple(map(int, row)) for row in args.rows)
        if any(len(row) != 2 for row in rows):
            parser.error("Use two digits per row")
        print(table([header, *trace("before", rows, args.slots),
                     *trace("after", redirect(rows), args.slots)]), end="")
        return
    if not __debug__:
        raise RuntimeError("Run checks without Python optimization")
    test_paths()
    assert ledger(1, 0) == (60, 68)
    assert [ledger(4, f) for f in range(3)] == [(240, 200), (240, 240), (240, 280)]
    for n in range(9):
        for r in range(n+1):
            ledger(n, r)
    counts = exhaustive()
    assert summary(counts, lambda i, j: True) == (207740, 199176, 207740, 0)
    assert summary(counts, lambda i, j: i < 8) == (207740, 201608, 205308, 6912)
    assert summary(counts, lambda i, j: i < j) == (207740, 406916, 0, 294216)
    print("All checks passed for", sum(counts.values()), "assignments")
    print("Rule / improved / tied / worsened / net round-two services")
    for title, rule in [("always", lambda i, j: True), ("one bit", lambda i, j: i < 8),
                        ("preview", lambda i, j: i < j)]:
        print(title, *summary(counts, rule))
    outputs = {
        "traces.csv": table([header, *(r for k, v in examples().items() for r in trace(k, v))]),
        "coverage.csv": table([["before/after", *range(2, 9)],
                               *[[i, *(counts[i, j] for j in range(2, 9))] for i in range(2, 9)]]),
        "reorganization.svg": figure(),
    }
    for name, content in outputs.items():
        target = HERE / name
        if args.write:
            target.write_bytes(content.encode("utf-8"))
        else:
            assert target.read_text(encoding="utf-8") == content, f"Stale {name}"


if __name__ == "__main__":
    main()
