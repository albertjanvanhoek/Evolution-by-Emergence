"""Figure for reach/RESULTS.md. Run from research/package-vortex: python3 reach/figure.py [OUT.png]
Reads reach/results/snapshots_*.csv; needs matplotlib and numpy."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
BLUE, GREY = "#1f5fa8", "#6B6B6B"
SETS = (("all_nodes", BLUE, "o", "-", "all packages"), ("live_nodes", GREY, "s", "--", "live packages"))


def read(key):
    return list(csv.DictReader(open(HERE / "results" / f"snapshots_{key}.csv")))


def draw(out=HERE / "reach.png"):
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(7.2, 2.7), gridspec_kw=dict(wspace=0.8))
    for key, col, mk, ls, lab in SETS:
        rows = read(key)
        n = np.array([float(r["nodes"]) for r in rows])
        l = np.array([float(r["links"]) for r in rows])
        yr = np.array([float(r["year"]) for r in rows])
        a.plot(n, l, ls, marker=mk, color=col, ms=3, lw=1.1, label=lab)
        b.plot(yr, [float(r["mean_reach"]) for r in rows], ls, marker=mk, color=col, ms=3, lw=1.1, label=lab)
        c.plot(yr, [float(r["efficiency"]) for r in rows], ls, marker=mk, color=col, ms=3, lw=1.1, label=lab)
    rows = read("all_nodes")
    n0, l0 = float(rows[0]["nodes"]), float(rows[0]["links"])
    xs = np.array([n0, float(rows[-1]["nodes"])])
    a.plot(xs, l0 * xs / n0, ":", color="black", lw=0.8)
    a.text(0.98, 0.04, "dotted: links in\nproportion to nodes", fontsize=7, va="bottom", ha="right", transform=a.transAxes)
    a.set_xscale("log")
    a.set_yscale("log")
    a.set_xticks([5000, 10000, 20000], ["5k", "10k", "20k"])
    a.set_xticks([], minor=True)
    a.set_yticks([10000, 30000, 100000], ["10k", "30k", "100k"])
    a.set_yticks([], minor=True)
    a.set_xlabel("Packages (nodes)")
    a.set_ylabel("Dependency links")
    a.set_title("Links against nodes", loc="left")
    c.legend(loc="lower right", frameon=False)
    b.set_xlabel("Date")
    b.set_ylabel("Mean packages a package\ncan use (reach)")
    b.set_title("Reach", loc="left")
    b.set_ylim(bottom=0)
    c.set_xlabel("Date")
    c.set_ylabel("Network efficiency\n(mean 1 / path length)")
    c.set_title("How close everything is", loc="left")
    c.set_ylim(bottom=0)
    for ax in (b, c):
        ax.set_xticks([2018, 2020, 2022, 2024, 2026])
        ax.set_xticklabels(["2018", "", "2022", "", "2026"])
    for ax in (a, b, c):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b, c)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "reach.png")
