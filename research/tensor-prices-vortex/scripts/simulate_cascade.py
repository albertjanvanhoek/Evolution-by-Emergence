#!/usr/bin/env python3
"""Can bridges pay for bridges? A chain of fields on the costs of BRIDGE.md.

Deterministic, no third-party packages, no network. Runs in about a second.

World: K fields in a row, each FIELD_W columns by ROWS rows, with gaps between
them. Field k holds its own label. Fields earn nothing: only a site in the gap
between field k and field k+1 that holds both labels earns (v2 per period).
Costs (BRIDGE.md): combining at z costs d(z, holders of L_k) + d(z, holders of
L_k+1); kept combinations count as holders of both. A starting fund pays the
first bridge only. Each period: income minus upkeep gives slack; a share beta
goes into a stored fund; the fund buys best-payback steps and otherwise saves.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROWS = 3
FIELD_W = 4


def dist(u, v):
    return math.hypot(u[0] - v[0], u[1] - v[1])


def d_set(z, holders):
    return min(dist(z, h) for h in holders)


def build(gaps):
    fields, gap_sites, x = [], [], 0
    for k in range(len(gaps) + 1):
        fields.append({(x + i, y) for i in range(FIELD_W) for y in range(ROWS)})
        x += FIELD_W
        if k < len(gaps):
            gap_sites.append([(x + i, y) for i in range(gaps[k]) for y in range(ROWS)])
            x += gaps[k]
    return fields, gap_sites


def run(gaps, v2=1.0, h2=0.02, h_src=0.05, beta=0.5, periods=400, value_cap=None, max_payback=None):
    fields, gap_sites = build(gaps)
    combos = [set() for _ in gaps]
    first_cost = min(d_set(z, fields[0]) + d_set(z, fields[1]) for z in gap_sites[0])
    fund = first_cost  # pays the first bridge only
    leaps, timeline = [], []
    for t in range(periods):
        n = sum(len(c) for c in combos)
        earning = sum(len(c) if value_cap is None else min(len(c), value_cap) for c in combos)
        slack = earning * v2 - n * (h2 + h_src)
        fund += beta * slack
        timeline.append({"t": t, "combinations": n, "slack": round(slack, 9)})
        while True:
            best = None
            for k, sites in enumerate(gap_sites):
                left = fields[k] | combos[k] | (combos[k - 1] if k > 0 else set())
                right = fields[k + 1] | combos[k] | (combos[k + 1] if k + 1 < len(combos) else set())
                for z in sites:
                    if z in combos[k]:
                        continue
                    cost = d_set(z, left) + d_set(z, right)
                    if value_cap is not None and len(combos[k]) >= value_cap:
                        continue  # no further value in this gap
                    if max_payback is not None and cost / v2 > max_payback + 1e-12:
                        continue  # beyond the horizon
                    key = (round(cost / v2, 12), round(cost, 12), z)
                    if best is None or key < best[0]:
                        best = (key, cost, k, z)
            if best is None or best[1] > fund + 1e-12:
                break
            _, cost, k, z = best
            fund -= cost
            if not combos[k]:
                leaps.append({"gap": k, "t": t, "cost": round(cost, 9),
                              "slack_before": timeline[-1]["slack"]})
            combos[k].add(z)
    waits = [b["t"] - a["t"] for a, b in zip(leaps, leaps[1:])]
    return {"gaps": gaps, "leaps": leaps, "waits_between_leaps": waits,
            "bridged": len(leaps), "of": len(gaps),
            "final_combinations": sum(len(c) for c in combos)}


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def main():
    cases = {
        "equal spacing": dict(gaps=[6, 6, 6, 6, 6]),
        "doubling spacing": dict(gaps=[2, 4, 8, 16, 32]),
        "faster than geometric spacing": dict(gaps=[2, 3, 6, 18, 72]),
        "high upkeep": dict(gaps=[6, 6, 6, 6, 6], h_src=1.0),
        "no stored slack (beta 0)": dict(gaps=[6, 6, 6, 6, 6], beta=0.0),
        "equal spacing, value capped at 6 per gap": dict(gaps=[6, 6, 6, 6, 6], value_cap=6),
        "doubling spacing, value capped at 3 per gap": dict(gaps=[2, 4, 8, 16, 32], value_cap=3),
        "doubling spacing, payback horizon 20": dict(gaps=[2, 4, 8, 16, 32], max_payback=20.0),
    }
    results = {name: run(**kw) for name, kw in cases.items()}

    eq = results["equal spacing"]
    require(eq["bridged"] == eq["of"], "equal spacing: every gap should be bridged")
    require(all(x >= y for x, y in zip(eq["waits_between_leaps"], eq["waits_between_leaps"][1:])),
            "equal spacing: waits should not grow")
    require(eq["waits_between_leaps"][-1] < eq["waits_between_leaps"][0], "equal spacing: waits should shrink")
    hu = results["high upkeep"]
    require(hu["bridged"] == 1, "high upkeep: the first bridge cannot pay for a second")
    require(results["no stored slack (beta 0)"]["bridged"] == 1, "no invested slack: one bridge only")
    capped = results["doubling spacing, value capped at 3 per gap"]
    w = capped["waits_between_leaps"]
    require(capped["bridged"] == capped["of"] and all(x < y for x, y in zip(w[1:], w[2:])),
            "fixed value per gap and doubling distances: the cascade continues but slows")
    require(results["doubling spacing, payback horizon 20"]["bridged"] == 4,
            "a horizon of 20 periods stops the cascade before the bridge of cost 33")
    for r in results.values():
        for leap, gap in zip(r["leaps"], [r["gaps"][x["gap"]] for x in r["leaps"]]):
            require(leap["cost"] >= gap + 1 - 1e-9, "each first combination costs at least the distance")

    out = Path(__file__).resolve().parent.parent / "results" / "cascade.json"
    slim = {k: {kk: vv for kk, vv in v.items()} for k, v in results.items()}
    text = json.dumps(slim, indent=2, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        out.write_text(text)
    elif out.exists() and out.read_text() != text:
        raise AssertionError("saved results differ from this run; rerun with --write deliberately")
    for name, r in results.items():
        print(f"{name:32s} bridged {r['bridged']}/{r['of']}  leaps at {[l['t'] for l in r['leaps']]}  "
              f"costs {[l['cost'] for l in r['leaps']]}  waits {r['waits_between_leaps']}")


if __name__ == "__main__":
    main()
