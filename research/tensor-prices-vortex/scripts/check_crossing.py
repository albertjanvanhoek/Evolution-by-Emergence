#!/usr/bin/env python3
"""Finite checks for CROSSING.md (task 8 of the brief: the price of crossing).

A declared accounting model, not a tensor computation. Exact arithmetic with
Fraction. No third-party packages, network access, randomness or optimization.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def ties(site: str, labels: dict[str, set[str]]) -> set[str]:
    """A tie: another site sharing at least one label with `site`."""
    out: set[str] = set()
    for members in labels.values():
        if site in members:
            out |= members
    out.discard(site)
    return out


def cross(site: str, labels: dict[str, set[str]], old: str, new: str) -> dict[str, set[str]]:
    after = {k: set(v) for k, v in labels.items()}
    require(site in after[old] and site not in after[new], "site must hold old, not new")
    after[old].discard(site)
    after[new].add(site)
    return after


def lost_and_gained(site, labels, old, new) -> tuple[int, int]:
    before, after = ties(site, labels), ties(site, cross(site, labels, old, new))
    return len(before - after), len(after - before)


def gain(T, v, w, pi, e, d, R, lost, gained):
    """Net value of crossing over horizon T. Positive: crossing is the cheaper choice."""
    return T * ((1 - e) * pi * w + v * (gained - lost)) - (d + R)


def groups(n_a: int, n_b: int, method_members: set[str] | None = None) -> dict[str, set[str]]:
    a = {f"a{i}" for i in range(n_a)}
    b = {f"b{i}" for i in range(n_b)}
    labels = {"p": a | {"s"}, "not_p": b}
    if method_members is not None:
        labels["method"] = set(method_members)
    return labels


def main() -> None:
    results: dict = {}

    # P1. Without a shared method, crossing loses every tie in A and gains every tie in B.
    for n_a, n_b in [(1, 1), (5, 2), (8, 8), (10, 3)]:
        lost, gained = lost_and_gained("s", groups(n_a, n_b), "p", "not_p")
        require((lost, gained) == (n_a, n_b), f"P1 failed for {(n_a, n_b)}")
    results["P1_no_method_lost_gained_equal_group_sizes"] = True

    # P2. If everyone shares a method label, crossing loses and gains no ties.
    for n_a, n_b in [(1, 1), (5, 2), (10, 3)]:
        everyone = {f"a{i}" for i in range(n_a)} | {f"b{i}" for i in range(n_b)} | {"s"}
        lost, gained = lost_and_gained("s", groups(n_a, n_b, everyone), "p", "not_p")
        require((lost, gained) == (0, 0), "P2 failed")
    results["P2_shared_method_no_ties_lost_or_gained"] = True

    # Partial method: m of A's members share the method with s (and none of B).
    partial = []
    for m in range(0, 11):
        members = {f"a{i}" for i in range(m)} | {"s"}
        lost, gained = lost_and_gained("s", groups(10, 3, members), "p", "not_p")
        require(lost == 10 - m and gained == 3, "partial method count failed")
        partial.append({"method_ties_in_A": m, "lost": lost, "gained": gained})
    results["partial_method_counts"] = partial

    # P3. If v(lost - gained) >= (1-e) w, crossing never pays, at any horizon and any evidence.
    grid = [F(x, 4) for x in range(0, 9)]
    checked = 0
    for v, w, e, d, R in product([F(1), F(1, 2)], [F(1), F(4)], [F(0), F(1, 2), F(9, 10)], [F(0), F(2)], [F(0), F(3)]):
        for lost, gained in [(10, 3), (5, 5), (3, 10), (4, 0)]:
            if v * (lost - gained) >= (1 - e) * w:
                for T in range(0, 60):
                    for pi in grid:
                        if pi > 1:
                            continue
                        require(gain(T, v, w, pi, e, d, R, lost, gained) <= 0,
                                "P3: crossing paid despite the tie condition")
                        checked += 1
    results["P3_denial_at_every_horizon_cases_checked"] = checked

    # Worked example.
    v, w, e, d, R = F(1), F(4), F(1, 2), F(2), F(3)
    example = {}
    for name, labels in [
        ("no shared method", groups(10, 3)),
        ("method shared by 8 of A", groups(10, 3, {f"a{i}" for i in range(8)} | {"s"})),
        ("method shared by everyone", groups(10, 3, {f"a{i}" for i in range(10)} | {f"b{i}" for i in range(3)} | {"s"})),
    ]:
        lost, gained = lost_and_gained("s", labels, "p", "not_p")
        rate = (1 - e) * w + v * (gained - lost)  # per period, with pi = 1
        if rate > 0:
            horizon = (d + R) / rate
            verdict = f"crossing pays for horizons longer than {horizon}"
        else:
            horizon = None
            verdict = "crossing never pays, at any horizon"
        example[name] = {"lost": lost, "gained": gained, "net_per_period": str(rate), "verdict": verdict}
    results["worked_example"] = {"v": "1", "w": "4", "e": "1/2", "d": "2", "R": "3", "cases": example}
    require(example["no shared method"]["verdict"].startswith("crossing never"), "example A")
    require(example["method shared by everyone"]["verdict"].startswith("crossing pays"), "example C")

    # P4. Hysteresis: dependent structure grows with time held, R = r * t0.
    r, T = F(1), 10
    lost, gained = 0, 0  # shared method: isolate the effect of structure
    rate = (1 - e) * w
    tenure_limit = (T * rate - d) / r
    rows = []
    for t0 in range(0, 25, 3):
        value = gain(T, v, w, F(1), e, d, r * t0, lost, gained)
        rows.append({"time_held": t0, "net_value_of_crossing": str(value)})
        require((value > 0) == (t0 < tenure_limit), "P4 tenure threshold failed")
    results["P4_hysteresis"] = {"r": "1", "T": T, "tenure_limit": str(tenure_limit), "rows": rows}

    # P5. Denial that exists only because part of the cost falls on others.
    wedge = []
    for e_val in [F(0), F(1, 4), F(1, 2), F(3, 4)]:
        value = gain(10, F(1), F(4), F(1), e_val, F(2), F(3), 3, 3)
        wedge.append({"share_on_others": str(e_val), "net_value_of_crossing": str(value)})
    require(gain(10, 1, 4, 1, F(0), 2, 3, 3, 3) > 0 and gain(10, 1, 4, 1, F(9, 10), 2, 3, 3, 3) < 0,
            "P5: externalization must be able to flip the choice")
    results["P5_externalization_flip"] = wedge

    out = Path(__file__).resolve().parent.parent / "results" / "crossing_checks.json"
    text = json.dumps(results, indent=2, sort_keys=True) + "\n"
    if out.exists() and out.read_text() != text:
        raise AssertionError("saved results differ from this run; regenerate deliberately")
    if not out.exists():
        out.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
