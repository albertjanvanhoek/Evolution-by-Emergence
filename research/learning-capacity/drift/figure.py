"""Figure for drift/RESULTS.md. From research/learning-capacity: python3 -B -m drift.figure [OUT.png]
Needs matplotlib (not used by the tests or the run)."""
import csv
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA = Path(__file__).parent / "data"
STYLE = {"designer": ("#6B6B6B", "s", "--", "designer, two fixed probes"),
         "freeze": ("#b2182b", "^", "-", "freeze updating at the fork"),
         "keep": ("#1f5fa8", "o", "-", "keep learning"),
         "erase": ("#1f5fa8", "x", ":", "erase once, then learn"),
         "singles": ("black", "D", ":", "single switches only")}


def draw(out=Path(__file__).parent / "drift.png"):
    rows = [r for r in csv.DictReader(open(DATA / "means.csv")) if r["w"] == "6" and r["block"] == "late"]
    res = json.loads((DATA / "results.json").read_text())
    mus = sorted({float(r["mu"]) for r in rows})
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(wspace=0.5))
    for arm, (col, mk, ls, label) in STYLE.items():
        ys = [float(next(r["mean_per_round"] for r in rows if r["arm"] == arm and float(r["mu"]) == m)) for m in mus]
        a.plot(mus, ys, ls, marker=mk, color=col, ms=4.5 if mk != "x" else 6, lw=1.2, label=label,
               mfc="white" if arm == "freeze" else col)
    a.set_ylim(0.29, 0.5)
    a.set_xlabel("Chance per round that the region moves, μ")
    a.set_ylabel("Plates identified per round\n(rounds 41–60 after the fork)")
    a.set_title("Freezing beats learning under drift", loc="left")
    fig.legend(*a.get_legend_handles_labels(), loc="upper center", ncol=3, frameon=False,
               bbox_to_anchor=(0.5, 0.0))
    for arm in ("keep", "freeze", "designer"):
        col, mk, ls, label = STYLE[arm]
        ys = [100 * next(s["per_arm"][arm]["relevant_share"] for s in res["settings"]
                         if s["w"] == 6 and s["mu"] == m) for m in mus]
        b.plot(mus, ys, ls, marker=mk, color=col, ms=4.5, lw=1.2, mfc="white" if arm == "freeze" else col)
    b.set_ylim(0, 105)
    b.set_xlabel("Chance per round that the region moves, μ")
    b.set_ylabel("Held probes inside the current region (%)")
    b.set_title("Learning keeps probes in the region", loc="left")
    for ax in (a, b):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "drift.png")
