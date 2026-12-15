"""First run, repaired (Amendment 4, Part 4).

simulate.py and results_summary.json stay as they were. This file replaces the parts the
external review found faulty and reruns the first study's pipeline into results_summary_v2.json.

Replaced:
  1. L2 graphs: bounded-step relaxation with reflecting walls, a real Delaunay triangulation,
     and checks (separation, edge count <= 3n-6, no crossings, connected). Coordinates stored.
  2. S1 steady states: root-finding from 40 starts on every support, stability from the
     Jacobian, budget condition reported separately.
  3. Outside planner: shape iterated to convergence; the net margin maximised exactly over
     total material (golden section on log material, then a dense check).
  4. Literature benchmark: iterated to convergence; loops reported apart from connectivity.
  5. Closure: static bound, local-rule survival scan, best stationary path cost, apart.

Everything else is the first pipeline, called unchanged from simulate.py.
Remaining fidelity issues (listed, not fixed): arm 2's deterministic schedule, arm 4's
scaling to arm 1's material, and the settling criteria.

Run:  python3 firstrun_v2.py --check   (regression tests)
      python3 firstrun_v2.py           (full rerun, writes results_summary_v2.json)
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from scipy.optimize import root
from scipy.spatial import Delaunay

sys.path.insert(0, str(Path(__file__).resolve().parent))
import simulate as S  # noqa: E402
from simulate import (ALPHA, B_REF, C_LOOP, DELTA_DEFAULT, EXP_FLOW, U_DEFAULT, GraphSpec,
                      count_loops, solve_flow)

HERE = Path(__file__).resolve().parent
TOL_CONV = 1e-9
MAX_ITER = 5000


# ---------------------------------------------------------------------------------------
# 1. L2 graphs
# ---------------------------------------------------------------------------------------
def _segments_cross(p1, p2, p3, p4) -> bool:
    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    d1, d2 = orient(p3, p4, p1), orient(p3, p4, p2)
    d3, d4 = orient(p1, p2, p3), orient(p1, p2, p4)
    return (d1 * d2 < 0) and (d3 * d4 < 0)


def graph_checks(pos: np.ndarray, edges: np.ndarray) -> dict:
    n = len(pos)
    diff = pos[:, None, :] - pos[None, :, :]
    dist = np.sqrt((diff ** 2).sum(axis=2))
    np.fill_diagonal(dist, np.inf)
    crossings = 0
    for a in range(len(edges)):
        i, j = edges[a]
        for b in range(a + 1, len(edges)):
            k, l = edges[b]
            if len({int(i), int(j), int(k), int(l)}) < 4:
                continue
            if _segments_cross(pos[i], pos[j], pos[k], pos[l]):
                crossings += 1
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for i, j in edges:
        parent[find(int(i))] = find(int(j))
    comps = len({find(v) for v in range(n)})
    out = dict(n_nodes=n, n_edges=int(len(edges)), max_planar_edges=3 * n - 6,
               min_separation=float(dist.min()), crossings=int(crossings), components=comps)
    out["ok"] = bool(out["min_separation"] > 1e-4 and out["n_edges"] <= 3 * n - 6
                     and crossings == 0 and comps == 1)
    return out


def build_disordered_planar_v2(seed: int, n_nodes: int = 100) -> tuple[GraphSpec, dict]:
    rng = np.random.default_rng(seed)
    pos = rng.uniform(0.05, 0.95, size=(n_nodes, 2))
    lo, hi, max_step = 0.04, 0.96, 0.005
    for _ in range(80):  # same force law and count as the first run
        diff = pos[:, None, :] - pos[None, :, :]
        dist2 = np.sum(diff * diff, axis=2) + 1e-4
        np.fill_diagonal(dist2, 1.0)
        inv_r3 = 1.0 / (dist2 ** 1.5)
        np.fill_diagonal(inv_r3, 0.0)
        step = 0.0005 * np.sum(diff * inv_r3[:, :, None], axis=1)
        norm = np.linalg.norm(step, axis=1, keepdims=True)
        step = np.where(norm > max_step, step * (max_step / np.maximum(norm, 1e-300)), step)
        pos = pos + step
        pos = np.where(pos < lo, 2 * lo - pos, pos)   # reflecting walls
        pos = np.where(pos > hi, 2 * hi - pos, pos)
    tri = Delaunay(pos)
    eset = set()
    for simplex in tri.simplices:
        a, b, c = sorted(int(x) for x in simplex)
        eset.update({(a, b), (a, c), (b, c)})
    edges = np.array(sorted(eset), dtype=int)
    checks = graph_checks(pos, edges)

    # landmark and pair rules unchanged from simulate.build_disordered_planar
    center = np.array([0.5, 0.5])
    landmarks: list[int] = []
    for k in range(6):
        ang = k * math.pi / 3.0
        target = center + 0.35 * np.array([math.cos(ang), math.sin(ang)])
        dists = np.linalg.norm(pos - target, axis=1)
        for idx in np.argsort(dists):
            if int(idx) not in landmarks:
                landmarks.append(int(idx))
                break
    cdists = np.linalg.norm(pos - center, axis=1)
    center_nodes = [int(x) for x in np.argsort(cdists) if int(x) not in landmarks]
    m1, m2 = center_nodes[0], center_nodes[4]
    m3, m4 = center_nodes[2], center_nodes[6]
    L = landmarks
    spec = GraphSpec(
        name=f"L2v2_seed{seed}", n_nodes=n_nodes, edges=edges, fixed_job=(L[0], L[3]),
        train_pairs=[(L[0], L[3]), (L[1], L[4]), (L[2], L[5]), (L[0], L[2]), (L[2], L[4]), (L[4], L[0])],
        held_pairs=[(L[0], L[1]), (L[1], L[2]), (L[2], L[3]), (L[3], L[4]), (L[4], L[5]), (L[5], L[0]),
                    (m1, m2), (m3, m4)],
        shift_pairs=[(L[0], L[1]), (m1, m2)], b_max=25.0, b_init=15.0, b_test=15.0,
        e_in_levels=[24.0, 30.0, 40.0])
    record = dict(seed=seed, checks=checks, positions=np.round(pos, 6).tolist(),
                  edges=edges.tolist(), landmarks=L, centre_nodes=[m1, m2, m3, m4])
    return spec, record


# ---------------------------------------------------------------------------------------
# Corson iteration run to convergence (planner and benchmark only; arm 4 stays as it was)
# ---------------------------------------------------------------------------------------
def corson_converged(n_nodes, edges, pairs, gamma_c, total_budget_k=1.0, seed=0):
    rng = np.random.default_rng(seed)
    m = len(edges)
    cond = rng.uniform(0.5, 1.5, size=m)
    cond /= np.sum(cond ** gamma_c) ** (1.0 / gamma_c)
    cond *= total_budget_k
    exp1, exp2 = 1.0 / (1.0 + gamma_c), gamma_c / (1.0 + gamma_c)
    u_arr, v_arr = edges[:, 0], edges[:, 1]
    change = float("inf")
    it = 0
    for it in range(1, MAX_ITER + 1):
        q2 = np.zeros(m)
        try:
            lap = np.zeros((n_nodes, n_nodes))
            np.add.at(lap, (u_arr, u_arr), cond)
            np.add.at(lap, (v_arr, v_arr), cond)
            np.add.at(lap, (u_arr, v_arr), -cond)
            np.add.at(lap, (v_arr, u_arr), -cond)
            rhs = np.zeros((n_nodes - 1, len(pairs)))
            for k, (s, t) in enumerate(pairs):
                if s > 0:
                    rhs[s - 1, k] += 1.0
                if t > 0:
                    rhs[t - 1, k] -= 1.0
            p = np.vstack([np.zeros((1, len(pairs))), np.linalg.solve(lap[1:, 1:], rhs)])
            fl = cond[:, None] * (p[u_arr, :] - p[v_arr, :])
            q2 = np.mean(fl * fl, axis=1)
        except np.linalg.LinAlgError:
            for s, t in pairs:
                _, fl = solve_flow(n_nodes, edges, cond, s, t)
                q2 += fl * fl
            q2 /= len(pairs)
        numer = np.power(np.maximum(q2, 0.0), exp1)
        denom = float(np.sum(np.power(np.maximum(q2, 0.0), exp2)))
        if denom <= 0.0:
            break
        new = 0.5 * cond + 0.5 * (numer / denom ** (1.0 / gamma_c)) * total_budget_k
        new[new < 1e-12] = 0.0
        change = float(np.max(np.abs(new - cond)) / max(float(np.max(new)), 1e-300))
        cond = new
        if change < TOL_CONV:
            break
    return cond, dict(iterations=it, final_change=change, converged=bool(change < TOL_CONV))


# ---------------------------------------------------------------------------------------
# 3. Outside planner: exact maximisation of the net margin over total material
# ---------------------------------------------------------------------------------------
PLANNER_LOG: list[dict] = []


def _golden_max(f, a, b, tol=1e-13):
    g = (math.sqrt(5) - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = f(c), f(d)
    while b - a > tol * (1 + abs(a) + abs(b)):
        if fc >= fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = f(d)
    x = 0.5 * (a + b)
    return x, f(x)


def run_outside_planner_v2(spec, pairs, e_in, delta=DELTA_DEFAULT, u_cost=U_DEFAULT):
    c_hat, conv = corson_converged(spec.n_nodes, spec.edges, pairs, gamma_c=1.0, total_budget_k=1.0, seed=0)
    c_hat /= float(np.sum(c_hat))
    r_unit = [solve_flow(spec.n_nodes, spec.edges, c_hat, s, t)[0] for s, t in pairs]

    def margin(m):
        return sum(max(0.0, e_in - r / m) for r in r_unit) / len(r_unit) - u_cost * delta * m

    def g(logm):
        return margin(math.exp(logm))
    lo, hi = math.log(1e-4), math.log(1e5)
    grid = np.linspace(lo, hi, 4001)
    vals = np.array([g(x) for x in grid])
    i = int(np.argmax(vals))
    a, b = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    x_best, f_best = _golden_max(g, a, b)
    f_best = max(f_best, float(vals[i]))
    check_ok = bool(f_best >= float(vals.max()) - 1e-12)
    m_star = math.exp(x_best) if f_best >= float(vals[i]) else math.exp(grid[i])
    feasible = bool(f_best >= 0.0)
    m_viable = None
    if feasible:  # the first run's objective: the largest material still within budget
        lo_m, hi_m = m_star, m_star * 2
        while margin(hi_m) >= 0 and hi_m < 1e9:
            lo_m, hi_m = hi_m, hi_m * 2
        for _ in range(200):
            mid = 0.5 * (lo_m + hi_m)
            if margin(mid) >= 0:
                lo_m = mid
            else:
                hi_m = mid
        m_viable = lo_m
    cond = m_star * c_hat if feasible else np.zeros(len(spec.edges))
    loops, n_act = count_loops(spec.n_nodes, spec.edges, cond, C_LOOP) if feasible else (0, 0)
    PLANNER_LOG.append(dict(graph=spec.name, e_in=e_in, n_pairs=len(pairs), feasible=feasible,
                            m_max_margin=m_star if feasible else None, max_margin=f_best,
                            m_largest_viable=m_viable, shape_iteration=conv, dense_check_ok=check_ok,
                            r_unit_mean=float(np.mean(r_unit))))
    return {"feasible": feasible, "cond": cond, "c_hat": c_hat, "m_tot": float(m_star) if feasible else 0.0,
            "loops": loops, "n_act": n_act,
            "mean_R_train": float(np.mean(r_unit) / m_star) if feasible else float("inf")}


# ---------------------------------------------------------------------------------------
# 4. Literature benchmark, converged
# ---------------------------------------------------------------------------------------
def benchmark_v2():
    n, edges = S.build_grid(8, 8)
    res = {}
    for label, pairs in [("steady_single", [(0, 63)]), ("moving_sink", [(0, i) for i in range(1, n)])]:
        res[label] = {}
        for gc in [0.25, 0.5, 0.75, 0.9]:
            c, conv = corson_converged(n, edges, pairs, gamma_c=gc, total_budget_k=10.0, seed=1)
            loops, n_act = count_loops(n, edges, c, thresh=1e-2)
            pos_conn = [math.isfinite(solve_flow(n, edges, c, s, t)[0]) for s, t in pairs]
            thr = np.where(c > 1e-2, c, 0.0)
            thr_conn = [math.isfinite(solve_flow(n, edges, thr, s, t)[0]) for s, t in pairs]
            res[label][str(gc)] = dict(loops_above_threshold=loops, edges_above_threshold=n_act,
                                       loops_any_positive=count_loops(n, edges, c, thresh=0.0)[0],
                                       destinations_connected=float(np.mean(pos_conn)),
                                       destinations_connected_above_threshold=float(np.mean(thr_conn)),
                                       **conv)
    return res


# ---------------------------------------------------------------------------------------
# 2. S1 steady states at the balance cap
# ---------------------------------------------------------------------------------------
def s1_steady_states(spec: GraphSpec, e_in: float = 9.0, n_starts: int = 40) -> dict:
    s, t = spec.fixed_job
    m = len(spec.edges)
    phi = spec.b_max / (B_REF + spec.b_max)
    k = ALPHA * phi / DELTA_DEFAULT

    def flows(full):
        return solve_flow(spec.n_nodes, spec.edges, full, s, t)

    rows = []
    for mask in range(1, 1 << m):
        sup = np.array([(mask >> i) & 1 for i in range(m)], dtype=bool)
        idx = np.flatnonzero(sup)
        if not math.isfinite(flows(sup.astype(float))[0]):
            continue

        def full_of(c):
            f = np.zeros(m)
            f[idx] = c
            return f

        def F(y):
            c = np.exp(np.clip(y, -30.0, 30.0))
            try:
                _, q = flows(full_of(c))
            except np.linalg.LinAlgError:
                return np.full(len(idx), 1e6)
            return 1.0 - k * np.abs(q[idx]) ** EXP_FLOW / c

        rng = np.random.default_rng(1000 + mask)
        found: list[np.ndarray] = []
        for _ in range(n_starts):
            y0 = np.log(rng.uniform(0.05, 3.0, size=len(idx)))
            with np.errstate(all="ignore"):
                sol = root(F, y0, method="hybr", tol=1e-14)
            if not np.all(np.isfinite(sol.x)):
                continue
            with np.errstate(over="ignore"):
                c = np.exp(sol.x)
            if c.min() <= 1e-9 or c.max() > 1e9:
                continue
            try:
                _, q = flows(full_of(c))
            except np.linalg.LinAlgError:
                continue
            resid = float(np.max(np.abs(c - k * np.abs(q[idx]) ** EXP_FLOW)))
            if resid >= 1e-10 or c.min() <= 1e-9:
                continue
            if all(np.max(np.abs(c - g)) > 1e-6 for g in found):
                found.append(c)
        for c in found:
            full = full_of(c)
            r_eff, _ = flows(full)

            def field(cv):
                _, q = flows(full_of(cv))
                return ALPHA * phi * np.abs(q[idx]) ** EXP_FLOW - DELTA_DEFAULT * cv
            J = np.zeros((len(idx), len(idx)))
            for j in range(len(idx)):
                h = 1e-6 * c[j]
                cp, cm = c.copy(), c.copy()
                cp[j] += h
                cm[j] -= h
                J[:, j] = (field(cp) - field(cm)) / (2 * h)
            ev = np.linalg.eigvals(J)
            mev = np.linalg.eigvals(np.eye(len(idx)) + S.DT * J)
            lam = float(np.max(ev.real))
            stab = "stable" if lam < -1e-7 else ("unstable" if lam > 1e-7 else "marginal")
            M = float(c.sum())
            upkeep = U_DEFAULT * DELTA_DEFAULT * M
            loops, n_act = count_loops(spec.n_nodes, spec.edges, full, thresh=1e-9)
            # below the cap the same support is steady with every conductance scaled by
            # k(B)/k(cap); the energy needed is R1/s + u*delta*M1*s for scale s <= 1
            s_opt = min(1.0, math.sqrt(r_eff / (U_DEFAULT * DELTA_DEFAULT * M)))
            cost_under_cap = r_eff / s_opt + U_DEFAULT * DELTA_DEFAULT * M * s_opt
            b_opt = B_REF * (phi * s_opt) / (1.0 - phi * s_opt)
            rows.append(dict(mask=mask, edges=idx.tolist(), n_edges=n_act, loops=loops,
                             least_energy_under_cap=cost_under_cap, balance_at_least=b_opt,
                             conductances=np.round(c, 10).tolist(), M=M, R=r_eff,
                             max_real_eigenvalue=lam, map_spectral_radius=float(np.max(np.abs(mev))),
                             stability=stab, upkeep_at_steady_state=upkeep,
                             energy_needed=r_eff + upkeep,
                             within_budget_at_e_in=bool(e_in - r_eff >= upkeep)))
    stable = [r for r in rows if r["stability"] == "stable"]
    return dict(e_in=e_in, balance_cap=spec.b_max, phi_at_cap=phi, k=k, starts_per_support=n_starts,
                supports_tried=(1 << m) - 1, solutions=len(rows), stable_solutions=len(stable),
                within_budget_stable=sum(r["within_budget_at_e_in"] for r in stable),
                best_energy_needed_at_cap=min((r["energy_needed"] for r in rows), default=None),
                best_stable_energy_needed_at_cap=min((r["energy_needed"] for r in stable), default=None),
                best_stationary_energy_needed=min((r["least_energy_under_cap"] for r in rows), default=None),
                best_stable_energy_needed=min((r["least_energy_under_cap"] for r in stable), default=None),
                solutions_list=rows)


# ---------------------------------------------------------------------------------------
# 5. Closure, three numbers kept apart
# ---------------------------------------------------------------------------------------
def closure_v2(spec: GraphSpec, s1_states: dict) -> dict:
    s, t = spec.fixed_job
    d = len(S.shortest_path_edges(spec.n_nodes, spec.edges, s, t))
    static = 2 * d * math.sqrt(U_DEFAULT * DELTA_DEFAULT)
    scan = []
    for e in np.round(np.arange(5.90, 6.30 + 1e-9, 0.01), 2):
        out = S.run_dynamics(spec, [spec.fixed_job], e_in=float(e), t_total=400.0)
        scan.append(dict(e_in=float(e), survived=out["survived"], collapse_time=out["collapse_time"],
                         m_tot=out["m_tot"], balance=out["balance"]))
    surv = [r["e_in"] for r in scan if r["survived"]]
    dead = [r["e_in"] for r in scan if not r["survived"]]
    threshold = None
    if surv:
        cands = [e for e in surv if all(x <= e or x in surv for x in [r["e_in"] for r in scan])
                 and all(r["survived"] for r in scan if r["e_in"] >= e)]
        threshold = min(cands) if cands else None
    return dict(static_bound=static, shortest_path_edges=d,
                local_rule_survival_threshold=threshold,
                note_threshold="smallest scanned E from which every higher scanned E survives; "
                               "None if the highest scanned E dies",
                highest_dead=max(dead) if dead else None, lowest_alive=min(surv) if surv else None,
                best_stationary_energy_needed=s1_states["best_stationary_energy_needed"],
                best_stable_energy_needed=s1_states["best_stable_energy_needed"], scan=scan)


# ---------------------------------------------------------------------------------------
def strict(x):
    if isinstance(x, dict):
        return {str(k): strict(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [strict(v) for v in x]
    if isinstance(x, np.ndarray):
        return strict(x.tolist())
    if isinstance(x, (np.bool_, bool)):
        return bool(x)
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (float, np.floating)):
        x = float(x)
        if math.isnan(x):
            return "nan"
        if math.isinf(x):
            return "inf" if x > 0 else "-inf"
        return x
    return x


def checks() -> str:
    specs = S.make_specs()
    s1 = specs["S1"]
    msgs = []
    for seed in range(5):
        _, rec = build_disordered_planar_v2(seed)
        c = rec["checks"]
        assert c["ok"], c
    msgs.append("L2 graphs: 5 of 5 planar, connected, edges <= 3n-6, separation > 1e-4")
    old = S.build_disordered_planar(0)
    msgs.append(f"(old L2 seed 0 had {len(old.edges)} edges)")
    p_hi = run_outside_planner_v2(s1, [s1.fixed_job], 6.0001)
    p_lo = run_outside_planner_v2(s1, [s1.fixed_job], 5.9999)
    assert p_hi["feasible"] and not p_lo["feasible"], (p_hi["feasible"], p_lo["feasible"])
    assert abs(PLANNER_LOG[-2]["max_margin"] - 1e-4) < 1e-8, PLANNER_LOG[-2]
    assert abs(p_hi["m_tot"] - 3.0) < 1e-4, p_hi["m_tot"]
    msgs.append("planner: S1 feasible at 6.0001 (margin 1e-4 at material 3), infeasible at 5.9999")
    st = s1_steady_states(s1, n_starts=10)
    k = st["k"]
    paths = [r for r in st["solutions_list"] if r["n_edges"] == 3 and r["loops"] == 0]
    assert len(paths) == 3 and all(max(abs(c - k) for c in r["conductances"]) < 1e-9 for r in paths)
    assert all(r["stability"] == "stable" for r in paths)
    assert abs(st["best_stable_energy_needed"] - 6.0) < 1e-9, st["best_stable_energy_needed"]
    msgs.append(f"S1: the three shortest paths are steady states with C = k = {k:.4f} on each link, stable; "
                "below the cap the best stable path needs exactly the static bound 6")
    PLANNER_LOG.clear()
    return "Checks: " + "; ".join(msgs)


def main():
    if "--check" in sys.argv:
        print(checks())
        return
    t0 = time.time()
    S.run_outside_planner = run_outside_planner_v2   # the pipeline looks it up by name
    specs = S.make_specs()
    print("1. literature benchmark (converged)", flush=True)
    lit = benchmark_v2()
    print("2. S1 steady states", flush=True)
    s1_states = s1_steady_states(specs["S1"], e_in=9.0)
    print("3. closure", flush=True)
    closure_old = S.closure_scans(specs)
    closure_new = closure_v2(specs["S1"], s1_states)

    def compare(spec, **kw):
        PLANNER_LOG.clear()
        out = S.compare_arms_and_payoff(spec, **kw)
        out["planner_detail"] = [dict(p) for p in PLANNER_LOG]
        return out
    print("4. small graphs", flush=True)
    small = [compare(specs[n], e_in=e, tau_switch=1.0, n_seeds=10)
             for n in ["S1", "S2", "S3"] for e in specs[n].e_in_levels]
    tau_s1 = [compare(specs["S1"], e_in=9.0, tau_switch=tau, n_seeds=10) for tau in [0.2, 5.0]]
    print("5. L1", flush=True)
    l1 = [compare(specs["L1"], e_in=e, tau_switch=1.0, n_seeds=5) for e in specs["L1"].e_in_levels]
    tau_l1 = [compare(specs["L1"], e_in=30.0, tau_switch=tau, n_seeds=5) for tau in [0.2, 5.0]]
    print("6. L2 (rebuilt graphs)", flush=True)
    l2, l2_graphs = [], []
    for gseed in range(5):
        g, rec = build_disordered_planar_v2(gseed)
        assert rec["checks"]["ok"], rec["checks"]
        l2_graphs.append(rec)
        l2.append(compare(g, e_in=30.0, tau_switch=1.0, n_seeds=3))
    print("7. feedback probes", flush=True)
    fb_s1 = S.feedback_threshold_probe(specs["S1"], e_in_train=9.0, e_in_probes=[3.5, 4.0, 4.5, 5.0, 6.0, 7.5, 9.0])
    fb_l1 = S.feedback_threshold_probe(specs["L1"], e_in_train=30.0, e_in_probes=[8.0, 10.0, 12.0, 16.0, 20.0, 24.0, 30.0])
    l1_rep = S.run_dynamics(specs["L1"], specs["L1"].train_pairs, e_in=30.0, t_total=60.0, tau_switch=1.0, seed=100)
    loop_sens = {str(th): count_loops(specs["L1"].n_nodes, specs["L1"].edges, l1_rep["cond"], thresh=th)[0]
                 for th in [1e-3, 1e-2, 1e-1]}
    payload = dict(
        elapsed_seconds=round(time.time() - t0, 2),
        note="Amendment 4, Part 4. Strings 'inf' and 'nan' stand for non-finite numbers. "
             "Arm 3 is now the planner that maximises the net margin; planner_detail also gives the "
             "largest material within budget, the first run's objective.",
        literature_check=lit, s1_steady_states=s1_states, closure=closure_old, closure_v2=closure_new,
        small_runs=small, tau_runs_s1=tau_s1, l1_runs=l1, tau_runs_l1=tau_l1, l2_runs=l2,
        l2_graphs=l2_graphs, feedback_probes={"S1": fb_s1, "L1": fb_l1},
        loop_threshold_sensitivity_L1=loop_sens,
        environment=dict(python=sys.version.split()[0], numpy=np.__version__,
                         scipy=__import__("scipy").__version__))
    (HERE / "results_summary_v2.json").write_text(json.dumps(strict(payload), indent=1, allow_nan=False))
    print(f"done in {payload['elapsed_seconds']} s")


if __name__ == "__main__":
    main()
