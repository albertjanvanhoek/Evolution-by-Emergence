"""Exact finite checks for ReciprocalLearning.lean. Python 3.10+, standard library.

Run from anywhere. With --check compare against the committed results.json.
With no arguments print the full snapshot. No random seeds or file writes.
"""
import json
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def subsets(items):
    items = sorted(items)
    for n in range(len(items) + 1):
        for subset in combinations(items, n):
            yield set(subset)


def train(own, received):
    # All three legs are read before any write.
    return own | {(x, y) for x, u in own for i, v in received if i == u
                  for j, y in own if j == v}


def pulse(routes, sources):
    return {j for i, j in routes if i in sources}


def arrivals(a, b):
    # On a forward graph the activity stops. No waiting or delayed pulses.
    active = {0}
    times = {}
    tick = 0
    while active:
        active = pulse(a if tick % 2 == 0 else b, active)
        tick += 1
        require(tick <= 7, "the seven-port trace should be acyclic")
        if tick % 2:
            for node in active:
                times.setdefault(node, set()).add(tick)
    return times


def pairs(times, window=0):
    return {(y, z) for y, z in combinations(sorted(times), 2)
            if any(abs(i - j) <= window for i in times[y] for j in times[z])}


def local_test(times, erase=False):
    # All coincident B pairs are stored symmetrically. After this, neither
    # crossing bank participates. The fixed local branch 5 -> 7 is identical
    # in every arm. One pulse at 5, followed by one at 6 after retiring 5.
    memory = {(i, j) for pair in pairs(times) for i, j in (pair, pair[::-1])}
    if erase:
        memory -= {(5, 6), (6, 5)}
    local = memory | {(5, 7)}
    active = pulse(local, {5})
    local |= {(i, j) for i in active for j in active if i != j}
    remaining = {(i, j) for i, j in local if 5 not in (i, j)}
    return 7 in pulse(remaining, {6})


def witness():
    a = {(0, 1), (2, 3), (4, 5), (0, 6)}
    b = {(1, 2), (3, 4)}
    bp = train(b, a)
    require(bp - b == {(1, 4)}, bp)
    arms = {
        "original": (a, b),
        "freeze_A": (a, bp),
        "reply_from_old_B": (train(a, b), bp),
        "only_new_route_returned": (train(a, bp - b), bp),
        "full": (train(a, bp), bp),
    }
    out = {}
    for name, (left, right) in arms.items():
        t = arrivals(left, right)
        success = name in ("only_new_route_returned", "full")
        require(local_test(t) == success, name)
        require(not local_test(t, erase=True), name)
        out[name] = {"arrivals_5": sorted(t[5]), "arrivals_6": sorted(t[6]),
                     "stored_5_6": (5, 6) in pairs(t), "after_retiring_5": local_test(t)}

    # Enumerate both masks independently, even when a masked edge is absent.
    table = Counter()
    for sent, keep in product(subsets(a), subsets(bp)):
        new_b = train(b, sent)
        new_a = train(a, new_b & keep)
        t = arrivals(new_a, new_b)
        good = (2, 3) in sent and (1, 4) in keep
        require(((1, 4) in new_b) == ((2, 3) in sent), (sent, keep))
        require(((0, 5) in new_a) == good, (sent, keep))
        require(((5, 6) in pairs(t)) == good, (sent, keep))
        require(local_test(t) == good, (sent, keep))
        table["passed" if good else "blocked"] += 1
    return {"arms": out, "message_masks": dict(table)}


def predicted_pairs(times, m, n):
    # Independent use of the all-times criterion proved in Lean. Inputs here
    # are arrival times before learning. Do not select only shortest paths.
    return {(y, z) for y, z in combinations(sorted(times), 2)
            if any(max(i, j) <= m + (m+n+1)*min(i, j)
                   for t in times[y] for u in times[z] for i, j in [(t//2, u//2)])}


def graph_scan():
    # The class is intentionally narrow. One edge per unordered cross-pair
    # is either absent or points from the lower to the higher number.
    left, right = {0, 2, 4}, {1, 3, 5, 6}
    possible = {(min(x, y), max(x, y)) for x in left for y in right}
    require(len(possible) == 12, possible)
    totals = Counter()
    # Windows are tolerances of the detector only. They do not change propagation.
    window_counts = {str(w): Counter() for w in (0, 2, 4)}
    for g in subsets(possible):
        a = {e for e in g if e[0] in left}
        b = g - a
        bp = train(b, a)
        baseline = arrivals(a, b)
        full = arrivals(train(a, bp), bp)
        stale = arrivals(train(a, b), bp)
        frozen = arrivals(a, bp)
        totals["graphs"] += 1
        for trace, m, n in [(baseline, 0, 0), (full, 2, 1), (stale, 1, 1), (frozen, 0, 1)]:
            require(pairs(trace) == predicted_pairs(baseline, m, n), (g, m, n))
        # Two parallel rounds have enough temporal depth here.
        ap = train(a, b)
        two = arrivals(train(ap, bp), train(bp, ap))
        require(pairs(two) == pairs(full) and all(1 in ts for ts in two.values()),
                ("second parallel round", g))
        require(set(baseline) == set(full) == set(stale) == set(frozen), g)
        # 5 is the largest possible odd distance in this ordered class.
        require(all(1 in ts for ts in full.values()), (g, full))
        require({y for x, y in train(a, b) if x == 0} ==
                {y for y, ts in baseline.items() if min(ts) <= 3}, g)
        for w in (0, 2, 4):
            old, updated, control, fixed = (pairs(t, w) for t in (baseline, full, stale, frozen))
            require(old <= control <= updated and fixed <= updated, (g, w))
            new = updated - old
            depends = updated - (old | control | fixed)
            if w == 0:
                pure_gap = {(i, j) for i, j in combinations(sorted(baseline), 2)
                            if (baseline[i] == {1} and baseline[j] == {5})
                            or (baseline[i] == {5} and baseline[j] == {1})}
                require(depends == pure_gap, (g, pure_gap, depends))
            c = window_counts[str(w)]
            c["graph_pair_tests"] += 6
            c["reachable_endpoint_pairs"] += len(updated)
            c["already_coincident"] += len(old)
            c["new_after_one_round"] += len(new)
            c["graphs_with_new_pairs"] += bool(new)
            c["missing_in_both_controls"] += len(depends)
            c["graphs_missing_in_both_controls"] += bool(depends)
    require(totals["graphs"] == 4096, totals)
    require(window_counts["4"]["new_after_one_round"] == 0, "wide window control")
    return {"graphs": totals["graphs"], "by_window": window_counts}


def convention():
    # Exhaust the two independent fair convention bits. A perfect mismatch
    # also determines the other bit. Initial states and flips are enumerated.
    for a, b, flip_a, flip_b, x in product((0, 1), repeat=5):
        fail = (x ^ a ^ b) != x
        aa = a ^ (fail and flip_a)
        bb = b ^ (fail and flip_b)
        require(((x ^ aa ^ bb) == x) == (a == b or flip_a != flip_b),
                (a, b, flip_a, flip_b, x))
    cases = list(product((0, 1), repeat=2))
    result = {}
    for name, states in {"initial": cases, "only_A_repairs": [(b, b) for a, b in cases],
                         "always_opposite": [(a, 1-a) for a, b in cases]}.items():
        require(sum(a for a, b in states) == sum(b for a, b in states) == 2, states)
        result[name] = {"matches_of_four": sum(a == b for a, b in states),
                        "distinct_pairs": len(set(states))}
    return result


def main():
    report = {"convention": convention(), "fork": witness(), "ordered_graphs": graph_scan()}
    output = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--check"]:
        expected = Path(__file__).with_name("results.json").read_text(encoding="utf-8")
        require(output == expected, "snapshot mismatch. Run without --check to inspect")
        print("Conventions, fork, 128 masks and 4,096 graphs passed.")
    elif not sys.argv[1:]:
        print(output, end="")
    else:
        raise SystemExit("usage: python3 check.py [--check]")


if __name__ == "__main__":
    main()
