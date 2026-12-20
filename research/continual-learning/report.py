"""Write the two model tables. Round at the output boundary only."""
import argparse
import csv
from pathlib import Path

from learning import ARMS, HORIZONS, World, history, stationary, worlds


def decimal(x):
    return f"{float(x):.9f}"


def finite(writer):
    writer.writerow(["rounds", *ARMS, "keep_minus_erase", "keep_minus_freeze",
                     "keep_minus_replay", "replay_minus_erase", "repair_minus_abandon"])
    paths = [history(World(), a, max(HORIZONS)) for a in ARMS]
    for h in HORIZONS:
        entries = [path[h] for path in paths]
        keep, erase, freeze, replay, repair, abandon = entries
        differences = [keep - erase, keep - freeze, keep - replay,
                       replay - erase, repair - abandon]
        writer.writerow([h, *map(decimal, entries + differences)])


def limits(writer):
    writer.writerow(["scenario", "L", "arm", "correct", "stale", "checks", "attempts",
                     "net", "net_c0", "net_c2", "break_even_exact", "break_even"])
    for name, w in worlds():
        for arm in ARMS:
            ledger = stationary(w, arm)
            net = ledger.value(w)
            free = net + w.c * ledger.attempts
            expensive = free - 2 * ledger.attempts
            threshold = free / ledger.attempts if ledger.attempts else None
            writer.writerow([name, w.L, arm, *map(decimal, ledger),
                             *map(decimal, [net, free, expensive]),
                             str(threshold) if threshold is not None else "",
                             decimal(threshold) if threshold is not None else ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outdir", type=Path)
    folder = parser.parse_args().outdir
    folder.mkdir(exist_ok=True, parents=True)
    for name, write in [("finite", finite), ("limits", limits)]:
        with (folder / f"{name}.csv").open("w", newline="", encoding="utf-8") as file:
            write(csv.writer(file, lineterminator="\n"))


if __name__ == "__main__":
    main()
