"""Draw figures/needs_loop.png from results/needs_loop.json. Needs matplotlib."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).parent
STYLE = {
    "font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "savefig.dpi": 300,
}
LINES = [  # result name starts with, label, colour, dash
    ("B1e", "nearby, kept things earn", "#b5460f", "-"),
    ("B1b", "everywhere, kept things earn", "#2f5d8a", "-"),
    ("B1c", "nearby, only break even", "#b5460f", (0, (4, 2))),
    ("B1a", "everywhere, only break even", "#2f5d8a", (0, (4, 2))),
]


def make():
    d = json.loads((HERE / "results" / "needs_loop.json").read_text())
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.2, 3.3), gridspec_kw=dict(width_ratios=[1.15, 1], wspace=0.34))
    for key, label, colour, dash in LINES:
        path = next(p for n, p in d["paths"].items() if n.startswith(key))
        t, k = [p[0] for p in path], [p[1] for p in path]
        t, k = ([*t, 1500], [*k, k[-1]]) if k[-1] < 5000 else (t, k)
        a.plot(t, k, color=colour, ls=dash, lw=1.8, solid_capstyle="round")
    a.set_yscale("log")
    a.set_yticks([20, 100, 500, 5000], ["20", "100", "500", "5000"])
    a.minorticks_off()
    a.set_xlim(-20, 1540)
    a.set_ylim(17, 9000)
    a.set_xlabel("time")
    a.set_ylabel("kept things")
    a.set_title("Only one of these four keeps growing")
    ends = {key: next(p for n, p in d["paths"].items() if n.startswith(key))[-1] for key, *_ in LINES}
    a.text(ends["B1e"][0] + 40, 5000, "nearby,\nkept things earn", color="#b5460f", fontsize=8, va="center")
    a.text(1500, ends["B1b"][1] * 1.12, "everywhere, kept things earn", color="#2f5d8a", fontsize=8, ha="right", va="bottom")
    a.text(1500, ends["B1c"][1] * 0.86, "nearby, break even", color="#b5460f", fontsize=8, ha="right", va="top")
    a.text(1500, ends["B1a"][1] * 0.86, "everywhere, break even", color="#2f5d8a", fontsize=8, ha="right", va="top")

    vs = sorted({c["v"] for c in d["B3"]})
    rs = sorted({c["s_over_dw"] for c in d["B3"]})
    grid = np.array([[next(c["share"] for c in d["B3"] if c["v"] == v and c["s_over_dw"] == r) for v in vs] for r in rs])
    lr = np.log10(rs)
    im = b.pcolormesh(vs, lr, grid, cmap="Greys", vmin=0, vmax=1.25, shading="nearest")
    v = np.linspace(1.08, 4.125, 300)
    b.plot(v, np.log10(1 / (v - 1)), color="#b5460f", lw=2)
    b.set_xlim(0.875, 4.125)
    b.set_ylim(lr[0] - 1 / 12, lr[-1] + 1 / 12)
    b.set_yticks([-1, 0, 1], ["0.1", "1", "10"])
    b.set_xlabel("new needs per kept thing, v")
    b.set_ylabel("earnings against fading, s / (d w)")
    b.set_title("The tipping point (looking nearby)")
    b.text(1.05, -0.83, "runs die out", fontsize=8)
    b.text(3.95, 0.8, "runs go on", fontsize=8, color="white", ha="right")
    b.text(2.95, -0.56, "s (v − 1) = d w", fontsize=8, color="#b5460f", ha="center", va="center")
    bar = fig.colorbar(im, ax=b, fraction=0.05, pad=0.03, boundaries=np.linspace(0, 1, 101), ticks=[0, 0.5, 1])
    bar.set_label("share of runs reaching 2000", fontsize=8)
    bar.ax.tick_params(labelsize=7)
    for ax, letter in ((a, "a"), (b, "b")):
        ax.text(-0.17, 1.03, letter, transform=ax.transAxes, fontsize=10, fontweight="bold", va="bottom")
    return fig


if __name__ == "__main__":
    plt.rcParams.update(STYLE)
    (HERE / "figures").mkdir(exist_ok=True)
    make().savefig(HERE / "figures" / "needs_loop.png", bbox_inches="tight")
