"""Reproduce the fixed-design results and expansion paths. No network or packages."""
import argparse
import csv
from pathlib import Path
from expansion import FEES, RULES, history, summaries
from renewal import Design, MAX_BATCH, MODES, bound, cycle, minimal
from optimizer import solve


def save(path, records):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = None
        for row in records:
            if writer is None:
                writer = csv.DictWriter(file, fieldnames=row, lineterminator="\n")
                writer.writeheader()
            writer.writerow(row)


def designs():
    for total in range(4, 23):
        for u in range(2, total-1):
            yield Design(u, total-u)
    for q in range(1, MAX_BATCH+1):
        for mode in MODES:
            if mode != "mutual" or sum(minimal(q).full) > 22:
                yield minimal(q, mode)


def witness_text(steps):
    return " ".join(f"{x}/{y}:{a}/{b}" for (x, y), (a, b), _, _ in steps)


def survey():
    for d in designs():
        solution = solve(d)
        q, forecast = bound(d) if d.mode == "mutual" else (None, None)
        yield dict(mode=d.mode, total=d.u+d.v, u=d.u, v=d.v,
                   states=d.u*d.v, viable=len(solution.viable),
                   tolerance=solution.tolerance(d.full),
                   rate=solution.rate, period=len(solution.witness) or None,
                   expected_rate=forecast, expected_period=q,
                   witness=witness_text(solution.witness))


def allocation(rows):
    for total in range(4, 23, 2):
        panel = [r for r in rows if r["mode"] == "mutual" and r["total"] == total]
        equal = next(r for r in panel if r["u"] == r["v"])
        w = max(r["rate"] for r in panel)
        h = max(r["tolerance"] for r in panel)

        def splits(field, value):
            return " ".join(f"{r['u']}/{r['v']}" for r in panel if r[field] == value)

        yield dict(total=total, equal_work=equal["rate"], best_work=w,
                   work_splits=splits("rate", w), equal_tolerance=equal["tolerance"],
                   best_tolerance=h, tolerance_splits=splits("tolerance", h))


def phases():
    for q in range(1, MAX_BATCH+1):
        d = minimal(q)
        solution = solve(d)
        for t, (s, act, target, w) in enumerate(cycle(q)):
            yield dict(q=q, phase=t, u=d.u, v=d.v, x=s[0], y=s[1],
                       a=act[0], b=act[1], next_x=target[0], next_y=target[1],
                       work=w, tolerance=solution.tolerance(s))


def produce(out):
    out.mkdir(exist_ok=True, parents=True)
    survey_rows = list(survey())
    save(out / "designs.csv", survey_rows)
    save(out / "allocation.csv", allocation(survey_rows))
    save(out / "phases.csv", phases())
    save(out / "expansion.csv", summaries())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--full-trace", action="store_true", help="also save every account entry")
    args = parser.parse_args()
    produce(args.out)
    if args.full_trace:
        save(args.out / "trace.csv", (row for seed in (1, 2) for fee in FEES
                                     for rule in RULES for row in history(seed, fee, rule)))
