#!/usr/bin/env python3
"""Finite checks for BRIDGE.md (task 5 of the brief: the bridge and the gap).

Declared model: sites in the plane, free local linear maps, binary wires bought
at their Euclidean length. No third-party packages, network access, randomness
or optimization runs. Tensor coefficients are integers; ranks use Fraction.
Geometry and costs use floats of exact formulas.
"""

from __future__ import annotations

import json
import math
import sys
from itertools import combinations, combinations_with_replacement
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_tensor_prices import (  # noqa: E402
    diagonal,
    diagonal_price,
    flatten,
    local_map,
    rank,
    require,
    tensor_product,
)

Point = tuple[int, int]


def dist(u: Point, v: Point) -> float:
    return math.hypot(u[0] - v[0], u[1] - v[1])


def d_set(z: Point, holders: list[Point]) -> float:
    return min(dist(z, h) for h in holders)


def close(actual: float, expected: float) -> None:
    if not math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12):
        raise AssertionError((actual, expected))


# 1. Exact tensor witness at five parties: a1 a2 (field A), b1 b2 (field B), z.

def tensor_witness() -> dict:
    a1, a2, b1, b2, z = range(5)
    n = 5
    x = tensor_product(diagonal(n, (a1, a2), 2), diagonal(n, (b1, b2), 2))
    y = tensor_product(diagonal(n, (a1, a2, z), 2), diagonal(n, (b1, b2, z), 2))
    holders_a, holders_b = {a1, a2}, {b1, b2}

    demands = {}
    for size in range(0, 4 + 1):
        for others in combinations([a1, a2, b1, b2], size):
            cut = tuple(sorted((z,) + others))
            if len(cut) == n:
                continue
            rx, ry = rank(flatten(x, cut)), rank(flatten(y, cut))
            ratio = ry // rx
            require(ry % rx == 0, "rank ratio must be a power of two here")
            needed = int(math.log2(ratio)) if ratio > 1 else 0
            formula = int(not (set(cut) & holders_a)) + int(not (set(cut) & holders_b))
            require(needed == formula, f"cut {cut}: needed {needed}, formula {formula}")
            demands[str(cut)] = needed

    # Constructive upper bound: one wire z-a1, one wire z-b1, copy maps at a1, b1.
    built = tensor_product(tensor_product(x, diagonal(n, (z, a1), 2)), diagonal(n, (z, b1), 2))
    copy = [[1, 0, 0, 0], [0, 0, 0, 1]]  # label (x) wire -> label, keep i == j
    built = local_map(built, a1, copy)
    built = local_map(built, b1, copy)
    require(built.dims == y.dims and built.entries == y.entries,
            "two wires and two copy maps must produce the target exactly")
    return {"cut_demands_with_z_inside": demands, "constructed_target_exactly": True}


# 2. Combinatorial minimum over wire multisets subject to the cut demands.

def min_cost(sites: list[Point], z: int, ha: set[int], hb: set[int], max_wires: int = 3):
    others = [v for v in range(len(sites)) if v != z]
    cuts = []
    for size in range(0, len(others)):
        for rest in combinations(others, size):
            c = {z, *rest}
            cuts.append((c, int(not (c & ha)) + int(not (c & hb))))
    pairs = list(combinations(range(len(sites)), 2))
    best = math.inf
    best_set = None
    for k in range(1, max_wires + 1):
        for wires in combinations_with_replacement(pairs, k):
            ok = all(sum((u in c) != (v in c) for u, v in wires) >= need for c, need in cuts)
            if ok:
                cost = sum(dist(sites[u], sites[v]) for u, v in wires)
                if cost < best - 1e-12:
                    best, best_set = cost, wires
    return best, best_set


def combinatorial_checks() -> list[dict]:
    cases = [
        ("one holder each, z between", [(0, 0), (4, 0), (2, 0)], 2, {0}, {1}),
        ("one holder each, z off the line", [(0, 0), (4, 0), (2, 3)], 2, {0}, {1}),
        ("relay site available", [(0, 0), (6, 0), (3, 2), (3, 0)], 2, {0}, {1}),
        ("two holders in A", [(0, 0), (0, 2), (5, 1), (2, 1)], 3, {0, 1}, {2}),
        ("holder of both labels nearby", [(0, 0), (8, 0), (4, 0), (5, 0)], 3, {0, 2}, {1, 2}),
    ]
    out = []
    for name, sites, z, ha, hb in cases:
        best, wires = min_cost(sites, z, ha, hb)
        predicted = d_set(sites[z], [sites[h] for h in ha]) + d_set(sites[z], [sites[h] for h in hb])
        close(best, predicted)
        out.append({"case": name, "min_cost": round(best, 12), "predicted": round(predicted, 12),
                    "wires": [list(w) for w in wires]})
    return out


# 3. The leap, the steps after it, and the price as a lower bound.

def leap_and_steps() -> dict:
    field_a = [(0, 0), (0, 2)]
    field_b = [(10, 0), (10, 2)]
    gap = [(x, 1) for x in range(1, 10)]
    distance_between = min(dist(a, b) for a in field_a for b in field_b)

    def combine_cost(z, ha, hb):
        return d_set(z, ha) + d_set(z, hb)

    first = {str(z): combine_cost(z, field_a, field_b) for z in gap}
    cheapest_site = min(gap, key=lambda z: combine_cost(z, field_a, field_b))
    cheapest = combine_cost(cheapest_site, field_a, field_b)
    require(all(c >= distance_between - 1e-12 for c in first.values()),
            "no first combination may cost less than the distance between fields")

    # Small steps instead of one jump: copy label A along the gap, then combine at (9,1).
    route = dist((0, 0), (1, 1)) + sum(dist((x, 1), (x + 1, 1)) for x in range(1, 9))
    route += d_set((9, 1), field_b)
    require(route >= distance_between - 1e-12, "small steps must not avoid the leap")

    # After a retained bridge at c, neighbouring combinations.
    c = cheapest_site
    ha2, hb2 = field_a + [c], field_b + [c]
    after = {}
    for z in [(4, 1), (6, 1), (5, 2), (5, 0)]:
        with_bridge = combine_cost(z, ha2, hb2)
        without = combine_cost(z, field_a, field_b)
        require(with_bridge <= 2 * dist(z, c) + 1e-12, "bound 2|z-c| must hold")
        require(with_bridge < without, "the bridge must lower these steps")
        after[str(z)] = {"with_bridge": round(with_bridge, 12), "without": round(without, 12)}

    # Paid transfer with a declared upkeep h: n combined sites at unit distance from c.
    # Retained: K_c + h + 2 per further site. Not retained: each fetches from the fields.
    per_site_without = combine_cost((6, 1), field_a, field_b)
    threshold = []
    for h in [0, 5, 20]:
        n = 1
        while not (cheapest + h + 2 * (n - 1) < cheapest + per_site_without * (n - 1)):
            n += 1
            require(n < 1000, "threshold must exist when per-site saving is positive")
        threshold.append({"upkeep_h": h, "smallest_n_where_retention_pays": n})

    # Price increments versus actual cost of the first combination (price is a bound).
    prices = []
    for z in [cheapest_site, (2, 1), (8, 1)]:
        inc = (diagonal_price(field_a + [z]) - diagonal_price(field_a)
               + diagonal_price(field_b + [z]) - diagonal_price(field_b))
        actual = combine_cost(z, field_a, field_b)
        require(inc <= actual + 1e-12, "price increment must not exceed the actual cost")
        prices.append({"site": list(z), "price_increment": round(inc, 12),
                       "actual_cost": round(actual, 12), "ratio_actual_to_price": round(actual / inc, 6)})
    single_a, single_b, mid = [(0, 0)], [(10, 0)], (5, 0)
    tight_inc = diagonal_price(single_a + [mid]) + diagonal_price(single_b + [mid])
    close(tight_inc, combine_cost(mid, single_a, single_b))

    return {
        "distance_between_fields": distance_between,
        "first_combination_cost_by_site": {k: round(v, 12) for k, v in first.items()},
        "cheapest_first_combination": {"site": list(cheapest_site), "cost": round(cheapest, 12)},
        "small_step_route_cost": round(route, 12),
        "steps_after_bridge": after,
        "paid_transfer_threshold": threshold,
        "price_as_lower_bound": prices,
        "price_tight_for_single_site_fields": True,
    }


# 4. Leaving a label costs nothing in this model.

def leaving_is_free() -> dict:
    a1, a2, s = range(3)
    member = diagonal(3, (a1, a2, s), 2)
    left = local_map(member, s, [[1, 1]])  # sum over s's value: s drops out
    rest = diagonal(3, (a1, a2), 2)
    require(left.dims == rest.dims and left.entries == rest.entries,
            "after s leaves, the others must still share the label, at no wire cost")
    require(rank(flatten(left, (s,))) == 1, "s must hold nothing correlated after leaving")
    return {"leaving_costs_wires": 0, "others_still_share_label": True}


def main() -> None:
    result = {
        "tensor_witness": tensor_witness(),
        "combinatorial_minimum": combinatorial_checks(),
        "leap_and_steps": leap_and_steps(),
        "leaving_is_free": leaving_is_free(),
    }
    out = Path(__file__).resolve().parent.parent / "results" / "bridge_checks.json"
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if out.exists() and out.read_text() != text:
        raise AssertionError("saved results differ from this run; regenerate deliberately")
    if not out.exists():
        out.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
