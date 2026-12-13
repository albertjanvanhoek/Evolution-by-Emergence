#!/usr/bin/env python3
"""Budget-window map for PR #170 (cumulative compression). Exploratory.

Runs PR #170's cumulative.py unchanged at every budget from 8 to 600 and
writes the tables in this folder.

    python3 window_map.py /path/to/cumulative.py          # sweep + tables (about 5 min)
    python3 window_map.py /path/to/cumulative.py --figure # also draw budget_window.png

cumulative.py comes from PR #170 at commit
d0483ca195ce3c227ec6cdc3358e709f26277814
(research/cumulative-compression/scripts/cumulative.py).

Needs pandas and numpy for the tables, matplotlib for the figure.
"""
import csv
import gc
import gzip
import importlib.util
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
BUDGETS = list(range(8, 601, 4))
# New design seeds, disjoint from the frozen study seeds 100-123.
# Seed 217 is left out: make_world(217, "unrelated") never returns (see README).
DESIGN = [s for s in range(200, 249) if s != 217]


def load(path):
    spec = importlib.util.spec_from_file_location("cumulative", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["cumulative"] = mod
    spec.loader.exec_module(mod)
    return mod


def sweep(cum, out):
    jobs = [("design", s, w, h) for s in DESIGN for w in ("composed", "unrelated") for h in (0.1, 2.0)]
    jobs += [("study", s, "composed", 0.1) for s in cum.SEEDS]
    gc.disable()
    with gzip.open(out, "wt", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["seedset", "seed", "world", "h", "B", "arm", "task", "kind", "solved",
                     "code_bits", "forecast_bits", "later_used", "later_entries", "how"])
        for B in BUDGETS:
            for sset, s, w, h in jobs:
                for arm in ("growing", "fixed", "strong"):
                    if arm == "strong" and h != 0.1:
                        continue  # the strong solver keeps nothing, so h does not apply
                    for r in cum.run_sequence(s, w, arm, B, h)["rows"]:
                        wr.writerow((sset, s, w, h, B, arm, r["task"], r["kind"], int(r["solved"]),
                                     r["code_bits"], r["bits"], int(bool(r["later_used"])),
                                     "|".join(map(str, r["later_used"])), r["how"]))
            gc.collect()
    gc.enable()


def tables(cum, sweep_file):
    df = pd.read_csv(sweep_file, dtype={"later_entries": str})
    df["model_bits"] = df["code_bits"] - df["forecast_bits"]
    s2 = df[(df.arm == "strong") & (df.seedset == "design")].copy()
    s2["h"] = 2.0
    df = pd.concat([df, s2], ignore_index=True)

    key = ["seedset", "world", "h", "B", "seed", "task", "kind"]
    wide = df.pivot_table(index=key, columns="arm", values="solved").reset_index()
    wide = wide.join(df[df.arm == "growing"].set_index(key)["later_used"], on=key)
    wide["G_only"] = (wide.growing == 1) & (wide.fixed == 0) & (wide.strong == 0)
    wide["G_only_new"] = wide.G_only & (wide.later_used == 1)
    wide["G_over_F_new"] = (wide.growing == 1) & (wide.fixed == 0) & (wide.later_used == 1)

    def per_budget(kind):
        sub = wide[wide.kind == kind]
        ps = sub.groupby(["seedset", "world", "h", "B", "seed"]).agg(
            G=("growing", "sum"), F=("fixed", "sum"), S=("strong", "sum"),
            G_only=("G_only", "sum"), G_only_new=("G_only_new", "sum"),
            G_over_F_new=("G_over_F_new", "sum")).reset_index()
        ps["margin_vs_fixed"] = (ps.G - ps.F) >= 2
        ps["margin_vs_both"] = (ps.G - np.maximum(ps.F, ps.S)) >= 2
        return ps.groupby(["seedset", "world", "h", "B"]).agg(
            seeds=("seed", "nunique"), growing=("G", "mean"), fixed=("F", "mean"), strong=("S", "mean"),
            growing_only=("G_only", "mean"), growing_only_via_new_entry=("G_only_new", "mean"),
            over_fixed_via_new_entry=("G_over_F_new", "mean"),
            seeds_margin2_vs_fixed=("margin_vs_fixed", "sum"),
            seeds_margin2_vs_both=("margin_vs_both", "sum")).reset_index()

    reuse, fresh = per_budget("reuse"), per_budget("fresh")
    reuse.round(4).to_csv(HERE / "window_by_budget_reuse.csv", index=False)
    fresh.round(4).to_csv(HERE / "window_by_budget_fresh.csv", index=False)
    code = (df[df.kind == "reuse"].groupby(["seedset", "world", "h", "B", "arm"])
            [["code_bits", "model_bits", "forecast_bits"]].mean().reset_index())
    code.round(4).to_csv(HERE / "code_length_by_budget_reuse.csv", index=False)

    # Removal test: every window case, rerun without the later-learned rule.
    cases = wide[(wide.seedset == "design") & (wide.world == "composed") & (wide.h == 0.1)
                 & (wide.kind == "reuse") & wide.G_only_new]
    ent = df[(df.arm == "growing") & (df.seedset == "design") & (df.world == "composed")
             & (df.h == 0.1)].set_index(["B", "seed", "task"])["later_entries"]
    fails = []
    for _, r in cases.iterrows():
        e = [int(float(x)) for x in str(ent.loc[(r.B, r.seed, r.task)]).split("|")]
        fails.append(not cum.ablate(int(r.seed), "composed", int(r.B), 0.1, int(r.task), e))
    cases = cases.assign(fails_without_new_entry=fails)
    cases[["B", "seed", "task", "fails_without_new_entry"]].to_csv(
        HERE / "window_cases_removal_test.csv", index=False)
    print(f"window cases: {len(cases)}; fail without the later rule: {sum(fails)}")
    return reuse, fresh, code


def figure(reuse, fresh, code):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "axes.labelsize": 9, "axes.titlesize": 9,
                         "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "legend.frameon": False, "axes.titlelocation": "left"})
    sel = lambda t, w="composed", h=0.1: t[(t.seedset == "design") & (t.world == w) & (t.h == h)].sort_values("B")
    d = sel(reuse)
    win = d[d.growing_only_via_new_entry > 0].B
    lo, hi = win.min(), win.max()
    C_G, C_F, C_S, C_Ft = "#C4511A", "#6F8FAF", "#3A3A3A", "#4E6E8E"
    cc = code[(code.seedset == "design") & (code.world == "composed") & (code.h == 0.1)]
    fig, axs = plt.subplots(2, 2, figsize=(7.2, 5.0))
    axs = axs.ravel()
    for ax in axs:
        ax.axvspan(lo, hi, color="#F3D9C9", lw=0, zorder=0)
        ax.axvline(196, color="#6B6B6B", ls="--", lw=0.8, zorder=1)
        ax.set_xlabel("Budget per task (work units)")
        ax.set_xlim(0, 610)
    ax = axs[0]
    for col, c, lw in [("strong", C_S, 1.1), ("fixed", C_F, 1.1), ("growing", C_G, 1.6)]:
        ax.plot(d.B, d[col], color=c, lw=lw)
    ax.set_ylabel("Reuse tasks solved (of 8)")
    ax.set_title("Strong solver takes over at B = 196")
    ax.text(590, 7.4, "strong solver", color=C_S, ha="right", va="top", fontsize=8)
    ax.text(560, 6.1, "growing library", color=C_G, ha="right", va="bottom", fontsize=8)
    ax.text(560, 3.3, "fixed library", color=C_Ft, ha="right", va="top", fontsize=8)
    ax.set_ylim(-0.3, 8.6)
    ax = axs[1]
    for t, lab, c, ls, lw in [(sel(reuse), "composed, h = 0.1", C_G, "-", 1.6),
                              (sel(reuse, h=2.0), "composed, h = 2", "#8C6D5A", "--", 1.1),
                              (sel(reuse, w="unrelated"), "unrelated world", C_F, "-", 1.1),
                              (sel(fresh), "fresh tasks", C_S, ":", 1.1)]:
        ax.plot(t.B, t.growing_only_via_new_entry, color=c, ls=ls, lw=lw, label=lab)
    ax.set_ylabel("Tasks per seed solved\nonly by growing library")
    ax.set_title("Advantage peaks below one task")
    ax.legend(loc="upper right", handlelength=1.8)
    ax.set_ylim(-0.03, 1.0)
    ax = axs[2]
    for arm, col, lw in [("strong", C_S, 1.1), ("fixed", C_F, 1.1), ("growing", C_G, 1.6)]:
        t = cc[cc.arm == arm].sort_values("B")
        ax.plot(t.B, t.code_bits, color=col, lw=lw)
    ax.set_ylabel("Two-part code per reuse task (bits)")
    ax.set_title("Structure appears at a budget")
    ax.text(590, 18, "strong solver", color=C_S, ha="right", va="bottom", fontsize=8)
    ax.text(420, 49, "fixed", color=C_Ft, ha="left", va="bottom", fontsize=8)
    ax.text(330, 37, "growing", color=C_G, ha="left", va="top", fontsize=8)
    ax.set_ylim(10, 67)
    ax = axs[3]
    ax.plot(d.B, d.seeds_margin2_vs_fixed, color=C_F, lw=1.1)
    ax.plot(d.B, d.seeds_margin2_vs_both, color=C_G, lw=1.6)
    ax.axhline(36, color=C_S, ls=":", lw=1)
    ax.text(605, 37, "required: 36 of 48 seeds", color=C_S, ha="right", va="bottom", fontsize=7)
    ax.text(330, 19, "beats fixed library", color=C_Ft, ha="left", va="bottom", fontsize=8)
    ax.text(20, 14, "beats both", color=C_G, ha="left", va="bottom", fontsize=8)
    ax.set_ylabel("Seeds with growing ahead\nby 2+ tasks (of 48)")
    ax.set_title("No budget passes the criterion")
    ax.set_ylim(-1, 44)
    for ax, letter in zip(axs, "abcd"):
        ax.text(-0.18, 1.02, letter, transform=ax.transAxes, fontweight="bold", fontsize=10)
    fig.tight_layout(h_pad=1.4, w_pad=1.5)
    fig.savefig(HERE / "budget_window.png", dpi=400, bbox_inches="tight")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    cum = load(sys.argv[1])
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "sweep.csv.gz"
        sweep(cum, out)
        reuse, fresh, code = tables(cum, out)
    if "--figure" in sys.argv:
        figure(reuse, fresh, code)


if __name__ == "__main__":
    main()
