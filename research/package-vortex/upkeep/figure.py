"""Figure for upkeep/RESULTS.md. Run from research/package-vortex: python3 upkeep/figure.py [OUT.png]
Reads upkeep/results/bins.csv; needs matplotlib."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FOCAL, GREY = "#1f5fa8", "#6B6B6B"


def draw(out=HERE / "upkeep.png"):
    rows = list(csv.DictReader(open(HERE / "results" / "bins.csv")))
    labels = [r["dependents"] for r in rows]
    x = list(range(len(rows)))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(wspace=0.4))
    a.plot(x, [float(r["mean_builds"]) for r in rows], "-", marker="o", color=FOCAL, ms=4.5, lw=1.2,
           label="builds")
    a.plot(x, [float(r["mean_new_versions"]) for r in rows], "--", marker="s", color=GREY, ms=4.5, lw=1.2,
           label="new versions")
    a.plot(x, [float(r["mean_past_rate"]) for r in rows], ":", marker="D", color="black", ms=4, lw=1.2,
           label="past builds per year")
    a.set_xticks(x)
    a.set_xticklabels(labels)
    a.set_ylim(0, 45)
    a.set_xlabel("Dependents before the window")
    a.set_ylabel("Mean per package,\nDec 2024 to Dec 2026")
    a.set_title("Depended-on packages get more upkeep", loc="left")
    a.legend(loc="upper left", frameon=False)
    b.plot(x, [100 * float(r["share_any_build"]) for r in rows], "-", marker="o", color=FOCAL, ms=4.5, lw=1.2)
    b.set_xticks(x)
    b.set_xticklabels([f"{l}\n({int(r['packages']):,})" for l, r in zip(labels, rows)])
    b.set_ylim(50, 100)
    b.set_xlabel("Dependents before the window (packages)")
    b.set_ylabel("Packages with any build\nin the window (%)")
    b.set_title("and are more often kept alive", loc="left")
    for ax in (a, b):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "upkeep.png")
