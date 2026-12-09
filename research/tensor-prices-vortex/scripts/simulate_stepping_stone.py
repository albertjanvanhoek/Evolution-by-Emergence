#!/usr/bin/env python3
"""Does a stepping stone change the leap? Costs from BRIDGE.md, generalized.

Deterministic, no third-party packages, no network.

World: fields in a row (3 rows high, FIELD_W columns), each holding its own
label. A "product" is a pair of labels combined at a site in a given region,
worth a value per period. Combining labels i and j at z costs
d(z, holders of i) + d(z, holders of j) (BRIDGE.md theorem); every combined
site counts as a holder of both its labels. Fields share a fixed total income
per period (so adding a field does not add income). Loop: income minus upkeep
gives slack, a share beta goes into the fund (stored, or expiring each period),
the fund buys best-payback products and otherwise saves.

Direct world: fields A and B, gap 13 (distance 14); product A+B in the gap.
Stepping-stone world: A, C, B with the same 13 columns between A and B
(gap 4, C of width 4, gap 5); products A+C and C+B in the gaps, and A+B on C.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

ROWS, FIELD_W = 3, 4


def dist(u, v):
    return math.hypot(u[0] - v[0], u[1] - v[1])


def d_set(z, holders):
    return min(dist(z, h) for h in holders)


def cols(x0, w):
    return [(x0 + i, y) for i in range(w) for y in range(ROWS)]


def world(kind):
    a = set(cols(0, FIELD_W))
    if kind == "direct":
        gap = cols(4, 13)
        b = set(cols(17, FIELD_W))
        fields = {"A": a, "B": b}
        products = [("A", "B", gap)]
    else:
        g1 = cols(4, 4)
        c = set(cols(8, FIELD_W))
        g2 = cols(12, 5)
        b = set(cols(17, FIELD_W))
        fields = {"A": a, "C": c, "B": b}
        products = [("A", "C", g1), ("C", "B", g2), ("A", "B", sorted(c))]
    return fields, products


def run(kind, beta=0.5, storage=True, max_payback=None, field_income=4.32,
        v=1.0, upkeep=0.07, periods=300):
    fields, products = world(kind)
    done = [set() for _ in products]
    fund, events, earned = 0.0, [], []
    for t in range(periods):
        n = sum(len(d) for d in done)
        earned.append(n * v)
        slack = field_income + n * (v - upkeep)
        if not storage:
            fund = 0.0
        fund += beta * slack
        while True:
            holders = {k: set(s) for k, s in fields.items()}
            for (i, j, _), d in zip(products, done):
                holders[i] |= d
                holders[j] |= d
            best = None
            for p, (i, j, region) in enumerate(products):
                for z in region:
                    if z in done[p]:
                        continue
                    cost = d_set(z, holders[i]) + d_set(z, holders[j])
                    if max_payback is not None and cost / v > max_payback + 1e-12:
                        continue
                    key = (round(cost / v, 12), round(cost, 12), p, z)
                    if best is None or key < best[0]:
                        best = (key, cost, p, z)
            if best is None or best[1] > fund + 1e-12:
                break
            _, cost, p, z = best
            fund -= cost
            first = not done[p]
            done[p].add(z)
            events.append({"t": t, "product": "+".join(products[p][:2]), "cost": round(cost, 9), "first": first})
    firsts = [e for e in events if e["first"]]
    ab = next((e for e in events if e["product"] == "A+B"), None)
    spent_before_ab = round(sum(e["cost"] for e in events if ab and (e["t"], events.index(e)) <= (ab["t"], events.index(ab))), 9) if ab else None
    return {
        "first_leaps": [{"product": e["product"], "t": e["t"], "cost": e["cost"]} for e in firsts],
        "largest_single_step": max((e["cost"] for e in events), default=None),
        "first_A_plus_B_at": ab["t"] if ab else None,
        "first_A_plus_B_cost": ab["cost"] if ab else None,
        "total_spent_up_to_first_A_plus_B": spent_before_ab,
        "products_made": len(events),
        "value_from_combinations_by_period_20": round(sum(earned[:20]), 9),
        "value_from_combinations_by_period_40": round(sum(earned[:40]), 9),
    }


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def main():
    settings = {
        "stored slack": dict(),
        "no storage, beta 1, field income 6.5": dict(storage=False, beta=1.0, field_income=6.5),
        "stored slack, horizon 10": dict(max_payback=10.0),
    }
    results = {}
    for name, kw in settings.items():
        results[name] = {k: run(k, **kw) for k in ["direct", "stepping stone"]}

    s = results["stored slack"]
    require(s["direct"]["first_A_plus_B_cost"] >= 14 - 1e-9, "direct A+B costs at least the distance")
    require(s["stepping stone"]["total_spent_up_to_first_A_plus_B"] >= 14 - 1e-9,
            "by any route, reaching the first A+B costs at least the distance (BRIDGE.md)")
    require(s["stepping stone"]["largest_single_step"] < s["direct"]["largest_single_step"],
            "a stepping stone lowers the largest single leap")
    require(s["stepping stone"]["first_A_plus_B_at"] > s["direct"]["first_A_plus_B_at"],
            "with stored slack and no horizon limit, the direct leap reaches A+B sooner")
    ns = results["no storage, beta 1, field income 6.5"]
    require(ns["direct"]["first_A_plus_B_at"] is None and ns["stepping stone"]["first_A_plus_B_at"] is not None,
            "without storage, only the stepping stone reaches A+B")
    hz = results["stored slack, horizon 10"]
    require(hz["direct"]["first_A_plus_B_at"] is None and hz["stepping stone"]["first_A_plus_B_at"] is not None,
            "with a short horizon, only the stepping stone reaches A+B")

    out = Path(__file__).resolve().parent.parent / "results" / "stepping_stone.json"
    text = json.dumps(results, indent=2, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        out.write_text(text)
    elif out.exists() and out.read_text() != text:
        raise AssertionError("saved results differ from this run; rerun with --write deliberately")
    for name, r in results.items():
        for k, x in r.items():
            print(f"{name:38s} {k:15s} first A+B at {x['first_A_plus_B_at']} (cost {x['first_A_plus_B_cost']}), "
                  f"largest step {x['largest_single_step']}, spent to reach A+B {x['total_spent_up_to_first_A_plus_B']}, "
                  f"leaps {[(l['product'], l['t'], l['cost']) for l in x['first_leaps']]}, "
                  f"value by 20/40: {x['value_from_combinations_by_period_20']}/{x['value_from_combinations_by_period_40']}")


if __name__ == "__main__":
    main()
