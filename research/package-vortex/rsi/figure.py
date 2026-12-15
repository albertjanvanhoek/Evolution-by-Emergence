"""Figure for rsi/RESULTS.md. Run from research/package-vortex: python3 rsi/figure.py [OUT.png]
Reads rsi/results/series.csv; needs matplotlib."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
FOCAL, GREY = "#1f5fa8", "#6B6B6B"


def draw(out=HERE / "rsi_fit.png"):
    rows = list(csv.DictReader(open(HERE / "results" / "series.csv")))
    x = list(range(len(rows)))
    labels = [r["half"] for r in rows]
    idx = lambda key: [float(r[key]) / float(rows[0][key]) for r in rows]
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(wspace=0.4))
    series = (("stock", "packages present", GREY, "s", "--"),
              ("builds", "builds (work on the commons)", "black", "D", ":"),
              ("credited", "new reusing packages", FOCAL, "o", "-"))
    for key, label, col, mk, ls in series:
        y = idx(key)
        a.plot(x, y, ls, color=col, marker=mk, ms=3.5, lw=1.2, label=label)
    a.set_yscale("log")
    a.set_yticks([1, 2, 4, 8, 16])
    a.set_yticklabels(["1×", "2×", "4×", "8×", "16×"])
    a.set_xticks(x[::4])
    a.set_xticklabels(labels[::4])
    a.legend(loc="upper left", frameon=False)
    a.set_ylim(0.85, 28)
    a.set_ylabel("Relative to 2019H1")
    a.set_xlabel("Half-year")
    a.set_title("Work grows with the stock; births do not", loc="left")
    per = [float(r["credited"]) / float(r["builds"]) * 1000 for r in rows]
    b.plot(x, per, "-", color=FOCAL, marker="o", ms=3.5, lw=1.2)
    b.set_ylim(0, max(per) * 1.1)
    b.set_xticks(x[::4])
    b.set_xticklabels(labels[::4])
    b.set_xlabel("Half-year")
    b.set_ylabel("New reusing packages\nper 1,000 builds")
    b.set_title("Births per unit of work fall", loc="left")
    for ax in (a, b):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "rsi_fit.png")
