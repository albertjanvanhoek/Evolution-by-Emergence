"""Figure for RESULTS.md: cohort R_3 against 1, and the per-capita offspring rate against the stock.

Run:  python3 figure.py        (reads results/; writes figure_package_vortex.png)
Plain matplotlib; no repository-specific style needed.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
FOCAL = "#1f5fa8"
GREY = "#6B6B6B"


def draw(out=HERE / "figure_package_vortex.png"):
    rows = list(csv.DictReader(open(RES / "cohort_R.csv")))
    res = json.loads((RES / "results.json").read_text())
    unit = res["sensitivity"]["S2_unit_credit"]["cohort_R3"]
    hy = list(csv.DictReader(open(RES / "halfyear.csv")))

    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(wspace=0.62))

    # a: cohort mean R_3 with bootstrap 95% interval
    for r in rows:
        c = int(r["cohort"]); m = float(r["mean_R3"]); lo = float(r["ci_lo"]); hi = float(r["ci_hi"])
        main = c >= 2019
        a.errorbar(c, m, yerr=[[m - lo], [hi - m]], fmt="o", ms=5, capsize=2.5, lw=1.2,
                   color=FOCAL if main else GREY, mfc=FOCAL if main else "white", zorder=3)
    uc = sorted((int(k), v) for k, v in unit.items())
    a.plot([c for c, _ in uc], [v for _, v in uc], "D", ms=4.5, mfc="white", mec=GREY, mew=1.0, zorder=2)
    a.axhline(1, color="black", lw=0.8, ls="--", zorder=1)
    a.text(2017.75, 1.04, "R = 1", fontsize=8, va="bottom", color="black")
    a.text(2023.25, float(rows[-1]["mean_R3"]), "  fractional\n  credit (main)", fontsize=8, va="center", color=FOCAL)
    a.text(2023.25, uc[-1][1], "  unit credit\n  (sensitivity S2)", fontsize=8, va="center", color=GREY)
    a.set_xticks(range(2018, 2024))
    a.set_xlim(2017.6, 2025.2)
    a.set_ylim(0, 2.0)
    a.set_xlabel("Cohort (year of first build)")
    a.set_ylabel("Reuse offspring per package\nwithin 3 years (mean $R_3$)")
    a.set_title("Every cohort below R = 1 (main measure)", loc="left")

    # b: per-capita offspring rate against stock
    xs = [int(r["stock"]) / 1000 for r in hy]
    ys = [float(r["rate"]) for r in hy]
    partial = [float(r["observed_share"]) < 1 for r in hy]
    b.plot(xs, ys, "-", color=FOCAL, lw=0.8, alpha=0.5, zorder=1)
    for x, y, p in zip(xs, ys, partial):
        b.plot(x, y, "o", ms=4.5, color=FOCAL, mfc="white" if p else FOCAL, zorder=2)
    for i, off, ha in ((len(hy) - 1, (5, -3), "left"),):
        b.annotate(hy[i]["half"], (xs[i], ys[i]), xytext=off, textcoords="offset points",
                   ha=ha, fontsize=8, color=GREY)
    b.set_ylim(0, 0.23)
    b.set_xlim(0, 40)
    b.set_xlabel("Packages already present (thousands)")
    b.set_ylabel("New reusing packages per\npresent package, per half-year")
    b.set_title("Offspring per package fall as stock grows", loc="left")
    b.text(0.98, 0.98, "Spearman ρ = −0.95\nn = 16 half-years", transform=b.transAxes,
           ha="right", va="top", fontsize=8, color=GREY)
    for ax in (a, b):
        ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw()
