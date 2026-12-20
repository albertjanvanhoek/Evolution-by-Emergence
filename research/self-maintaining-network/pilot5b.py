"""Pilot for the reworked vortex test (Amendment 5, Addendum 5): where is money the limit?

Checks enrolment conditions only. It does NOT run the spend and keep branches, so it
cannot show the answer to the vortex question. Seeds 910 to 915; the main run never uses them.
For each link-price factor kappa and v in {0, 2}: state at clone times 30 and 50 (functioning,
balance, reserve, tranche in links, free edges, kept sites), and kept sites at 150 (can it still grow?).
Run:  python3 pilot5b.py                 -> pilot5b_results.json (first pilot: every network died; see Addendum 5)
      python3 pilot5b.py --established   -> pilot5c_results.json (home market already built)
"""
from __future__ import annotations

import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emergence5 as e5  # noqa: E402

START_MARKET = "--established" in sys.argv  # second pilot: the home market is already built


def state(sim):
    owns = bool(((sim.owner == 0) & (sim.C > sim.p["c_dead"])).any())
    t = sim.step_i * sim.dt
    reserve = sim.p["reserve_t"] * sim.last_cost[0] + 1.0
    seed_cost = sim.p["u"] * sim.p["seed_c"] * sim.p["kappa"]
    mine = (sim.owner == 0) & (sim.C > sim.p["c_dead"])
    touched = np.zeros(e5.E.V, dtype=bool)
    touched[e5.E.EA[mine]] = True
    touched[e5.E.EB[mine]] = True
    free = int(((sim.owner == -1) & (touched[e5.E.EA] | touched[e5.E.EB])).sum())
    tranche = 0.5 * max(0.0, sim.B[0] - reserve)
    return dict(functioning=bool(owns and sim.last_served_t[0] >= t - 10.0), balance=float(sim.B[0]),
                reserve=float(reserve), tranche_links=float(tranche / seed_cost), free_edges=free,
                owned_links=int(mine.sum()), kept=sim.need_stats["kept_sites"],
                enrollable=bool(owns and sim.last_served_t[0] >= t - 10.0 and tranche >= 10 * seed_cost and free >= 10))


def job(args):
    kappa, v, seed = args
    if e5.E.N != e5.GRID:
        e5.set_world(e5.GRID)
    sim = e5.Sim5(e5.params5(v, 50.0, T=150.0, kappa=kappa, start_market=START_MARKET), seed)
    out = dict(kappa=kappa, v=v, seed=seed)
    for tc in (30.0, 50.0):
        sim.run_until(tc)
        out[f"t{int(tc)}"] = state(sim)
    sim.run_until(150.0)
    out["kept_150"] = sim.need_stats["kept_sites"]
    return out


def main():
    e5.set_world(e5.GRID)
    t0 = time.time()
    jobs = [(k, v, s) for k in (10.0, 30.0, 100.0) for v in (2.0, 0.0) for s in range(910, 916)]
    with Pool(2) as pool:
        res = pool.map(job, jobs, chunksize=1)
    out = dict(note="Pilot for the reworked vortex test, seeds 910-915; branches not run; established home market: "
                    + str(START_MARKET), runs=res,
               seconds=round(time.time() - t0, 1))
    name = "pilot5c_results.json" if START_MARKET else "pilot5b_results.json"
    (HERE / name).write_text(json.dumps(e5.strict(out), allow_nan=False, indent=1))
    print(f"done in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
