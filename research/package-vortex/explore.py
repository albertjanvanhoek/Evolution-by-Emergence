"""Exploratory follow-ups to analyse.py. Written AFTER the pre-registered run; not part of PLAN.md.

Questions:
  E1  Where does the credit go? Share of each year's fractional credit that lands on the initial
      stock (packages already there before 2018) against packages born since.
  E2  Credit available against credit captured: for each main cohort, the reuse births in its
      3-year window, the stock it competes with, and the R_3 it would have had if credit were
      spread evenly over the stock (a no-preference benchmark).
Run:  python3 explore.py --data DIR   (same DIR and EBE_DOWNLOAD_TS as analyse.py)
Writes results/exploratory.json.
"""
from __future__ import annotations

import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyse import HERE, MAIN_COHORTS, YEAR, build, cohort_members, load, year_of


def main():
    data_dir = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ["EBE_DOWNLOAD_TS"])
    info, children = build(load(data_dir), now)

    # E1: credit by parent origin and child birth year
    by_year = defaultdict(lambda: defaultdict(float))
    for p, kids in children.items():
        origin = "initial_stock" if info[p]["stock"] else "born_since_2018"
        for tc, s in kids:
            by_year[year_of(tc)][origin] += s
    e1 = {y: dict(initial_stock=round(v["initial_stock"], 1), born_since_2018=round(v["born_since_2018"], 1),
                  stock_share=round(v["initial_stock"] / (v["initial_stock"] + v["born_since_2018"]), 3))
          for y, v in sorted(by_year.items()) if y >= 2018}

    # E2: no-preference benchmark for each main cohort
    births = sorted((i["t0"], n) for n, i in info.items() if not i["stock"] and i["parents"])
    t_births = np.array([t for t, _ in births])
    e2 = {}
    for c in MAIN_COHORTS:
        m = cohort_members(info, c)
        even = []
        for n in m:
            t0 = info[n]["t0"]
            # each reuse birth in (t0, t0+3y] spreads 1 unit evenly over the non-base packages alive then
            idx = np.nonzero((t_births > t0) & (t_births <= t0 + 3 * YEAR))[0]
            even.append(len(idx))
        # stock alive at a child's birth: packages (non-base) with t0 before it, or initial stock
        alive_t = np.sort([i["t0"] if not i["stock"] else -np.inf for i in info.values() if not i["base"]])
        stock_at = np.searchsorted(alive_t, t_births, side="left")
        bench = []
        for n in m:
            t0 = info[n]["t0"]
            idx = np.nonzero((t_births > t0) & (t_births <= t0 + 3 * YEAR))[0]
            bench.append(float(np.sum(1.0 / stock_at[idx])))
        e2[c] = dict(n=len(m), reuse_births_in_window_mean=round(float(np.mean(even)), 1),
                     R3_if_credit_even=round(float(np.mean(bench)), 3))
    out = dict(note="exploratory, written after the pre-registered run", E1_credit_by_origin=e1, E2_even_benchmark=e2)
    (HERE / "results" / "exploratory.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
