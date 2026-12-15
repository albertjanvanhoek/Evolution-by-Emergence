"""Pilot for Amendment 5 (Addendum 3): is the design able to answer, and how long must runs be?

Seeds 900 and up only; the main run uses seeds 0 to 39 and never these.
It checks informativeness, not the hypothesis:
  - growth: v in {0.5, 1, 1.5, 2, 4}, L = 50, five seeds, to time 200; kept sites at 50, 100, 150, 200;
  - vortex: v in {0, 2}, six seeds each: how many enrol, and how far the branches differ.
Run:  python3 pilot5.py     (about 15 minutes on two cores) -> pilot5_results.json
"""
from __future__ import annotations

import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emergence5 as e5  # noqa: E402


def growth(job):
    v, seed = job
    if e5.E.N != e5.GRID:
        e5.set_world(e5.GRID)
    t0 = time.time()
    sim = e5.Sim5(e5.params5(v, 50.0, T=200.0), seed)
    kept = {}
    for w in (50, 100, 150, 200):
        sim.run_until(float(w))
        kept[str(w)] = sim.need_stats["kept_sites"]
    owns = bool(((sim.owner == 0) & (sim.C > sim.p["c_dead"])).any())
    return dict(v=v, seed=seed, kept=kept, functioning=bool(owns and sim.last_served_t[0] >= 190.0),
                needs=dict(sim.need_stats), open_jobs=len(sim.jobs), seconds=round(time.time() - t0, 1))


def vortex(job):
    t0 = time.time()
    r = e5.vortex_pair5(job)
    r["seconds"] = round(time.time() - t0, 1)
    return r


def main():
    e5.set_world(e5.GRID)
    t0 = time.time()
    gjobs = [(v, s) for v in (4.0, 2.0, 1.5, 1.0, 0.5) for s in range(900, 905)]
    vjobs = [(v, s) for v in (2.0, 0.0) for s in range(900, 906)]
    with Pool(2) as pool:
        g = pool.map(growth, gjobs, chunksize=1)
        print(f"growth done, {time.time() - t0:.0f} s", flush=True)
        vx = pool.map(vortex, vjobs, chunksize=1)
    out = dict(note="Pilot on seeds 900+, Addendum 3 of AMENDMENT_5.md", growth=g, vortex=vx,
               seconds=round(time.time() - t0, 1))
    (HERE / "pilot5_results.json").write_text(json.dumps(e5.strict(out), allow_nan=False, indent=1))
    print(f"done in {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
