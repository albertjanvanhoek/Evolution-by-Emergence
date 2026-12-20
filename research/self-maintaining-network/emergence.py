"""Amendment 2 (see AMENDMENT_2.md): can slack, innovation and collaboration emerge?

Run:  python emergence.py           (needs numpy; a few minutes)
      python emergence.py --check   (physics and bookkeeping checks only)

Writes emergence_results.json.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- the world
N = 12


def _grid(n):
    e = []
    for r in range(n):
        for c in range(n):
            i = r * n + c
            if c + 1 < n:
                e.append((i, i + 1))
            if r + 1 < n:
                e.append((i, i + n))
    return np.array(e, dtype=int)


EDGES = _grid(N)
M = len(EDGES)
V = N * N
EA, EB = EDGES[:, 0], EDGES[:, 1]
EA_L, EB_L = EA.tolist(), EB.tolist()
INC = [[] for _ in range(V)]
for _k, (_a, _b) in enumerate(EDGES):
    INC[_a].append(_k)
    INC[_b].append(_k)
INC = [np.array(x, dtype=int) for x in INC]

DEFAULTS = dict(
    u=2.0, delta=0.5, beta=0.5, pi=3.0, arrival=0.5, life=50.0, dmin=2, dmax=8,
    season_rate=0.01, season_len=15.0, season_factor=0.3, leak=0.01, eta=0.2,
    reserve_t=5.0, seed_c=0.2, c_dead=1e-3, patience=10.0, dt=0.1, T=400.0, b0=20.0,
    rule="efficient", storage=True, homes=((5, 5),), mode="solo", premium=0.1,
    debt_limit=5.0, defector=None, forced_season=None, fork_at=None, fork=None,
)


def node(r, c):
    return r * N + c


def manhattan(a, b):
    return abs(a // N - b // N) + abs(a % N - b % N)


# ---------------------------------------------------------------- physics
def components(acc):
    parent = list(range(V))

    def find(x):
        r = x
        while parent[r] != r:
            r = parent[r]
        while parent[x] != r:
            parent[x], x = r, parent[x]
        return r

    for k in acc:
        ra, rb = find(EA_L[k]), find(EB_L[k])
        if ra != rb:
            parent[ra] = rb
    return np.array([find(x) for x in range(V)])


def solve_flows(acc, C, pairs):
    """Unit flow for each (s, t) pair over the edges in acc with conductance C.

    Returns per-pair edge flows (len(pairs) x M, positive from EA to EB),
    resistances R (inf if not connected) and a served mask.
    """
    out_q = np.zeros((len(pairs), M))
    R = np.full(len(pairs), np.inf)
    ok = np.zeros(len(pairs), dtype=bool)
    if len(pairs) == 0 or len(acc) == 0:
        return out_q, R, ok
    lab = components(acc)
    groups = {}
    for j, (s, t) in enumerate(pairs):
        if lab[s] == lab[t]:
            groups.setdefault(lab[s], []).append(j)
    for root, js in groups.items():
        ce = acc[lab[EA[acc]] == root]
        nodes = np.unique(np.concatenate([EA[ce], EB[ce]]))
        idx = -np.ones(V, dtype=int)
        idx[nodes] = np.arange(len(nodes))
        a, b, c = idx[EA[ce]], idx[EB[ce]], C[ce]
        n = len(nodes)
        L = np.zeros((n, n))
        np.add.at(L, (a, a), c)
        np.add.at(L, (b, b), c)
        np.add.at(L, (a, b), -c)
        np.add.at(L, (b, a), -c)
        rhs = np.zeros((n, len(js)))
        for col, j in enumerate(js):
            s, t = pairs[j]
            rhs[idx[s], col] += 1.0
            rhs[idx[t], col] -= 1.0
        x = np.zeros((n, len(js)))
        x[:-1] = np.linalg.solve(L[:-1, :-1], rhs[:-1])
        q = c[:, None] * (x[a] - x[b])
        for col, j in enumerate(js):
            s, t = pairs[j]
            out_q[j, ce] = q[:, col]
            R[j] = x[idx[s], col] - x[idx[t], col]
            ok[j] = True
    return out_q, R, ok


# ---------------------------------------------------------------- one run
def run(params: dict, seed: int, record_every: float = 1.0) -> dict:
    p = {**DEFAULTS, **params}
    rng = np.random.default_rng(seed)
    dt, T = p["dt"], p["T"]
    n_steps = int(round(T / dt))
    rec_steps = max(1, int(round(record_every / dt)))
    homes = [node(*h) for h in p["homes"]]
    K = len(homes)

    C = np.zeros(M)
    owner = -np.ones(M, dtype=int)
    for i, h in enumerate(homes):
        for k in INC[h]:
            if owner[k] == -1:
                C[k], owner[k] = 0.5, i
    B = np.full(K, float(p["b0"]))
    alive = np.ones(K, dtype=bool)
    access = np.eye(K, dtype=bool) if p["mode"] == "solo" else np.ones((K, K), dtype=bool)
    debt = np.zeros((K, K))  # debt[i, k]: unpaid amount i owes k

    seasons = []
    if p["season_rate"] > 0:
        t0 = rng.exponential(1 / p["season_rate"])
        while t0 < T:
            seasons.append((t0, t0 + p["season_len"]))
            t0 += p["season_len"] + rng.exponential(1 / p["season_rate"])
    if p["forced_season"] is not None:
        seasons.append((p["forced_season"][0], p["forced_season"][0] + p["forced_season"][1]))

    jobs = []
    books = {k: np.zeros(K) for k in ("revenue", "diss", "upkeep", "explore", "leak", "discard", "t_in", "t_out")}
    unpaid_total = 0.0
    series = []

    for step in range(n_steps):
        t = step * dt
        q = dict(p)
        if p["fork_at"] is not None and t >= p["fork_at"]:
            q.update(p["fork"])
        f = p["season_factor"] if any(a <= t < b for a, b in seasons) else 1.0

        # jobs arrive and expire
        for _ in range(rng.poisson(p["arrival"] * dt)):
            s = int(rng.integers(V))
            while True:
                e = int(rng.integers(V))
                d = manhattan(s, e)
                if p["dmin"] <= d <= p["dmax"]:
                    break
            jobs.append(dict(s=s, t=e, d=d, pay=p["pi"] * d, end=t + rng.exponential(p["life"]), lost=0.0))
        jobs = [j for j in jobs if j["end"] > t and j["lost"] <= p["patience"]]

        active = C > p["c_dead"]
        # sellers: holder of the strongest active link at the job's start
        sell = []
        for j in jobs:
            ks = INC[j["s"]]
            ks = ks[active[ks] & (owner[ks] >= 0)]
            if len(ks) == 0:
                sell.append(-1)
                continue
            k = ks[np.argmax(C[ks])]
            sell.append(int(owner[k]) if alive[owner[k]] else -1)

        # flows, per seller over the links it may use
        Qj = np.zeros((len(jobs), M))
        Rj = np.full(len(jobs), np.inf)
        served = np.zeros(len(jobs), dtype=bool)
        for i in range(K):
            js = [n for n, s_ in enumerate(sell) if s_ == i]
            if not js or not alive[i]:
                continue
            allowed = np.where(access[:, i] & alive)[0]
            acc = np.where(active & np.isin(owner, allowed))[0]
            qq, rr, ok = solve_flows(acc, C, [(jobs[n]["s"], jobs[n]["t"]) for n in js])
            for col, n in enumerate(js):
                Qj[n], Rj[n], served[n] = qq[col], rr[col], ok[col]
        # volume: a job is served at the flow x that maximises pay*x - R*x^2 (x <= 1),
        # so no job is carried at a loss (smoke-test change, see AMENDMENT_2.md)
        vol = np.zeros(len(jobs))
        for n, j in enumerate(jobs):
            if served[n] and Rj[n] > 0:
                vol[n] = min(1.0, j["pay"] * f / (2.0 * Rj[n]))
        Qj *= vol[:, None]
        Q = Qj.sum(axis=0)
        with np.errstate(divide="ignore", invalid="ignore"):
            diss_e = np.where(C > 0, Q ** 2 / np.where(C > 0, C, 1.0), 0.0)

        # rebuild requests
        if q["rule"] == "efficient":
            with np.errstate(divide="ignore", invalid="ignore"):
                grad = np.where(C > 0, Q ** 2 / np.where(C > 0, C, 1.0) ** 2, 0.0)
            r_req = C * np.maximum(0.0, q["delta"] + q["beta"] * (grad - q["u"] * q["delta"]))
            r_req = np.minimum(r_req, C * (q["delta"] + 1.0))
        else:  # the first run's rule
            phi = np.where(owner >= 0, (B[np.maximum(owner, 0)] / (2.0 + B[np.maximum(owner, 0)])), 0.0)
            r_req = np.where(C > 0, phi * np.abs(Q) ** (4.0 / 3.0), 0.0)

        # money: revenue to sellers
        rev = np.zeros(K)
        for n, j in enumerate(jobs):
            if served[n]:
                rev[sell[n]] += j["pay"] * f * vol[n]
        B += rev * dt
        books["revenue"] += rev * dt

        # transfers: seller pays each carrier its cost (dissipation + upkeep caused) plus premium
        owe = np.zeros((K, K))
        if p["mode"] != "solo" and served.any():
            absq = np.abs(Qj)
            tot_abs = absq.sum(axis=0)
            with np.errstate(divide="ignore", invalid="ignore"):
                share = np.where(tot_abs > 0, absq / np.where(tot_abs > 0, tot_abs, 1.0), 0.0)
                dj = np.where(C > 0, Qj * Q / np.where(C > 0, C, 1.0), 0.0)
            upk_e = q["u"] * r_req
            for n in np.where(served)[0]:
                i = sell[n]
                cost_e = np.maximum(dj[n], 0.0) + upk_e * share[n]
                for k in range(K):
                    if k != i:
                        owe[i, k] += (1 + p["premium"]) * cost_e[owner == k].sum() * dt
        paid = np.zeros((K, K))
        for i in range(K):
            want = owe[i].sum()
            if want <= 0:
                continue
            frac = 0.0 if (p["defector"] is not None and i == p["defector"]) else min(1.0, B[i] / want)
            paid[i] = owe[i] * frac
            debt[i] += owe[i] - paid[i]
            unpaid_total += (owe[i] - paid[i]).sum()
            B[i] -= paid[i].sum()
        B += paid.sum(axis=0)
        books["t_out"] += paid.sum(axis=1)
        books["t_in"] += paid.sum(axis=0)
        if p["mode"] == "policed":
            access &= ~(debt.T > p["debt_limit"])  # k shuts out i once debt[i, k] > limit
            np.fill_diagonal(access, True)

        # dissipation on own links
        diss_k = np.array([diss_e[owner == k].sum() for k in range(K)]) * dt
        pay_d = np.minimum(diss_k, B)
        B -= pay_d
        books["diss"] += pay_d

        # upkeep, throttled by the balance
        cost_k = np.array([q["u"] * r_req[owner == k].sum() for k in range(K)]) * dt
        scale = np.ones(K)
        for k in range(K):
            if cost_k[k] > B[k]:
                scale[k] = B[k] / cost_k[k] if cost_k[k] > 0 else 0.0
        spend = cost_k * scale
        B -= spend
        books["upkeep"] += spend
        r_act = r_req * np.where(owner >= 0, scale[np.maximum(owner, 0)], 0.0)
        reserve = q["reserve_t"] * cost_k / dt + 1.0

        # storing slack
        if q["storage"]:
            lk = B * q["leak"] * dt
            B -= lk
            books["leak"] += lk
        else:
            over = np.maximum(0.0, B - reserve)
            B -= over
            books["discard"] += over

        # exploration from slack
        seed_cost = q["u"] * q["seed_c"]
        for k in range(K):
            if not alive[k] or q["eta"] <= 0 or B[k] <= reserve[k]:
                continue
            budget = q["eta"] * (B[k] - reserve[k]) * dt
            n_new = int(budget // seed_cost) + (1 if rng.random() < (budget % seed_cost) / seed_cost else 0)
            if n_new == 0:
                continue
            mine = (owner == k) & active
            touched = np.zeros(V, dtype=bool)
            touched[EA[mine]] = True
            touched[EB[mine]] = True
            if not touched.any():
                touched[homes[k]] = True
            free = np.where((owner == -1) & (touched[EA] | touched[EB]))[0]
            if len(free) == 0:
                continue
            pick = rng.choice(free, size=min(n_new, len(free)), replace=False)
            C[pick], owner[pick] = q["seed_c"], k
            B[k] -= seed_cost * len(pick)
            books["explore"][k] += seed_cost * len(pick)

        # links wear and are rebuilt
        C = C + (r_act - q["delta"] * C) * dt
        dead = C < p["c_dead"]
        C[dead], owner[dead] = 0.0, -1

        # death
        for k in range(K):
            if alive[k] and C[owner == k].sum() < 0.01 and B[k] < seed_cost:
                alive[k] = False
                C[owner == k], owner[owner == k] = 0.0, -1

        if step % rec_steps == 0:
            reach = []
            for k in range(K):
                mine = (owner == k) & (C > p["c_dead"])
                tch = np.zeros(V, dtype=bool)
                tch[EA[mine]] = True
                tch[EB[mine]] = True
                reach.append(int(tch.sum()))
            series.append(dict(
                t=round(t, 2), season=f < 1.0, B=np.round(B, 3).tolist(), alive=alive.tolist(),
                conductance=[round(float(C[owner == k].sum()), 3) for k in range(K)], reach=reach,
                served=[int(sum(1 for n in range(len(jobs)) if served[n] and sell[n] == k)) for k in range(K)],
                revenue=np.round(rev, 3).tolist(), open_jobs=len(jobs),
            ))

    return dict(params={k: v for k, v in p.items() if k != "fork"} | {"fork": p["fork"]}, seed=seed,
                books={k: np.round(v, 4).tolist() for k, v in books.items()}, final_B=np.round(B, 4).tolist(),
                alive=alive.tolist(), unpaid_total=round(unpaid_total, 4), debt=np.round(debt, 3).tolist(),
                access=access.tolist(), series=series)


# ---------------------------------------------------------------- checks
def checks() -> list[str]:
    out = []
    rng = np.random.default_rng(7)
    C = rng.uniform(0.1, 2.0, M)
    acc = np.arange(M)
    pairs = [(node(0, 0), node(11, 11)), (node(3, 4), node(8, 2))]
    q, R, ok = solve_flows(acc, C, pairs)
    for j, (s, t) in enumerate(pairs):
        net = np.zeros(V)
        np.add.at(net, EA, q[j])
        np.add.at(net, EB, -q[j])
        want = np.zeros(V)
        want[s], want[t] = 1.0, -1.0
        assert np.allclose(net, want, atol=1e-9), "flow is not conserved"
        assert math.isclose(R[j], float((q[j] ** 2 / C).sum()), rel_tol=1e-9), "R differs from dissipation"
    out.append("flow conserved and resistance equals dissipation")
    # a single path: R = d / C
    path = [k for k in range(M) if EA[k] // N == 0 and EB[k] // N == 0]
    q, R, ok = solve_flows(np.array(path), np.full(M, 2.0), [(node(0, 0), node(0, 5))])
    assert math.isclose(R[0], 5 / 2.0, rel_tol=1e-12)
    out.append("series path resistance correct")
    # bookkeeping: every unit of energy is accounted for
    for mode, extra in (("solo", {}), ("open", {}), ("policed", dict(defector=0))):
        res = run(dict(T=60.0, homes=((3, 3), (3, 8), (8, 3), (8, 8)), mode=mode, **extra), seed=1)
        bk = {k: np.array(v) for k, v in res["books"].items()}
        lhs = np.array(res["final_B"]) - DEFAULTS["b0"]
        rhs = bk["revenue"] + bk["t_in"] - bk["t_out"] - bk["diss"] - bk["upkeep"] - bk["explore"] - bk["leak"] - bk["discard"]
        assert np.allclose(lhs, rhs, atol=1e-6), f"energy books do not close in mode {mode}"
    out.append("energy books close in solo, open and policed")
    return out


# ---------------------------------------------------------------- experiments
FOUR = ((3, 3), (3, 8), (8, 3), (8, 8))
SEEDS = range(5)


def experiments():
    runs = []
    for s in SEEDS:  # A1
        for rule in ("efficient", "first_run"):
            runs.append(("A1", rule, run(dict(rule=rule), s)))
    for s in SEEDS:  # A2
        for storage in (True, False):
            runs.append(("A2", "store" if storage else "no_store",
                         run(dict(season_rate=0.0, forced_season=(210.0, 30.0), fork_at=200.0,
                                  fork=dict(eta=0.0, storage=storage)), s)))
    for s in SEEDS:  # A3
        for eta in (0.0, 0.05, 0.2, 0.5):
            runs.append(("A3", f"eta={eta}", run(dict(eta=eta), s)))
    for s in SEEDS:  # B
        for pi in (2.2, 3.0, 4.0):
            runs.append(("B", f"pi={pi}", run(dict(pi=pi), s)))
    for s in SEEDS:  # C
        for mode, extra in (("solo", {}), ("open", {}), ("open_defector", dict(defector=0)),
                            ("policed", dict(defector=0))):
            m = "open" if mode == "open_defector" else mode
            runs.append(("C", mode, run(dict(homes=FOUR, mode=m, **extra), s)))
    return runs


def main():
    t0 = time.time()
    c = checks()
    print("Checks:", "; ".join(c), flush=True)
    if "--check" in sys.argv:
        return
    runs = experiments()
    out = dict(amendment="AMENDMENT_2.md", checks=c, defaults={k: v for k, v in DEFAULTS.items()},
               runs=[dict(test=a, arm=b, **r) for a, b, r in runs], elapsed_seconds=round(time.time() - t0, 1))
    (HERE / "emergence_results.json").write_text(json.dumps(out, default=lambda x: x if not isinstance(x, tuple) else list(x)))
    print(f"Done: {len(runs)} runs in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
