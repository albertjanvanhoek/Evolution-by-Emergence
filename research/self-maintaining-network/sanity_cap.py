"""The sanity check behind AMENDMENT_2.md, section "Why" (needs numpy; uses simulate.py unchanged).

Run:  python sanity_cap.py

1. Does getting leaner create slack? S1, one job, energy 1.3 x threshold, the first run's rules.
2. Does slack make the network more stable? A lean season (income at half the threshold) starting
   at different times; the longest season survived, with the first run's balance cap and without it.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simulate as sim  # noqa: E402

spec = sim.make_specs()["S1"]
PAIR = spec.fixed_job
E_STAR = 6.0
E0 = 1.3 * E_STAR


def run(t_total, b_max, dip=None, record=False, seed=0):
    """Same dynamics as simulate.run_dynamics (paid arm), with an optional lean season
    dip = (start, length, income). b_max = inf removes the cap."""
    rng = np.random.default_rng(seed)
    cond = np.full(len(spec.edges), sim.C_INIT) * rng.uniform(0.9, 1.1, len(spec.edges))
    B, rows = spec.b_init, []
    for step in range(int(round(t_total / sim.DT))):
        t = step * sim.DT
        E = E0 if (dip is None or not (dip[0] <= t < dip[0] + dip[1])) else dip[2]
        R, Q = sim.solve_flow(spec.n_nodes, spec.edges, cond, *PAIR)
        earn = max(0.0, E - R) if math.isfinite(R) else 0.0
        phi = B / (sim.B_REF + B) if B > 0 else 0.0
        req = phi * sim.ALPHA * np.abs(Q) ** sim.EXP_FLOW
        cost = sim.U_DEFAULT * req.sum() * sim.DT
        avail = B + earn * sim.DT
        if cost > avail:
            req, spend, B = req * (avail / cost), avail, 0.0
        else:
            spend = cost
            B = min(b_max, avail - spend)
        cond = cond + (req - sim.DELTA_DEFAULT * cond) * sim.DT
        cond[cond < sim.C_DEAD] = 0.0
        if record and step % int(round(5 / sim.DT)) == 0:
            rows.append((t, cond.sum(), earn, spend / sim.DT, earn - spend / sim.DT, B))
        if cond.sum() < 1e-2:
            return False, rows
    return True, rows


def longest(start, b_max):
    lo, hi = 0.0, 200.0
    if run(start + hi + 60, b_max, dip=(start, hi, 0.5 * E_STAR))[0]:
        return hi
    for _ in range(25):
        mid = (lo + hi) / 2
        if run(start + mid + 60, b_max, dip=(start, mid, 0.5 * E_STAR))[0]:
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    print("1. time  structure  earning  upkeep  surplus  balance")
    for r in run(40, spec.b_max, record=True)[1]:
        print("   %4.0f  %9.2f  %7.2f  %6.2f  %7.2f  %7.2f" % r)
    print("2. lean season starts at   longest survived, with cap   without cap")
    for start in (1, 5, 20, 60, 120):
        print("   %22.0f   %25.2f   %11.2f" % (start, longest(start, spec.b_max), longest(start, math.inf)))
