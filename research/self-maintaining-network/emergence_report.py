"""Tables for RESULTS_AMENDMENT_2.md from emergence_results.json (numpy only).

Run:  python emergence_report.py      writes emergence_summary.csv and prints the tables.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def ranks(x):
    x = np.asarray(x, dtype=float)
    order = x.argsort(kind="mergesort")
    r = np.empty(len(x))
    r[order] = np.arange(len(x))
    for v in np.unique(x):  # average ties
        m = x == v
        r[m] = r[m].mean()
    return r


def spearman(a, b):
    ra, rb = ranks(a), ranks(b)
    if ra.std() == 0 or rb.std() == 0:
        return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


def series(r, key, agent=None):
    v = np.array([(s[key][agent] if agent is not None else sum(s[key])) for s in r["series"]], dtype=float)
    t = np.array([s["t"] for s in r["series"]])
    return v, t


def window(r, key, a=200, b=400):
    v, t = series(r, key)
    m = (t >= a) & (t < b)
    return float(v[m].mean())


def main():
    res = json.loads((HERE / "emergence_results.json").read_text())
    runs = res["runs"]
    rows = []
    for r in runs:
        b = {k: np.array(v) for k, v in r["books"].items()}
        rev = b["revenue"].sum()
        reach, t = series(r, "reach")
        B, _ = series(r, "B")
        cond, _ = series(r, "conductance")
        full = t[np.argmax(reach >= 144)] if (reach >= 144).any() else np.nan
        rows.append(dict(
            test=r["test"], arm=r["arm"], seed=r["seed"], n_networks=len(r["alive"]), alive_end=sum(r["alive"]),
            revenue=rev, surplus_share=((b["revenue"] + b["t_in"] - b["t_out"] - b["diss"] - b["upkeep"]).sum() / rev) if rev > 0 else np.nan,
            explore=b["explore"].sum(), return_on_exploration=((b["revenue"] - b["diss"]).sum() / b["explore"].sum()) if b["explore"].sum() > 0 else np.nan,
            peak_reach=reach.max(), t_full_grid=full, reach_end=reach[-1], served_end=series(r, "served")[0][-1],
            served_200_400=window(r, "served"), B_200_400=window(r, "B"), B_end=B[-1],
            cond_209=cond[209], cond_240=cond[240], cond_end=cond[-1],
            B_net1_end=r["final_B"][0], B_others_end=float(np.mean(r["final_B"][1:])) if len(r["final_B"]) > 1 else np.nan,
            unpaid=r["unpaid_total"],
        ))
    keys = list(rows[0])
    with open(HERE / "emergence_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        for row in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()})

    def table(test, cols):
        sel = [x for x in rows if x["test"] == test]
        arms = list(dict.fromkeys(x["arm"] for x in sel))
        print(f"\n{test}")
        print("  arm".ljust(18) + "".join(c.rjust(16) for c in cols))
        for a in arms:
            g = [x for x in sel if x["arm"] == a]
            print(("  " + a).ljust(18) + "".join(f"{np.nanmean([x[c] for x in g]):16.2f}" for c in cols))

    table("A1", ["alive_end", "surplus_share", "B_200_400"])
    table("A2", ["alive_end", "cond_209", "cond_240", "cond_end"])
    table("A3", ["alive_end", "reach_end", "served_200_400", "return_on_exploration"])
    table("B", ["alive_end", "peak_reach", "t_full_grid", "served_200_400", "B_end"])
    table("C", ["alive_end", "served_200_400", "B_200_400", "B_net1_end", "B_others_end", "unpaid"])

    print("\nB, vortex test: balance now against growth in reach over the next 20 time units,")
    print("  over time points where the network is alive at both ends and the grid is not yet full")
    for pi in ("pi=2.2", "pi=3.0", "pi=4.0"):
        pooled_B, pooled_g, within = [], [], []
        for r in [r for r in runs if r["test"] == "B" and r["arm"] == pi]:
            reach, _ = series(r, "reach")
            B, _ = series(r, "B")
            al = np.array([s["alive"][0] for s in r["series"]])
            idx = [i for i in range(len(reach) - 20) if al[i] and al[i + 20] and reach[i] < 144]
            if not idx:
                continue
            bb, gg = B[idx], reach[[i + 20 for i in idx]] - reach[idx]
            pooled_B += bb.tolist()
            pooled_g += gg.tolist()
            if len(idx) > 5 and gg.std() > 0:
                within.append(round(spearman(bb, gg), 2))
        print(f"  {pi}: n = {len(pooled_B)}, pooled rho = {spearman(pooled_B, pooled_g):.2f}, within single runs: {within}")


if __name__ == "__main__":
    main()
