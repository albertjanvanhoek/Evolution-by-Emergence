"""Amendment 5 (see AMENDMENT_5.md): a vortex test with needs that kept things create.

Run:  python3 emergence5.py --check     regression tests only
      python3 emergence5.py --smoke     tests, then the smoke test on seeds 900 and 901 (timing only)
      python3 emergence5.py             tests, then experiments G, A and V (two processes)
Writes emergence5_results.json (strict JSON).

Built on emergence4.py (the repaired accounting). Changes:
  - a world of any size (set_world), here 20 x 20;
  - outside jobs only in a home market around the network's home;
  - each newly served job creates Poisson(v) needs at its destination, keyed by
    (seed, start, end, times this pair was served before);
  - aimed search (exploratory arm);
  - connected reach, needs met and faded, and reuse of new links.
With v = 0 and no home market, a run on the 12 x 12 grid reproduces emergence4.py exactly.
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

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emergence as E  # noqa: E402
import emergence4 as e4  # noqa: E402

GRID = 20
HOME = (10, 10)
TOL = 1e-6
ANNULUS: list[np.ndarray] = []


def set_world(n: int) -> None:
    """Rebuild the grid in emergence.py and emergence4.py (their functions read module globals)."""
    global ANNULUS
    ed = E._grid(n)
    M, V = len(ed), n * n
    EA, EB = ed[:, 0], ed[:, 1]
    inc = [[] for _ in range(V)]
    for k, (a, b) in enumerate(ed):
        inc[a].append(k)
        inc[b].append(k)
    inc = [np.array(x, dtype=int) for x in inc]
    for mod in (E, e4):
        for name, val in dict(N=n, EDGES=ed, M=M, V=V, EA=EA, EB=EB, INC=inc).items():
            if hasattr(mod, name):
                setattr(mod, name, val)
    E.EA_L, E.EB_L = EA.tolist(), EB.tolist()
    e4.HELD = e4.held_out_pairs()
    r, c = np.divmod(np.arange(V), n)
    ANNULUS = []
    for site in range(V):
        d = np.abs(r - r[site]) + np.abs(c - c[site])
        ANNULUS.append(np.where((d >= 2) & (d <= 8))[0])


def need_draws(seed, site, v, life, pi):
    """The needs a newly connected destination creates (Addendum 1): keyed by seed and site."""
    g = np.random.default_rng([seed, 6, int(site)])
    k = int(g.poisson(v)) if v > 0 else 0
    out = []
    for _ in range(k):
        dest = int(g.choice(ANNULUS[site]))
        out.append((int(site), dest, float(g.exponential(life)), pi * E.manhattan(site, dest)))
    return out


DEFAULTS5 = {**e4.DEFAULTS4, "home_radius": None, "v": 0.0, "need_life": 50.0, "aim": False, "aim_half": 50.0,
             "kappa": 1.0, "start_market": False, "cap_spend": False}
# kappa: price factor of building a new link; start_market: the home market's links are already built
# (both for the reworked vortex test, Addendum 5). Defaults reproduce the earlier runs.


class Sim5(e4.Sim):
    def __init__(self, params, seed):
        super().__init__({**DEFAULTS5, **params}, seed)
        p = self.p
        if p["home_radius"] is not None:
            h = self.homes[0]
            self.market = np.array([x for x in range(E.V) if E.manhattan(x, h) <= p["home_radius"]])
        else:
            self.market = None
        if p["start_market"] and self.market is not None:  # an established network (Addendum 5)
            inside = np.zeros(E.V, dtype=bool)
            inside[self.market] = True
            built = np.where(inside[E.EA] & inside[E.EB] & (self.owner == -1))[0]
            self.C[built], self.owner[built] = 0.5, 0
        self.kept_sites = set()  # destinations this network has delivered to (Addendum 1)
        self.needs = {}  # job id -> dict(created, met, opened)
        self.need_stats = dict(created=0, met=0, faded=0, opened=0, kept_sites=0)
        self.track = None  # link indices whose users are recorded (vortex spend branch)
        self.track_users = None
        self.cum["needs_met"] = np.zeros(self.K)

    # ------------------------------------------------------------ outside arrivals
    def _arrivals(self, t):
        p = self.p
        for _ in range(self.world.poisson(p["arrival"] * self.dt)):
            if self.market is None:  # as emergence4: anywhere in the world
                s = int(self.world.integers(E.V))
                while True:
                    e = int(self.world.integers(E.V))
                    d = E.manhattan(s, e)
                    if p["dmin"] <= d <= p["dmax"]:
                        break
            else:
                s = int(self.market[self.world.integers(len(self.market))])
                while True:
                    e = int(self.market[self.world.integers(len(self.market))])
                    d = E.manhattan(s, e)
                    if p["dmin"] <= d <= p["dmax"]:
                        break
            end = t + self.world.exponential(p["life"])
            self.jobs.append(dict(id=self.next_id, s=s, t=e, pay=p["pi"] * d, end=end))
            self.next_id += 1
            self.fingerprint = (self.fingerprint * 1_000_003 + s * E.V + e + int(end * 1000)) % (2 ** 61 - 1)
            self.arrivals += 1

    # ------------------------------------------------------------ one step (emergence4.Sim.step, extended)
    def step(self):
        p, dt, K = self.p, self.dt, self.K
        t = self.step_i * dt
        q = dict(p)
        if p["fork_at"] is not None and t >= p["fork_at"]:
            q.update(p["fork"])
        f = p["season_factor"] if any(a <= t < b for a, b in self.seasons) else 1.0
        order = np.random.default_rng([self.seed, 2, self.step_i]).permutation(K)
        B0 = self.B.copy()

        self._arrivals(t)
        for j in self.jobs:  # needs that fade now
            if j["end"] <= t and j["id"] in self.needs and not self.needs[j["id"]]["met"]:
                self.need_stats["faded"] += 1
        self.jobs = [j for j in self.jobs if j["end"] > t]
        jobs = self.jobs
        C, owner = self.C, self.owner
        active = C > p["c_dead"]

        sell = []
        for j in jobs:
            ks = E.INC[j["s"]]
            ks = ks[active[ks] & (owner[ks] >= 0)]
            if len(ks) == 0:
                sell.append(-1)
                continue
            k = ks[np.argmax(C[ks])]
            sell.append(int(owner[k]) if self.alive[owner[k]] else -1)

        Qunit = np.zeros((len(jobs), E.M))
        served = np.zeros(len(jobs), dtype=bool)
        for i in order:
            js = [n for n, s_ in enumerate(sell) if s_ == i]
            if not js or not self.alive[i]:
                continue
            allowed = np.where(self.access[:, i] & self.alive)[0]
            acc = np.where(active & np.isin(owner, allowed))[0]
            qq, rr, ok = E.solve_flows(acc, C, [(jobs[n]["s"], jobs[n]["t"]) for n in js])
            for col, n in enumerate(js):
                Qunit[n], served[n] = qq[col], ok[col]

        S = np.where(served)[0]
        x = np.zeros(len(jobs))
        if len(S):
            pay = np.array([f * jobs[n]["pay"] for n in S])
            x0 = np.array([self.vol_prev.get(jobs[n]["id"], np.nan) for n in S])
            x0 = None if np.isnan(x0).any() else x0
            xs, _ = e4.dispatch(Qunit[S], C, pay, x0)
            x[S] = xs
        self.vol_prev = {jobs[n]["id"]: x[n] for n in S}
        Qj = Qunit * x[:, None]
        Q = Qj.sum(axis=0)
        with np.errstate(divide="ignore", invalid="ignore"):
            invC = np.where(C > 0, 1.0 / np.where(C > 0, C, 1.0), 0.0)
        loss_e = Q * Q * invC
        phys = float(loss_e.sum()) * dt
        self.physical_loss += phys

        if self.track is not None:  # reuse of tracked links
            for n in S:
                if x[n] > 1e-12:
                    used = np.abs(Qj[n, self.track]) > 1e-9
                    for li in np.where(used)[0]:
                        self.track_users[li].add(jobs[n]["id"])

        rev = np.zeros(K)
        job_loss = (Qj * (Q * invC)).sum(axis=1)
        owed_loss = np.zeros(K)
        for n in S:
            rev[sell[n]] += f * jobs[n]["pay"] * x[n]
            owed_loss[sell[n]] += job_loss[n]
        self.B += rev * dt
        self.books["revenue"] += rev * dt
        owed = owed_loss * dt
        pay_loss = np.where(owed > 0, np.minimum(owed, np.maximum(self.B, 0.0)), owed)
        self.shortfall += float(np.maximum(owed - pay_loss, 0.0).sum())
        self.B -= pay_loss
        self.books["loss_paid"] += pay_loss

        grad = Q * Q * invC * invC
        if q["tau"] > 0:
            self.mem += (grad - self.mem) * (1.0 - np.exp(-dt / q["tau"]))
        if q["rule"] == "efficient":
            r_req = C * np.maximum(0.0, q["delta"] + q["beta"] * (grad - q["u"] * q["delta"]))
            r_req = np.minimum(r_req, C * (q["delta"] + 1.0))
            if q["tau"] > 0:
                r_req = np.where(self.mem > q["u"] * q["delta"], np.maximum(r_req, q["delta"] * C), r_req)
        else:
            phi = np.where(owner >= 0, self.B[np.maximum(owner, 0)] / (2.0 + self.B[np.maximum(owner, 0)]), 0.0)
            r_req = np.where(C > 0, phi * np.abs(Q) ** (4.0 / 3.0), 0.0)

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

        seed_cost = q["u"] * q["seed_c"] * q["kappa"]
        ex = np.zeros(K)
        targets = None
        for k in order:
            if not self.alive[k] or q["eta"] <= 0 or self.B[k] <= reserve[k]:
                continue
            g = np.random.default_rng([self.seed, 3, self.step_i, int(k)])
            budget = q["eta"] * (self.B[k] - reserve[k]) * dt
            n_new = int(budget // seed_cost) + (1 if g.random() < (budget % seed_cost) / seed_cost else 0)
            if q["cap_spend"]:  # costly-link world only (Addendum 5): never beyond the money above the reserve
                n_new = min(n_new, int((self.B[k] - reserve[k]) // seed_cost))
            prio = g.random(E.M)
            if n_new == 0:
                continue
            n_aim = 0
            if q["aim"]:
                share_aim = len(self.contracts[k]) / (len(self.contracts[k]) + q["aim_half"])
                n_aim = int((g.random(n_new) < share_aim).sum())
                if targets is None:
                    targets = np.array(sorted({jobs[n][e] for n in range(len(jobs))
                                               if not (served[n] and x[n] > 1e-12) for e in ("s", "t")}), dtype=int)
            picked = self._seed_links5(k, n_new, prio, q, n_aim, targets)
            ex[k] = seed_cost * len(picked)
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
        new_needs = []
        for n in S:
            if x[n] > 1e-12:
                k = sell[n]
                vol[k] += x[n]
                j = jobs[n]
                if j["id"] not in self.contracts[k]:  # a newly served job
                    self.contracts[k].add(j["id"])
                    is_need = j["id"] in self.needs and not self.needs[j["id"]]["met"]
                    if is_need:
                        self.needs[j["id"]]["met"] = True
                        self.need_stats["met"] += 1
                        self.cum["needs_met"][k] += 1
                    if j["t"] not in self.kept_sites:  # a newly connected destination: a kept thing
                        self.kept_sites.add(j["t"])
                        self.need_stats["kept_sites"] += 1
                        if is_need:
                            self.needs[j["id"]]["opened"] = True
                            self.need_stats["opened"] += 1
                        if q["v"] > 0:
                            new_needs += need_draws(self.seed, j["t"], q["v"], q["need_life"], q["pi"])
        self.jobs = list(self.jobs)  # new needs join from the next step on
        for s_, t_, life, payv in new_needs:
            self.jobs.append(dict(id=self.next_id, s=s_, t=t_, pay=payv, end=t + dt + life))
            self.needs[self.next_id] = dict(created=t + dt, met=False, opened=False)
            self.need_stats["created"] += 1
            self.next_id += 1
        self.last_served_t[vol > 0] = t
        net = rev * dt - pay_loss - spend + paid.sum(axis=0) - paid.sum(axis=1)
        self.cum["net_income"] += net
        self.cum["explore"] += ex
        self.cum["volume"] += vol * dt

        delta_books = rev * dt - pay_loss - spend + paid.sum(axis=0) - paid.sum(axis=1) - ex
        delta_books -= (self.books["leak"] - getattr(self, "_leak_prev", 0)) + (self.books["discard"] - getattr(self, "_disc_prev", 0))
        self._leak_prev, self._disc_prev = self.books["leak"].copy(), self.books["discard"].copy()
        self.max_identity_gap = max(self.max_identity_gap, float(np.abs((self.B - B0) - delta_books).max()))

        unmet = int(sum(1 for n in range(len(served)) if not (served[n] and x[n] > 1e-12)))  # jobs of this step
        if self.step_i % int(round(1.0 / dt)) == 0:
            rec = dict(
                t=round(t + dt, 2), season=f < 1.0, B=self.B.round(4).tolist(),
                conductance=[round(float(self.C[self.owner == k].sum()), 4) for k in range(K)],
                reach=[self._reach(k) for k in range(K)], volume=vol.round(5).tolist(),
                served=[int(sum(1 for n in S if sell[n] == k and x[n] > 1e-12)) for k in range(K)],
                unmet=unmet, loss=round(phys / dt, 5))
            if self.p["home_radius"] is not None:  # Amendment 5 fields
                rec["creach"] = [self.connected_reach(k) for k in range(K)]
                rec["needs"] = dict(self.need_stats)
            self.series.append(rec)
        self.step_i += 1

    def _seed_links5(self, k, n_new, prio, q, n_aim=0, targets=None):
        """New thin links on free edges next to network k; n_aim of them aimed at open needs."""
        mine = (self.owner == k) & (self.C > self.p["c_dead"])
        touched = np.zeros(E.V, dtype=bool)
        touched[E.EA[mine]] = True
        touched[E.EB[mine]] = True
        if not touched.any():
            touched[self.homes[k]] = True
        free = np.where((self.owner == -1) & (touched[E.EA] | touched[E.EB]))[0]
        if len(free) == 0:
            return np.array([], dtype=int)
        order = free[np.argsort(-prio[free])]
        picks = []
        if n_aim > 0 and targets is not None and len(targets):
            outer = np.where(touched[E.EA[free]], E.EB[free], E.EA[free])
            orr, occ = np.divmod(outer, E.N)
            tr, tc = np.divmod(targets, E.N)
            dist = (np.abs(orr[:, None] - tr[None, :]) + np.abs(occ[:, None] - tc[None, :])).min(axis=1)
            aimed = free[np.lexsort((-prio[free], dist))][:n_aim]
            picks = list(aimed)
        taken = set(picks)
        rest = [e for e in order if e not in taken][: n_new - len(picks)]
        pick = np.array(picks + rest, dtype=int)
        self.C[pick], self.owner[pick], self.mem[pick] = q["seed_c"], k, 0.0
        return pick

    def summary(self):
        out = super().summary()
        out["need_stats"] = dict(self.need_stats)
        res = self.need_stats["met"] + self.need_stats["faded"]
        out["theta"] = self.need_stats["met"] / res if res else None
        out["R_hat"] = self.p["v"] * self.need_stats["opened"] / res if res else None  # Addendum 1
        out["final_creach"] = [self.connected_reach(k) for k in range(self.K)]
        return out


def creach_at(r, when):
    """Connected reach at the recorded time nearest `when` (the final state for the end of the run)."""
    if when >= r["series"][-1]["t"]:
        return r["final_creach"][0]
    best = min(r["series"], key=lambda s: abs(s["t"] - when))
    return best["creach"][0]


def kept_at(r, when):
    """Kept sites (destinations delivered to; Addendum 2) at the recorded time nearest `when`."""
    if when >= r["series"][-1]["t"]:
        return r["need_stats"]["kept_sites"]
    best = min(r["series"], key=lambda s: abs(s["t"] - when))
    return best["needs"]["kept_sites"]


# ---------------------------------------------------------------- experiments
def params5(v, life, aim=False, T=400.0, kappa=1.0, start_market=False):
    return dict(home_radius=4, v=v, need_life=life, aim=aim, homes=(HOME,), season_rate=0.0,
                arrival=0.5, pi=3.0, T=T, kappa=kappa, start_market=start_market, cap_spend=kappa != 1.0)


T_GROWTH = 150.0  # Addendum 4
MARKS = (50, 100, 150)


def run_growth(job):
    test, v, life, aim, seed = job[:5]
    T = job[5] if len(job) > 5 else T_GROWTH
    if E.N != GRID:
        set_world(GRID)
    sim = Sim5(params5(v, life, aim, T=T), seed)
    sim.run_until(sim.p["T"])
    r = sim.summary()
    marks = MARKS if T == T_GROWTH else (100, 200, 300, 400)
    reach = {str(w): creach_at(r, w) for w in marks}
    kept = {str(w): kept_at(r, w) for w in marks}
    r["series"] = r["series"][::5]
    return dict(test=test, v=v, life=life, aim=aim, reach_at=reach, kept_at=kept,
                goes_on=bool(r["need_stats"]["kept_sites"] >= E.V // 2), **r)


LAGS = (20.0, 40.0)  # Addendum 5: t_c + 100 dropped


def vortex_pair5(args):
    v, seed = args[:2]
    kappa = args[2] if len(args) > 2 else 1.0
    t_c = args[3] if len(args) > 3 else 50.0
    if E.N != GRID:
        set_world(GRID)
    sim = Sim5(params5(v, 50.0, kappa=kappa, start_market=kappa != 1.0), seed)
    sim.run_until(t_c)
    owns = bool(((sim.owner == 0) & (sim.C > sim.p["c_dead"])).any())
    functioning = owns and sim.last_served_t[0] >= t_c - 10.0
    reserve = sim.p["reserve_t"] * sim.last_cost[0] + 1.0
    tranche = 0.5 * max(0.0, sim.B[0] - reserve)
    mine = (sim.owner == 0) & (sim.C > sim.p["c_dead"])
    touched = np.zeros(E.V, dtype=bool)
    touched[E.EA[mine]] = True
    touched[E.EB[mine]] = True
    n_free = int(((sim.owner == -1) & (touched[E.EA] | touched[E.EB])).sum())
    seed_cost = sim.p["u"] * sim.p["seed_c"] * sim.p["kappa"]
    base = dict(v=v, seed=seed, kappa=kappa, t_c=t_c, functioning=bool(functioning), tranche=tranche,
                free_edges=n_free, balance=float(sim.B[0]), reserve=float(reserve),
                kept_at_tc=sim.need_stats["kept_sites"])
    if not (functioning and tranche >= 10 * seed_cost and n_free >= 10):
        return dict(**base, enrolled=False)
    branches = {}
    for name in ("spend", "keep"):
        b = copy.deepcopy(sim)
        spent, picked = 0.0, np.array([], dtype=int)
        if name == "spend":
            prio = np.random.default_rng([seed, 4, int(v * 10)]).random(E.M)
            picked = b._seed_links5(0, int(tranche // seed_cost), prio, b.p)
            spent = len(picked) * seed_cost
            b.B[0] -= spent
            b.books["explore"][0] += spent
            b.track, b.track_users = picked, [set() for _ in picked]
        start = {k: val.copy() for k, val in b.cum.items()}
        out = dict(spent=spent, n_links=int(len(picked)))
        ex20 = None
        for lag in LAGS:
            b.run_until(t_c + lag)
            if lag == 20.0:
                ex20 = float(b.cum["explore"][0])
            if lag == 40.0:
                out["explore_window2"] = float(b.cum["explore"][0]) - ex20
                if b.track is not None:
                    users = [len(u) for u in b.track_users]
                    out["reuse"] = dict(median=float(np.median(users)) if users else 0.0,
                                        share_used=float(np.mean([u > 0 for u in users])) if users else 0.0,
                                        distinct_contracts=len(set().union(*b.track_users)) if users else 0)
                    b.track, b.track_users = None, None
            owns_b = bool(((b.owner == 0) & (b.C > b.p["c_dead"])).any())
            out[f"t+{int(lag)}"] = dict(
                kept=b.need_stats["kept_sites"], creach=b.connected_reach(0), balance=float(b.B[0]),
                net_income=float(b.cum["net_income"][0] - start["net_income"][0]),
                volume=float(b.cum["volume"][0] - start["volume"][0]),
                needs_met=float(b.cum["needs_met"][0] - start["needs_met"][0]),
                functioning=bool(owns_b and b.last_served_t[0] >= b.step_i * b.dt - 10.0))
        branches[name] = out
    s, k = branches["spend"], branches["keep"]
    extra40 = s["t+40"]["net_income"] - k["t+40"]["net_income"]
    return dict(**base, enrolled=True, branches=branches, extra_net_income=extra40,
                paid_back=bool(extra40 >= s["spent"]), paid_back_tranche=bool(extra40 >= tranche),
                second_round=bool(s["explore_window2"] >= k["explore_window2"]),
                criterion=bool(extra40 >= s["spent"] and s["explore_window2"] >= k["explore_window2"]),
                reach_ahead_40=bool(s["t+40"]["kept"] > k["t+40"]["kept"]),
                creach_ahead_40=bool(s["t+40"]["creach"] > k["t+40"]["creach"]))


def job_list():
    """Addendum 4: the trimmed growth run."""
    jobs = []
    for v in (0.0, 0.5, 1.0, 1.5, 2.0):
        for life in (25.0, 50.0, 100.0):
            for s in range(20):
                jobs.append(("G", v, life, False, s))
    for v in (1.0, 1.5):
        for s in range(20):
            jobs.append(("A", v, 50.0, True, s))
    return jobs


# ---------------------------------------------------------------- regression tests
def checks():
    out = []
    # 1. with no home market and v = 0, on 12 x 12, the run equals emergence4's
    set_world(12)
    for seed in (0, 1):
        a = e4.run4(dict(T=60.0), seed)
        sim = Sim5(dict(T=60.0), seed)
        sim.run_until(60.0)
        b = sim.summary()
        for key in a:
            assert json.dumps(e4.strict(a[key])) == json.dumps(e4.strict(b[key])), (seed, key)
    out.append("v = 0 and no home market on 12 x 12: identical to emergence4.py, field by field (seeds 0 and 1)")
    set_world(GRID)
    # 2. needs: count, distances, keying
    draws = [need_draws(seed, 210, 2.0, 50.0, 3.0) for seed in range(3000)]
    mean = np.mean([len(d) for d in draws])
    assert abs(mean - 2.0) < 0.1, mean
    assert all(x[0] == 210 and 2 <= E.manhattan(210, x[1]) <= 8 for d in draws for x in d)
    assert need_draws(7, 210, 2.0, 50.0, 3.0) == need_draws(7, 210, 2.0, 50.0, 3.0)
    out.append(f"needs: mean {mean:.3f} per kept thing at v = 2, destinations 2 to 8 steps away, keyed")
    # 3. home market: outside jobs only within distance 4 of home
    sim = Sim5(params5(0.0, 50.0, T=30.0), 3)
    sim.run_until(30.0)
    h = sim.homes[0]
    assert all(E.manhattan(j["s"], h) <= 4 and E.manhattan(j["t"], h) <= 4 for j in sim.jobs)
    out.append("outside jobs stay in the home market")
    # 4. clones with the same history create the same needs
    sim = Sim5(params5(2.0, 50.0, T=80.0), 2)
    sim.run_until(30.0)
    a, b = copy.deepcopy(sim), copy.deepcopy(sim)
    a.run_until(60.0)
    b.run_until(60.0)
    assert [(j["s"], j["t"], j["end"]) for j in a.jobs] == [(j["s"], j["t"], j["end"]) for j in b.jobs]
    assert a.need_stats == b.need_stats
    out.append(f"two clones create identical needs ({a.need_stats['created']} by time 60 in seed 2)")
    # 5. aimed link goes to the free edge nearest a target
    sim = Sim5(params5(0.0, 50.0, T=1.0), 0)
    home = sim.homes[0]
    target = np.array([E.node(10, 16)])
    pick = sim._seed_links5(0, 1, np.zeros(E.M), sim.p, n_aim=1, targets=target)
    assert {int(E.EA[pick[0]]), int(E.EB[pick[0]])} == {E.node(10, 11), E.node(10, 12)}, pick
    assert E.manhattan(home, E.node(10, 11)) == 1
    out.append("aimed search picks the free edge nearest the target")
    # 6. energy books close in a growing run
    r = run_growth(("check", 2.0, 50.0, True, 4, 400.0))
    assert r["shortfall"] < TOL and r["max_identity_gap"] < TOL and r["books_residual"] < TOL, (
        r["shortfall"], r["max_identity_gap"], r["books_residual"])
    assert r["need_stats"]["kept_sites"] <= E.V and r["need_stats"]["opened"] <= r["need_stats"]["met"]
    out.append(f"energy books close with needs and aimed search (gap {r['max_identity_gap']:.1e}); "
               f"kept sites {r['need_stats']['kept_sites']} <= {E.V}")
    return out


def strict(x):
    return e4.strict(x)


def main():
    t0 = time.time()
    c = checks()
    print("Checks:", "; ".join(c), flush=True)
    if "--check" in sys.argv:
        return
    set_world(GRID)
    if "--smoke" in sys.argv:
        for job in (("G", 2.0, 100.0, False, 900), ("G", 4.0, 100.0, False, 901), ("G", 0.0, 50.0, False, 900)):
            t1 = time.time()
            r = run_growth(job)
            print(f"  smoke {job}: {time.time() - t1:.1f} s, functioning {r['functioning']}, kept {r['kept_at']}, "
                  f"needs {r['need_stats']}, R_hat {r['R_hat']}", flush=True)
        for args in ((2.0, 900), (0.0, 901)):
            t1 = time.time()
            v = vortex_pair5(args)
            print(f"  smoke vortex {args}: {time.time() - t1:.1f} s, enrolled {v['enrolled']}, tranche {v['tranche']:.1f}", flush=True)
        return
    jobs = job_list()
    with Pool(2) as pool:
        runs = []
        for n, r in enumerate(pool.imap(run_growth, jobs, chunksize=1), 1):
            runs.append(r)
            if n % 20 == 0:
                print(f"  {n} of {len(jobs)} runs, {time.time() - t0:.0f} s", flush=True)
        vortex = []  # Addendum 4: the vortex test is reworked before it runs (see vortex_main)
    env = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
               blas_threads=os.environ.get("OPENBLAS_NUM_THREADS"), platform=platform.platform())
    out = dict(amendment="AMENDMENT_5.md, Addendum 4", checks=c, environment=env, grid=GRID, home=HOME, T=T_GROWTH,
               defaults=DEFAULTS5, runs=runs, vortex=vortex, elapsed_seconds=round(time.time() - t0, 1))
    (HERE / "emergence5_results.json").write_text(json.dumps(strict(out), allow_nan=False))
    print(f"Done: {len(runs)} runs and {len(vortex)} vortex pairs in {time.time() - t0:.1f} s")


def vortex_main():
    """Addendum 5: the vortex run (kappa 30, home market built, clone at 30)."""
    t0 = time.time()
    set_world(GRID)
    with Pool(2) as pool:
        vortex = pool.map(vortex_pair5, [(v, s, 30.0, 30.0) for v in (0.0, 2.0) for s in range(40)], chunksize=1)
    env = dict(python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
               blas_threads=os.environ.get("OPENBLAS_NUM_THREADS"), platform=platform.platform())
    out = dict(amendment="AMENDMENT_5.md, Addendum 5", environment=env, grid=GRID, home=HOME, kappa=30.0, t_c=30.0,
               lags=LAGS, vortex=vortex, elapsed_seconds=round(time.time() - t0, 1))
    (HERE / "emergence5_vortex_results.json").write_text(json.dumps(strict(out), allow_nan=False))
    print(f"Done: {len(vortex)} vortex pairs in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    if "--vortex" in sys.argv:
        print("Checks:", "; ".join(checks()), flush=True)
        vortex_main()
    else:
        main()
