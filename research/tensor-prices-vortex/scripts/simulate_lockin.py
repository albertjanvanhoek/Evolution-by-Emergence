#!/usr/bin/env python3
"""Crossing and lock-in in motion: CROSSING.md's accounting inside the bridge loop.

Deterministic, no third-party packages, no network.

World: field A (left) believes p, field B (right) believes not-p; the two
labels exclude each other. From period t_fact on, p is shown false (pi = 1).
Each period every A site still holding p evaluates crossing (CROSSING.md):

  G = T_i * [(1 - e) * pi * w + tie_net] - (d_i + r * t)

  tie_net = (1 - m) * [v_in * (C - (P - 1)) + n_B * v_out]
    P: A sites holding p (including this one); C: A sites that crossed;
    m: share of ties that run through a shared method and survive crossing;
    v_in: value of a tie within A; v_out: value of a tie to a site in B.
  d_i: distance to the nearest holder of not-p (acquiring the label, BRIDGE.md).
  r * t: structure built on p grows with the time it has been held.
  T_i: each site's horizon, spread deterministically from 2 to 24 by position.

Sites with G > 0 cross (all decisions in a period use the same state; crossing
is not undone). Bridging: combinations in the gap between A and B earn v2 per
period; combining at z costs d(z, crossed A sites and combinations) +
d(z, B and combinations), so nothing can be bridged until some A site crosses.
The bridge fund works as in DYNAMICS.md: fixed field income plus combination
income, a share beta stored, best payback first.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROWS, FIELD_W, GAP = 3, 4, 6


def dist(u, v):
    return math.hypot(u[0] - v[0], u[1] - v[1])


def d_set(z, holders):
    return min(dist(z, h) for h in holders)


A = [(x, y) for x in range(FIELD_W) for y in range(ROWS)]
G_SITES = [(x, y) for x in range(FIELD_W, FIELD_W + GAP) for y in range(ROWS)]
B = [(x, y) for x in range(FIELD_W + GAP, 2 * FIELD_W + GAP) for y in range(ROWS)]
# Horizons from 2 to 24: sites nearer B look further ahead (a declared choice).
HORIZON = {s: 2 + round(22 * (s[0] * ROWS + s[1]) / (len(A) - 1)) for s in A}


def run(m=0.5, t_fact=0, r=0.2, e=0.5, w=4.0, v_in=1.0, v_out=0.1,
        v2=1.0, upkeep=0.07, field_income=4.32, beta=0.5, periods=120, social_update=True):
    crossed, combos = {}, set()
    fund = 0.0
    n_b = len(B)
    combo_value = 0.0
    for t in range(periods):
        pi = 1.0 if t >= t_fact else 0.0
        P = len(A) - len(crossed) if social_update else len(A)
        C = len(crossed) if social_update else 0
        not_p = set(B) | ({s for s in crossed} | combos if social_update else set())
        tie_net = (1 - m) * (v_in * (C - (P - 1)) + n_b * v_out)
        newly = []
        for s in A:
            if s in crossed:
                continue
            G = HORIZON[s] * ((1 - e) * pi * w + tie_net) - (d_set(s, not_p) + r * t)
            if G > 1e-12:
                newly.append(s)
        for s in newly:
            crossed[s] = t
        # bridge loop
        slack = field_income + len(combos) * (v2 - upkeep)
        combo_value += len(combos) * v2
        fund += beta * slack
        while crossed:
            src_a = set(crossed) | combos
            src_b = set(B) | combos
            best = None
            for z in G_SITES:
                if z in combos:
                    continue
                cost = d_set(z, src_a) + d_set(z, src_b)
                key = (round(cost / v2, 12), round(cost, 12), z)
                if best is None or key < best[0]:
                    best = (key, cost, z)
            if best is None or best[1] > fund + 1e-12:
                break
            fund -= best[1]
            combos.add(best[2])
    times = sorted(crossed.values())
    return {
        "crossed": len(crossed), "of": len(A),
        "first_cross_at": times[0] if times else None,
        "all_crossed_at": times[-1] if len(times) == len(A) else None,
        "combinations": len(combos), "gap_sites": len(G_SITES),
        "combination_value": round(combo_value, 6),
    }


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def main():
    results = {"by_method_share": [], "by_fact_time": [], "externalized": []}
    for m in [0.0, 0.5, 0.8, 0.95]:
        results["by_method_share"].append({"m": m, **run(m=m)})
    for t_fact in [0, 10, 20, 30, 40, 50, 60, 80]:
        for m in [0.8, 0.95]:
            results["by_fact_time"].append({"t_fact": t_fact, "m": m, **run(m=m, t_fact=t_fact)})
    for e in [0.0, 0.5, 0.9]:
        results["externalized"].append({"e": e, **run(m=0.8, e=e)})
    results["social_feedback"] = []
    for t_fact in [0, 20, 40]:
        for upd in [True, False]:
            results["social_feedback"].append({"t_fact": t_fact, "social_update": upd, **run(m=0.95, t_fact=t_fact, social_update=upd)})

    ms = {r["m"]: r for r in results["by_method_share"]}
    for m in [0.0, 0.5, 0.8]:
        require(ms[m]["crossed"] == 0 and ms[m]["combinations"] == 0, "too little shared method: full lock-in")
    require(ms[0.95]["crossed"] == len(A), "enough shared method: everyone crosses")
    late = [r for r in results["by_fact_time"] if r["m"] == 0.95]
    require(all(x["crossed"] >= y["crossed"] for x, y in zip(late, late[1:])), "later facts leave no fewer holdouts")
    require(all(x["combination_value"] > y["combination_value"] for x, y in zip(late, late[1:])), "later facts cost value")
    ex = {r["e"]: r for r in results["externalized"]}
    require(ex[0.0]["crossed"] == len(A) and ex[0.5]["crossed"] == 0, "externalized loss flips the choice")
    sf = results["social_feedback"]
    for live, frozen in zip(sf[0::2], sf[1::2]):
        require(live["crossed"] > frozen["crossed"], "seeing others cross makes more sites cross")

    out = Path(__file__).resolve().parent.parent / "results" / "lockin.json"
    text = json.dumps(results, indent=2, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        out.write_text(text)
    elif out.exists() and out.read_text() != text:
        raise AssertionError("saved results differ from this run; rerun with --write deliberately")
    for k, rows in results.items():
        for row in rows:
            print(k, row)


if __name__ == "__main__":
    main()
