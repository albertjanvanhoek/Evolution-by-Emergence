"""Figure for return-flow/RESULTS.md. Run from research/package-vortex: python3 return-flow/figure.py [OUT.png]
Reads return-flow/results/results.json and return-flow/data/pypi.json; needs matplotlib and numpy."""
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
BLUE, GREY = "#1f5fa8", "#6B6B6B"


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def draw(out=HERE / "return_flow.png"):
    res = json.loads((HERE / "results" / "results.json").read_text())
    rows = [r for r in json.loads((HERE / "data" / "pypi.json").read_text())["sample"] if r["status"] == 200]
    fig, (a, b, c) = plt.subplots(1, 3, figsize=(7.2, 2.7), gridspec_kw=dict(wspace=0.75))

    q = res["A_ratio"]["ratio"]
    yrs = [int(y) for y in q]
    a.plot(yrs, [1000 * q[str(y)] if str(y) in q else 1000 * q[y] for y in yrs], "-o", color=BLUE, ms=3.5, lw=1.2)
    a.set_ylim(bottom=0)
    a.set_xticks([2014, 2018, 2022])
    a.set_xlabel("Year of publication")
    a.set_ylabel("Papers presenting a Python tool\nper 1,000 papers using one")
    a.set_title("Return per use (PMC)", loc="left")

    cohorts = sorted({r["cohort"] for r in rows})
    for flag, col, mk, lab, dx in ((lambda r: bool(r["hits"]), BLUE, "o", "cites a paper", -0.12),
                                   (lambda r: bool(r["hits"]) and r["cite"], GREY, "s", "and asks to be cited", 0.12)):
        ks = [sum(flag(r) for r in rows if r["cohort"] == y) for y in cohorts]
        ns = [sum(1 for r in rows if r["cohort"] == y) for y in cohorts]
        p = [100 * k / n for k, n in zip(ks, ns)]
        ci = [wilson(k, n) for k, n in zip(ks, ns)]
        err = [[pp - 100 * lo for pp, (lo, hi) in zip(p, ci)], [100 * hi - pp for pp, (lo, hi) in zip(p, ci)]]
        b.errorbar([y + dx for y in cohorts], p, yerr=err, fmt=mk, color=col, ms=3.5, lw=1, capsize=0, label=lab)
    b.set_ylim(bottom=0)
    b.set_xticks([2018, 2021, 2024])
    b.set_xlabel("Year of first conda-forge build")
    b.set_ylabel("New packages whose PyPI\ntext cites a paper (%)")
    b.set_title("Packages from science", loc="left")
    b.legend(loc="lower left", frameon=False, bbox_to_anchor=(0.0, -0.48))

    dep_f = [np.mean([r["dependents_2y"] for r in rows if r["cohort"] == y and r["hits"]]) for y in cohorts]
    dep_o = [np.mean([r["dependents_2y"] for r in rows if r["cohort"] == y and not r["hits"]]) for y in cohorts]
    c.plot(cohorts, dep_f, "-o", color=BLUE, ms=3.5, lw=1.2, label="cites a paper")
    c.plot(cohorts, dep_o, "--s", color=GREY, ms=3.5, lw=1.2, label="does not")
    c.set_ylim(bottom=0)
    c.set_xticks([2018, 2021, 2024])
    c.set_xlabel("Year of first conda-forge build")
    c.set_ylabel("Mean dependents within\ntwo years")
    c.set_title("Do they feed the commons?", loc="left")
    c.legend(loc="lower left", frameon=False, bbox_to_anchor=(0.0, -0.48))
    for ax in (a, b, c):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b, c)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "return_flow.png")
