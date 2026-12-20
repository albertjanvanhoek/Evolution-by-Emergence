"""Fixed rules, a robot that weighs possible futures, and a clairvoyant robot,
in the world of robot_counterfactual.py (unchanged; standard library only).

Run:  python anticipate.py           prints the comparison table (exact fractions)
      python anticipate.py --check   also asserts the 20 comparison cells and the best first move

Three ways of choosing, all under the same rules and the same 20 or 400 equally
weighted weather histories:

- fixed rule: the paired arms of robot_counterfactual.py. Cycle 1 is chosen once
  (charge or rebuild B); from cycle 2 the common rule builds A, then B when it can,
  then charges the battery.
- weighs possible futures: at every cycle the robot picks the allocation (rebuild B
  or not, how much to store) that maximises its chance of surviving to the horizon.
  It knows the rules and how many G, R and F days remain in the current season,
  but not their order. Exact, by dynamic programming.
- clairvoyant: knows the exact future and picks every allocation for it.
"""
from __future__ import annotations

import sys
from dataclasses import replace
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import robot_counterfactual as rob  # noqa: E402

SEASON = (3, 1, 1)  # G, R, F days per five-cycle season


def options(helper, charge, symbol, rules):
    """Successor states a robot may choose after building A (A is mandatory)."""
    e = rob.WEATHER[symbol]
    available = charge + e.harvest
    cost = rules.full_cost - (rules.recycling_saving if helper and e.scrap else 0)
    if available < cost:
        return []
    rem = available - cost
    return [(b, q) for b in (False, True) for q in range(rules.battery_capacity + 1)
            if rules.helper_cost * b + q <= rem]


def weighing(rules, seasons):
    """Exact survival probability for each first choice, best choices afterwards."""

    @lru_cache(None)
    def value(helper, charge, g, r, f, left):
        if g + r + f == 0:
            if left == 0:
                return Fraction(1)
            g, r, f = SEASON
            left -= 1
        n = g + r + f
        total = Fraction(0)
        for symbol, count, nxt in (("G", g, (g - 1, r, f)), ("R", r, (g, r - 1, f)), ("F", f, (g, r, f - 1))):
            if count:
                best = max((value(b, q, *nxt, left) for b, q in options(helper, charge, symbol, rules)),
                           default=Fraction(0))
                total += Fraction(count, n) * best
        return total

    return {o: value(o[0], o[1], 0, 0, 0, seasons) for o in options(rob.INITIAL.helper, rob.INITIAL.charge, "I", rules)}


def clairvoyant(rules, weather):
    @lru_cache(None)
    def ok(helper, charge, i):
        if i == len(weather):
            return True
        return any(ok(b, q, i + 1) for b, q in options(helper, charge, weather[i], rules))

    return any(ok(b, q, 0) for b, q in options(rob.INITIAL.helper, rob.INITIAL.charge, "I", rules))


def table(capacity, seasons):
    rules = replace(rob.BASE, battery_capacity=capacity)
    n = 20 ** seasons
    last = rob.summarize(seasons, rules)[0][-1]
    charge, rebuild = rob.totals(last)
    first_known = sum(v for k, v in last.items() if k != (False, False))
    w = weighing(rules, seasons)
    clair = sum(clairvoyant(rules, "".join(o)) for o in product(rob.ORDERS, repeat=seasons))
    return dict(charge=Fraction(charge, n), rebuild=Fraction(rebuild, n), first_known=Fraction(first_known, n),
                weighing=max(w.values()), by_first=w, clairvoyant=Fraction(clair, n))


def main():
    rows = {}
    print("Survival to the horizon, exact (percent)")
    print("battery  cycles   fixed:charge  fixed:rebuild  fixed, cycle 1 known  weighs futures  clairvoyant")
    for cap, seasons in ((2, 1), (2, 2), (3, 1), (3, 2)):
        t = table(cap, seasons)
        rows[(cap, seasons)] = t
        print(f"{cap:>7}{1 + 5 * seasons:>8}" + "".join(f"{float(t[k]) * 100:>15.2f}" for k in
                                                         ("charge", "rebuild", "first_known", "weighing", "clairvoyant")))
    print("\nWeighing possible futures: survival by first choice (A alone with charge q, or A+B)")
    for (cap, seasons), t in rows.items():
        parts = ", ".join(f"{'A+B' if b else 'A'} q={q}: {float(v) * 100:.2f}" for (b, q), v in sorted(t["by_first"].items()))
        print(f"  battery {cap}, {1 + 5 * seasons} cycles: {parts}")
    if "--check" in sys.argv:
        F = Fraction
        want = {(2, 1): (F(30, 100), F(35, 100), F(50, 100), F(50, 100), F(70, 100)),
                (2, 2): (F(675, 10000), F(2, 100), F(825, 10000), F(145, 1000), F(31, 100)),
                (3, 1): (F(30, 100), F(50, 100), F(65, 100), F(65, 100), F(85, 100)),
                (3, 2): (F(9, 100), F(25, 100), F(3375, 10000), F(415, 1000), F(7525, 10000))}
        for key, vals in want.items():
            got = tuple(rows[key][k] for k in ("charge", "rebuild", "first_known", "weighing", "clairvoyant"))
            assert got == vals, (key, got, vals)
            best = max(rows[key]["by_first"], key=rows[key]["by_first"].get)
            assert best == (True, 0), (key, best)
        print("\nOK. The 20 comparison cells (both fixed rules, first choice known, weighs futures, clairvoyant)\n"
              "and the best first choice (A+B) are checked. Other numbers in RESULTS.md come from\n"
              "robot_counterfactual.py or from the external review, as marked there.")


if __name__ == "__main__":
    main()
