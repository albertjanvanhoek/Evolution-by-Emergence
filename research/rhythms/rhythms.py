"""Rhythms pilot (PLAN.md): when do periodic schedules let a population mix?

Run: python3 rhythms.py   (about a minute). Writes rhythms.json. Needs numpy.
"""
import json
import math
import os

import numpy as np

N, H, SEEDS = 200, 2000, 20
REGIMES = {
    "same 7": [7],
    "same 8": [8],
    "composite": [6, 8, 12],
    "prime": [5, 7, 11, 13],
    "mixed": list(range(5, 14)),
}


def population(periods, rng, n=N, extra=()):
    L = rng.choice(periods, size=n)
    L = np.concatenate([L, np.array(extra, dtype=int)]) if extra else L
    phi = np.array([rng.integers(0, l) for l in L])
    return L, phi


def presence(L, phi, horizon=H):
    t = np.arange(horizon)
    return (t[None, :] % L[:, None]) == phi[:, None]  # agents x days


def groups(P):
    """Connected components of the meeting graph (union over days)."""
    n = P.shape[0]
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    for day in range(P.shape[1]):
        idx = np.flatnonzero(P[:, day])
        for j in idx[1:]:
            ra, rb = find(idx[0]), find(j)
            if ra != rb:
                parent[ra] = rb
    return len({find(i) for i in range(n)})


def spread(P, seed_agent):
    """Day by which 90% know, or None; also the final share."""
    n = P.shape[0]
    know = np.zeros(n, dtype=bool)
    know[seed_agent] = True
    target = math.ceil(0.9 * n)
    for day in range(P.shape[1]):
        here = P[:, day]
        if (know & here).any():
            know |= here
        if know.sum() >= target:
            return day, float(know.mean())
    return None, float(know.mean())


def contacts(P):
    per_day = P.sum(axis=0)
    present = P.sum()
    return float(((per_day - 1).clip(min=0) * per_day).sum() / present)


def run_condition(periods, seed, extra=()):
    rng = np.random.default_rng(seed)
    L, phi = population(periods, rng, extra=extra)
    P = presence(L, phi)
    d90, share = spread(P, int(rng.integers(0, P.shape[0])))
    return {"groups": groups(P), "day90": d90, "share": round(share, 4),
            "contacts": round(contacts(P), 3), "L": L, "phi": phi}


def pair_facts(maxn=2000):
    g = np.gcd.outer(np.arange(1, maxn + 1), np.arange(1, maxn + 1))
    return {"share_coprime": round(float((g == 1).mean()), 4),
            "mean_inverse_gcd": round(float((1 / g).mean()), 4),
            "one_over_zeta2": round(6 / math.pi ** 2, 4)}


def mean_inv_gcd(L, rng, pairs=4000):
    i = rng.integers(0, len(L), pairs)
    j = rng.integers(0, len(L), pairs)
    keep = i != j
    return float((1 / np.gcd(L[i[keep]], L[j[keep]])).mean())


def main():
    out = {"pairs": pair_facts()}

    # R1, R2: regimes.
    reg = {}
    for name, periods in REGIMES.items():
        rows = [run_condition(periods, 1000 * s + len(name)) for s in range(SEEDS)]
        reg[name] = {
            "groups": sorted({r["groups"] for r in rows}),
            "reached_90_in": sum(r["day90"] is not None for r in rows),
            "median_day90": float(np.median([r["day90"] for r in rows if r["day90"] is not None])) if any(r["day90"] is not None for r in rows) else None,
            "max_share": max(r["share"] for r in rows),
            "mean_contacts": round(float(np.mean([r["contacts"] for r in rows])), 3),
        }
    out["regimes"] = reg

    # R4: connectors with period 5 in the composite regime.
    con = {}
    for m in [0, 1, 2, 5, 10]:
        rows = [run_condition(REGIMES["composite"], 7000 + s, extra=[5] * m) for s in range(SEEDS)]
        days = [r["day90"] for r in rows if r["day90"] is not None]
        con[str(m)] = {
            "groups": sorted({r["groups"] for r in rows}),
            "reached_90_in": len(days),
            "median_day90": float(np.median(days)) if days else None,
        }
    out["connectors"] = con

    # R3: random period sets.
    rng = np.random.default_rng(42)
    sets, match = [], 0
    for k in range(200):
        size = int(rng.integers(3, 6))
        periods = sorted(rng.choice(np.arange(4, 21), size=size, replace=False).tolist())
        g_all = math.gcd(*periods)
        r = run_condition(periods, 50_000 + k)
        L = r["L"]
        match += r["groups"] == g_all
        sets.append({"periods": periods, "gcd_all": g_all, "groups": r["groups"],
                     "day90": r["day90"], "presence": float((1 / L).mean()),
                     "inv_gcd": mean_inv_gcd(L, rng)})
    ok = [s for s in sets if s["gcd_all"] == 1 and s["day90"] is not None]
    y = np.log([s["day90"] + 1 for s in ok])
    X1 = np.column_stack([np.ones(len(ok)), [s["presence"] for s in ok]])
    X2 = np.column_stack([X1, [s["inv_gcd"] for s in ok]])

    def r2(X):
        beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        res = y - X @ beta
        return 1 - (res @ res) / ((y - y.mean()) @ (y - y.mean()))
    out["random_sets"] = {
        "n_sets": len(sets),
        "groups_equal_gcd_share": round(match / len(sets), 4),
        "n_gcd1_reaching_90": len(ok),
        "n_gcd1_total": sum(s["gcd_all"] == 1 for s in sets),
        "R2_presence_only": round(float(r2(X1)), 4),
        "R2_presence_plus_inv_gcd": round(float(r2(X2)), 4),
    }
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rhythms.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
