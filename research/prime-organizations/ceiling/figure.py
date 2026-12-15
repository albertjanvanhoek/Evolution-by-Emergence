"""Figure for ceiling/RESULTS.md. From research/prime-organizations: python3 -B -m ceiling.figure [OUT.png]
Needs matplotlib (not used by the tests or the run)."""
import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATA = Path(__file__).parent / "data"
STYLE = {"F3": ("#1f5fa8", "o", "-", "fresh choice,\nthree producers know"),
         "F": ("#6B6B6B", "s", "--", "fresh choice,\nall producers know"),
         "U": ("#b2182b", "^", ":", "standing index,\nheld every cycle")}


def draw(out=Path(__file__).parent / "ceiling.png"):
    rows = list(csv.DictReader(open(DATA / "primary.csv")))
    x0 = next(r for r in rows if r["arm"] == "X" and r["regime"] == "-")
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 2.9), gridspec_kw=dict(wspace=0.5))
    for regime, (col, mk, ls, label) in STYLE.items():
        rs = [x0] + sorted((r for r in rows if r["arm"] == "X" and r["regime"] == regime),
                           key=lambda r: float(r["lam"]))
        lam = [float(r["lam"]) for r in rs]
        a.plot(lam, [100 * (float(r["N_rel"]) - 1) for r in rs], ls, marker=mk, color=col, ms=4, lw=1.2)
        b.plot(lam, [100 * float(r["composite_share"]) for r in rs], ls, marker=mk, color=col, ms=4, lw=1.2)
        b.lines[-1].set_label(label.replace("\n", " "))
    a.axhline(0, color="black", lw=0.8)
    a.text(2.6, 0.2, "rings only", fontsize=8, va="bottom", color="black")
    a.set_xlim(-0.15, 4.2)
    a.set_xlabel("Price of a shared choice, λ (work per unit)")
    a.set_ylabel("Networks carried by the same flow,\nall layouts vs rings only (%)")
    a.set_title("A price on the choice erases the gain", loc="left")
    b.set_xlim(-0.15, 4.2)
    b.set_ylim(-2, 56)
    b.legend(loc="upper right", handlelength=1.6, frameon=False)
    b.set_xlabel("Price of a shared choice, λ (work per unit)")
    b.set_ylabel("Networks at composite sizes (%)")
    b.set_title("Composite sizes empty as the price rises", loc="left")
    for ax in (a, b):
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.savefig(out)
    return fig, (a, b)


if __name__ == "__main__":
    draw(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "ceiling.png")
