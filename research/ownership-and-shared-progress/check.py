"""Reproduce the exact service examples and the two-class policy paths.

Python 3.10+ and the standard library. No data downloads.
    python3 check.py --check       # test, compare saved tables and figure
    python3 check.py --write       # regenerate them
    python3 check.py --route 3 --kit 1 --markup 1 --return-to-route 0 --rounds 2
"""
from __future__ import annotations

import argparse
import csv
import io
from fractions import Fraction as F
from itertools import product
from math import exp, isclose, log
from pathlib import Path

HERE = Path(__file__).resolve().parent
UP, DOWN, CAP = 50*log(2), 100*log(2), 50*log(9/4)
PERIOD = UP + DOWN


def plans(a, b, m, r):
    """Flows are (route, equipment, private cash), in that order."""
    if not (0 <= r <= m <= a and b >= 0):
        raise ValueError("Require 0 <= returned <= markup <= route and kit >= 0")
    return {
        "at_cost": (a, b, 0),
        "cash": (a-m, b, m),
        "kit_only": (a-m, b+m, 0),
        "linked": (a, b, 0),
        "selected": (a-m+r, b+m-r, 0),
    }


def history(funding, q):
    """Pair inventories explicitly. Probability here is the ex ante rollout CDF."""
    left = right = count = 0
    survival = F(1)
    for t, (a, b, _) in enumerate(funding, 1):
        left += a
        right += b
        this_time = min(left, right)
        left -= this_time
        right -= this_time
        count += this_time
        survival *= q ** this_time
        yield t, left, right, count, 1-survival


def cdf(plan, t, q):
    return 1 - q ** (t * min(plan[:2]))


def sweep():
    counts = dict(slower=0, tied=0, faster=0)
    for a, b in product(range(9), repeat=2):
        for m in range(a+1):
            for r in range(m+1):
                scenarios = plans(a, b, m, r)
                for f in scenarios.values():
                    assert sum(f) == a+b and min(f) >= 0
                v = min(a, b)
                w = min(scenarios["selected"][:2])
                gap, d = max(a-b, 0), m-r
                assert (w < v) == (gap < d)
                assert (v < w) == (0 < d < gap)
                assert (v == w) == (d == 0 or d == gap)
                assert (min(scenarios["cash"][:2]) < v) == (gap < m)
                counts["slower" if w < v else "tied" if w == v else "faster"] += 1
                for q in (F(1, 2), F(4, 5)):
                    base = scenarios["at_cost"]
                    for n, _, _, k, p in history([scenarios["selected"]]*4, q):
                        assert k == n*w and p == cdf(scenarios["selected"], n, q)
                        assert (p < cdf(base, n, q)) == (w < v)
                        assert (p > cdf(base, n, q)) == (w > v)
    return counts


def exact_checks():
    s = plans(2, 2, 1, 0)
    # Independent check. Enumerate all eight fair trial bits, reuse each
    # sequence in both worlds and compare first success by each deadline.
    for t in range(5):
        fast = slow = 0
        for seq in product((False, True), repeat=8):
            f, g = any(seq[:2*t]), any(seq[:t])
            assert not g or f
            fast += f
            slow += g
        assert F(fast, 256) == cdf(s["linked"], t, F(1, 2))
        assert F(slow, 256) == cdf(s["kit_only"], t, F(1, 2))
    q = F(1, 2)
    for case, n in (("linked", 2), ("cash", 4), ("kit_only", 4)):
        assert cdf(s[case], n-1, q) < F(9, 10) <= cdf(s[case], n, q)
    diff = cdf(s["at_cost"], 2, q) - cdf(s["cash"], 2, q)
    assert diff == F(3, 16)
    balances = [F(2)] + [-F(2, 99)]*99
    assert sum(balances) == 0
    changes = [money - 16*diff for money in balances]
    assert max(changes) == -1 and sum(changes) == -300
    assert balances[0] / diff == F(32, 3) and balances[0] - 8*diff == F(1, 2)
    # A shielded owner has no loss in access. In this example the
    # conditional chances would be 1 before and 1 after the upgrade.
    assert diff * (1-1) == 0
    # Two periods of staggered complementary deliveries can work together.
    path = list(history([(3, 0, 0), (0, 2, 0), (0, 1, 0)], q))
    assert [row[3] for row in path] == [0, 2, 3]
    assert [min(plans(3, 1, m, 0)["kit_only"][:2]) for m in range(4)] == [1, 2, 1, 0]


def policy(s, previous, cost=1.0):
    if s <= .30:
        return False
    if s >= .50:
        return s < cost
    return previous


def rise(t):
    return .1 + .2*exp(t/50)


def fall(t):
    return .1 + .4*exp(-t/100)


def shares(t):
    """All start at 30% after the same half-reset. No smoothing across switches."""
    z = t % PERIOD
    cycle = rise(z) if z < UP else fall(z-UP)
    unchanged = rise(t) if t <= CAP else .775 - .225*exp(-(t-CAP)/25)
    permanent = .1 + .2*exp(-t/100)
    return unchanged, permanent, cycle


def policy_checks():
    assert not policy(.3, True) and policy(.5, False)
    assert not policy(.5, False, .5)
    assert policy(.4, True) and not policy(.4, False)
    assert isclose(rise(50*log(3/2)), .4) and isclose(fall(100*log(4/3)), .4)
    for t, expected in ((0, .30), (UP, .50), (PERIOD, .30), (2*PERIOD + UP, .50)):
        assert isclose(shares(t)[2], expected)
    assert isclose(shares(CAP)[0], .55)
    assert isclose(shares(5000)[0], .775) and isclose(shares(5000)[1], .1)
    # Recalculate the payments for the two groups independently of the
    # closed forms. Compare central differences away from switch times.
    for t in range(1, 241):
        for i, s in enumerate(shares(t)):
            x, y = 10*s, 10*(1-s)/9
            due = max(1, 10-18*y)
            assert isclose(10*min(2*x, due) + 90*min(2*y, due), 100)
            levy = .03 if i == 1 or (i == 2 and t % PERIOD >= UP) else 0
            flow = .05*(.6*(x-min(2*x, due)) + .2*(1-x)) + levy*(1-x)
            h = 1e-4
            assert isclose(flow/10, (shares(t+h)[i]-shares(t-h)[i])/(2*h), abs_tol=1e-10)


def table(header, rows):
    buf = io.StringIO()
    out = csv.writer(buf, lineterminator="\n")
    out.writerow(header)
    out.writerows(rows)
    return buf.getvalue()


def reports(a, b, m, r, q, rounds):
    rows = []
    for case, f in plans(a, b, m, r).items():
        for t, left, right, k, p in history([f]*rounds, q):
            rows.append((case, t, *f, left, right, k, str(p), f"{float(p):.8f}"))
    return table(("rule", "round", "route_in", "kit_in", "cash_out", "unused_route",
                  "unused_kit", "trials_to_date", "probability_exact", "probability"), rows)


def figure():
    # Generated from the same analytic paths as the table. Include switch
    # times as vertices, so the plotted extrema really are 30% and 50%.
    x = lambda t: 70 + 3.15*t
    y = lambda s: 368 - 400*s
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="438" viewBox="0 0 1000 438" role="img" aria-labelledby="title desc">',
             '<title id="title">Three futures after a common redistribution</title>',
             '<desc id="desc">The top ten begin at 30 percent. The unreformed share rises to 77.5 percent, the permanent levy tends to 10 percent, and switching repeats between 30 and 50 percent.</desc>',
             '<rect width="1000" height="438" fill="#faf9f5"/>',
             '<g font-family="system-ui, sans-serif" fill="#213749" font-size="16">',
             '<text x="20" y="28" font-size="19" font-weight="600">Share held by the initial top ten · 100 households</text>']
    for pct in (10, 30, 50, 70):
        yy = y(pct/100)
        lines.append(f'<path d="M70 {yy}H826" stroke="#cfdbde"/><text x="59" y="{yy+5}" text-anchor="end">{pct}%</text>')
    for t in range(0, 241, 40):
        lines.append(f'<text x="{x(t)}" y="389" text-anchor="middle">{t}</text>')
    lines.append('<text x="448" y="420" text-anchor="middle">Model years after the reset</text>')
    times = sorted({i/2 for i in range(481)} | {UP, CAP, PERIOD, UP+PERIOD, 2*PERIOD})
    for i, (color, label, dash) in enumerate((("#963b25", "Reset alone", ""),
                                               ("#006960", "Lasting levy", "9 4"),
                                               ("#374eab", "Switching levy", "3 3"))):
        points = " ".join(f"{x(t):.2f},{y(shares(t)[i]):.2f}" for t in times)
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        lines.append(f'<polyline points="{points}" stroke="{color}" stroke-width="3.3" stroke-linejoin="round" fill="none"{dashed}/>')
        lines.append(f'<text x="837" y="{y(shares(240)[i])+5:.2f}" fill="{color}" font-weight="600">{label}</text>')
    for t in [UP, PERIOD, UP+PERIOD, 2*PERIOD]:
        yy = y(shares(t)[2])
        label = "On" if shares(t)[2] > .4 else "Off"
        offset = -12 if label == "On" else 24
        lines.append(f'<circle cx="{x(t):.1f}" cy="{yy:.1f}" r="4.3" fill="#374eab"/><text x="{x(t):.1f}" y="{yy+offset:.1f}" fill="#374eab" text-anchor="middle">{label}</text>')
    return "\n".join(lines + ["</g></svg>", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    parser.add_argument("--route", type=int, default=2)
    parser.add_argument("--kit", type=int, default=2)
    parser.add_argument("--markup", type=int, default=1)
    parser.add_argument("--return-to-route", type=int, default=0)
    parser.add_argument("--failure", type=F, default=F(1, 2))
    parser.add_argument("--rounds", type=int, default=4)
    args = parser.parse_args()
    if not args.check and not args.write:
        if not (0 <= args.failure <= 1 and 0 < args.rounds):
            parser.error("Use a probability in [0,1] and a positive horizon.")
        print(reports(args.route, args.kit, args.markup, args.return_to_route,
                      args.failure, args.rounds), end="")
        return
    if not __debug__:
        raise RuntimeError("Run checks without Python optimization.")
    exact_checks()
    policy_checks()
    print("All checks passed.", sweep())
    rows = [(t, *(f"{s:.9f}" for s in shares(t))) for t in range(241)]
    outputs = {"deadlines.csv": reports(2, 2, 1, 0, F(1, 2), 8),
               "ownership.csv": table(("year", "reset_only", "permanent", "switching"), rows),
               "ownership.svg": figure()}
    for name, content in outputs.items():
        path = HERE / name
        if args.write:
            path.write_bytes(content.encode("utf-8"))
        else:
            assert path.read_text(encoding="utf-8") == content, f"Stale {name}, rerun --write"
    print("Verified" if args.check else "Wrote", ", ".join(outputs))


if __name__ == "__main__":
    main()
