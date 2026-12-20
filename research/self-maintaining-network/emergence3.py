"""Amendment 3 (see AMENDMENT_3.md): reality and same-history counterfactuals.

Run:  python emergence3.py           (frozen Amendment 3: memory in the growth term; about 5 minutes)
      python emergence3.py --keep    (variant 3b: memory keeps without growing)
      python emergence3.py --check   (checks only)

Reuses the world and physics of emergence.py (Amendment 2), unchanged. Adds:
memory in the rebuilding rule, a random processing order, a random seat for the
free rider, and one random stream for the world (jobs and seasons) that no
decision of any network touches, so every arm with the same seed sees the same history.

Writes emergence3_results.json.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from emergence import (DEFAULTS, EA, EB, INC, M, V, FOUR, manhattan, node,  # noqa: E402
                       solve_flows)

DEFAULTS3 = {**DEFAULTS, "tau": 30.0, "defector": None}
SEEDS = range(20)
MEMORY_MODE = "keep" if "--keep" in sys.argv else "grow"  # "grow": frozen Amendment 3; "keep": variant 3b


def seat_of(seed: int, K: int) -> int:
    """The free rider's seat for this seed (also recorded where there is no free rider)."""
    return int(np.random.default_rng(seed + 7_000_001).integers(K))


def run3(params: dict, seed: int, record_every: float = 1.0) -> dict:
    p = {**DEFAULTS3, **params}
    world = np.random.default_rng(seed)               # jobs and seasons only
    agent = np.random.default_rng(seed + 1_000_003)   # exploration and processing order
    dt, T = p["dt"], p["T"]
    n_steps = int(round(T / dt))
    rec_steps = max(1, int(round(record_every / dt)))
    homes = [node(*h) for h in p["homes"]]
    K = len(homes)
    seat = seat_of(seed, K)
    defector = seat if p["defector"] == "random" else None

    C = np.zeros(M)
    mem = np.zeros(M)
    owner = -np.ones(M, dtype=int)
    for i, h in enumerate(homes):
        for k in INC[h]:
            if owner[k] == -1:
                C[k], owner[k] = 0.5, i
    B = np.full(K, float(p["b0"]))
    alive = np.ones(K, dtype=bool)
    access = np.eye(K, dtype=bool) if p["mode"] == "solo" else np.ones((K, K), dtype=bool)
    debt = np.zeros((K, K))

    seasons = []
    if p["season_rate"] > 0:
        t0 = world.exponential(1 / p["season_rate"])
        while t0 < T:
            seasons.append((t0, t0 + p["season_len"]))
            t0 += p["season_len"] + world.exponential(1 / p["season_rate"])
    if p["forced_season"] is not None:
        seasons.append((p["forced_season"][0], p["forced_season"][0] + p["forced_season"][1]))

    jobs = []
    books = {k: np.zeros(K) for k in ("revenue", "diss", "upkeep", "explore", "leak", "discard", "t_in", "t_out")}
    unpaid_total = 0.0
    fingerprint, arrivals = 0, 0
    series = []

    for step in range(n_steps):
        t = step * dt
        q = dict(p)
        if p["fork_at"] is not None and t >= p["fork_at"]:
            q.update(p["fork"])
        f = p["season_factor"] if any(a <= t < b for a, b in seasons) else 1.0
        order = agent.permutation(K)

        # the world: jobs arrive (world stream only) and expire
        for _ in range(world.poisson(p["arrival"] * dt)):
            s = int(world.integers(V))
            while True:
                e = int(world.integers(V))
                d = manhattan(s, e)
                if p["dmin"] <= d <= p["dmax"]:
                    break
            end = t + world.exponential(p["life"])
            jobs.append(dict(s=s, t=e, d=d, pay=p["pi"] * d, end=end))
            fingerprint = (fingerprint * 1_000_003 + s * V + e + int(end * 1000)) % (2 ** 61 - 1)
            arrivals += 1
        jobs = [j for j in jobs if j["end"] > t]

        active = C > p["c_dead"]
        sell = []
        for j in jobs:
            ks = INC[j["s"]]
            ks = ks[active[ks] & (owner[ks] >= 0)]
            if len(ks) == 0:
                sell.append(-1)
                continue
            k = ks[np.argmax(C[ks])]
            sell.append(int(owner[k]) if alive[owner[k]] else -1)

        Qj = np.zeros((len(jobs), M))
        Rj = np.full(len(jobs), np.inf)
        served = np.zeros(len(jobs), dtype=bool)
        for i in order:
            js = [n for n, s_ in enumerate(sell) if s_ == i]
            if not js or not alive[i]:
                continue
            allowed = np.where(access[:, i] & alive)[0]
            acc = np.where(active & np.isin(owner, allowed))[0]
            qq, rr, ok = solve_flows(acc, C, [(jobs[n]["s"], jobs[n]["t"]) for n in js])
            for col, n in enumerate(js):
                Qj[n], Rj[n], served[n] = qq[col], rr[col], ok[col]
        vol = np.zeros(len(jobs))
        for n, j in enumerate(jobs):
            if served[n] and Rj[n] > 0:
                vol[n] = min(1.0, j["pay"] * f / (2.0 * Rj[n]))
        Qj *= vol[:, None]
        Q = Qj.sum(axis=0)
        with np.errstate(divide="ignore", invalid="ignore"):
            diss_e = np.where(C > 0, Q ** 2 / np.where(C > 0, C, 1.0), 0.0)
            grad = np.where(C > 0, Q ** 2 / np.where(C > 0, C, 1.0) ** 2, 0.0)

        # memory: moving average of the saving each link brings
        if q["tau"] > 0:
            mem += (grad - mem) * (1.0 - np.exp(-dt / q["tau"]))  # exact moving average, stable for any tau
        if q["tau"] > 0 and MEMORY_MODE == "grow":  # frozen Amendment 3: memory in the growth term
            g_eff = np.maximum(grad, mem)
        else:
            g_eff = grad
        r_req = C * np.maximum(0.0, q["delta"] + q["beta"] * (g_eff - q["u"] * q["delta"]))
        r_req = np.minimum(r_req, C * (q["delta"] + 1.0))
        if q["tau"] > 0 and MEMORY_MODE == "keep":  # variant 3b: keep what paid, replace its wear, no growth
            r_req = np.where(mem > q["u"] * q["delta"], np.maximum(r_req, q["delta"] * C), r_req)

        rev = np.zeros(K)
        for n, j in enumerate(jobs):
            if served[n]:
                rev[sell[n]] += j["pay"] * f * vol[n]
        B += rev * dt
        books["revenue"] += rev * dt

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
        for i in order:
            want = owe[i].sum()
            if want <= 0:
                continue
            frac = 0.0 if (defector is not None and i == defector) else min(1.0, B[i] / want)
            paid[i] = owe[i] * frac
            debt[i] += owe[i] - paid[i]
            unpaid_total += (owe[i] - paid[i]).sum()
            B[i] -= paid[i].sum()
        B += paid.sum(axis=0)
        books["t_out"] += paid.sum(axis=1)
        books["t_in"] += paid.sum(axis=0)
        if p["mode"] == "policed":
            access &= ~(debt.T > p["debt_limit"])
            np.fill_diagonal(access, True)

        diss_k = np.array([diss_e[owner == k].sum() for k in range(K)]) * dt
        pay_d = np.minimum(diss_k, B)
        B -= pay_d
        books["diss"] += pay_d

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

        if q["storage"]:
            lk = B * q["leak"] * dt
            B -= lk
            books["leak"] += lk
        else:
            over = np.maximum(0.0, B - reserve)
            B -= over
            books["discard"] += over

        seed_cost = q["u"] * q["seed_c"]
        for k in order:
            if not alive[k] or q["eta"] <= 0 or B[k] <= reserve[k]:
                continue
            budget = q["eta"] * (B[k] - reserve[k]) * dt
            n_new = int(budget // seed_cost) + (1 if agent.random() < (budget % seed_cost) / seed_cost else 0)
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
            pick = agent.choice(free, size=min(n_new, len(free)), replace=False)
            C[pick], owner[pick], mem[pick] = q["seed_c"], k, 0.0
            B[k] -= seed_cost * len(pick)
            books["explore"][k] += seed_cost * len(pick)

        C = C + (r_act - q["delta"] * C) * dt
        dead = C < p["c_dead"]
        C[dead], owner[dead], mem[dead] = 0.0, -1, 0.0

        for k in range(K):
            if alive[k] and C[owner == k].sum() < 0.01 and B[k] < seed_cost:
                alive[k] = False
                gone = owner == k
                C[gone], owner[gone], mem[gone] = 0.0, -1, 0.0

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
                revenue=np.round(rev, 3).tolist(),
            ))

    return dict(params={k: v for k, v in p.items() if k != "fork"} | {"fork": p["fork"]}, seed=seed,
                seat=seat, defector=defector, world_fingerprint=fingerprint, arrivals=arrivals,
                seasons=[list(s) for s in seasons],
                books={k: np.round(v, 4).tolist() for k, v in books.items()}, final_B=np.round(B, 4).tolist(),
                alive=alive.tolist(), unpaid_total=round(unpaid_total, 4), debt=np.round(debt, 3).tolist(),
                access=access.tolist(), series=series)


ARMS_FOUR = {
    "reality": dict(tau=30.0, mode="policed", defector="random"),
    "no_memory": dict(tau=0.0, mode="policed", defector="random"),
    "no_policing": dict(tau=30.0, mode="open", defector="random"),
    "no_free_rider": dict(tau=30.0, mode="open", defector=None),
    "no_collaboration": dict(tau=30.0, mode="solo", defector=None),
}


def checks() -> list[str]:
    out = []
    # energy books close
    for name, arm in ARMS_FOUR.items():
        r = run3(dict(T=60.0, homes=FOUR, **arm), seed=3)
        bk = {k: np.array(v) for k, v in r["books"].items()}
        lhs = np.array(r["final_B"]) - DEFAULTS["b0"]
        rhs = bk["revenue"] + bk["t_in"] - bk["t_out"] - bk["diss"] - bk["upkeep"] - bk["explore"] - bk["leak"] - bk["discard"]
        # totals are saved rounded to 4 decimals, so 8 terms can differ by up to 4e-4
        assert np.allclose(lhs, rhs, atol=1e-3), f"energy books do not close in {name}"
    out.append("energy books close in all five four-network arms (to the saved rounding)")
    # one world history per seed, whatever the networks do
    fps = set()
    for arm in list(ARMS_FOUR.values()) + [dict(homes=((5, 5),), tau=0.0), dict(homes=((5, 5),), tau=30.0, eta=0.5)]:
        arm = {"homes": FOUR, **arm}
        r = run3(dict(T=60.0, **arm), seed=11)
        fps.add((r["world_fingerprint"], r["arrivals"], tuple(map(tuple, r["seasons"]))))
    assert len(fps) == 1, "world histories differ between arms"
    out.append("world history identical across seven different arms (same seed)")
    return out


def experiments():
    runs = []
    for s in SEEDS:
        for pi in (3.0, 4.0):
            for name, tau in (("reality", 30.0), ("no_memory", 0.0)):
                runs.append(("one", f"pi={pi}", name, run3(dict(pi=pi, tau=tau), s)))
        for name, tau in (("reality", 30.0), ("no_memory", 0.0)):
            runs.append(("durability", "pi=3.0", name,
                         run3(dict(tau=tau, season_rate=0.0, forced_season=(210.0, 30.0), fork_at=200.0,
                                   fork=dict(eta=0.0)), s)))
        for name, arm in ARMS_FOUR.items():
            runs.append(("four", "pi=3.0", name, run3(dict(homes=FOUR, **arm), s)))
        print(f"  seed {s} done", flush=True)
    return runs


def main():
    t0 = time.time()
    c = checks()
    print("Checks:", "; ".join(c), flush=True)
    if "--check" in sys.argv:
        return
    runs = experiments()
    out = dict(amendment="AMENDMENT_3.md", memory_mode=MEMORY_MODE, checks=c, defaults=DEFAULTS3,
               runs=[dict(test=a, world=b, arm=n, **r) for a, b, n, r in runs],
               elapsed_seconds=round(time.time() - t0, 1))
    name = "emergence3b_results.json" if MEMORY_MODE == "keep" else "emergence3_results.json"
    (HERE / name).write_text(json.dumps(out))
    print(f"Done: {len(runs)} runs in {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
