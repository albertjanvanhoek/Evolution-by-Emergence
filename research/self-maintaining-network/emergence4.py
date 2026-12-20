"""Amendment 4 (see AMENDMENT_4.md): the repaired network model, reruns and the vortex test.

Run:  python emergence4.py --check        regression tests only
      python emergence4.py                tests, then R3, R2 and the vortex test (two processes)
Writes emergence4_results.json (strict JSON).

Repairs against emergence3.py: joint volumes; the sender pays transport losses, split
exactly over jobs; carriers bill realised upkeep; keyed randomness; functioning reported
apart from solvency; an energy residual checked every step.
"""
from __future__ import annotations

import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import copy  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import platform  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from multiprocessing import Pool  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
import scipy  # noqa: E402
from scipy.optimize import minimize  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from emergence import DEFAULTS, EA, EB, EDGES, FOUR, INC, M, N, V, components, manhattan, node, solve_flows  # noqa: E402

DEFAULTS4 = {**DEFAULTS, "tau": 30.0, "defector": None, "rule": "efficient"}
SEEDS = range(20)
TOL = 1e-6


def edge_index(a, b):
    a, b = min(a, b), max(a, b)
    return int(np.where((EA == a) & (EB == b))[0][0])


def held_out_pairs():
    rng = np.random.default_rng(12345)
    out = []
    while len(out) < 30:
        s, t = int(rng.integers(V)), int(rng.integers(V))
        if 2 <= manhattan(s, t) <= 8:
            out.append((s, t))
    return out


HELD = held_out_pairs()


def dispatch(Qs, C, pay, x0=None):
    """Joint volumes: maximise pay.x - x'Gx over 0 <= x <= 1. Returns x and G."""
    with np.errstate(divide="ignore"):
        invC = np.where(C > 0, 1.0 / np.where(C > 0, C, 1.0), 0.0)
    G = (Qs * invC) @ Qs.T
    n = len(pay)
    if x0 is None:
        d = np.maximum(np.diag(G), 1e-12)
        x0 = np.clip(pay / (2 * d), 0, 1)
    res = minimize(lambda x: (x @ G @ x - pay @ x, 2 * G @ x - pay), x0, jac=True, method="L-BFGS-B",
                   bounds=[(0.0, 1.0)] * n, options=dict(ftol=1e-15, gtol=1e-12, maxiter=1000))
    return np.clip(res.x, 0.0, 1.0), G


class Sim:
    def __init__(self, params: dict, seed: int):
        p = {**DEFAULTS4, **params}
        self.p, self.seed = p, seed
        self.world = np.random.default_rng(seed)
        self.dt = p["dt"]
        self.homes = [node(*h) for h in p["homes"]]
        K = self.K = len(self.homes)
        self.seat = int(np.random.default_rng(seed + 7_000_001).integers(K))
        self.defector = self.seat if p["defector"] == "random" else None
        self.C, self.mem = np.zeros(M), np.zeros(M)
        self.owner = -np.ones(M, dtype=int)
        for i, h in enumerate(self.homes):
            for k in INC[h]:
                if self.owner[k] == -1:
                    self.C[k], self.owner[k] = 0.5, i
        self.B = np.full(K, float(p["b0"]))
        self.alive = np.ones(K, dtype=bool)
        self.access = np.eye(K, dtype=bool) if p["mode"] == "solo" else np.ones((K, K), dtype=bool)
        self.debt = np.zeros((K, K))
        self.seasons = []
        if p["season_rate"] > 0:
            t0 = self.world.exponential(1 / p["season_rate"])
            while t0 < p["T"]:
                self.seasons.append((t0, t0 + p["season_len"]))
                t0 += p["season_len"] + self.world.exponential(1 / p["season_rate"])
        if p["forced_season"] is not None:
            a, ln = p["forced_season"]
            self.seasons.append((a, a + ln))
        self.jobs, self.next_id = [], 0
        self.vol_prev = {}
        self.books = {k: np.zeros(K) for k in ("revenue", "loss_paid", "upkeep", "explore", "leak", "discard", "t_in", "t_out")}
        self.physical_loss = 0.0
        self.shortfall = 0.0
        self.max_identity_gap = 0.0
        self.fingerprint, self.arrivals = 0, 0
        self.step_i = 0
        self.last_served_t = np.full(K, -1e9)
        self.contracts = [set() for _ in range(K)]
        self.last_cost = np.zeros(K)
        self.series = []
        self.cum = {k: np.zeros(K) for k in ("net_income", "explore", "volume")}

    # ---------------------------------------------------------------- one step
    def step(self):
        p, dt, K = self.p, self.dt, self.K
        t = self.step_i * dt
        q = dict(p)
        if p["fork_at"] is not None and t >= p["fork_at"]:
            q.update(p["fork"])
        f = p["season_factor"] if any(a <= t < b for a, b in self.seasons) else 1.0
        order = np.random.default_rng([self.seed, 2, self.step_i]).permutation(K)
        B0 = self.B.copy()

        for _ in range(self.world.poisson(p["arrival"] * dt)):
            s = int(self.world.integers(V))
            while True:
                e = int(self.world.integers(V))
                d = manhattan(s, e)
                if p["dmin"] <= d <= p["dmax"]:
                    break
            end = t + self.world.exponential(p["life"])
            self.jobs.append(dict(id=self.next_id, s=s, t=e, pay=p["pi"] * d, end=end))
            self.next_id += 1
            self.fingerprint = (self.fingerprint * 1_000_003 + s * V + e + int(end * 1000)) % (2 ** 61 - 1)
            self.arrivals += 1
        self.jobs = [j for j in self.jobs if j["end"] > t]
        jobs = self.jobs
        C, owner = self.C, self.owner
        active = C > p["c_dead"]

        sell = []
        for j in jobs:
            ks = INC[j["s"]]
            ks = ks[active[ks] & (owner[ks] >= 0)]
            if len(ks) == 0:
                sell.append(-1)
                continue
            k = ks[np.argmax(C[ks])]
            sell.append(int(owner[k]) if self.alive[owner[k]] else -1)

        Qunit = np.zeros((len(jobs), M))
        served = np.zeros(len(jobs), dtype=bool)
        for i in order:
            js = [n for n, s_ in enumerate(sell) if s_ == i]
            if not js or not self.alive[i]:
                continue
            allowed = np.where(self.access[:, i] & self.alive)[0]
            acc = np.where(active & np.isin(owner, allowed))[0]
            qq, rr, ok = solve_flows(acc, C, [(jobs[n]["s"], jobs[n]["t"]) for n in js])
            for col, n in enumerate(js):
                Qunit[n], served[n] = qq[col], ok[col]

        S = np.where(served)[0]
        x = np.zeros(len(jobs))
        if len(S):
            pay = np.array([f * jobs[n]["pay"] for n in S])
            x0 = np.array([self.vol_prev.get(jobs[n]["id"], np.nan) for n in S])
            x0 = None if np.isnan(x0).any() else x0
            xs, _ = dispatch(Qunit[S], C, pay, x0)
            x[S] = xs
        self.vol_prev = {jobs[n]["id"]: x[n] for n in S}
        Qj = Qunit * x[:, None]
        Q = Qj.sum(axis=0)
        with np.errstate(divide="ignore", invalid="ignore"):
            invC = np.where(C > 0, 1.0 / np.where(C > 0, C, 1.0), 0.0)
        loss_e = Q * Q * invC
        phys = float(loss_e.sum()) * dt
        self.physical_loss += phys

        # revenue to sellers, then each seller pays its jobs' exact share of the loss
        rev = np.zeros(K)
        job_loss = (Qj * (Q * invC)).sum(axis=1)  # identity: sums to loss_e.sum()
        owed_loss = np.zeros(K)
        for n in S:
            rev[sell[n]] += f * jobs[n]["pay"] * x[n]
            owed_loss[sell[n]] += job_loss[n]
        self.B += rev * dt
        self.books["revenue"] += rev * dt
        owed = owed_loss * dt
        # a positive share is paid from the balance (which already holds this step's revenue);
        # a negative share (the job reduces the loss) is a credit
        pay_loss = np.where(owed > 0, np.minimum(owed, np.maximum(self.B, 0.0)), owed)
        self.shortfall += float(np.maximum(owed - pay_loss, 0.0).sum())
        self.B -= pay_loss
        self.books["loss_paid"] += pay_loss

        # memory and rebuild requests (variant 3b: keep without growing)
        grad = Q * Q * invC * invC
        if q["tau"] > 0:
            self.mem += (grad - self.mem) * (1.0 - np.exp(-dt / q["tau"]))
        if q["rule"] == "efficient":
            r_req = C * np.maximum(0.0, q["delta"] + q["beta"] * (grad - q["u"] * q["delta"]))
            r_req = np.minimum(r_req, C * (q["delta"] + 1.0))
            if q["tau"] > 0:
                r_req = np.where(self.mem > q["u"] * q["delta"], np.maximum(r_req, q["delta"] * C), r_req)
        else:  # the first run's rule
            phi = np.where(owner >= 0, self.B[np.maximum(owner, 0)] / (2.0 + self.B[np.maximum(owner, 0)]), 0.0)
            r_req = np.where(C > 0, phi * np.abs(Q) ** (4.0 / 3.0), 0.0)

        # owners pay upkeep, throttled by the balance
        cost_k = np.array([q["u"] * r_req[owner == k].sum() for k in range(K)]) * dt
        scale = np.ones(K)
        for k in range(K):
            if cost_k[k] > self.B[k]:
                scale[k] = max(self.B[k], 0.0) / cost_k[k] if cost_k[k] > 0 else 0.0
        spend = cost_k * scale
        self.B -= spend
        self.books["upkeep"] += spend
        r_act = r_req * np.where(owner >= 0, scale[np.maximum(owner, 0)], 0.0)
        uk_e = q["u"] * r_act * dt
        reserve = q["reserve_t"] * cost_k / dt + 1.0
        self.last_cost = cost_k / dt

        # sellers owe carriers their realised upkeep share, plus the premium
        owe = np.zeros((K, K))
        if p["mode"] != "solo" and len(S):
            absq = np.abs(Qj[S])
            tot = absq.sum(axis=0)
            share = np.where(tot > 0, absq / np.where(tot > 0, tot, 1.0), 0.0)
            for row, n in enumerate(S):
                i = sell[n]
                c_e = uk_e * share[row]
                for k in range(K):
                    if k != i:
                        owe[i, k] += (1 + p["premium"]) * c_e[owner == k].sum()
        paid = np.zeros((K, K))
        for i in order:
            want = owe[i].sum()
            if want <= 0:
                continue
            frac = 0.0 if (self.defector is not None and i == self.defector) else min(1.0, max(self.B[i], 0) / want)
            paid[i] = owe[i] * frac
            self.debt[i] += owe[i] - paid[i]
            self.B[i] -= paid[i].sum()
        self.B += paid.sum(axis=0)
        self.books["t_out"] += paid.sum(axis=1)
        self.books["t_in"] += paid.sum(axis=0)
        if p["mode"] == "policed":
            self.access &= ~(self.debt.T > p["debt_limit"])
            np.fill_diagonal(self.access, True)

        if q["storage"]:
            lk = self.B * q["leak"] * dt
            self.B -= lk
            self.books["leak"] += lk
        else:
            over = np.maximum(0.0, self.B - reserve)
            self.B -= over
            self.books["discard"] += over

        # exploration, keyed by seed, step and network
        seed_cost = q["u"] * q["seed_c"]
        ex = np.zeros(K)
        for k in order:
            if not self.alive[k] or q["eta"] <= 0 or self.B[k] <= reserve[k]:
                continue
            g = np.random.default_rng([self.seed, 3, self.step_i, int(k)])
            budget = q["eta"] * (self.B[k] - reserve[k]) * dt
            n_new = int(budget // seed_cost) + (1 if g.random() < (budget % seed_cost) / seed_cost else 0)
            prio = g.random(M)
            if n_new == 0:
                continue
            n_new = self._seed_links(k, n_new, prio, q)
            ex[k] = seed_cost * n_new
        self.B -= ex
        self.books["explore"] += ex

        self.C = C + (r_act - q["delta"] * C) * dt
        dead = self.C < p["c_dead"]
        self.C[dead], self.owner[dead], self.mem[dead] = 0.0, -1, 0.0
        for k in range(K):
            if self.alive[k] and self.C[self.owner == k].sum() < 0.01 and self.B[k] < seed_cost:
                self.alive[k] = False
                gone = self.owner == k
                self.C[gone], self.owner[gone], self.mem[gone] = 0.0, -1, 0.0

        vol = np.zeros(K)
        for n in S:
            if x[n] > 1e-12:
                vol[sell[n]] += x[n]
                self.contracts[sell[n]].add(jobs[n]["id"])
        self.last_served_t[vol > 0] = t
        net = rev * dt - pay_loss - spend + paid.sum(axis=0) - paid.sum(axis=1)
        self.cum["net_income"] += net
        self.cum["explore"] += ex
        self.cum["volume"] += vol * dt

        # identity: change in balances equals the books of this step
        delta_books = rev * dt - pay_loss - spend + paid.sum(axis=0) - paid.sum(axis=1) - ex
        delta_books -= (self.books["leak"] - getattr(self, "_leak_prev", 0)) + (self.books["discard"] - getattr(self, "_disc_prev", 0))
        self._leak_prev, self._disc_prev = self.books["leak"].copy(), self.books["discard"].copy()
        self.max_identity_gap = max(self.max_identity_gap, float(np.abs((self.B - B0) - delta_books).max()))

        unmet = int(sum(1 for n in range(len(jobs)) if not (served[n] and x[n] > 1e-12)))
        if self.step_i % int(round(1.0 / dt)) == 0:
            self.series.append(dict(
                # state at the end of this step
                t=round(t + dt, 2), season=f < 1.0, B=self.B.round(4).tolist(),
                conductance=[round(float(self.C[self.owner == k].sum()), 4) for k in range(K)],
                reach=[self._reach(k) for k in range(K)], volume=vol.round(5).tolist(),
                served=[int(sum(1 for n in S if sell[n] == k and x[n] > 1e-12)) for k in range(K)],
                unmet=unmet, loss=round(phys / dt, 5)))
        self.step_i += 1

    def _seed_links(self, k, n_new, prio, q):
        mine = (self.owner == k) & (self.C > self.p["c_dead"])
        touched = np.zeros(V, dtype=bool)
        touched[EA[mine]] = True
        touched[EB[mine]] = True
        if not touched.any():
            touched[self.homes[k]] = True
        free = np.where((self.owner == -1) & (touched[EA] | touched[EB]))[0]
        if len(free) == 0:
            return 0
        pick = free[np.argsort(-prio[free])][:n_new]
        self.C[pick], self.owner[pick], self.mem[pick] = q["seed_c"], k, 0.0
        return len(pick)

    def _reach(self, k):
        mine = (self.owner == k) & (self.C > self.p["c_dead"])
        tch = np.zeros(V, dtype=bool)
        tch[EA[mine]] = True
        tch[EB[mine]] = True
        return int(tch.sum())

    def connected_reach(self, k):
        mine = np.where((self.owner == k) & (self.C > self.p["c_dead"]))[0]
        if len(mine) == 0:
            return 0
        lab = components(mine)
        nodes = np.unique(np.concatenate([EA[mine], EB[mine]]))
        roots, counts = np.unique(lab[nodes], return_counts=True)
        return int(counts.max())

    def held_reach(self, k):
        mine = np.where((self.owner == k) & (self.C > self.p["c_dead"]))[0]
        _, R, ok = solve_flows(mine, self.C, HELD)
        cond = np.where(ok, 1.0 / np.where(ok, R, 1.0), 0.0)
        return float(ok.mean()), float(cond.mean())

    def run_until(self, t_end):
        while self.step_i * self.dt < t_end - 1e-9:
            self.step()

    def summary(self):
        p, K = self.p, self.K
        t_end = self.step_i * self.dt
        owns = np.array([bool(((self.owner == k) & (self.C > p["c_dead"])).any()) for k in range(K)])
        serves = self.last_served_t >= t_end - 10.0
        books = {k: v.tolist() for k, v in self.books.items()}
        resid = (self.B - p["b0"]) - (self.books["revenue"] - self.books["loss_paid"] - self.books["upkeep"]
                                      - self.books["explore"] - self.books["leak"] - self.books["discard"]
                                      + self.books["t_in"] - self.books["t_out"])
        return dict(seed=self.seed, seat=self.seat, defector=self.defector, world_fingerprint=self.fingerprint,
                    arrivals=self.arrivals, seasons=[list(s) for s in self.seasons], books=books,
                    final_B=self.B.tolist(), final_conductance=[float(self.C[self.owner == k].sum()) for k in range(K)],
                    solvent=(self.B > 1e-9).tolist(), owns_links=owns.tolist(), serves=serves.tolist(),
                    functioning=(owns & serves).tolist(), alive_flag=self.alive.tolist(),
                    contracts=[len(c) for c in self.contracts], volume_total=self.cum["volume"].tolist(),
                    connected_reach=[self.connected_reach(k) for k in range(K)],
                    physical_loss=self.physical_loss, shortfall=self.shortfall, max_identity_gap=self.max_identity_gap,
                    books_residual=float(np.abs(resid).max()), unpaid_debt=float(self.debt.sum()),
                    series=self.series)


def run4(params, seed):
    sim = Sim(params, seed)
    sim.run_until(sim.p["T"])
    return sim.summary()


# ---------------------------------------------------------------- regression tests
def _path_sim(mode="open", K=2):
    s = Sim(dict(homes=FOUR[:K], mode=mode, arrival=0.0, season_rate=0.0, eta=0.0, T=1.0), seed=0)
    s.C[:], s.owner[:] = 0.0, -1
    return s


def checks():
    out = []
    # one job on a 3-link path of unit conductance: R = 3
    path = [edge_index(node(0, c), node(0, c + 1)) for c in range(3)]
    C = np.zeros(M)
    C[path] = 1.0
    qq, R, ok = solve_flows(np.array(path), C, [(node(0, 0), node(0, 3))])
    for pay in (6.0, 3.0):
        x, _ = dispatch(qq, C, np.array([pay]))
        assert abs(x[0] - min(1.0, pay / (2 * R[0]))) < 1e-7, (pay, x, R)
    out.append("one job: volume = min(1, p/2R)")
    # three identical jobs on a 2-link series path, conductance 0.2 each (R = 10), pay 6
    path2 = path[:2]
    C2 = np.zeros(M)
    C2[path2] = 0.2
    qq, R, ok = solve_flows(np.array(path2), C2, [(node(0, 0), node(0, 2))] * 3)
    x, G = dispatch(qq, C2, np.array([6.0, 6.0, 6.0]))
    Q = (qq * x[:, None]).sum(axis=0)
    invC = np.where(C2 > 0, 1 / np.where(C2 > 0, C2, 1), 0)
    loss = float((Q * Q * invC).sum())
    shares = (qq * x[:, None] * (Q * invC)).sum(axis=1)
    assert abs(x.sum() - 0.3) < 1e-6 and 6 * x.sum() >= loss - 1e-9 and np.all(6 * x >= shares - 1e-9)
    assert abs(shares.sum() - loss) < 1e-9
    out.append("three identical jobs: joint volume 0.3, every job's payment covers its loss share")
    # two opposite equal jobs: both at volume 1, zero net flow, zero loss
    qq, R, ok = solve_flows(np.array(path2), C2, [(node(0, 0), node(0, 2)), (node(0, 2), node(0, 0))])
    x, G = dispatch(qq, C2, np.array([6.0, 6.0]))
    Q = (qq * x[:, None]).sum(axis=0)
    assert np.allclose(x, 1.0, atol=1e-7) and np.abs(Q).max() < 1e-9
    out.append("counterflow: both at volume 1, net flow and loss zero")
    # an insolvent carrier: network 0 sells over network 1's links; network 1 has nothing
    s = _path_sim("open")
    e01, e12 = edge_index(node(0, 0), node(0, 1)), edge_index(node(0, 1), node(0, 2))
    e23, e34 = edge_index(node(0, 2), node(0, 3)), edge_index(node(0, 3), node(0, 4))
    s.C[[e01, e12, e23, e34]] = 1.0
    s.owner[[e01, e12]] = 0
    s.owner[[e23, e34]] = 1
    s.B[:] = [20.0, 0.0]
    s.jobs = [dict(id=0, s=node(0, 0), t=node(0, 4), pay=12.0, end=1e9)]
    s.next_id = 1
    s.step()
    assert s.books["loss_paid"][1] == 0.0 and s.shortfall < 1e-12 and s.B[1] >= 0 and s.cum["volume"][0] > 0
    out.append("insolvent carrier: route still used, carrier pays no loss, nothing unfunded")
    # excluded routes: network 1 has shut network 0 out
    s = _path_sim("policed")
    s.C[[e01, e12, e23, e34]] = 1.0
    s.owner[[e01, e12]] = 0
    s.owner[[e23, e34]] = 1
    s.access[1, 0] = False
    s.jobs = [dict(id=0, s=node(0, 0), t=node(0, 4), pay=12.0, end=1e9)]
    s.next_id = 1
    s.step()
    assert s.cum["volume"][0] == 0.0
    out.append("excluded routes: a shut-out network cannot route over its partner's links")
    # energy residual over full short runs in every four-network arm
    for name, arm in ARMS_FOUR.items():
        r = run4(dict(T=60.0, homes=FOUR, **arm), seed=3)
        assert r["shortfall"] < TOL, (name, r["shortfall"])
        assert r["max_identity_gap"] < TOL and r["books_residual"] < TOL, (name, r["max_identity_gap"], r["books_residual"])
        assert abs(r["physical_loss"] - sum(r["books"]["loss_paid"]) - r["shortfall"]) < TOL, name
    out.append("energy residual: zero (within 1e-6) in all six four-network arms; physical loss = funded loss")
    # world histories identical across arms
    fps = {(r["world_fingerprint"], r["arrivals"]) for r in
           (run4(dict(T=30.0, homes=FOUR, **arm), seed=5) for arm in ARMS_FOUR.values())}
    assert len(fps) == 1
    out.append("world history identical across arms")
    return out


# ---------------------------------------------------------------- experiments
ARMS_FOUR = {
    "main": dict(tau=30.0, mode="policed", defector="random"),
    "no_memory": dict(tau=0.0, mode="policed", defector="random"),
    "no_policing": dict(tau=30.0, mode="open", defector="random"),
    "honest_open": dict(tau=30.0, mode="open", defector=None),
    "honest_policed": dict(tau=30.0, mode="policed", defector=None),
    "solo": dict(tau=30.0, mode="solo", defector=None),
}


def job_list():
    jobs = []
    for s in SEEDS:  # R3
        for pi in (3.0, 4.0):
            for arm, tau in (("memory", 30.0), ("no_memory", 0.0)):
                jobs.append(("R3_one", f"pi={pi}", arm, dict(pi=pi, tau=tau), s))
        for arm, tau in (("memory", 30.0), ("no_memory", 0.0)):
            jobs.append(("R3_durability", "pi=3.0", arm, dict(tau=tau, season_rate=0.0, forced_season=(210.0, 30.0),
                                                              fork_at=200.0, fork=dict(eta=0.0)), s))
        for arm, a in ARMS_FOUR.items():
            jobs.append(("R3_four", "pi=3.0", arm, dict(homes=FOUR, **a), s))
        for rule in ("efficient", "first_run"):  # R2
            jobs.append(("R2_rule", "pi=3.0", rule, dict(rule=rule), s))
        for eta in (0.0, 0.05, 0.2, 0.5):
            jobs.append(("R2_eta", "pi=3.0", f"eta={eta}", dict(eta=eta), s))
        for pi in (2.2, 3.0, 4.0):
            jobs.append(("R2_pi", f"pi={pi}", "memory", dict(pi=pi), s))
    return jobs


def run_job(job):
    test, world, arm, params, seed = job
    r = run4(params, seed)
    if test not in ("R3_one", "R3_four"):  # keep files small: series only where seasons are analysed
        r["series"] = r["series"][::5]
    return dict(test=test, world=world, arm=arm, **r)


def vortex_pair(args):
    pi, seed = args
    t_c = 30.0
    sim = Sim(dict(pi=pi), seed)
    sim.run_until(t_c)
    owns = bool(((sim.owner == 0) & (sim.C > sim.p["c_dead"])).any())
    if not (owns and sim.last_served_t[0] >= t_c - 10.0):
        return dict(pi=pi, seed=seed, enrolled=False)
    reserve = sim.p["reserve_t"] * sim.last_cost[0] + 1.0
    tranche = 0.5 * max(0.0, sim.B[0] - reserve)
    branches = {}
    for name in ("spend", "keep"):
        b = copy.deepcopy(sim)
        spent = 0.0
        if name == "spend" and tranche > 0:
            seed_cost = b.p["u"] * b.p["seed_c"]
            n_new = int(tranche // seed_cost)
            prio = np.random.default_rng([seed, 4, int(pi * 10)]).random(M)
            placed = b._seed_links(0, n_new, prio, b.p)
            spent = placed * seed_cost
            b.B[0] -= spent
            b.books["explore"][0] += spent
        start = {k: v.copy() for k, v in b.cum.items()}
        out = dict(spent=spent)
        for lag in (20.0, 40.0):
            if lag == 40.0:
                ex_mid = b.cum["explore"][0]
            b.run_until(t_c + lag)
            frac, gmean = b.held_reach(0)
            owns_b = bool(((b.owner == 0) & (b.C > b.p["c_dead"])).any())
            out[f"t+{int(lag)}"] = dict(
                held_connected=frac, held_conductance=gmean, balance=float(b.B[0]),
                net_income=float(b.cum["net_income"][0] - start["net_income"][0]),
                volume=float(b.cum["volume"][0] - start["volume"][0]),
                functioning=bool(owns_b and b.last_served_t[0] >= b.step_i * b.dt - 10.0))
        out["explore_window2"] = float(b.cum["explore"][0] - ex_mid)
        branches[name] = out
    s, k = branches["spend"], branches["keep"]
    extra = s["t+40"]["net_income"] - k["t+40"]["net_income"]
    return dict(pi=pi, seed=seed, enrolled=True, tranche=tranche, branches=branches,
                paid_back=bool(extra >= s["spent"]), extra_net_income=extra,
                second_round=bool(s["explore_window2"] >= k["explore_window2"]),
                criterion=bool(extra >= s["spent"] and s["explore_window2"] >= k["explore_window2"]))


def strict(x):
    if isinstance(x, float):
        return x if math.isfinite(x) else None
    if isinstance(x, (np.floating,)):
        return strict(float(x))
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.bool_,)):
        return bool(x)
    if isinstance(x, dict):
        return {k: strict(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [strict(v) for v in x]
    return x


def main():
    t0 = time.time()
    c = checks()
    print("Checks:", "; ".join(c), flush=True)
    if "--check" in sys.argv:
        return
    jobs = job_list()
    with Pool(2) as pool:
        runs = []
        for n, r in enumerate(pool.imap(run_job, jobs, chunksize=1), 1):
            runs.append(r)
            if n % 40 == 0:
                print(f"  {n} of {len(jobs)} runs, {time.time() - t0:.0f} s", flush=True)
        vortex = pool.map(vortex_pair, [(pi, s) for pi in (3.0, 4.0) for s in range(40)])
    env = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
               blas_threads=os.environ.get("OPENBLAS_NUM_THREADS"), platform=platform.platform())
    out = dict(amendment="AMENDMENT_4.md", checks=c, environment=env, defaults=DEFAULTS4, held_pairs=HELD,
               runs=runs, vortex=vortex, elapsed_seconds=round(time.time() - t0, 1))
    (HERE / "emergence4_results.json").write_text(json.dumps(strict(out), allow_nan=False))
    print(f"Done: {len(runs)} runs and {len(vortex)} vortex pairs in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
