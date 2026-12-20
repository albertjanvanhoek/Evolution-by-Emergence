#!/usr/bin/env python3
"""The best strategy in a compact vortex, found exactly by working backwards.

Deterministic dynamic programming, standard library only, no network.

State each period: fund F, number of combinations n in the gap (0..G), whether
the combinations are kept as sources, whether the node has crossed to the
correct belief. One action per period, each a plain verb:

  save     do nothing
  cross    give up the old belief: pay K once, then lose tie value tau per period
  bridge   first combination of the two fields: pay D (BRIDGE.md: at least the
           distance between them, by any route); needs crossed
  extend   one more combination next to the existing ones: pay 2 if they are
           kept as sources (BRIDGE.md: at most twice the distance), else D
  release  stop keeping the combinations as sources (no more source upkeep)

Each period: slack = I0 + v*n - h*n*[kept] - tau*[crossed] - (1-e)*w*[not crossed].
The fund gains the slack and loses what an action costs; it cannot go below 0.
Private goal: total slack minus spending over the horizon T.
Collective goal: the same, minus the share e*w of being wrong that falls on others.
"""

from __future__ import annotations

import json
import sys
from functools import lru_cache
from pathlib import Path

ACTIONS = ["save", "cross", "bridge", "extend", "release"]


def make(T=40, D=8, G=6, I0=2.0, v=3.0, h=0.5, K=6.0, tau=0.0, w=4.0, e=0.5,
         start_crossed=True, goal="private"):
    def slack(n, kept, crossed):
        s = I0 + v * n - (h * n if kept else 0.0) - (tau if crossed else 0.0)
        if not crossed:
            s -= (1 - e) * w
        return s

    def others_loss(crossed):
        return 0.0 if crossed else e * w

    def options(F, n, kept, crossed):
        out = [("save", 0.0, (n, kept, crossed))]
        if not crossed and F >= K:
            out.append(("cross", K, (n, kept, True)))
        if crossed and n == 0 and F >= D:
            out.append(("bridge", float(D), (1, True, crossed)))
        if 1 <= n < G:
            c = 2.0 if kept else float(D)
            if F >= c:
                out.append(("extend", c, (n + 1, kept, crossed)))
        if kept and n >= 1:
            out.append(("release", 0.0, (n, False, crossed)))
        return out

    @lru_cache(maxsize=None)
    def V(t, F, n, kept, crossed):
        if t == T:
            return 0.0, None
        best = None
        for name, cost, (n2, k2, c2) in options(F, n, kept, crossed):
            s = slack(n2, k2, c2)
            gain = s - cost - (others_loss(c2) if goal == "collective" else 0.0)
            F2 = max(0.0, round(F - cost + s, 6))
            future, _ = V(t + 1, F2, n2, k2, c2)
            total = gain + future
            if best is None or total > best[0] + 1e-9:
                best = (total, name)
        return best

    def plan():
        F, n, kept, crossed = 0.0, 0, False, start_crossed
        steps = []
        for t in range(T):
            value, act = V(t, F, n, kept, crossed)
            cost = 0.0
            for name, c, nxt in options(F, n, kept, crossed):
                if name == act:
                    cost, (n, kept, crossed) = c, nxt
                    break
            F = max(0.0, round(F - cost + slack(n, kept, crossed), 6))
            steps.append(act)
        return V(0, 0.0, 0, False, start_crossed)[0], steps

    def heuristic():
        """The rules used in DYNAMICS.md, adapted: cross by the static rule of
        CROSSING.md (ignores the growth crossing unlocks); bridge when affordable
        and its payback fits the remaining horizon; extend when affordable; release
        when the gap is full."""
        F, n, kept, crossed = 0.0, 0, False, start_crossed
        total, steps = 0.0, []
        for t in range(T):
            left = T - t
            act, cost = "save", 0.0
            if not crossed:
                static_gain = left * ((1 - e) * w - tau) - K
                if static_gain > 0 and F >= K:
                    act, cost = "cross", K
            elif n == 0 and F >= D and D / v <= left:
                act, cost = "bridge", float(D)
            elif 1 <= n < G and F >= (2.0 if kept else D):
                act, cost = "extend", (2.0 if kept else float(D))
            elif kept and n == G:
                act = "release"
            if act == "cross":
                crossed = True
            elif act == "bridge":
                n, kept = 1, True
            elif act == "extend":
                n += 1
            elif act == "release":
                kept = False
            s = slack(n, kept, crossed)
            total += s - cost - (others_loss(crossed) if goal == "collective" else 0.0)
            F = max(0.0, round(F - cost + s, 6))
            steps.append(act)
        return total, steps

    return plan, heuristic


def compress(steps):
    """Run-length summary in plain verbs: 'save x3, bridge, extend x5, ...'."""
    out, prev, k = [], None, 0
    for s in steps + [None]:
        if s == prev:
            k += 1
        else:
            if prev is not None:
                out.append(prev if k == 1 else f"{prev} x{k}")
            prev, k = s, 1
    return ", ".join(out)


def first(steps, verb):
    return steps.index(verb) if verb in steps else None


def require(cond, msg):
    if not cond:
        raise AssertionError(msg)


def main():
    results = {}

    def case(name, **kw):
        plan, heur = make(**kw)
        v_opt, s_opt = plan()
        v_h, s_h = heur()
        results[name] = {"params": kw, "optimal_value": round(v_opt, 6), "optimal_plan": compress(s_opt),
                         "rule_value": round(v_h, 6), "rule_plan": compress(s_h),
                         "first_bridge": first(s_opt, "bridge"), "first_cross": first(s_opt, "cross"),
                         "release_at": first(s_opt, "release"), "extends": s_opt.count("extend")}
        require(v_opt >= v_h - 1e-9, f"{name}: the optimum cannot be worse than the rule")
        return results[name]

    base = case("baseline")
    for h in [0.0, 2.0, 3.5]:
        case(f"upkeep h={h}", h=h)
    for T in [6, 10, 20]:
        case(f"horizon T={T}", T=T)
    for D in [4, 20]:
        case(f"distance D={D}", D=D)
    # Crossing: the node starts on the wrong belief (more base income, so it can save).
    for tau in [1.0, 3.0, 8.0, 12.0, 14.0, 16.0]:
        for goal in ["private", "collective"]:
            case(f"must cross, tie loss {tau}, {goal}", start_crossed=False, tau=tau, goal=goal, I0=4.0)
    for T in [10, 14, 20]:
        for goal in ["private", "collective"]:
            case(f"must cross, tie loss 5, horizon {T}, {goal}", start_crossed=False, tau=5.0, T=T, goal=goal, I0=4.0)
    case("trap: being wrong eats the whole surplus", start_crossed=False, tau=1.0, I0=2.0)

    # Checks on what the optimum does (outcomes of this model, not theorems).
    require(base["release_at"] is not None and base["extends"] == 5, "baseline: fill the gap, then release")
    require(results["upkeep h=0.0"]["release_at"] is None, "free upkeep: never release")
    require(results["horizon T=6"]["first_bridge"] is None, "a short horizon: no bridge")
    hi = results["upkeep h=3.5"]
    require(hi["rule_value"] < 1 and hi["optimal_value"] > 500 and hi["release_at"] == hi["first_bridge"] + 1,
            "high upkeep: release at once; the keep-while-extending rule goes bankrupt")
    m3 = results["must cross, tie loss 3.0, private"]
    require(m3["rule_plan"] == "save x40" and m3["first_cross"] is not None and m3["optimal_value"] > m3["rule_value"],
            "counting the growth that crossing unlocks beats the static rule")
    require(m3["first_bridge"] == m3["first_cross"] + 1, "cross only when the bridge can follow at once")
    require(results["must cross, tie loss 14.0, private"]["first_cross"] is None
            and results["must cross, tie loss 14.0, collective"]["first_cross"] is not None,
            "a band where only the collective goal crosses")
    require(results["must cross, tie loss 5, horizon 14, private"]["first_cross"] is None
            and results["must cross, tie loss 5, horizon 14, collective"]["first_cross"] is not None,
            "the same band in the horizon")
    require(results["trap: being wrong eats the whole surplus"]["first_cross"] is None, "the trap")

    out = Path(__file__).resolve().parent.parent / "results" / "optimal_strategy.json"
    text = json.dumps(results, indent=2, sort_keys=True) + "\n"
    if "--write" in sys.argv:
        out.write_text(text)
    elif out.exists() and out.read_text() != text:
        raise AssertionError("saved results differ from this run; rerun with --write deliberately")
    for k, r in results.items():
        print(f"{k:45s} best {r['optimal_value']:8.1f}  rule {r['rule_value']:8.1f}\n   best: {r['optimal_plan']}\n   rule: {r['rule_plan']}")


if __name__ == "__main__":
    main()
