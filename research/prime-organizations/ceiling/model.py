"""A shared resource ceiling and a charge for a shared choice (DESIGN.md in this folder).

Standard library only. Reuses the catalogue, proposals and bills of population/model.py.
"""
from __future__ import annotations

from functools import lru_cache
from math import fsum, log2

from population.model import SIZES, catalogue, cost_rows, proposals

ARMS = ("R", "A", "B", "AB", "X")
EXTRA = {"R": (), "A": ((15, 1057),), "B": ((15, 4681),), "AB": ((15, 1057), (15, 4681))}
REGIMES = ("F", "F3", "U")
LAMBDAS = (0.0, 0.25, 0.5, 1.0, 2.0, 4.0)
CAPS = tuple(range(8, 27))


# ---------------------------------------------------------------- arms
@lru_cache(None)
def arm(name):
    """States of the arm and, for each, its index in the exact catalogue."""
    full = catalogue("exact")
    keep = [i for i, s in enumerate(full)
            if name == "X" or s.code == 0 or (s.n, s.code) in EXTRA[name]]
    return tuple(full[i] for i in keep), tuple(keep)


def half_perimeter(points):
    """Half the perimeter of points already in convex boundary order."""
    if len(points) < 2:
        return 0.0
    return 0.5 * fsum(abs(points[k] - points[k - 1]) for k in range(len(points)))


@lru_cache(None)
def pair_data(name):
    """For each state i: list of (j, proposal weight, bills per loss, m_j).
    Plus per-loss W of all survivors and of the three sites after the lost block."""
    states, keep = arm(name)
    full_bills = cost_rows("exact", "diameter", 1)
    q = proposals(states)
    sizes = {}
    for s in states:
        sizes[s.n] = sizes.get(s.n, 0) + 1
    rows, w_all, w_three = [], [], []
    for i, (x, row) in enumerate(zip(states, q)):
        entries = []
        for j, weight in row:
            bills = full_bills[keep[i]][keep[j]]
            entries.append((j, weight, bills, sizes[states[j].n]))
        rows.append(tuple(entries))
        wa, w3 = [], []
        for l in range(x.n):  # loss l removes sites l, l+1, l+2 (as in population/model.py)
            surv = [x.sites[(l + 3 + k) % x.n] for k in range(x.n - 3)]
            wa.append(half_perimeter(surv))
            w3.append(half_perimeter(surv[:3]))
        w_all.append(tuple(wa))
        w_three.append(tuple(w3))
    return states, tuple(rows), tuple(w_all), tuple(w_three)


def charges(name, regime, lam):
    """Fixed charge per (i, j, loss), paid once per parent and cycle."""
    states, rows, w_all, w_three = pair_data(name)
    out = []
    for i, row in enumerate(rows):
        r = []
        for j, weight, bills, m in row:
            if lam == 0 or m == 1 or (regime in ("F", "F3") and j == i):
                r.append(None)
                continue
            w = w_three[i] if regime == "F3" else w_all[i]
            r.append(tuple(lam * wl * log2(m) for wl in w))
        out.append(r)
    return out


# ---------------------------------------------------------------- offspring matrix
def matrix(name, maxima, regime="U", lam=0.0):
    """Dense mean offspring matrix for given per-state maximum harvests."""
    states, rows, _, _ = pair_data(name)
    ch = charges(name, regime, lam)
    k = len(states)
    M = [[0.0] * k for _ in range(k)]
    for i, row in enumerate(rows):
        R = maxima[i]
        if R <= 0:
            continue
        for (j, weight, bills, m), f in zip(row, ch[i]):
            n = len(bills)
            if f is None:
                tot = fsum(max(0.0, 1 - c / R) + max(0.0, 1 - 2 * c / R) for c in bills)
            else:
                tot = fsum(max(0.0, 1 - (fl + c) / R) + max(0.0, 1 - (fl + 2 * c) / R)
                           for c, fl in zip(bills, f))
            M[i][j] += weight * tot / n
    return M


def capacity(states, cap):
    return [min(s.n - 3, cap) for s in states]


def solve(A, b):
    """Gaussian elimination with partial pivoting. Returns None if singular."""
    n = len(A)
    M = [list(r) + [bv] for r, bv in zip(A, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        if abs(M[p][c]) < 1e-300:
            return None
        M[c], M[p] = M[p], M[c]
        piv = M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / piv
            if f:
                Mr, Mc = M[r], M[c]
                for cc in range(c, n + 1):
                    Mr[cc] -= f * Mc[cc]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - fsum(M[r][cc] * x[cc] for cc in range(r + 1, n))) / M[r][r]
    return x


def subcritical(M):
    """True iff the spectral radius is below one (irreducible nonnegative M):
    then (I - M) y = 1 has a strictly positive solution, and not otherwise."""
    k = len(M)
    A = [[(1.0 if a == b else 0.0) - M[a][b] for b in range(k)] for a in range(k)]
    y = solve(A, [1.0] * k)
    return y is not None and min(y) > 0


def perron_left(M):
    """Left Perron vector of M (spectral radius one), normalised to sum one."""
    k = len(M)
    A = [[M[b][a] - (1.0 if a == b else 0.0) for b in range(k)] for a in range(k)]
    A[-1] = [1.0] * k
    pi = solve(A, [0.0] * (k - 1) + [1.0])
    return pi


def critical(name, cap, regime="U", lam=0.0, lo=1.0, hi=400.0, rel=1e-12):
    """Primary ceiling P: harvest H_c at which the spectral radius is one."""
    states = arm(name)[0]
    c = capacity(states, cap)
    if not subcritical(matrix(name, [lo * ci for ci in c], regime, lam)):
        raise ValueError("lower bracket not subcritical")
    if subcritical(matrix(name, [hi * ci for ci in c], regime, lam)):
        raise ValueError("upper bracket still subcritical")
    while hi - lo > rel * hi:
        mid = 0.5 * (lo + hi)
        if subcritical(matrix(name, [mid * ci for ci in c], regime, lam)):
            lo = mid
        else:
            hi = mid
    h = 0.5 * (lo + hi)
    pi = perron_left(matrix(name, [h * ci for ci in c], regime, lam))
    load = fsum(p * ci for p, ci in zip(pi, c))
    return dict(H_c=h, pi=pi, inv_N=h * load)   # N* = Phi / inv_N


def critical_equal(name, cap, harvest=15.0, regime="U", lam=0.0, rel=1e-12):
    """Sensitivity ceiling E: maximum min(H c_n, phi); phi_c where the radius is one."""
    states = arm(name)[0]
    c = capacity(states, cap)
    top = harvest * max(c)
    lo, hi = 1.0, top
    f = lambda phi: [min(harvest * ci, phi) for ci in c]
    if subcritical(matrix(name, f(hi), regime, lam)):
        raise ValueError("no equilibrium below the uncrowded harvest")
    while hi - lo > rel * hi:
        mid = 0.5 * (lo + hi)
        if subcritical(matrix(name, f(mid), regime, lam)):
            lo = mid
        else:
            hi = mid
    phi = 0.5 * (lo + hi)
    pi = perron_left(matrix(name, f(phi), regime, lam))
    load = fsum(p * m for p, m in zip(pi, f(phi)))
    return dict(phi_c=phi, pi=pi, inv_N=load)


# ---------------------------------------------------------------- summaries
def composite(n):
    return any(n % d == 0 for d in range(2, n))


def summary(name, res):
    states = arm(name)[0]
    pi = res["pi"]
    by_size = {n: fsum(p for p, s in zip(pi, states) if s.n == n) for n in SIZES}
    out = dict(composite_share=fsum(v for n, v in by_size.items() if composite(n)),
               by_size=by_size)
    at15 = [(s.code, p) for s, p in zip(states, pi) if s.n == 15]
    tot15 = fsum(p for _, p in at15)
    # A charge can leave no 15-site networks in the equilibrium mix: shares undefined.
    out["share_within_15"] = {code: (p / tot15 if tot15 > 0 else float("nan")) for code, p in at15}
    return out


def simulate(name, cap, harvest, phi_total=1e4, generations=3000, regime="U", lam=0.0):
    """Direct ceiling dynamics from one 17-site ring: x_{t+1} = x_t M(s_t H)."""
    states = arm(name)[0]
    c = capacity(states, cap)
    x = [float((s.n, s.code) == (17, 0)) for s in states]
    s = 1.0
    for _ in range(generations):
        demand = harvest * fsum(xi * ci for xi, ci in zip(x, c))
        s = min(1.0, phi_total / demand) if demand > 0 else 1.0
        M = matrix(name, [s * harvest * ci for ci in c], regime, lam)
        x = [fsum(x[i] * M[i][j] for i in range(len(x))) for j in range(len(x))]
    return s * harvest, x
