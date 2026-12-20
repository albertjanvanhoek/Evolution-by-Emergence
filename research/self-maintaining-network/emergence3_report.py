"""Tables for RESULTS_AMENDMENT_3.md from emergence3_results.json (numpy only).

Run:  python emergence3_report.py          frozen run: reads emergence3_results.json, writes emergence3_summary.csv
      python emergence3_report.py --keep   variant 3b: reads emergence3b_results.json, writes emergence3b_summary.csv
Every comparison between reality and a counterfactual is paired: same seed, same world history.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

import sys

import numpy as np

HERE = Path(__file__).resolve().parent
TAG = "3b" if "--keep" in sys.argv else "3"


def ser(r, key, agg=sum):
    return np.array([agg(s[key]) for s in r["series"]], dtype=float), np.array([s["t"] for s in r["series"]])


def window(r, key, a=200, b=400):
    v, t = ser(r, key)
    m = (t >= a) & (t < b)
    return float(v[m].mean())


def seasons_stats(r):
    """Per lean season: lowest conductance in it over the level just before; time to regain 90%."""
    cond, t = ser(r, "conductance")
    out = []
    for a, b in r["seasons"]:
        i0 = int(np.floor(a)) - 1
        if i0 < 0 or b >= t[-1]:
            continue
        pre = cond[i0]
        if pre <= 1.0:
            continue
        inside = (t >= a) & (t < b)
        low = cond[inside].min() if inside.any() else np.nan
        after = np.where((t >= b) & (cond >= 0.9 * pre))[0]
        rec = float(t[after[0]] - b) if len(after) else np.nan
        out.append(dict(start=a, pre=pre, ratio=low / pre, recovery=rec))
    return out


def paired(rows, metric, arm_a, arm_b, key=("world",)):
    """Median of (a - b) over seeds, and in how many seeds a > b, a < b."""
    idx = {}
    for x in rows:
        idx[(x["arm"], x["seed"]) + tuple(x[k] for k in key)] = x[metric]
    diffs = []
    for (arm, seed, *rest), v in idx.items():
        if arm != arm_a:
            continue
        w = idx.get((arm_b, seed, *rest))
        if w is None or v is None or w is None or np.isnan(v) or np.isnan(w):
            continue
        diffs.append(v - w)
    d = np.array(diffs)
    if len(d) == 0:
        return "no pairs"
    return f"median {np.median(d):+.2f}; {arm_a} ahead in {int((d > 1e-9).sum())}, behind in {int((d < -1e-9).sum())}, equal in {int((np.abs(d) <= 1e-9).sum())} of {len(d)} seeds"


def main():
    res = json.loads((HERE / f"emergence{TAG}_results.json").read_text())
    runs = res["runs"]
    print("Checks:", "; ".join(res["checks"]))

    # the world histories really are shared within a seed
    fp = {}
    for r in runs:
        fp.setdefault((r["test"], r["world"], r["seed"]), set()).add((r["world_fingerprint"], r["arrivals"]))
    print("World histories identical across arms within every test, world and seed:", all(len(v) == 1 for v in fp.values()))

    rows = []
    for r in runs:
        cond, t = ser(r, "conductance")
        st = seasons_stats(r) if r["test"] == "one" else []
        fb = np.array(r["final_B"])
        tot = fb.sum()
        rows.append(dict(
            test=r["test"], world=r["world"], arm=r["arm"], seed=r["seed"], seat=r["seat"],
            n_alive=int(sum(r["alive"])), served=window(r, "served"), savings=window(r, "B"),
            cond_209=cond[209] if len(cond) > 240 else np.nan, cond_240=cond[240] if len(cond) > 240 else np.nan,
            cond_end=cond[-1], season_low_ratio=float(np.mean([s["ratio"] for s in st])) if st else np.nan,
            season_recovery=float(np.nanmean([s["recovery"] for s in st])) if st and not all(np.isnan([s["recovery"] for s in st])) else np.nan,
            n_seasons_measured=len(st),
            top_share=float(fb.max() / tot) if tot > 1.0 else np.nan,
            seat_savings=float(fb[r["seat"]]) if len(fb) > 1 else np.nan,
            seat_over_others=float(fb[r["seat"]] / max(1e-9, np.delete(fb, r["seat"]).mean())) if len(fb) > 1 and np.delete(fb, r["seat"]).mean() > 1.0 else np.nan,
            unpaid=r["unpaid_total"],
        ))
    with open(HERE / f"emergence{TAG}_summary.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for x in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in x.items()})

    def show(test, world, arms, cols):
        print(f"\n{test}, {world}")
        print("  arm".ljust(20) + "".join(c.rjust(18) for c in cols))
        for a in arms:
            g = [x for x in rows if x["test"] == test and x["world"] == world and x["arm"] == a]
            vals = []
            for c in cols:
                v = np.array([x[c] for x in g], dtype=float)
                vals.append(f"{np.nanmedian(v):18.2f}" if c not in ("n_alive",) else f"{v.sum():12.0f} of {len(v) * (4 if test == 'four' else 1):3d}")
            print(("  " + a).ljust(20) + "".join(vals))

    one_cols = ["n_alive", "served", "savings", "season_low_ratio", "season_recovery"]
    for world in ("pi=3.0", "pi=4.0"):
        show("one", world, ["reality", "no_memory"], one_cols)
        for m in ("n_alive", "season_low_ratio", "season_recovery", "served", "savings"):
            print(f"    paired {m}: {paired([x for x in rows if x['test'] == 'one' and x['world'] == world], m, 'reality', 'no_memory')}")
        # season retention only where both arms were alive going into the same seasons
        both = {}
        for x in rows:
            if x["test"] == "one" and x["world"] == world:
                both.setdefault(x["seed"], {})[x["arm"]] = x
        d = [v["reality"]["season_low_ratio"] - v["no_memory"]["season_low_ratio"] for v in both.values()
             if len(v) == 2 and not np.isnan(v["reality"]["season_low_ratio"]) and not np.isnan(v["no_memory"]["season_low_ratio"])]
        print(f"    seeds with seasons measured in both arms: {len(d)}")

    show("durability", "pi=3.0", ["reality", "no_memory"], ["n_alive", "cond_209", "cond_240", "cond_end"])
    dur = [x for x in rows if x["test"] == "durability"]
    for m in ("cond_240", "cond_end"):
        print(f"    paired {m}: {paired(dur, m, 'reality', 'no_memory')}")
    print(f"    seeds with structure at 209 (>1) in both arms: "
          f"{sum(1 for s in range(20) if all(x['cond_209'] > 1 for x in dur if x['seed'] == s))}")

    arms4 = ["reality", "no_memory", "no_policing", "no_free_rider", "no_collaboration"]
    show("four", "pi=3.0", arms4, ["n_alive", "served", "savings", "top_share", "seat_over_others", "unpaid"])
    four = [x for x in rows if x["test"] == "four"]
    for cf in arms4[1:]:
        for m in ("served", "savings", "n_alive"):
            print(f"    reality vs {cf}, {m}: {paired(four, m, 'reality', cf)}")
    ts = [x["top_share"] for x in four if not np.isnan(x["top_share"])]
    print(f"\n  concentration: runs with savings left {len(ts)}; richest holds more than half in {sum(1 for v in ts if v > 0.5)}")
    for a in arms4:
        v = [x["top_share"] for x in four if x["arm"] == a and not np.isnan(x["top_share"])]
        print(f"    {a}: richest share > 0.5 in {sum(1 for x in v if x > 0.5)} of {len(v)}")
    print("\n  free rider's gain: its savings at 400 minus the same seat's savings without a free rider (same seed)")
    for a in ("reality", "no_policing"):
        print(f"    {a}: {paired(four, 'seat_savings', a, 'no_free_rider')}")
    print(f"    reality vs no_policing, seat savings: {paired(four, 'seat_savings', 'reality', 'no_policing')}")


if __name__ == "__main__":
    main()
