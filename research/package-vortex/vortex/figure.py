"""Figure for vortex/RESULTS.md. Run from research/package-vortex: python3 vortex/figure.py [OUT.png]
Reads vortex/results/cohorts.csv; needs matplotlib."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FOCAL, GREY = "#1f5fa8", "#6B6B6B"


def col(rows, key):
    pts = [(int(r["year"]), float(r[key])) for r in rows if r[key] != ""]
    return [p[0] for p in pts], [p[1] for p in pts]


def draw(out=HERE / "vortex.png"):
    rows = list(csv.DictReader(open(HERE / "results" / "cohorts.csv")))
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2), gridspec_kw=dict(wspace=0.75, hspace=0.75))
    a, b, c, d = axes.ravel()
    x, y = col(rows, "median_stands_on")
    a.plot(x, y, "-", marker="o", color=FOCAL, ms=4, lw=1.2, label="packages stood on (median)")
    a2 = a.twinx()
    x2, y2 = col(rows, "median_own_kb")
    a2.plot(x2, y2, "--", marker="s", color=GREY, ms=4, lw=1.2)
    a.set_ylim(0, 30)
    a2.set_ylim(0, 120)
    a.set_ylabel("Packages stood on\n(circles)", color=FOCAL)
    a2.set_ylabel("Own size, kB\n(squares)", color=GREY)
    a.set_title("E: no clear rise in leverage", loc="left")
    a2.spines["top"].set_visible(False)
    x, y = col(rows, "novel_share")
    b.plot(x, [100 * v for v in y], "-", marker="o", color=FOCAL, ms=4, lw=1.2)
    x, y = col(rows, "novel_share_2_3_parents")
    b.plot(x, [100 * v for v in y], "--", marker="s", color=GREY, ms=4, lw=1.2)
    b.text(2026.2, 70, "all", fontsize=8, color=FOCAL, va="center")
    b.text(2026.2, 52, "2–3\nparents", fontsize=8, color=GREY, va="center")
    b.set_ylim(0, 100)
    b.set_xlim(2018.5, 2027.4)
    b.set_ylabel("Never-seen pair\nof parents (%)")
    b.set_title("P: novelty high, slightly falling", loc="left")
    x, y = col(rows, "reach10_within_3y")
    c.plot(x, [100 * v for v in y], "-", marker="o", color=FOCAL, ms=4, lw=1.2)
    c.set_ylim(0, 3)
    c.set_ylabel("Reaching ten dependents\nwithin 3 years (%)")
    c.set_title("F: uptake not faster", loc="left")
    x, y = col(rows, "alive_in_year3")
    d.plot(x, [100 * v for v in y], "-", marker="o", color=FOCAL, ms=4, lw=1.2)
    d.set_ylim(0, 100)
    d.set_ylabel("Still built in their\nthird year (%)")
    d.set_title("B: lasting rose, dip in 2023", loc="left")
    for ax in (a, b, c, d):
        ax.set_xlabel("Year of first build")
        ax.set_xticks(range(2019, 2027, 2))
        ax.spines["top"].set_visible(False)
        if ax is not a:
            ax.spines["right"].set_visible(False)
    c.set_xlim(2018.5, 2026.5)
    d.set_xlim(2018.5, 2026.5)
    fig.savefig(out)
    return fig, (a, b, c, d)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "vortex.png")
