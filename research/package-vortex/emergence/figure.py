"""Figure for emergence/RESULTS.md. Run from research/package-vortex: python3 emergence/figure.py [OUT.png]
Reads emergence/results/{layers.csv, backports.csv}; needs matplotlib and numpy."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
FOCAL, GREY = "#1f5fa8", "#6B6B6B"
FLOOR = 0.1
SHOW = (("dataclasses", 2018.49, FOCAL, "o", "-", "dataclasses (Python 3.7)"),
        ("importlib-metadata", 2019.79, "black", "s", "--", "importlib-metadata (3.8)"),
        ("tomli", 2022.81, "#b2182b", "^", ":", "tomli (3.11)"))


def draw(out=HERE / "emergence.png"):
    rows = list(csv.DictReader(open(HERE / "results" / "layers.csv")))
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(wspace=0.38))
    ages = sorted({int(r["age"]) for r in rows})
    rng = np.random.default_rng(0)
    for ag in ages:
        vals = np.array([float(r["A"]) for r in rows if int(r["age"]) == ag])
        jit = ag + rng.uniform(-0.18, 0.18, len(vals))
        low = vals < FLOOR
        a.scatter(jit[~low], vals[~low], s=6, color=GREY, alpha=0.45, lw=0, zorder=1)
        a.scatter(jit[low], np.full(low.sum(), FLOOR), s=8, facecolors="none", edgecolors=GREY, lw=0.6, zorder=1)
    med = [np.median([float(r["A"]) for r in rows if int(r["age"]) == ag]) for ag in ages]
    a.plot(ages, med, "-", color=FOCAL, marker="D", ms=5, lw=1.6, zorder=3, label="median of layers")
    a.axhline(1, color="black", lw=0.8, ls="--", zorder=2)
    a.text(ages[-1] + 0.45, 1.0, "size alone", va="center", fontsize=8)
    a.set_yscale("log")
    a.set_yticks([0.1, 0.25, 0.5, 1, 2, 4, 8])
    a.set_yticklabels(["≤0.1", "0.25", "0.5", "1", "2", "4", "8"])
    a.set_ylim(0.08, 20)
    a.set_xlim(-0.5, ages[-1] + 1.8)
    a.set_xlabel("Years since a layer had 10 dependents")
    a.set_ylabel("Attraction relative to size, A")
    a.set_title("New layers attract more, then less", loc="left")
    a.legend(loc="upper right", frameon=False)
    bp = {r["package"]: r for r in csv.DictReader(open(HERE / "results" / "backports.csv"))}
    years = list(range(2018, 2027))
    for name, absorbed, col, mk, ls, label in SHOW:
        ys = [float(bp[name][str(y)]) for y in years]
        b.plot(years, ys, ls, color=col, marker=mk, ms=4, lw=1.2, label=label)
        b.axvline(absorbed, color=col, lw=0.8, ls=ls, alpha=0.6)
    b.set_xticks(years[::2])
    b.set_xlabel("Year (2026 scaled to a full year)")
    b.set_ylabel("New dependents per year")
    b.set_title("Backports after Python took in the feature", loc="left")
    b.legend(loc="upper left", frameon=False)
    b.set_ylim(0, 75)
    for ax in (a, b):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "emergence.png")
