"""Reproduce the study in a directory of your choice. No network or data required."""
import argparse
import csv
import json
from pathlib import Path

from forks import grid, optimum, examples
from histories import run_histories, usefulness, decide
from machine import HARVEST


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    table = grid()
    cases = examples()
    write_csv(out / "frontier.csv", table)
    write_csv(out / "decision_trees.csv", optimum())
    write_csv(out / "probes.csv", list(usefulness()))
    starts, pairs = run_histories()
    write_csv(out / "histories.csv", pairs)
    report = dict(founders=starts, P1=cases["primary"], P1_price_sensitive=any(
        not row["P1"] for row in table if row["harvest"] == HARVEST
        and 1 <= row["price"] <= 4), **decide(pairs))
    for name, data in [("report", report), ("traces", cases)]:
        (out / f"{name}.json").write_text(
            json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    main(parser.parse_args().out)
