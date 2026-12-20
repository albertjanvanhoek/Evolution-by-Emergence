"""Part A of PLAN.md: the cohesion landscape along the growth path.

Cohesion C(n) = phi(n)/(n-1): the chance that a ring of n nodes with a step
drawn at random from 1..n-1 stays whole. Run: python3 landscape.py
Writes landscape.json next to this file. Needs numpy.
"""
import json
import math
import os

import numpy as np

N = 10**6
NEAR = 0.9

# Euler's totient for all n <= N by sieve.
phi = np.arange(N + 1, dtype=np.int64)
for p in range(2, N + 1):
    if phi[p] == p:  # p is prime
        phi[p::p] -= phi[p::p] // p

n = np.arange(N + 1)
cohesion = np.zeros(N + 1)
cohesion[3:] = phi[3:] / (n[3:] - 1)
is_prime = np.zeros(N + 1, dtype=bool)
is_prime[2:] = phi[2:] == n[2:] - 1
near = cohesion >= NEAR

bands = [(3, 100), (100, 1000), (1000, 10**4), (10**4, 10**5), (10**5, 10**6)]
rows = []
for lo, hi in bands:
    idx = np.arange(lo, hi)
    pr = idx[is_prime[lo:hi]]
    nr = idx[near[lo:hi]]
    rows.append({
        "band": f"{lo}-{hi}",
        "share_prime": round(float(is_prime[lo:hi].mean()), 4),
        "share_near_cohesive": round(float(near[lo:hi].mean()), 4),
        "share_near_cohesive_not_prime": round(float((near & ~is_prime)[lo:hi].mean()), 4),
        "mean_cohesion": round(float(cohesion[lo:hi].mean()), 4),
        "max_prime_gap": int(np.diff(pr).max()) if len(pr) > 1 else None,
        "max_near_cohesive_gap": int(np.diff(nr).max()) if len(nr) > 1 else None,
    })

# Largest prime gap after p compared with sqrt(p) * ln p.
primes = np.flatnonzero(is_prime)
gaps = np.diff(primes)
ratio = gaps / (np.sqrt(primes[:-1]) * np.log(primes[:-1]))
worst = int(np.argmax(ratio[10:]) + 10)  # skip the smallest primes
gap_check = {
    "largest_gap_up_to_N": int(gaps.max()),
    "at_prime": int(primes[int(np.argmax(gaps))]),
    "max_ratio_gap_over_sqrtp_lnp_for_p_ge_31": round(float(ratio[worst]), 4),
    "at_prime_for_max_ratio": int(primes[worst]),
}

out = {"N": N, "near_threshold": NEAR, "bands": rows, "gap_check": gap_check}
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "landscape.json")
with open(path, "w") as f:
    json.dump(out, f, indent=1)
print(json.dumps(out, indent=1))
