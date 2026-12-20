"""Matched renewal histories. Controls share targets, never observations."""
from collections import defaultdict
from hashlib import sha256
from math import sqrt

from machine import (COUNT, DESIGNED, Machine, allowance, coverage, renew,
                     HARVEST)

SEEDS = 4096
CHECKS = 1, 2, 4, 8, 12, 24
ARMS = "keep", "erase", "singles", "designed"
MEASURES = ("solved", "useful_issued", "active", "active_new", "core", "copy",
            "experiments", "issue", "unused")


def target(seed, round_no):
    retry = 0
    while True:
        digest = sha256(f"D76/{seed}/{round_no}/{retry}".encode("utf-8")).digest()
        x = int.from_bytes(digest, "big")
        if x < (1 << 256) // COUNT * COUNT:
            return x % COUNT
        retry += 1


def usefulness():
    empty = coverage((), allowance(0))
    for i in range(COUNT):
        one = coverage((i,), allowance(1))
        fresh = ~(1 << i)
        more = (fresh & one & ~empty).bit_count()
        fewer = (fresh & empty & ~one).bit_count()
        yield dict(probe=i, gain=more, loss=fewer, useful=int(more > fewer))


def history(pool, founder, post, useful, fixed):
    """The first plate has already been offered. Return cumulative post-fork bills."""
    state = pool
    seen = set()
    core = copy = experiments = issue = unused = solved = 0
    for t, item in enumerate(post, 1):
        state, found, bill, _ = renew(state, item, fixed=fixed)
        assert state is not None
        if found is not None:
            solved += 1
            if found != founder and found in useful:
                seen.add(found)
        core += bill.core
        copy += bill.copies
        experiments += bill.trials
        issue += bill.issue
        unused += bill.unused
        if t in CHECKS:
            assert core + copy + experiments + issue + unused == t * HARVEST
            active = useful.intersection(state.menu)
            yield (solved, len(seen), len(active), len(active - {founder}),
                   core, copy, experiments, issue, unused)


def interval(n, total, ss):
    if n < 2:
        raise ValueError("Too few paired observations")
    mean = total / n
    se = sqrt((ss * n - total * total) / (n * n * (n - 1)))
    return tuple(round(x, 8) for x in (mean, mean - 1.96 * se, mean + 1.96 * se))


def run_histories(count=SEEDS):
    useful = {u["probe"] for u in usefulness() if u["useful"]}
    # Integer sufficient statistics per scope, comparison, time and measure.
    totals = defaultdict(lambda: [0] * 6)
    starts = defaultdict(int)
    for seed in range(count):
        founder = target(seed, 0)
        donor, solved, first_bill, _ = renew(Machine(), founder)
        starts["success"] += int(solved is not None)
        for k, v in vars(first_bill).items():
            starts[k] += v
        post = tuple(target(seed, t) for t in range(1, max(CHECKS) + 1))
        initial = (donor, Machine(1), Machine(1), Machine(1, DESIGNED))
        histories = [list(history(init, founder, post, useful, idx >= 2))
                     for idx, init in enumerate(initial)]
        keep, erase = histories[:2]
        if solved is None:
            assert keep == erase
        scopes = ("all", "enrolled") if solved is not None else ("all",)
        for scope in scopes:
            for arm, other in zip(ARMS[1:], histories[1:]):
                for t, baseline, control in zip(CHECKS, keep, other):
                    for key, x, y in zip(MEASURES, baseline, control):
                        agg = totals[scope, arm, t, key]
                        agg[0] += 1
                        agg[1] += x
                        agg[2] += y
                        agg[3] += (x - y) ** 2
                        agg[4] += int(x > y)
                        agg[5] += int(x < y)
    result = []
    for (scope, arm, t, name), (n, x, y, ss, wins, losses) in totals.items():
        avg, lo, hi = interval(n, x - y, ss)
        result.append(dict(group=scope, vs=arm, rounds=t, measure=name,
                           n=n, keep_total=x, control_total=y, delta=avg,
                           lo=lo, hi=hi, sum_sq_diff=ss, wins=wins, losses=losses))
    return dict(n=count, **starts), sorted(
        result, key=lambda x: (x['group'], x['vs'], x['rounds'], x['measure']))


def decide(rows):
    def effect(scope, arm, measure):
        row, = (r for r in rows if r["rounds"] == 12 and r["group"] == scope
                and r["vs"] == arm and r["measure"] == measure)
        return {k: row[k] for k in ("n", "delta", "lo", "hi")}

    extra = effect("enrolled", "erase", "useful_issued")
    controls = {arm: effect("all", arm, "solved") for arm in ("singles", "designed")}
    p2 = ("supports" if extra["lo"] > 1 else
          "against" if extra["hi"] < 1 else "unresolved")
    return dict(P2=p2, additional=extra,
                P3=all(v["lo"] > 0 for v in controls.values()), controls=controls)
