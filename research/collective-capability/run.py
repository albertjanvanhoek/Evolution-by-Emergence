"""Rebuild every study table. No network calls. See README for the input revision."""
from argparse import ArgumentParser
import csv
from fractions import Fraction
from pathlib import Path

from network import ARMS, COMMON, Experiment, N, TEMP
from observations import comparisons, network_series, ORDERS, rankings


def save(path, records, exact=False):
    def show(value):
        if isinstance(value, Fraction) and not exact:
            value = float(value)
        if isinstance(value, float):
            return f"{value:.8f}"
        return value

    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = None
        for record in records:
            if writer is None:
                writer = csv.DictWriter(stream, fieldnames=record.keys(), lineterminator="\n")
                writer.writeheader()
            writer.writerow({k: show(v) for k, v in record.items()})


def introduction(e):
    bg = e.background
    result = dict(background=int(bool(bg)), budget=e.budget, fee=e.fee,
                  feasible=int(e.free(bg | TEMP) >= 0))
    if not result["feasible"]:
        return result
    old, new = e.access(bg), e.access(bg | TEMP)
    gains, losses = new & ~old, old & ~new
    delta = gains.bit_count() - losses.bit_count()
    area = e.area(bg | TEMP) - e.area(bg)
    origin = (1 << N) - 1
    changes = [((new >> (i*N)) & origin).bit_count() - ((old >> (i*N)) & origin).bit_count()
               for i in range(N)]
    return dict(result, before=old.bit_count(), during=new.bit_count(),
                retained=(old & new).bit_count(), opened=gains.bit_count(), lost=losses.bit_count(),
                intro_delta_per_origin=Fraction(delta, N),
                intro_relative_change=Fraction(delta, old.bit_count()) if old else None,
                slack_change_per_origin=Fraction(area, N),
                origins_better=sum(c > 0 for c in changes), origins_worse=sum(c < 0 for c in changes))


def experiments(primary):
    for bg in (0, COMMON):
        for fee in ((1,) if primary else (0, 1, 2, 4)):
            for b in ((23,) if primary else range(4, 49)):
                e = Experiment(b, fee, bg)
                row = introduction(e)
                if not row["feasible"]:
                    yield dict(row, horizon=8)
                    continue
                distributions = e.distributions() if primary else e.distributions((8,), eventual=False)
                for h, distribution in distributions:
                    for arm in ARMS[1:]:
                        yield dict(row, horizon=h, control=arm,
                                   **e.contrast(distribution, arm))


def run(folder, output):
    output.mkdir(exist_ok=True, parents=True)
    save(output / "horizons.csv", experiments(True), exact=True)
    save(output / "budgets.csv", experiments(False))
    ranked = list(rankings(folder))
    save(output / "ranking.csv", ranked, exact=True)
    work = {order: sum(r["matches"] - r[order] for r in ranked) for order in ORDERS}
    assert tuple(work.values()) == (1182359, 1078109, 1087541, 1067622)
    series = list(network_series(folder))
    save(output / "growth.csv", series)
    save(output / "slopes.csv", comparisons(series))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="pinned research/package-vortex directory")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.folder, args.output)
