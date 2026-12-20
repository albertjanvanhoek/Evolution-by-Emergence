"""Run the small D67 comparisons. Use --write to regenerate the two tables."""
import argparse
import csv
from fractions import Fraction as F
from io import StringIO
from itertools import product
from pathlib import Path

from costs import (Prices, age_search, finite_costs, many_slot_floor, opening_reserve,
                   rates, rolling_resets)
from truth_tables import exact_search


ROOT = Path(__file__).resolve().parent
MAIN = Prices(r=12, p=8, q=1, h=1)
FUNDS = F(11, 2)
INCOME = F(5, 2)
HORIZON = 24


def require(condition, detail):
    if not condition:
        raise AssertionError(detail)


def as_csv(rows):
    stream = StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def sweep():
    rows = []
    for r, p, q, h in product((4, 8, 12), (1, 2, 4, 8), (1, 2, 4, 8), (0, 1, 3, 7)):
        s = Prices(r, p, q, h)
        rate, period = rates(s)
        a, b, c, d = (rate[arm] for arm in "ABCD")
        require(a >= b >= c >= d, ("policy order", s))
        require((d < c) == (q + h < b), ("strict saving", s))
        require(d <= many_slot_floor(s) <= c, ("multiple slots", s))
        costs = finite_costs(s, HORIZON)
        for arm in "ABCD":
            search = exact_search(s, arm)
            require(search == costs[arm][:5], ("Boolean search", s, arm, search, costs[arm][:5]))
            age = age_search(s, arm, HORIZON)
            require(age == costs[arm], ("age search", s, arm, age, costs[arm]))
            require(all(v >= t * rate[arm] for t, v in enumerate(age)), ("floor", s, arm))
            income = rate[arm]
            reserve = opening_reserve(s, arm, income)
            viable = age_search(s, arm, HORIZON, (reserve, income))
            require(viable[-1] is not None, ("opening funds", s, arm))
            if reserve > 0:
                # Without enough to calibrate, covering both may buy time.
                short = reserve - F(1, 100)
                last = short // (r - income)
                poor = age_search(s, arm, last + 1, (short, income))
                require(poor[last] is not None and poor[last + 1] is None,
                        ("underfunded", s, arm, last))
        rows.append(dict(r=r, p=p, q=q, h=h, **rate, C_block=period,
                         A_minus_B=a-b, B_minus_C=b-c, C_minus_D=c-d, B_minus_D=b-d,
                         many_slot_C_floor=many_slot_floor(s)))
    print("Price settings:", len(rows))
    print("Prefix comparisons:", len(rows)*4*4, "Boolean,", len(rows)*4*HORIZON, "age")
    for x, y in ("AB", "BC", "CD", "BD", "AD"):
        cheaper = sum(row[x] > row[y] for row in rows)
        print(f"{y} cheaper than {x}: {cheaper}, tied: {len(rows) - cheaper}")
    print("All four strictly ordered:", sum(r["A"] > r["B"] > r["C"] > r["D"] for r in rows))
    return rows


def example():
    s = MAIN
    rate, period = rates(s)
    print("Example rates:", {arm: str(v) for arm, v in rate.items()}, "C period:", period)
    free = finite_costs(s, HORIZON)
    feasible = {arm: age_search(s, arm, HORIZON, (FUNDS, INCOME)) for arm in rate}
    rows = []
    for t in range(HORIZON + 1):
        row = dict(round=t, available=FUNDS + INCOME * t)
        for arm in rate:
            row[arm + "_work"] = free[arm][t]
            spent = feasible[arm][t]
            row[arm + "_reserve"] = "failed" if spent is None else row["available"] - spent
        rows.append(row)
    for arm, seq in feasible.items():
        first = next((t for t, cost in enumerate(seq) if cost is None), None)
        print(arm, "first failure:", first, "minimum opening for perpetuity:",
              opening_reserve(s, arm, INCOME))
    require(rate == dict(A=12, B=8, C=F(17, 4), D=2) and period == 4, rate)
    require(many_slot_floor(s) == 3, "independent multiple-bit floor")
    for arm, first in zip("ABC", (1, 2, 4)):
        require(feasible[arm][first-1] is not None and feasible[arm][first] is None, arm)
    require(rows[-1]["D_reserve"] == F(23, 2), rows[-1])
    return rows


def controls():
    # Regression from the first check. One cent below the required reserve
    # can still cover both channels for eight rounds before failing.
    prior = Prices(4, 8, 1, 0)
    require(opening_reserve(prior, "C", F(7, 2)) == F(9, 2), "startup funds")
    short = age_search(prior, "C", 9, (F(449, 100), F(7, 2)))
    require(short[8] == 32 and short[9] is None, "delayed failure")
    # A known zero on every round can be served by its pre-wired match.
    for arm in "ABCD":
        require(exact_search(MAIN, arm, known_zero=True) == [0]*5, ("fixed match", arm))
    print("Known fixed demand: 0 extra cost, forced one-bit upkeep:", (HORIZON-1)*MAIN.h)
    for s in (Prices(12, 1, 1, 1), Prices(12, 8, 1, 7), Prices(12, 8, 8, 1)):
        rate, _ = rates(s)
        require(rate["B"] == rate["C"] == rate["D"], ("tie", s, rate))
        print(s, "B = C = D:", rate["D"])
    for arm in "BCD":
        public = exact_search(MAIN, arm, public=True)
        require(public == [0, 8, 9, 10, 11], ("free public record", arm, public))
    print("Free public prior: B, C, D each cost 8, 9, 10, 11 cumulatively.")
    for m in (11, 12):
        total = rolling_resets(MAIN, m)
        print("Reset interval:", m, "block cost:", total, "balance change:", m*INCOME - total)
    require(rolling_resets(MAIN, 11) > 11*INCOME, "short reset")
    require(rolling_resets(MAIN, 12) == 12*INCOME, "affordable reset")
    require(opening_reserve(MAIN, "D", 2) == 6, "break-even startup")
    require(age_search(MAIN, "D", HORIZON, (6, 2))[1:] ==
            [6 + 2*t for t in range(1, HORIZON + 1)], "critical balance")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace the saved result tables")
    args = parser.parse_args()
    outputs = {"prices.csv": as_csv(sweep()), "example.csv": as_csv(example())}
    controls()
    for name, result in outputs.items():
        path = ROOT / name
        if args.write:
            path.write_text(result, encoding="utf-8")
        else:
            require(path.read_text(encoding="utf-8") == result, f"Results changed in {name}")
    print("Tables written." if args.write else "Both tables reproduced.")


if __name__ == "__main__":
    main()
