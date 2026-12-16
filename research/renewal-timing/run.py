"""Reproduce the planned census using the standard library only."""
import argparse
from collections import Counter
import csv
from pathlib import Path

from renewal import (canonical, cover_time, label, maps, orbit, overlap, persists,
                     ring, roles, table, test_route, without)

DESIGNS = ((2, True), (3, True), (4, False))
MODES = ("founders", "twice", "retain")
ABC = ((2, 4), (5,), (3,))  # A from B or C, B from AC, C from AB


def save(path, records):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = None
        for row in records:
            if writer is None:
                writer = csv.DictWriter(file, fieldnames=row, lineterminator="\n")
                writer.writeheader()
            writer.writerow(row)


def describe(sequence):
    return " ".join(map(roles, sequence))


def example_rows():
    f = table(ABC)
    g = without(ABC, 0, 2)
    cut = without(ABC, 0)
    for name, start, keep_b, loss in (
            ("turns", 3, False, "none"),
            ("permanent", 3, False, "permanent"),
            ("miss_at_AB", 3, False, "pulse"),
            ("miss_at_AC", 5, False, "pulse"),
            ("overlap", 3, True, "none"),
            ("overlap_then_permanent", 3, True, "permanent"),
            ("overlap_then_no_A", 3, True, "all")):
        x = start
        row = dict(history=name, t0=roles(x))
        onset = 1 if keep_b else 0
        for t in range(6):
            if t < onset:
                x = f[x] | (x & 2)  # B alone remains for one extra round
            elif loss == "all":
                x = cut[x]
            elif loss == "permanent" or (loss == "pulse" and t == onset):
                x = g[x]
            else:
                x = f[x]
            row[f"t{t+1}"] = roles(x)
        yield row


def rings():
    for n in range(2, 13):
        f = ring(n)
        times = {key: overlap(f, 1, key)[0] for key in MODES}
        cover = cover_time(f, 1)
        assert times["twice"] == 2*n-3 and cover == n
        yield dict(n=n, first_coverage=cover, **times, bound=2*n-3)


def audit(n, own_input, details=False):
    full = (1 << n)-1
    summary = Counter(dict(maps=0, minimal=0, with_cycles=0, cycles=0,
                           with_substitution=0, with_mixed=0, with_mixed_active=0,
                           max_coverage=0, max_twice_surviving=0, max_twice_all=0))
    starts = {s: Counter(dict(starts=0, founders=0, twice=0, retain=0,
                              twice_only_vs_founders=0, retain_only_vs_twice=0,
                              twice_at_bound=0)) for s in (0, 1)}
    routes = {}
    witnesses, records, initial = {}, [], []
    for item in maps(n, own_input):
        summary["maps"] += 1
        if not item:
            continue
        summary["minimal"] += 1
        rules, f = item
        name = label(rules)
        cycles = set()
        for x in range(1, full):
            _, cycle = orbit(f, x)
            alive = int(cycle != (0,))
            assert full not in cycle
            if alive:
                cycles.add(canonical(cycle))
            span = cover_time(f, x)
            if span:
                summary["max_coverage"] = max(summary["max_coverage"], span)
            timed = {k: overlap(f, x, k) for k in MODES}
            times = {k: v[0] for k, v in timed.items()}
            a, b, c = (times[k] for k in MODES)
            assert a is None or b is not None and b <= a
            assert b is None or c is not None and c <= b
            if alive:
                assert span is not None and b is not None and b <= 2*n-3
                summary["max_twice_surviving"] = max(summary["max_twice_surviving"], b)
            if b is not None:
                summary["max_twice_all"] = max(summary["max_twice_all"], b)
            count = starts[alive]
            count["starts"] += 1
            count["twice_at_bound"] += int(b == 2*n-3)
            for k in MODES:
                count[k] += int(times[k] is not None)
            gap = {"twice_only_vs_founders": b is not None and a is None,
                   "retain_only_vs_twice": c is not None and b is None}
            for key, yes in gap.items():
                count[key] += int(yes)
            flags = [k for k, yes in gap.items() if yes]
            if not alive and b is not None:
                flags.append("rescued")
            if details:
                initial.append(dict(n=n, rules=name, start=roles(x), alive=alive, **times))
            for key in flags:
                tag = f"{key}_alive{alive}"
                if tag not in witnesses:
                    witnesses[tag] = dict(n=n, case=tag, rules=name, start=roles(x),
                                          cycle=describe(cycle), route="",
                                          **{k: describe(timed[k][1]) for k in MODES})
        summary["with_cycles"] += bool(cycles)
        summary["cycles"] += len(cycles)
        flags = set()
        for cycle in sorted(cycles):
            for i, ways in enumerate(rules):
                cut = without(rules, i)
                assert not any(persists(cut, x) for x in (full, *cycle))
                for p in ways:
                    route = f"{roles(p)}>{roles(1<<i)}"
                    result = test_route(f, rules, cycle, i, p)
                    alternative = result["alternative"]
                    values = routes.setdefault(alternative, Counter())
                    values["cycle_routes"] += 1
                    values.update({k: v for k, v in result.items() if k != "alternative"})
                    if details:
                        records.append(dict(n=n, rules=name, cycle=describe(cycle),
                                            route=route, **result))
                    for key, condition in (
                            ("substitution", alternative and result["permanent_fatal"]),
                            ("mixed", result["mixed"]), ("mixed_active", result["mixed_active"])):
                        if condition:
                            flags.add(key)
                            if key not in witnesses:
                                witnesses[key] = dict(n=n, case=key, rules=name, start="",
                                                      cycle=describe(cycle), route=route,
                                                      **dict.fromkeys(MODES, ""))
        for key in flags:
            summary["with_"+key] += 1
    return (dict(n=n, own_input=int(own_input), **summary),
            [dict(n=n, alive=k, **v) for k, v in starts.items()],
            [dict(n=n, alternative=k, **v) for k, v in sorted(routes.items())],
            list(witnesses.values()), initial, records)


def run(out, details=False):
    out.mkdir(parents=True, exist_ok=True)
    save(out / "example.csv", example_rows())
    save(out / "rings.csv", rings())
    names = ("maps", "starts", "routes", "witnesses", "each_start", "each_route")
    collections = {name: [] for name in names}
    for n, own in DESIGNS:
        result = audit(n, own, details)
        for key, data in zip(names, result):
            collections[key].extend([data] if key == "maps" else data)
    for key, data in collections.items():
        if data:
            save(out / (key+".csv"), data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--full", action="store_true", help="also export each start and cycle-route")
    args = parser.parse_args()
    run(args.out, args.full)
