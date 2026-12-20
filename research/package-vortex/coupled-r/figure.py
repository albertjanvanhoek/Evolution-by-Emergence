"""Figure for coupled-r/RESULTS.md. Run from research/package-vortex: python3 coupled-r/figure.py [OUT.png]
Reads coupled-r/results/k_by_package.csv and results.json; needs matplotlib and numpy."""
import csv
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
BLUE, GREY = "#1f5fa8", "#6B6B6B"


def draw(out=HERE / "coupled_r.png"):
    rows = list(csv.DictReader(open(HERE / "results" / "k_by_package.csv")))
    res = json.loads((HERE / "results" / "results.json").read_text())
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(wspace=0.5))
    for flag, col, ls, lab in (("1", BLUE, "-", "cites a paper"), ("0", GREY, "--", "does not")):
        k = np.sort([int(r["k"]) for r in rows if r["cites_paper"] == flag])
        xs = np.unique(k[k > 0])
        a.step(xs, [(k >= x).mean() * 100 for x in xs], where="post", color=col, ls=ls, lw=1.3,
               label=f"{lab} (n = {len(k)})")
    a.set_xscale("log")
    a.set_yscale("log")
    a.set_xticks([1, 10, 100, 1000])
    a.set_xticklabels(["1", "10", "100", "1k"])
    a.set_yticks([0.1, 1, 10, 100])
    a.set_yticklabels(["0.1", "1", "10", "100"])
    a.set_xlabel("PMC papers naming the tool within four years (k)")
    a.set_ylabel("Tools with at least k papers (%)")
    a.set_title("Papers naming each tool", loc="left")
    a.legend(loc="lower left", frameon=False)

    words = {l.strip() for l in open(HERE / "word_names.txt") if l.strip() and not l.startswith("#")}
    q = {int(y): v for y, v in res["q"].items()}
    cohorts = sorted(q)
    sci = [r for r in rows if r["cites_paper"] == "1"]
    for keep, col, mk, ls, lab in ((lambda r: True, GREY, "s", "--", "all names (pre-registered)"),
                                   (lambda r: r["pypi"] not in words, BLUE, "o", "-", "word-like names left out")):
        rr = [np.mean([int(r["k"]) for r in sci if int(r["cohort"]) == y and keep(r)]) * q[y] for y in cohorts]
        b.plot(cohorts, rr, ls, marker=mk, color=col, ms=4, lw=1.2, label=lab)
    b.axhline(1, color="black", lw=0.8, ls=":")
    b.text(cohorts[-1] + 0.15, 1.0, "R = 1", fontsize=7, va="center")
    b.set_yscale("log")
    b.set_yticks([0.1, 1, 10])
    b.set_yticklabels(["0.1", "1", "10"])
    b.set_ylim(0.02, 20)
    b.set_xticks(cohorts)
    b.set_xlabel("Year of first conda-forge build")
    b.set_ylabel("Science-born tools: new tools\nper tool a generation later")
    b.set_title("R rests on the names", loc="left")
    b.legend(loc="lower left", frameon=False)
    for ax in (a, b):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "coupled_r.png")
