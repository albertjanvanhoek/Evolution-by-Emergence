"""Part B of PLAN.md: a network whose size fluctuates under a drifting rule.

Run: python3 fluctuating.py            (main parameters q=0.1, tau=5)
     python3 fluctuating.py --check    (also the check with q=0.3, tau=20)
Writes fluctuating.json next to this file. Needs numpy.
"""
import json
import math
import os
import sys

import numpy as np

T, BURN, SEEDS = 20_000, 1_000, 20
WINDOWS = [0, 1, 3]
CENTRES = {
    "near 100": {
        "prime": [101, 103, 107, 109, 113],
        "near-prime composite": [121, 143],
        "highly composite": [105, 120, 126],
    },
    "near 1000": {
        "prime": [1009, 1013, 1019, 1021, 1031],
        "near-prime composite": [1003, 1007, 1027, 1037],
        "highly composite": [1008, 1020, 1050, 1080],
    },
}


def phi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            while m % p == 0:
                m //= p
            r -= r // p
        p += 1
    if m > 1:
        r -= r // m
    return r


def cohesion(n):
    return phi(n) / (n - 1)


def run(centre, w, q, tau, seed):
    rng = np.random.default_rng(seed)
    x = 0
    n = centre
    k = int(rng.integers(1, n))
    integrated, D = True, 0
    count = 0
    # hysteresis bookkeeping: integration when connected, split by recent history
    recent_split = 0  # periods since last disconnection (capped)
    after = [0, 0]  # [integrated, total] when connected and disconnected within last 10
    calm = [0, 0]   # same, when not disconnected within last 10
    for t in range(T):
        if w > 0:
            x = min(w, max(-w, x + int(rng.integers(-1, 2))))
        n = centre + x
        if rng.random() < q:
            k = int(rng.integers(1, n))
        connected = math.gcd(n, k % n) == 1
        if not connected:
            integrated = False
            D += 1
            recent_split = 0
        else:
            recent_split = min(recent_split + 1, 10_000)
            if not integrated and rng.random() < math.exp(-D / tau):
                integrated, D = True, 0
        if t >= BURN:
            count += integrated
            if connected:
                bucket = after if recent_split <= 10 else calm
                bucket[0] += integrated
                bucket[1] += 1
    frac = count / (T - BURN)
    return frac, after, calm


def summarise(values):
    a = np.array(values)
    half = 1.96 * a.std(ddof=1) / math.sqrt(len(a))
    return round(float(a.mean()), 4), round(float(half), 4)


def experiment(q, tau):
    rows = []
    for scale, groups in CENTRES.items():
        for kind, centres in groups.items():
            for c in centres:
                for w in WINDOWS:
                    fracs, aft, clm = [], [0, 0], [0, 0]
                    for s in range(SEEDS):
                        f, a, cl = run(c, w, q, tau, seed=10_000 * c + 100 * w + s)
                        fracs.append(f)
                        aft = [aft[0] + a[0], aft[1] + a[1]]
                        clm = [clm[0] + cl[0], clm[1] + cl[1]]
                    mean, half = summarise(fracs)
                    rows.append({
                        "scale": scale, "kind": kind, "centre": c, "w": w,
                        "is_prime": kind == "prime",
                        "window_cohesion": round(float(np.mean(
                            [cohesion(n) for n in range(c - w, c + w + 1)])), 4),
                        "integrated": mean, "ci95": half,
                        "p_integrated_connected_recent_split": round(aft[0] / aft[1], 4) if aft[1] else None,
                        "p_integrated_connected_calm": round(clm[0] / clm[1], 4) if clm[1] else None,
                    })
    return rows


def tests(rows):
    out = {}
    for w in [1, 3]:
        for scale in CENTRES:
            sel = [r for r in rows if r["w"] == w and r["scale"] == scale]
            m = {kind: float(np.mean([r["integrated"] for r in sel if r["kind"] == kind]))
                 for kind in CENTRES[scale]}
            out[f"w={w}, {scale}"] = {
                "mean_integrated": {k: round(v, 4) for k, v in m.items()},
                "P1_prime_minus_highly_composite_pp": round(100 * (m["prime"] - m["highly composite"]), 2),
                "P2_prime_minus_near_prime_pp": round(100 * (m["prime"] - m["near-prime composite"]), 2),
            }
        sel = [r for r in rows if r["w"] == w]
        y = np.array([r["integrated"] for r in sel])

        def r2(x):
            x = np.array(x, dtype=float)
            if x.std() == 0:
                return 0.0
            return float(np.corrcoef(x, y)[0, 1] ** 2)
        out[f"w={w}, P3"] = {
            "R2_window_cohesion": round(r2([r["window_cohesion"] for r in sel]), 4),
            "R2_is_prime": round(r2([r["is_prime"] for r in sel]), 4),
        }
    return out


if __name__ == "__main__":
    result = {"main": {"q": 0.1, "tau": 5}}
    rows = experiment(0.1, 5)
    result["main"]["rows"] = rows
    result["main"]["tests"] = tests(rows)
    if "--check" in sys.argv:
        rows2 = experiment(0.3, 20)
        result["check"] = {"q": 0.3, "tau": 20, "tests": tests(rows2), "rows": rows2}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fluctuating.json")
    with open(path, "w") as f:
        json.dump(result, f, indent=1)
    print(json.dumps({k: v["tests"] for k, v in result.items()}, indent=1))
