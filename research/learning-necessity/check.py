#!/usr/bin/env python3
"""Exhaustive check of the thresholds in LearningNecessity.lean (issue #230).

A process holds a stock.  In every episode one of two needs, A or B, has to be
served.  Serving the right one adds `fit`, serving the wrong one removes
`loss`, and covering both changes the stock by `both`.  The process stops when
the stock falls below zero.  The need is A for ever or B for ever, and nobody
says which.  An unmet need is reported in the next episode.  A met need is
silent.

This file does not use the proofs.  It searches over all rules of each class
up to a horizon past the step at which the Lean file says failure has occurred,
and compares the outcome with the stated condition.

Run without arguments to print the table; `--check` also fails on a mismatch.
"""
from itertools import product
import sys

ACTS = ("A", "B", "both")


def gain(need, act, fit, loss, both):
    return both if act == "both" else fit if act == need else -loss


def report(need, act):
    return None if act in ("both", need) else need


def step(pair, act_a, act_b, terms):
    """Advance (stock, report) on both histories; None if either stops."""
    (sa, _), (sb, _) = pair
    sa += gain("A", act_a, *terms)
    sb += gain("B", act_b, *terms)
    if min(sa, sb) < 0:
        return None
    return (sa, report("A", act_a)), (sb, report("B", act_b))


def pareto(pairs):
    """Drop a situation when another has the same reports and no less stock."""
    best = {}
    for (sa, oa), (sb, ob) in pairs:
        best.setdefault((oa, ob), set()).add((sa, sb))
    out = set()
    for (oa, ob), stocks in best.items():
        for x in stocks:
            if not any(y != x and y[0] >= x[0] and y[1] >= x[1] for y in stocks):
                out.add(((x[0], oa), (x[1], ob)))
    return out


def survives(kind, reserve, terms, horizon):
    """Can some rule of this kind last `horizon` episodes on both histories?"""
    if kind == "no state":
        # One action for each of the three possible reports, for ever.
        for quiet, on_a, on_b in product(ACTS, repeat=3):
            rule = {None: quiet, "A": on_a, "B": on_b}
            pair = ((reserve, None), (reserve, None))
            for _ in range(horizon):
                pair = step(pair, rule[pair[0][1]], rule[pair[1][1]], terms)
                if pair is None:
                    break
            if pair is not None:
                return True
        return False
    # The other kinds may do something different in every episode.  `told`
    # records whether the reports so far have ever differed.
    live = {False: {((reserve, None), (reserve, None))}, True: set()}
    for _ in range(horizon):
        new = {False: set(), True: set()}
        for told, pairs in live.items():
            for pair in pairs:
                differ = pair[0][1] != pair[1][1]
                free = {"fixed": False, "clock": differ,
                        "retains": told or differ}[kind]
                for act_a, act_b in product(ACTS, repeat=2):
                    if act_a != act_b and not free:
                        continue
                    nxt = step(pair, act_a, act_b, terms)
                    if nxt is not None:
                        new[told or differ].add(nxt)
        live = {k: pareto(v) for k, v in new.items()}
        if not live[False] and not live[True]:
            return False
    return True


def predicted(kind, reserve, terms):
    fit, loss, both = terms
    if both >= 0:
        return True
    if loss > reserve:
        return False
    return {"fixed": loss <= fit, "no state": loss <= fit,
            "clock": loss <= 3 * fit, "retains": fit >= 0}[kind]


KINDS = ("fixed", "no state", "clock", "retains")


def main():
    cases = bad = 0
    for reserve, fit, loss, both in product(
            range(0, 7), range(-1, 4), range(1, 8), (-2, -1, 0, 1)):
        terms = (fit, loss, both)
        for kind in KINDS:
            cases += 1
            got = survives(kind, reserve, terms, 4 * reserve + 2)
            if got != predicted(kind, reserve, terms):
                bad += 1
                print("MISMATCH", kind, "reserve", reserve, "terms", terms, got)
    print(f"{cases} class-by-parameter cases, {bad} mismatches")
    print("\nreserve 6, fit 1, both -1: does any rule of the class last?")
    print("loss " + "".join(f"{k:>10}" for k in KINDS))
    for loss in range(1, 8):
        row = [survives(k, 6, (1, loss, -1), 26) for k in KINDS]
        print(f"{loss:>4} " + "".join(f"{'yes' if r else 'no':>10}" for r in row))
    if "--check" in sys.argv and bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
