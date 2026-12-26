"""Three communities: a toy model for the second Artificial Dumbness essay.

Twenty observers each take one reading per period of a hidden quantity. All
communities have the same instruments and start from the same belief. They
differ only in what they do with readings far from what they already believe.

  open             average in every reading
  closed           reject readings more than 3 away, and forget them
  self-correcting  same filter, but keep the rejected readings; when more than
                   half of the last three periods' readings were rejected,
                   restart from the median of all of them

The outcome follows from these rules. It illustrates a mechanism and is not
evidence about real communities.

    python three_communities.py               table, a few seconds
    python three_communities.py --robustness  243 settings, about a minute
    python three_communities.py --figure      redraw ../figures/three-communities.svg

Needs numpy; the figure also needs matplotlib.
"""
import itertools
import pathlib
import sys

import numpy as np

RULES = ("open", "closed", "self-correcting")
START = 60  # the first period in which the world has changed or the falsehood runs


def run(rule, jump=0.0, liars=0.0, runs=4000, periods=120, n=20, junk=0.15,
        gain=0.3, width=3.0, memory=3, seed=1):
    """Absolute error of the community's belief, one row per run."""
    rng = np.random.default_rng(seed)
    belief, error, recent = np.zeros(runs), np.zeros((runs, periods)), []
    reopened = np.zeros(runs, bool)
    for t in range(periods):
        truth = jump if t >= START else 0.0
        bad = rng.random((runs, n)) < junk
        y = truth + np.where(bad, 10.0, 1.0) * rng.standard_normal((runs, n))
        if liars and t >= START:
            k = round(liars * n)
            y[:, :k] = 6.0 + rng.standard_normal((runs, k))
        keep = np.ones_like(bad) if rule == "open" else abs(y - belief[:, None]) <= width
        m = keep.sum(1)
        mean = np.where(m > 0, (y * keep).sum(1) / np.maximum(m, 1), belief)
        belief = belief + gain * (mean - belief)
        recent = (recent + [(y, keep)])[-memory:]
        if rule == "self-correcting" and len(recent) == memory:
            ys = np.concatenate([r[0] for r in recent], 1)
            ks = np.concatenate([r[1] for r in recent], 1)
            reopen = ks.mean(1) < 0.5
            belief = np.where(reopen, np.median(ys, 1), belief)
            reopened |= reopen
        error[:, t] = abs(belief - truth)
    return error, reopened


def table():
    print("average error          stable  after change  falsehood   (first 10 periods)")
    for rule in RULES:
        a, _ = run(rule, jump=6.0)
        b, _ = run(rule, liars=0.6)
        print(f"{rule:20s} {a[:, 20:60].mean():8.2f} {a[:, 60:70].mean():13.2f} {b[:, 60:70].mean():10.2f}")
    a = {r: run(r, jump=6.0)[0] for r in RULES}
    same = abs(a["closed"][:, :START] - a["self-correcting"][:, :START]).max()
    print(f"largest difference between closed and self-correcting before the change: {same}")
    print(f"closed communities still off by more than 1 after 20 periods: {(a['closed'][:, 80] > 1).mean():.2f}")
    print("share of runs in which the drawer was opened, by share of observers repeating the falsehood:")
    for liars in (0.3, 0.4, 0.6):
        print(f"  {liars:.1f}: {run('self-correcting', liars=liars)[1].mean():.3f}")


def robustness():
    grid = itertools.product((10, 20, 50), (0.05, 0.15, 0.25), (0.15, 0.3, 0.5), (2.5, 3.0, 4.0), (2, 3, 5))
    rows = []
    for n, junk, gain, width, memory in grid:
        kw = dict(n=n, junk=junk, gain=gain, width=width, memory=memory, runs=300, periods=110, seed=7)
        a = {r: run(r, jump=6.0, **kw)[0] for r in RULES}
        b = {r: run(r, liars=0.6, **kw)[0] for r in RULES}
        after = {r: a[r][:, 60:80].mean() for r in RULES}
        false = {r: b[r][:, 60:80].mean() for r in RULES}
        rows.append((a["closed"][:, 20:60].mean() < a["open"][:, 20:60].mean(),
                     after["self-correcting"] < after["closed"],
                     after["self-correcting"] < after["open"],
                     false["closed"] < false["self-correcting"]))
    share = np.mean(rows, 0)
    print(f"{len(rows)} settings; share in which")
    for label, s in zip(("stable world: closed beats open", "after change: self-correcting beats closed",
                         "after change: self-correcting beats open", "falsehood: closed beats self-correcting"), share):
        print(f"  {label:45s} {s:.2f}")


def figure():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "three-communities",
                         "font.family": "sans-serif", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    style = {"open": dict(color="#8a8a82", ls="--", lw=1.8), "closed": dict(color="#1a1a1a", lw=1.8),
             "self-correcting": dict(color="#2a78d6", lw=2.4)}
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.6), sharey=True)
    panels = (("The world changes", dict(jump=6.0), "Periods since the world changed"),
              ("Most observers repeat one falsehood", dict(liars=0.6), "Periods since the falsehood began"))
    x = np.arange(120) - (START - 1)
    show = (x >= -10) & (x <= 30)
    for ax, (title, kw, label) in zip(axes, panels):
        for rule in RULES:
            ax.plot(x[show], run(rule, **kw)[0].mean(0)[show], label=rule.capitalize(), **style[rule])
        ax.axvline(0.5, color="#8a8a82", lw=0.8, ls=":")
        ax.set_title(title, loc="left", fontsize=10.5, fontweight="bold")
        ax.set_xlabel(label)
        ax.set_ylim(-0.15, 6.4)
        ax.grid(axis="y", color="#e4e4de", lw=0.8)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Average error")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper left", ncols=3, frameon=False, bbox_to_anchor=(0.06, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    out = pathlib.Path(__file__).resolve().parent.parent / "figures" / "three-communities.svg"
    fig.savefig(out, metadata={"Date": None}, facecolor="white")
    print("wrote", out.name)
    return fig


if __name__ == "__main__":
    if "--robustness" in sys.argv:
        robustness()
    elif "--figure" in sys.argv:
        figure()
    else:
        table()
