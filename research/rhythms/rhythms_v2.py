"""Rhythms pilot, version 2 (PLAN_V2.md): slipping schedules and several places.

Run: python3 rhythms_v2.py   (about a minute). Writes rhythms_v2.json. Needs numpy.
"""
import json
import math
import os

import numpy as np

N, H, SEEDS = 200, 2000, 20
REGIMES = {"composite": [6, 8, 12], "prime": [5, 7, 11, 13]}


def run(periods, s, places, rho, seed):
    rng = np.random.default_rng(seed)
    L = rng.choice(periods, size=N)
    nxt = np.array([rng.integers(0, l) for l in L])
    home = rng.integers(0, places, size=N)
    know = np.zeros(N, dtype=bool)
    know[int(rng.integers(0, N))] = True
    target = math.ceil(0.9 * N)
    day90 = None
    for t in range(H):
        here = np.flatnonzero(nxt == t)
        if len(here):
            where = home[here].copy()
            if places > 1 and rho > 0:
                move = rng.random(len(here)) < rho
                for idx in np.flatnonzero(move):
                    others = [p for p in range(places) if p != where[idx]]
                    where[idx] = others[int(rng.integers(0, len(others)))]
            for p in np.unique(where):
                grp = here[where == p]
                if know[grp].any():
                    know[grp] = True
            step = L[here].copy()
            slip = rng.random(len(here)) < s
            step[slip] += rng.choice([-1, 1], size=int(slip.sum()))
            nxt[here] = t + step
        if day90 is None and know.sum() >= target:
            day90 = t
            break
    return day90, float(know.mean())


def condition(periods, s, places, rho, base):
    days, shares = [], []
    for k in range(SEEDS):
        d, sh = run(periods, s, places, rho, seed=base + k)
        shares.append(sh)
        if d is not None:
            days.append(d)
    return {"reached_90_in": len(days), "median_day90": float(np.median(days)) if days else None,
            "median_final_share": round(float(np.median(shares)), 3)}


def main():
    out = {"slips": {}, "places": {}}
    for s in [0, 0.01, 0.05, 0.2]:
        row = {name: condition(per, s, 1, 0.0, base=int(1e6 * s) + 17 * i)
               for i, (name, per) in enumerate(REGIMES.items())}
        c, p = row["composite"]["median_day90"], row["prime"]["median_day90"]
        row["ratio_composite_over_prime"] = round(c / p, 2) if c and p else None
        out["slips"][str(s)] = row
    for rho in [0.0, 0.1]:
        for s in [0, 0.05]:
            row = {name: condition(per, s, 3, rho, base=500_000 + int(1e4 * rho) + int(1e6 * s) + 17 * i)
                   for i, (name, per) in enumerate(REGIMES.items())}
            c, p = row["composite"]["median_day90"], row["prime"]["median_day90"]
            row["ratio_composite_over_prime"] = round(c / p, 2) if c and p else None
            out["places"][f"P=3, rho={rho}, s={s}"] = row
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rhythms_v2.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
