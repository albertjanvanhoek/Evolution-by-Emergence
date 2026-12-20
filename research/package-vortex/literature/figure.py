"""Figure for literature/RESULTS.md. Run from research/package-vortex: python3 literature/figure.py [OUT.png]
Reads literature/data/counts.json; needs matplotlib."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
STYLE = {"neuroscience": ("#1f5fa8", "o", "-"), "genomics": ("black", "s", "--"),
         "imaging": ("#6B6B6B", "D", "-"), "ecology": ("#1f5fa8", "^", ":"),
         "clinical": ("black", "v", ":"), "epidemiology": ("#6B6B6B", "x", "--")}


def draw(out=HERE / "literature.png"):
    d = json.loads((HERE / "data" / "counts.json").read_text())
    c = {(r["item"], r["domain"], r["year"]): r["count"] for r in d["counts"]}
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(wspace=0.55))
    years = list(range(2010, 2026))
    for dom, (col, mk, ls) in STYLE.items():
        ys = [100 * c[("any", dom, y)] / c[("total", dom, y)] for y in years]
        a.plot(years, ys, ls, color=col, marker=mk, ms=3.5, lw=1.1, label=dom)
    a.set_yscale("log")
    a.set_yticks([0.01, 0.1, 1, 10])
    a.set_yticklabels(["0.01", "0.1", "1", "10"])
    a.set_xlabel("Year of publication")
    a.set_ylabel("PMC papers mentioning one\nof 18 Python packages (%)")
    a.set_title("Use grows in every field", loc="left")
    fig.legend(*a.get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.32, 0.0))
    a.set_xticks([2010, 2015, 2020, 2025])
    yrs = list(range(2012, 2026))
    m = [sum(c[(p, "all", y)] for p in d["pypi_first_upload"]) / c[("any", "all", y)] for y in yrs]
    b.plot(yrs, m, "-", color="#1f5fa8", marker="o", ms=4, lw=1.2)
    b.set_ylim(1.0, 2.0)
    b.set_xticks([2012, 2016, 2020, 2024])
    b.set_xlabel("Year of publication")
    b.set_ylabel("Packages mentioned per\npaper that mentions any")
    b.set_title("Papers combine more tools", loc="left")
    for ax in (a, b):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "literature.png")
