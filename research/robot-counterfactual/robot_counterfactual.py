#!/usr/bin/env python3
"""Rebuild the helper or charge the battery? An exact paired simulation.

Run with Python 3.10+ and the standard library

    python robot_counterfactual.py
    python robot_counterfactual.py --trace GGRGF
    python robot_counterfactual.py --trace FGRGG
    python robot_counterfactual.py --csv > paired_histories.csv
    python robot_counterfactual.py --check

This is a constructed world. The costs 6, 3 and 2 follow the helpful
partner example in A. J. van Hoek's "The Arithmetic of Staying Alive" in
Evolution by Emergence. The weather, battery, construction rules, initial
state, intervention and time horizons below are modelling choices. See
https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/Individual_essays/The%20artihmetic%20of%20staying%20alive.tex

A is a harvester with a fabricator, control instructions and an integral
battery. B is a recycler. The old machines expire after each cycle. A has
the plans for both machines, so it can also produce a new B from scratch.
B can work only if present at the start of a cycle with accessible scrap.
Its work saves energy on building the next A. B has no energy source of
its own. Stocks other than battery charge do not carry across cycles.

Survival means an uninterrupted chain of complete A successors through
the specified cycle. Continuity of the A+B pair is a different endpoint.
Fabrication and recycling are abstract production rules. No evolution,
learning or origin of the first constructor is inferred here.

Cycle 1 is a common frozen, high-harvest day. After building A, use the
last two units either for its battery or for B. From cycle 2, both arms
use the SAME rule. Build A, then B when affordable, then store any
remainder up to capacity. No machine sees future weather. Each block
of five subsequent cycles contains three G, one R and one F. Every
distinct order gets the same weight. The next block is independently
ordered. At each block boundary the next cycle starts with the newly
built machines and their charge, or extinction. Nothing resets.

The CSV has 400 paired histories with 11 rows each. Each first-block
order therefore occurs 20 times. A blank cost of A means no harvester
was present. A blank final charge means no new A exists. The main
results refer to A's lineage, regardless of whether B was rebuilt.
"""
import argparse
import csv
import sys
from collections import Counter
from dataclasses import dataclass, replace
from itertools import permutations, product


@dataclass(frozen=True)
class Rules:
    full_cost: int = 6
    recycling_saving: int = 3
    helper_cost: int = 2
    battery_capacity: int = 2
    charge_first_later: bool = False


@dataclass(frozen=True)
class Robot:
    # A new object represents a wholly new A, with a new B if helper=True.
    helper: bool
    charge: int


@dataclass(frozen=True)
class Event:
    harvest: int
    scrap: bool


@dataclass(frozen=True)
class Record:
    cycle: int
    symbol: str
    prior: Robot | None
    available: int
    required: int | None
    spent_a: int
    spent_b: int
    lost: int
    successor: Robot | None


WEATHER = {
    "I": Event(8, False),  # initial freeze and intervention
    "G": Event(5, True),   # ordinary day, accessible scrap
    "R": Event(8, True),   # rich day, accessible scrap
    "F": Event(5, False),  # frozen day, inaccessible scrap
}
BASE = Rules()
INITIAL = Robot(True, 0)
ORDERS = tuple(sorted({"".join(p) for p in permutations("GGGRF")}))
ARMS = ("charge", "rebuild")


def step(cycle, symbol, prior, arm, rules=BASE):
    """Resolve the current cycle without looking ahead or retaining old parts."""
    if prior is None:
        # Available energy in the world cannot be harvested by an extinct lineage.
        return Record(cycle, symbol, None, 0, None, 0, 0, 0, None)
    event = WEATHER[symbol]
    available = prior.charge + event.harvest
    cost = rules.full_cost
    if prior.helper and event.scrap:
        cost -= rules.recycling_saving
    if available < cost:
        # No complete A can be built. Unused energy dissipates.
        return Record(cycle, symbol, prior, available, cost, 0, 0, available, None)
    rem = available - cost
    # This is the only use of the treatment label. At t=1 it determines
    # where the last two units go. Thereafter both worlds use the same policy.
    first_charge = (arm == "charge") if cycle == 1 else rules.charge_first_later
    reserved = min(rem, rules.battery_capacity) if first_charge else 0
    make_b = rem - reserved >= rules.helper_cost
    b_spend = rules.helper_cost if make_b else 0
    next_charge = min(rem - b_spend, rules.battery_capacity)
    lost = rem - b_spend - next_charge
    return Record(cycle, symbol, prior, available, cost, cost, b_spend, lost,
                  Robot(make_b, next_charge))


def simulate(weather, arm, rules=BASE):
    if arm not in ARMS:
        raise ValueError(arm)
    current = INITIAL
    records = []
    for cycle, symbol in enumerate("I" + weather, 1):
        record = step(cycle, symbol, current, arm, rules)
        records.append(record)
        current = record.successor
    return records


def pairs(blocks, rules=BASE):
    for orders in product(ORDERS, repeat=blocks):
        weather = "".join(orders)
        yield weather, simulate(weather, "charge", rules), simulate(weather, "rebuild", rules)


def duration(log):
    return sum(row.successor is not None for row in log)


def summarize(blocks, rules=BASE):
    counts = [Counter() for _ in range(1 + 5 * blocks)]
    end_states = [Counter(), Counter()]
    for _, left, right in pairs(blocks, rules):
        for i, (x, y) in enumerate(zip(left, right)):
            counts[i][x.successor is not None, y.successor is not None] += 1
        for dest, log in zip(end_states, (left, right)):
            dest[log[-1].successor] += 1
    return counts, end_states


def totals(c):
    return (c[True, True] + c[True, False], c[True, True] + c[False, True])


def describe(record):
    if record.prior is None:
        return "extinct"
    budget = f"{record.available} / {record.required}"
    if record.successor is None:
        return f"{budget}   failed"
    machine = "A+B" if record.successor.helper else "A"
    return f"{budget}   {machine:<3}   {record.successor.charge}"


def show_trace(weather):
    print(f"\nCycles after the intervention   {weather}")
    print("G = 5, scrap available    R = 8, scrap available    F = 5, frozen")
    print("Entries give available energy / cost of A, successors and stored energy.")
    print(f"{'Cycle':<7}{'Harvest':<10}{'Scrap':<9}{'Charge once':<24}Rebuild B once")
    for x, y in zip(*(simulate(weather, a) for a in ARMS)):
        e = WEATHER[x.symbol]
        print(f"{x.cycle:<7}{e.harvest:<10}{('yes' if e.scrap else 'no'):<9}"
              f"{describe(x):<24}{describe(y)}")


def write_csv():
    out = csv.writer(sys.stdout)
    out.writerow(["history_id", "order_1", "order_2", "cycle", "harvest_if_alive", "scrap_accessible"]
                 + [f"{arm}_{field}" for arm in ARMS for field in
                    ("energy_available", "cost_a", "spent_a", "spent_b",
                     "dissipated", "a_alive", "b_alive", "stored_end")])
    for history_id, (weather, left, right) in enumerate(pairs(2), 1):
        for a, b in zip(left, right):
            event = WEATHER[a.symbol]
            row = [history_id, weather[:5], weather[5:], a.cycle, event.harvest, int(event.scrap)]
            for r in (a, b):
                s = r.successor
                row.extend([r.available, r.required, r.spent_a, r.spent_b, r.lost,
                            int(s is not None), int(bool(s and s.helper)), s.charge if s else None])
            out.writerow(row)


def check():
    if not __debug__:
        raise RuntimeError("Run checks without the Python -O flag.")
    assert len(ORDERS) == 20
    assert step(1, "I", INITIAL, "charge").successor == Robot(False, 2)
    assert step(1, "I", INITIAL, "rebuild").successor == Robot(True, 0)
    # Compare every live state and type of weather against a separately
    # enumerated allocation of the available energy under the common policy.
    for b, q, code in product((False, True), range(3), WEATHER):
        old = Robot(b, q)
        e = WEATHER[code]
        n = q + e.harvest
        price = 3 if b and e.scrap else 6
        feasible = [(j, k) for j in (False, True) for k in range(3)
                    if price + 2 * j + k <= n]
        expected = Robot(*max(feasible)) if feasible else None
        for arm in ARMS:
            assert step(2, code, old, arm).successor == expected
    for weather, left, right in pairs(2):
        for log in (left, right):
            previous = INITIAL
            for code, rec in zip("I" + weather, log):
                assert rec.symbol == code and rec.prior == previous
                s = rec.successor
                assert rec.available == (previous.charge + WEATHER[code].harvest if previous else 0)
                assert rec.available == rec.spent_a + rec.spent_b + rec.lost + (s.charge if s else 0)
                assert rec.lost >= 0
                if previous is None:
                    assert s is None
                if s is not None:
                    assert s is not previous and 0 <= s.charge <= 2
                    assert rec.spent_a == rec.required and rec.spent_b == 2 * int(s.helper)
                previous = s
    assert [duration(simulate("GGRGF", a)) for a in ARMS] == [5, 6]
    assert [duration(simulate("FGRGG", a)) for a in ARMS] == [6, 1]
    first, states = summarize(1)
    second, _ = summarize(2)
    assert first[-1] == {(False, False): 10, (True, False): 3,
                         (False, True): 4, (True, True): 3}
    assert second[-1] == {(False, False): 367, (True, False): 25,
                          (False, True): 6, (True, True): 2}
    assert all(not s.helper for s in states[1] if s)
    assert sum(count for s, count in states[0].items() if s and s.helper) == 3
    wider = replace(BASE, battery_capacity=3)
    assert totals(summarize(2, wider)[0][-1]) == (36, 100)
    assert all(second[i] == {k: 20 * v for k, v in counts.items()}
               for i, counts in enumerate(first))
    # Independent factorization through the distribution of states at cycle 6.
    for arm_states, expected in zip(states, totals(second[-1])):
        continuations = 0
        for state, frequency in arm_states.items():
            for order in ORDERS:
                s = state
                for t, code in enumerate(order, 7):
                    s = step(t, code, s, "charge").successor
                continuations += frequency * (s is not None)
        assert continuations == expected
    print("OK. All state transitions, paired weather, energy balances, extinction, "
          "example traces and 400 two-block histories checked.")


def report():
    for seq in ("GGRGF", "FGRGG"):
        show_trace(seq)
    print("\nExact paired results over the same 400 ordered histories")
    print("Alive means A made a complete successor through that cycle.")
    print("Cycle   Charge   Rebuild   Charge only   Rebuild only   Both   Neither")
    for i, c in enumerate(summarize(2)[0], 1):
        x, y = totals(c)
        print(f"{i:>5}{x:>9}{y:>10}{c[True,False]:>14}{c[False,True]:>15}"
              f"{c[True,True]:>7}{c[False,False]:>10}")
    print("\nSurviving successors at cycle 6 over the 20 first blocks")
    print("Arm          A alone, q=0   A alone, q=1   A+B, q=0   A+B, q=1   Extinct")
    for arm, c in zip(ARMS, summarize(1)[1]):
        print(f"{arm:<10}{c[Robot(False,0)]:>15}{c[Robot(False,1)]:>15}"
              f"{c[Robot(True,0)]:>11}{c[Robot(True,1)]:>11}{c[None]:>10}")
    print("\nSensitivity to one change at a time. Counts are charge then rebuild.")
    print("Assumptions                           Cycle 6 / 20      Cycle 11 / 400")
    for name, rules in [
        ("Baseline", BASE),
        ("B saves 2 instead of 3", replace(BASE, recycling_saving=2)),
        ("B saves 4 instead of 3", replace(BASE, recycling_saving=4)),
        ("Battery capacity 3", replace(BASE, battery_capacity=3)),
        ("Charge first after cycle 1", replace(BASE, charge_first_later=True)),
    ]:
        print(f"{name:<38}{str(totals(summarize(1,rules)[0][-1])):<18}"
              f"{totals(summarize(2,rules)[0][-1])}")
    print("\nThese frequencies describe the chosen weather orders and rules only.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Exact paired self-rebuilding robot simulation.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--trace", help="weather after cycle 1, any non-empty string of G, R and F")
    mode.add_argument("--csv", action="store_true", help="print the 400 paired histories as CSV")
    mode.add_argument("--check", action="store_true", help="verify the model and results")
    args = parser.parse_args()
    if args.check:
        check()
    elif args.csv:
        write_csv()
    elif args.trace is not None:
        sequence = args.trace.strip().upper()
        if not sequence or set(sequence) - set("GRF"):
            parser.error("--trace requires one or more symbols from G, R and F")
        show_trace(sequence)
    else:
        report()
