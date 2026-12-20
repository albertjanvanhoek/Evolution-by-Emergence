"""Two checks from the review of PR #174 (vortex building costs).

Run:  python3 check_174_review.py      (needs numpy)

1. Upgrading the paid link 0-4 directly. PR #174 keeps the base star
   01, 02, 03, 04 fixed and lets only the six missing pairs grow. If the
   paid link 0-4 may also gain conductance (up to 1 extra), how much does
   it cost to reach a state that can live at the lower price, and how much
   does the test link 1-2 get cheaper? Costs use #174's own construction
   rule: material x/2 plus the log ratio of spanning-tree counts.
   Spokes are kept equal, so the costs are upper bounds on the cheapest
   design.

2. Upkeep. #174's access test compares a base trial with a trial from a
   later state. At what upkeep per link does the final state lose its
   access advantage? #174's planned test used 0.1; its follow-ups 1/400.
"""
from itertools import combinations
import math
import numpy as np

H = 1 / 400          # upkeep per added link per unit time in #174
PRICE = 9 / 20       # payment after the cut in #174
BASE = {(0, 1): 1.0, (0, 2): 1.0, (0, 3): 1.0, (0, 4): 1.0}


def laplacian(cond):
    lap = np.zeros((5, 5))
    for (i, j), c in cond.items():
        lap[i, i] += c
        lap[j, j] += c
        lap[i, j] -= c
        lap[j, i] -= c
    return lap


def resistance(cond, a, b):
    pinv = np.linalg.pinv(laplacian(cond))
    e = np.zeros(5)
    e[a], e[b] = 1.0, -1.0
    return float(e @ pinv @ e)


def log_trees(cond):
    return float(np.linalg.slogdet(laplacian(cond)[1:, 1:])[1])


def bisect(f, lo, hi, tol=1e-12):
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
        if hi - lo < tol:
            break
    return (lo + hi) / 2


def network(extra_04, spoke):
    cond = dict(BASE)
    cond[(0, 4)] = 1.0 + extra_04
    for leaf in (1, 2, 3):
        cond[(leaf, 4)] = spoke
    return cond


def net_margin_after_cut(extra_04, spoke):
    active = 3 + (1 if extra_04 > 0 else 0)
    cond = network(extra_04, spoke)
    return (1 - resistance(cond, 0, 4)) - H * active - (1 - PRICE)


def check_direct_upgrade():
    print("1. Upgrading the paid link 0-4 directly")
    grant = 0.5 + math.log(3)
    print(f"   opening grant in #174: {grant:.4f}")
    for extra in (0.0, 0.5, 1.0):
        spoke = bisect(lambda x: net_margin_after_cut(extra, x), 1e-9, 1.0)
        cond = network(extra, spoke)
        outlay = 0.5 * (extra + 3 * spoke) + log_trees(cond) - log_trees(BASE)
        print(f"   extra on 0-4 = {extra:.1f}: outlay to viability {outlay:.4f}, "
              f"spokes {spoke:.4f}, R(1,2) = {resistance(cond, 1, 2):.4f} (base 2)")


def check_upkeep():
    print("2. Upkeep at which the access advantage vanishes")
    t = 0.11                      # #174's test conductance on link 1-2
    u_final = 223 / 531           # #174's viable equal-spoke state
    r12_final = 2 * (1 - u_final)

    def gap(h):  # final-state trial cost minus base trial cost
        base = h + t / 2 + math.log(1 + 2 * t)
        final = 3 * h + h + t / 2 + math.log(1 + r12_final * t)
        return final - base

    for h in (1 / 400, 0.01, 0.02, 0.03, 0.1):
        print(f"   upkeep {h:<7.4f}: final minus base trial cost {gap(h):+.4f}")
    print(f"   advantage vanishes at upkeep {bisect(gap, 1e-9, 1.0):.4f}")


if __name__ == "__main__":
    check_direct_upgrade()
    check_upkeep()
