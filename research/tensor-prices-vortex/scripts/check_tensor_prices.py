#!/usr/bin/env python3
"""Finite witnesses for NOTE.md, not verification of the upstream theorem.

No third-party packages, network access, randomness or optimization runs.
Geometry uses float evaluations of stated exact formulas. Tensor coefficients
are integers; Gaussian elimination uses Fraction over Q.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product


Point = tuple[int, int]


def hull(points: list[Point]) -> list[Point]:
    """Monotone chain; integer cross products, removing interior collinear points."""
    points = sorted(set(points))
    if len(points) <= 1:
        return points

    def cross(a: Point, b: Point, c: Point) -> int:
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def half(seq: list[Point]) -> list[Point]:
        out: list[Point] = []
        for p in seq:
            while len(out) >= 2 and cross(out[-2], out[-1], p) <= 0:
                out.pop()
            out.append(p)
        return out

    return half(points)[:-1] + half(points[::-1])[:-1]


def width(points: list[Point]) -> float:
    """Half hull perimeter, counting a segment twice; empty set defined as zero."""
    boundary = hull(points)
    if len(boundary) <= 1:
        return 0.0
    return math.fsum(
        math.dist(p, boundary[(i + 1) % len(boundary)])
        for i, p in enumerate(boundary)
    ) / 2


def diagonal_price(points: list[Point], q: int = 2) -> float:
    if not isinstance(q, int) or q < 1:
        raise ValueError("Label size must be a positive integer")
    return width(points) * math.log2(q)


def pairwise_price(points: list[Point], q: int = 2) -> float:
    return math.fsum(diagonal_price([a, b], q) for a, b in combinations(points, 2))


@dataclass
class Tensor:
    dims: tuple[int, ...]
    entries: dict[tuple[int, ...], int]


def diagonal(parties: int, sites: tuple[int, ...], q: int) -> Tensor:
    if not sites or len(set(sites)) != len(sites) or q < 1:
        raise ValueError("A diagonal needs distinct sites and a positive label size")
    if any(s < 0 or s >= parties for s in sites):
        raise ValueError("Site outside party set")
    return Tensor(
        tuple(q if v in sites else 1 for v in range(parties)),
        {tuple(i if v in sites else 0 for v in range(parties)): 1 for i in range(q)},
    )


def tensor_product(t: Tensor, u: Tensor) -> Tensor:
    if len(t.dims) != len(u.dims):
        raise ValueError("Products need the same party set")
    entries: dict[tuple[int, ...], int] = {}
    for i, a in t.entries.items():
        for j, b in u.entries.items():
            key = tuple(x * d + y for x, y, d in zip(i, j, u.dims))
            entries[key] = entries.get(key, 0) + a * b
    return Tensor(tuple(a * b for a, b in zip(t.dims, u.dims)), entries)


def local_map(t: Tensor, site: int, matrix: list[list[int]]) -> Tensor:
    if not matrix or any(len(row) != t.dims[site] for row in matrix):
        raise ValueError("Incorrect local map shape")
    entries: dict[tuple[int, ...], int] = {}
    for index, coefficient in t.entries.items():
        for out, row in enumerate(matrix):
            value = row[index[site]] * coefficient
            if value:
                key = index[:site] + (out,) + index[site + 1:]
                entries[key] = entries.get(key, 0) + value
    dims = list(t.dims)
    dims[site] = len(matrix)
    return Tensor(tuple(dims), {i: c for i, c in entries.items() if c})


def flatten(t: Tensor, cut: tuple[int, ...]) -> list[list[int]]:
    complement = tuple(v for v in range(len(t.dims)) if v not in cut)
    if not cut or not complement or len(set(cut)) != len(cut):
        raise ValueError("A flattening needs a proper nonempty cut")

    def offset(index: tuple[int, ...], sites: tuple[int, ...]) -> int:
        out = 0
        for v in sites:
            out = out * t.dims[v] + index[v]
        return out

    matrix = [[0] * math.prod(t.dims[v] for v in complement)
              for _ in range(math.prod(t.dims[v] for v in cut))]
    for index, c in t.entries.items():
        matrix[offset(index, cut)][offset(index, complement)] = c
    return matrix


def rank(matrix: list[list[int]]) -> int:
    """Exact Gaussian elimination over Q."""
    a = [[Fraction(x) for x in row] for row in matrix]
    r = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        value = a[r][col]
        a[r] = [x / value for x in a[r]]
        for i in range(r + 1, len(a)):
            value = a[i][col]
            if value:
                a[i] = [x - value * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def close(actual: float, expected: float) -> None:
    if not math.isclose(actual, expected, rel_tol=1e-12, abs_tol=1e-12):
        raise AssertionError((actual, expected))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    triangle = [(0, 0), (4, 0), (0, 3)]
    square = [(0, 0), (2, 0), (2, 2), (0, 2)]
    a, b, z = (0, 0), (2, 0), (1, 0)
    price_cases = {
        "triangle_wire_AB": (diagonal_price(triangle[:2]), 4),
        "triangle_all_pairs": (pairwise_price(triangle), 12),
        "triangle_shared": (diagonal_price(triangle), 6),
        "triangle_mixture": (diagonal_price(triangle) + diagonal_price(triangle[:2]), 10),
        "triangle_interior_copy": (diagonal_price(triangle + [(1, 1)]), 6),
        "triangle_exterior_copy": (diagonal_price(triangle + [(4, 3)]), 7),
        "triangle_four_valued": (diagonal_price(triangle, 4), 12),
        "square_all_pairs": (pairwise_price(square), 8 + 4 * math.sqrt(2)),
        "square_shared": (diagonal_price(square), 4),
        "square_mixture": (diagonal_price(square) + 4 * math.sqrt(2), 4 + 4 * math.sqrt(2)),
        "square_interior_copy": (diagonal_price(square + [(1, 1)]), 4),
        "line_shared": (diagonal_price([a, b, z]), 2),
        "line_all_pairs": (pairwise_price([a, b, z]), 4),
    }
    for actual, expected in price_cases.values():
        close(actual, expected)

    # Degenerate cases and invariance controls for the geometry implementation.
    controls = 0
    for points in [[], [a], [a, a], [a, b], [a, z, b], triangle, square]:
        close(width(points), width(list(reversed(points))))
        close(width(points), width(points + points))
        close(width([(x + 7, y - 11) for x, y in points]), width(points))
        close(width([(-y, x) for x, y in points]), width(points))
        close(width([(3 * x, 3 * y) for x, y in points]), 3 * width(points))
        close(diagonal_price(points, 1), 0)
        close(diagonal_price(points, 4), 2 * diagonal_price(points))
        controls += 7
    close(width([a]), 0)
    close(width([a, b]), 2)
    close(width([a, z, b]), 2)
    require(rank([[1, 2], [2, 4]]) == 1, "Rank control failed")
    require(rank([[1, 0], [0, 1]]) == 2, "Rank identity control failed")

    # The source has a fixed local vector at z; the target correlates z with ab.
    witnesses = []
    for q in (2, 3, 4):
        source = diagonal(3, (0, 1), q)
        padded = local_map(source, 2, [[1]] + [[0] for _ in range(q - 1)])
        target = diagonal(3, (0, 1, 2), q)
        source_ranks = [rank(flatten(padded, (v,))) for v in range(3)]
        target_ranks = [rank(flatten(target, (v,))) for v in range(3)]
        require(source_ranks == [q, q, 1], "Unexpected source cut ranks")
        require(target_ranks == [q, q, q], "Unexpected target cut ranks")
        close(diagonal_price([a, b], q), diagonal_price([a, b, z], q))

        # Paid route: supply an a-z wire and enforce agreement at a.
        supplied = tensor_product(source, diagonal(3, (0, 2), q))
        equality = [[int(i == j == out) for i in range(q) for j in range(q)]
                    for out in range(q)]
        produced = local_map(supplied, 0, equality)
        require(produced == target, "Paid construction did not produce the target")

        # Discarding the new label is genuinely free (the reverse direction).
        discarded = local_map(target, 2, [[1] * q])
        require(discarded == source, "Discard map did not recover the source")

        # Check powers and a nontrivial returned-catalyst cut multiplicatively.
        x2, y2 = tensor_product(source, source), tensor_product(target, target)
        power_ranks = [rank(flatten(t, (2,))) for t in (x2, y2)]
        require(power_ranks == [1, q * q], "Power rank obstruction disappeared")
        catalyst = diagonal(3, (1, 2), 2)
        catalyst_ranks = [rank(flatten(tensor_product(t, catalyst), (2,)))
                          for t in (source, target)]
        require(catalyst_ranks == [2, 2 * q], "Catalyst rank obstruction disappeared")
        witnesses.append({
            "q": q,
            "price_before": diagonal_price([a, b], q),
            "price_after": diagonal_price([a, b, z], q),
            "source_cut_ranks_a_b_z": source_ranks,
            "target_cut_ranks_a_b_z": target_ranks,
            "two_copy_z_ranks": power_ranks,
            "with_returned_catalyst_z_ranks": catalyst_ranks,
            "paid_construction_equals_target": True,
        })

    # Contraction along a path preserves price for this particular output wire.
    path = tensor_product(diagonal(3, (0, 1), 2), diagonal(3, (1, 2), 2))
    contracted = local_map(path, 1, [[1, 0, 0, 1]])
    require(contracted == diagonal(3, (0, 2), 2), "Path contraction failed")

    # Procurement on exactly {a,b,z}, binary wires only. A z-cut crossing
    # resource is necessary. Enumeration checks this bound on small catalogues;
    # the proof in NOTE.md covers arbitrarily many purchased wires.
    edge_sites = ((0, 1), (0, 2), (1, 2))
    edge_costs = (2, 1, 1)
    edge_cut_ranks = [rank(flatten(diagonal(3, e, 2), (2,))) for e in edge_sites]
    require(edge_cut_ranks == [1, 2, 2], "Catalogue cut ranks are wrong")
    feasible_costs = []
    for counts in product(range(4), repeat=3):
        cut_rank = math.prod(r ** n for r, n in zip(edge_cut_ranks, counts))
        cost = sum(c * n for c, n in zip(edge_costs, counts))
        if cut_rank >= 2:
            feasible_costs.append(cost)
            require(cost >= 1, "A sub-unit resource passed the z-cut bound")
    require(min(feasible_costs) == 1, "Catalogue lower bound is not sharp")

    # Independent indices versus one common index, at the same three parties.
    triangle_wires = tensor_product(
        tensor_product(diagonal(3, (0, 1), 2), diagonal(3, (0, 2), 2)),
        diagonal(3, (1, 2), 2),
    )
    independent_ranks = [rank(flatten(triangle_wires, (v,))) for v in range(3)]
    require(independent_ranks == [4, 4, 4], "Independent-wire ranks wrong")
    shared = diagonal(3, (0, 1, 2), 2)
    require([rank(flatten(shared, (v,))) for v in range(3)] == [2, 2, 2],
            "Shared-label ranks wrong")

    # Pure ledger sensitivity, not a proof of equivalent workloads.
    n, c, h, r_score, r_operation = 2, 2, 1, 0, 1
    inline = n * c
    score_retained = c + h + n * r_score
    operational_retained = c + h + n * r_operation
    require(score_retained < inline < operational_retained, "Threshold did not reverse")
    identity_cases = 0
    for n, c, h in product(range(1, 5), range(1, 5), range(4)):
        for refs in product(range(3), repeat=n):
            require((n * c > c + h + sum(refs)) == ((n - 1) * c > h + sum(refs)),
                    "Heterogeneous reference-cost identity failed")
            identity_cases += 1

    print(json.dumps({
        "status": "passed",
        "scope": "finite witnesses; Euclidean formulas conditional on the preprint",
        "randomness": "none",
        "rank_arithmetic": "exact rational Gaussian elimination",
        "geometry_arithmetic": "integer hull predicates; floating-point lengths and logarithms",
        "price_examples": {name: actual for name, (actual, _) in price_cases.items()},
        "geometry_invariance_controls": controls,
        "copy_witnesses": witnesses,
        "binary_procurement": {
            "catalogues_enumerated": 64,
            "least_cost_passing_z_cut": min(feasible_costs),
            "attained_cost": 1,
            "euclidean_price_increment": 0,
        },
        "triangle_independent_wire_cut_ranks": independent_ranks,
        "threshold_sensitivity": {
            "inline_cost": inline,
            "retained_score_cost": score_retained,
            "retained_operational_cost": operational_retained,
            "equivalent_workload_claimed": False,
        },
        "heterogeneous_threshold_identity_cases": identity_cases,
        "negative_gate": "task 3: zero score increment is not a free restriction",
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
