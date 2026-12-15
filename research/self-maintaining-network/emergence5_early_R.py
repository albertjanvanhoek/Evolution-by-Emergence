"""Exploratory, written after the Amendment 5 growth run (not a frozen test).

G4 used R_hat averaged over the whole run. In a finite world every burst ends with R below 1,
so the run average says little about whether growth took off. This script estimates R early on,
from the saved series (every 5 time units): R_early = v * opened / (met + faded), at the first
sample where at least 20 needs are resolved. It also splits the run average into its parts:
theta (needs met / resolved) and the share of met needs that landed on a new site.

Run:  python3 emergence5_early_R.py   -> prints; writes emergence5_early_R.txt
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def main():
    res = json.loads((HERE / "emergence5_results.json").read_text())
    out = []
    rows = []
    for r in res["runs"]:
        if r["test"] != "G" or not r["functioning"][0] or r["v"] == 0.0:
            continue
        early = None
        for s in r["series"]:
            n = s["needs"]
            resolved = n["met"] + n["faded"]
            if resolved >= 20:
                early = (s["t"], r["v"] * n["opened"] / resolved, n["kept_sites"])
                break
        ns = r["need_stats"]
        met = ns["met"]
        rows.append(dict(v=r["v"], life=r["life"], seed=r["seed"], goes_on=r["goes_on"], early=early,
                         theta=r["theta"], new_share=ns["opened"] / met if met else None, kept=ns["kept_sites"]))
    out.append("Early R (first sample with >= 20 resolved needs), functioning runs with v > 0, all L:")
    for v in sorted({x["v"] for x in rows}):
        g = [x for x in rows if x["v"] == v and x["early"] is not None]
        e = [x["early"][1] for x in g]
        out.append(f"  v = {v}: median R_early {np.median(e):.2f} (range {min(e):.2f}-{max(e):.2f}) at time "
                   f"{np.median([x['early'][0] for x in g]):.0f}, kept sites then {np.median([x['early'][2] for x in g]):.0f}; "
                   f"theta {np.median([x['theta'] for x in g]):.3f}; met needs landing on a new site {np.median([x['new_share'] for x in g]):.2f}")
    g = [x for x in rows if x["early"] is not None]
    agree = [(x["early"][1] > 1) == x["goes_on"] for x in g]
    tab = {(a, b): sum(1 for x in g if (x["early"][1] > 1) == a and x["goes_on"] == b) for a in (True, False) for b in (True, False)}
    out.append(f"Agreement of 'R_early > 1' with 'goes on': {np.mean(agree):.3f} over {len(g)} runs "
               f"(R_early > 1 and goes on {tab[(True, True)]}; > 1 and stops {tab[(True, False)]}; "
               f"<= 1 and goes on {tab[(False, True)]}; <= 1 and stops {tab[(False, False)]})")
    out.append(f"Runs without 20 resolved needs (excluded): {sum(1 for x in rows if x['early'] is None)}")
    text = "\n".join(out)
    (HERE / "emergence5_early_R.txt").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
