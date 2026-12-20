"""Self-maintaining transport network simulation (D68 brief).

Run with a single command:
    python simulate.py

Implements the frozen specification in DESIGN.md:
1. Literature benchmark check (Corson 2010 / Tero et al. 2007 tree vs. loop regimes).
2. Exhaustive steady-state enumeration on S1 (2x3 grid, 512 edge subsets).
3. Closure parameter scans & edge-of-closure decline dynamics (S1 and L1).
4. Four-arm comparisons (Self-maintaining, Free structure, Outside planner,
   Fixed material) + equal-material Controls (a) & (b) across S1, S2, S3, L1, L2.
5. Payoff of retained structure & feedback tests after demand shift.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import json
import math
from pathlib import Path
import time
import numpy as np

# Frozen model constants (DESIGN.md Section 5)
ALPHA = 1.0
GAMMA_RK = 2.0 / 3.0       # 2*gamma = 4/3 -> Corson gamma_C = 1/gamma_RK - 1 = 0.5
EXP_FLOW = 2.0 * GAMMA_RK
GAMMA_CORSON = 0.5
DELTA_DEFAULT = 0.5
U_DEFAULT = 2.0
B_REF = 2.0
C_INIT = 0.5
C_DEAD = 1e-4
C_LOOP = 1e-2
DT = 0.05


@dataclass
class GraphSpec:
    name: str
    n_nodes: int
    edges: np.ndarray          # shape (M, 2), int
    fixed_job: tuple[int, int]
    train_pairs: list[tuple[int, int]]
    held_pairs: list[tuple[int, int]]
    shift_pairs: list[tuple[int, int]]
    b_max: float
    b_init: float
    b_test: float
    e_in_levels: list[float]


def build_grid(rows: int, cols: int) -> tuple[int, np.ndarray]:
    edges = []
    for r in range(rows):
        for c in range(cols):
            u = r * cols + c
            if r + 1 < rows:
                edges.append((u, (r + 1) * cols + c))
            if c + 1 < cols:
                edges.append((u, r * cols + (c + 1)))
    return rows * cols, np.array(edges, dtype=int)


def build_wheel_8() -> tuple[int, np.ndarray]:
    edges = []
    for i in range(1, 8):
        edges.append((0, i))
        nxt = 1 if i == 7 else i + 1
        edges.append((i, nxt))
    return 8, np.array(edges, dtype=int)


def build_disordered_planar(seed: int, n_nodes: int = 100) -> GraphSpec:
    """100-node disordered planar proximity graph via 1/r^2 repulsion + k-NN planarization."""
    rng = np.random.default_rng(seed)
    pos = rng.uniform(0.05, 0.95, size=(n_nodes, 2))
    # 1/r^2 repulsive relaxation (Ronellenfitsch & Katifori 2016 SM p. 6)
    for _ in range(80):
        diff = pos[:, None, :] - pos[None, :, :]
        dist2 = np.sum(diff * diff, axis=2) + 1e-4
        np.fill_diagonal(dist2, 1.0)
        inv_r3 = 1.0 / (dist2 ** 1.5)
        np.fill_diagonal(inv_r3, 0.0)
        force = np.sum(diff * inv_r3[:, :, None], axis=1)
        # Soft confining push inside [0.04, 0.96]^2
        pos += 0.0005 * force
        pos = np.clip(pos, 0.04, 0.96)

    # Delaunay-free planar Gabriel graph + short non-crossing chords:
    # Gabriel graph (guaranteed planar and connected for generic points)
    # plus short non-crossing edges sorted by length.
    dmat = np.sqrt(np.sum((pos[:, None, :] - pos[None, :, :]) ** 2, axis=2))
    cand = []
    for i in range(n_nodes):
        for j in range(i + 1, n_nodes):
            # Gabriel test: no k inside diametral circle of (i, j)
            mid = 0.5 * (pos[i] + pos[j])
            r2 = 0.25 * dmat[i, j] ** 2
            dk2 = np.sum((pos - mid) ** 2, axis=1)
            dk2[i] = dk2[j] = r2 + 1.0
            if np.all(dk2 >= r2 - 1e-12):
                cand.append((i, j))

    # Add shortest non-crossing chords up to mean degree ~5.2 (planar triangulation-like)
    def segments_cross(a, b, c, d):
        if len({a, b, c, d}) < 4:
            return False
        p1, p2, p3, p4 = pos[a], pos[b], pos[c], pos[d]

        def ccw(p, q, r):
            return (r[1] - p[1]) * (q[0] - p[0]) > (q[1] - p[1]) * (r[0] - p[0])

        return ccw(p1, p3, p4) != ccw(p2, p3, p4) and ccw(p1, p2, p3) != ccw(p1, p2, p4)

    edge_set = set(cand)
    all_pairs = [(dmat[i, j], i, j) for i in range(n_nodes) for j in range(i + 1, n_nodes) if (i, j) not in edge_set]
    all_pairs.sort()
    edges_list = list(cand)
    for dist, i, j in all_pairs:
        if dist > 0.28:
            break
        if not any(segments_cross(i, j, u, v) for (u, v) in edges_list):
            edges_list.append((i, j))
        if len(edges_list) >= int(2.6 * n_nodes):
            break

    edges = np.array(edges_list, dtype=int)
    center = np.array([0.5, 0.5])
    landmarks = []
    for k in range(6):
        ang = k * math.pi / 3.0
        target = center + 0.35 * np.array([math.cos(ang), math.sin(ang)])
        dists = np.linalg.norm(pos - target, axis=1)
        for idx in np.argsort(dists):
            if int(idx) not in landmarks:
                landmarks.append(int(idx))
                break

    # Interior pair near center
    cdists = np.linalg.norm(pos - center, axis=1)
    center_nodes = [int(x) for x in np.argsort(cdists) if int(x) not in landmarks]
    m1, m2 = center_nodes[0], center_nodes[4]
    m3, m4 = center_nodes[2], center_nodes[6]

    L = landmarks
    train_pairs = [
        (L[0], L[3]), (L[1], L[4]), (L[2], L[5]),
        (L[0], L[2]), (L[2], L[4]), (L[4], L[0]),
    ]
    held_pairs = [
        (L[0], L[1]), (L[1], L[2]), (L[2], L[3]),
        (L[3], L[4]), (L[4], L[5]), (L[5], L[0]),
        (m1, m2), (m3, m4),
    ]
    return GraphSpec(
        name=f"L2_seed{seed}",
        n_nodes=n_nodes,
        edges=edges,
        fixed_job=(L[0], L[3]),
        train_pairs=train_pairs,
        held_pairs=held_pairs,
        shift_pairs=[(L[0], L[1]), (m1, m2)],
        b_max=25.0,
        b_init=15.0,
        b_test=15.0,
        e_in_levels=[24.0, 30.0, 40.0],
    )


def make_specs() -> dict[str, GraphSpec]:
    n1, e1 = build_grid(2, 3)
    s1 = GraphSpec(
        name="S1_2x3",
        n_nodes=n1,
        edges=e1,
        fixed_job=(0, 5),
        train_pairs=[(0, 5), (2, 3), (0, 3), (2, 5)],
        held_pairs=[(0, 2), (3, 5), (1, 4), (0, 4), (1, 5)],
        shift_pairs=[(1, 4), (0, 2)],
        b_max=10.0,
        b_init=5.0,
        b_test=5.0,
        e_in_levels=[7.5, 9.0, 12.0],
    )
    n2, e2 = build_grid(2, 4)
    s2 = GraphSpec(
        name="S2_2x4",
        n_nodes=n2,
        edges=e2,
        fixed_job=(0, 7),
        train_pairs=[(0, 7), (3, 4), (0, 4), (3, 7)],
        held_pairs=[(0, 3), (4, 7), (1, 6), (2, 5), (1, 5)],
        shift_pairs=[(1, 6), (0, 3)],
        b_max=10.0,
        b_init=5.0,
        b_test=5.0,
        e_in_levels=[7.5, 9.0, 12.0],
    )
    n3, e3 = build_wheel_8()
    s3 = GraphSpec(
        name="S3_wheel8",
        n_nodes=n3,
        edges=e3,
        fixed_job=(1, 4),
        train_pairs=[(1, 4), (2, 5), (3, 6), (4, 7), (5, 1), (6, 2)],
        held_pairs=[(1, 2), (2, 3), (3, 4), (1, 3), (2, 4), (0, 3), (0, 6)],
        shift_pairs=[(1, 3), (2, 4)],
        b_max=10.0,
        b_init=5.0,
        b_test=5.0,
        e_in_levels=[7.5, 9.0, 12.0],
    )
    n4, e4 = build_grid(10, 10)

    def idx(r: int, c: int) -> int:
        return 10 * r + c

    l1 = GraphSpec(
        name="L1_10x10",
        n_nodes=n4,
        edges=e4,
        fixed_job=(idx(2, 2), idx(7, 7)),
        train_pairs=[
            (idx(2, 2), idx(7, 7)),
            (idx(2, 7), idx(7, 2)),
            (idx(1, 4), idx(8, 5)),
            (idx(4, 1), idx(5, 8)),
            (idx(1, 1), idx(8, 8)),
            (idx(1, 8), idx(8, 1)),
        ],
        held_pairs=[
            (idx(2, 2), idx(2, 7)),
            (idx(7, 2), idx(7, 7)),
            (idx(2, 2), idx(7, 2)),
            (idx(2, 7), idx(7, 7)),
            (idx(3, 4), idx(6, 5)),
            (idx(4, 3), idx(5, 6)),
            (idx(0, 4), idx(9, 5)),
            (idx(4, 0), idx(5, 9)),
            (idx(2, 4), idx(7, 5)),
            (idx(1, 6), idx(8, 3)),
        ],
        shift_pairs=[(idx(2, 2), idx(2, 7)), (idx(3, 4), idx(6, 5))],
        b_max=25.0,
        b_init=15.0,
        b_test=15.0,
        e_in_levels=[24.0, 30.0, 40.0],
    )
    return {"S1": s1, "S2": s2, "S3": s3, "L1": l1}


def solve_flow(
    n_nodes: int,
    edges: np.ndarray,
    cond: np.ndarray,
    src: int,
    snk: int,
) -> tuple[float, np.ndarray]:
    """Solve Kirchhoff flow for unit current src -> snk on active edges (cond > 0).

    Returns (effective_resistance, edge_flows). If src and snk are disconnected,
    returns (inf, zeros).
    """
    active_mask = cond > 0.0
    if not np.any(active_mask):
        return float("inf"), np.zeros(len(edges), dtype=float)

    u_arr = edges[:, 0]
    v_arr = edges[:, 1]

    # Fast path when all edges are active (common early/dense case)
    if np.all(active_mask):
        mask_other = np.ones(n_nodes, dtype=bool)
        mask_other[snk] = False
        local_idx = np.full(n_nodes, -1, dtype=int)
        local_idx[mask_other] = np.arange(n_nodes - 1)
        m_red = n_nodes - 1
        lap = np.zeros((m_red, m_red), dtype=float)
        iu = local_idx[u_arr]
        iv = local_idx[v_arr]
        mu = iu >= 0
        mv = iv >= 0
        mb = mu & mv
        np.add.at(lap, (iu[mu], iu[mu]), cond[mu])
        np.add.at(lap, (iv[mv], iv[mv]), cond[mv])
        np.add.at(lap, (iu[mb], iv[mb]), -cond[mb])
        np.add.at(lap, (iv[mb], iu[mb]), -cond[mb])
        rhs = np.zeros(m_red, dtype=float)
        rhs[local_idx[src]] = 1.0
        try:
            p_red = np.linalg.solve(lap, rhs)
            pot = np.zeros(n_nodes, dtype=float)
            pot[mask_other] = p_red
            flows = cond * (pot[u_arr] - pot[v_arr])
            return float(pot[src]), flows
        except np.linalg.LinAlgError:
            pass  # Fall through to component BFS if graph has disconnected nodes

    adj: list[list[int]] = [[] for _ in range(n_nodes)]
    for e_idx in np.flatnonzero(active_mask):
        u = int(u_arr[e_idx])
        v = int(v_arr[e_idx])
        adj[u].append(v)
        adj[v].append(u)

    visited = np.zeros(n_nodes, dtype=bool)
    visited[src] = True
    q = deque([src])
    comp = []
    while q:
        cur = q.popleft()
        comp.append(cur)
        for nb in adj[cur]:
            if not visited[nb]:
                visited[nb] = True
                q.append(nb)

    if not visited[snk]:
        return float("inf"), np.zeros(len(edges), dtype=float)

    comp_other = [v for v in comp if v != snk]
    if not comp_other:
        return 0.0, np.zeros(len(edges), dtype=float)

    local_idx = np.full(n_nodes, -1, dtype=int)
    local_idx[comp_other] = np.arange(len(comp_other))

    m_red = len(comp_other)
    lap = np.zeros((m_red, m_red), dtype=float)
    comp_edges = np.flatnonzero(active_mask & visited[u_arr] & visited[v_arr])

    c_ce = cond[comp_edges]
    iu = local_idx[u_arr[comp_edges]]
    iv = local_idx[v_arr[comp_edges]]
    mu = iu >= 0
    mv = iv >= 0
    mb = mu & mv
    np.add.at(lap, (iu[mu], iu[mu]), c_ce[mu])
    np.add.at(lap, (iv[mv], iv[mv]), c_ce[mv])
    np.add.at(lap, (iu[mb], iv[mb]), -c_ce[mb])
    np.add.at(lap, (iv[mb], iu[mb]), -c_ce[mb])

    rhs = np.zeros(m_red, dtype=float)
    rhs[local_idx[src]] = 1.0
    p_red = np.linalg.solve(lap, rhs)

    pot = np.zeros(n_nodes, dtype=float)
    pot[comp_other] = p_red

    flows = np.zeros(len(edges), dtype=float)
    flows[comp_edges] = c_ce * (pot[u_arr[comp_edges]] - pot[v_arr[comp_edges]])
    r_eff = float(pot[src])
    return r_eff, flows


def count_loops(n_nodes: int, edges: np.ndarray, cond: np.ndarray, thresh: float = C_LOOP) -> tuple[int, int]:
    """Return (independent_loops, active_edge_count) over edges with cond > thresh."""
    act = np.flatnonzero(cond > thresh)
    if len(act) == 0:
        return 0, 0
    parent = list(range(n_nodes))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    active_nodes = set()
    for e_idx in act:
        u = int(edges[e_idx, 0])
        v = int(edges[e_idx, 1])
        active_nodes.add(u)
        active_nodes.add(v)
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv

    comps = len({find(v) for v in active_nodes})
    loops = len(act) - len(active_nodes) + comps
    return int(loops), int(len(act))


def shortest_path_edges(n_nodes: int, edges: np.ndarray, src: int, snk: int) -> list[int]:
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n_nodes)]
    for e_idx, (u, v) in enumerate(edges):
        adj[int(u)].append((int(v), e_idx))
        adj[int(v)].append((int(u), e_idx))
    prev = [(-1, -1)] * n_nodes
    prev[src] = (src, -1)
    q = deque([src])
    while q:
        cur = q.popleft()
        if cur == snk:
            break
        for nb, e_idx in adj[cur]:
            if prev[nb][0] == -1:
                prev[nb] = (cur, e_idx)
                q.append(nb)
    path_edges = []
    cur = snk
    while cur != src:
        p, e_idx = prev[cur]
        path_edges.append(e_idx)
        cur = p
    return path_edges


def evaluate_held_out(
    n_nodes: int,
    edges: np.ndarray,
    cond: np.ndarray,
    held_pairs: list[tuple[int, int]],
) -> dict:
    rs = []
    for s, t in held_pairs:
        r_eff, _ = solve_flow(n_nodes, edges, cond, s, t)
        rs.append(r_eff)
    finite_rs = [r for r in rs if math.isfinite(r)]
    conds = [1.0 / r if (math.isfinite(r) and r > 0) else 0.0 for r in rs]
    return {
        "n_pairs": len(held_pairs),
        "connected_frac": len(finite_rs) / len(held_pairs),
        "median_R": float(np.median(finite_rs)) if finite_rs else float("inf"),
        "iqr_R": float(np.percentile(finite_rs, 75) - np.percentile(finite_rs, 25)) if len(finite_rs) >= 2 else 0.0,
        "mean_conductance": float(np.mean(conds)),
        "all_R": rs,
    }


def make_controls(
    spec: GraphSpec,
    m_tot: float,
    cond_ref: np.ndarray,
) -> dict[str, np.ndarray]:
    """Control (a) uniform spread over all edges (and active edges); Control (b) single-job shortest path."""
    m_edges = len(spec.edges)
    ctrl_a_all = np.full(m_edges, m_tot / m_edges, dtype=float)
    act = cond_ref > C_LOOP
    if np.any(act):
        ctrl_a_act = np.where(act, m_tot / int(np.sum(act)), 0.0)
    else:
        ctrl_a_act = ctrl_a_all.copy()
    sp = shortest_path_edges(spec.n_nodes, spec.edges, spec.fixed_job[0], spec.fixed_job[1])
    ctrl_b = np.zeros(m_edges, dtype=float)
    if sp:
        ctrl_b[sp] = m_tot / len(sp)
    return {"ctrl_a_all": ctrl_a_all, "ctrl_a_act": ctrl_a_act, "ctrl_b": ctrl_b}


def run_dynamics(
    spec: GraphSpec,
    pairs: list[tuple[int, int]],
    e_in: float,
    t_total: float,
    delta: float = DELTA_DEFAULT,
    u_cost: float = U_DEFAULT,
    tau_switch: float = 1.0,
    seed: int = 0,
    init_cond: np.ndarray | None = None,
    init_balance: float | None = None,
    free_structure: bool = False,
    stochastic_order: bool = False,
    jitter_init: bool = False,
) -> dict:
    rng = np.random.default_rng(seed)
    m_edges = len(spec.edges)
    if init_cond is None:
        cond = np.full(m_edges, C_INIT, dtype=float)
        if jitter_init:
            cond *= rng.uniform(0.9, 1.1, size=m_edges)
    else:
        cond = init_cond.copy()

    balance = spec.b_init if init_balance is None else float(init_balance)
    n_steps = int(round(t_total / DT))
    switch_steps = max(1, int(round(tau_switch / DT)))

    if free_structure:
        delta_eff = 0.0
        u_eff = 0.0
    else:
        delta_eff = delta
        u_eff = u_cost

    pair_idx = 0
    if stochastic_order and len(pairs) > 1:
        pair_idx = int(rng.integers(0, len(pairs)))

    total_upkeep_spent = 0.0
    viable_streak = 0
    viable_steps_req = max(1, int(round(2.0 / DT)))
    t_viable: float | None = None
    upkeep_to_viable: float | None = None
    history_m = []
    collapse_time: float | None = None

    for step in range(n_steps):
        if step > 0 and step % switch_steps == 0 and len(pairs) > 1:
            if stochastic_order:
                pair_idx = int(rng.integers(0, len(pairs)))
            else:
                pair_idx = (pair_idx + 1) % len(pairs)

        src, snk = pairs[pair_idx]
        r_eff, flows = solve_flow(spec.n_nodes, spec.edges, cond, src, snk)
        earn_rate = max(0.0, e_in - r_eff) if math.isfinite(r_eff) else 0.0

        phi = balance / (B_REF + balance) if balance > 0.0 else 0.0
        r_want = ALPHA * (np.abs(flows) ** EXP_FLOW)
        r_req = phi * r_want

        if u_eff > 0.0:
            u_req_step = u_eff * float(np.sum(r_req)) * DT
            b_avail = balance + earn_rate * DT
            if u_req_step > b_avail and u_req_step > 0.0:
                scale = max(0.0, b_avail / u_req_step)
                r_actual = r_req * scale
                spend = b_avail
                balance = 0.0
            else:
                r_actual = r_req
                spend = u_req_step
                balance = min(spec.b_max, b_avail - spend)
        else:
            r_actual = r_req
            spend = 0.0
            balance = min(spec.b_max, balance + earn_rate * DT)

        total_upkeep_spent += spend
        cond = cond + (r_actual - delta_eff * cond) * DT
        if not free_structure:
            cond[cond < C_DEAD] = 0.0

        m_tot = float(np.sum(cond))
        if not free_structure and collapse_time is None and m_tot <= 1e-2:
            collapse_time = (step + 1) * DT

        if not free_structure:
            req_maint = u_eff * delta_eff * m_tot
            if math.isfinite(r_eff) and earn_rate >= req_maint and earn_rate > 0.0:
                viable_streak += 1
                if viable_streak >= viable_steps_req and t_viable is None:
                    t_viable = max(0.0, (step + 1 - viable_steps_req) * DT)
                    upkeep_to_viable = total_upkeep_spent
            else:
                viable_streak = 0

        if step % max(1, n_steps // 20) == 0:
            history_m.append((round(step * DT, 2), round(m_tot, 4), round(balance, 4)))

    # Evaluate average earnings across training pairs
    mean_r_train = []
    mean_earn_train = []
    for s, t in pairs:
        r_eff, _ = solve_flow(spec.n_nodes, spec.edges, cond, s, t)
        mean_r_train.append(r_eff)
        mean_earn_train.append(max(0.0, e_in - r_eff) if math.isfinite(r_eff) else 0.0)

    loops, n_act = count_loops(spec.n_nodes, spec.edges, cond, C_LOOP)
    m_tot = float(np.sum(cond))
    survived = bool(m_tot > 1e-2 and np.mean(mean_earn_train) > 0.0)

    return {
        "cond": cond,
        "balance": float(balance),
        "m_tot": m_tot,
        "loops": loops,
        "n_act": n_act,
        "survived": survived,
        "collapse_time": collapse_time,
        "mean_R_train": float(np.mean(mean_r_train)) if all(math.isfinite(x) for x in mean_r_train) else float("inf"),
        "mean_earn_train": float(np.mean(mean_earn_train)),
        "total_upkeep_spent": float(total_upkeep_spent),
        "t_viable": t_viable,
        "upkeep_to_viable": upkeep_to_viable,
        "history_m": history_m,
    }


def optimize_corson(
    n_nodes: int,
    edges: np.ndarray,
    pairs: list[tuple[int, int]],
    gamma_c: float,
    total_budget_k: float = 1.0,
    n_iter: int = 120,
    seed: int = 0,
) -> np.ndarray:
    """Iterate Corson (2010) Eq. 6 for fixed sum(C^gamma_c) = K^gamma_c."""
    rng = np.random.default_rng(seed)
    m_edges = len(edges)
    cond = rng.uniform(0.5, 1.5, size=m_edges)
    cond /= np.sum(cond ** gamma_c) ** (1.0 / gamma_c)
    cond *= total_budget_k

    exp1 = 1.0 / (1.0 + gamma_c)
    exp2 = gamma_c / (1.0 + gamma_c)

    for _ in range(n_iter):
        # Batch solve when graph is connected (single matrix factorization across all pairs)
        u_arr = edges[:, 0]
        v_arr = edges[:, 1]
        lap_full = np.zeros((n_nodes, n_nodes), dtype=float)
        np.add.at(lap_full, (u_arr, u_arr), cond)
        np.add.at(lap_full, (v_arr, v_arr), cond)
        np.add.at(lap_full, (u_arr, v_arr), -cond)
        np.add.at(lap_full, (v_arr, u_arr), -cond)
        try:
            rhs_mat = np.zeros((n_nodes - 1, len(pairs)), dtype=float)
            for k, (s, t) in enumerate(pairs):
                if s > 0:
                    rhs_mat[s - 1, k] += 1.0
                if t > 0:
                    rhs_mat[t - 1, k] -= 1.0
            p_sub = np.linalg.solve(lap_full[1:, 1:], rhs_mat)
            pots = np.vstack([np.zeros((1, len(pairs)), dtype=float), p_sub])
            flows_mat = cond[:, None] * (pots[u_arr, :] - pots[v_arr, :])
            q2_mean = np.mean(flows_mat * flows_mat, axis=1)
        except np.linalg.LinAlgError:
            q2_mean = np.zeros(m_edges, dtype=float)
            for s, t in pairs:
                _, flows = solve_flow(n_nodes, edges, cond, s, t)
                q2_mean += flows * flows
            q2_mean /= len(pairs)
        numer = np.power(np.maximum(q2_mean, 0.0), exp1)
        denom = float(np.sum(np.power(np.maximum(q2_mean, 0.0), exp2)))
        if denom <= 0.0:
            break
        cond_new = (numer / (denom ** (1.0 / gamma_c))) * total_budget_k
        cond = 0.5 * cond + 0.5 * cond_new
        cond[cond < 1e-12] = 0.0
    return cond


def run_outside_planner(
    spec: GraphSpec,
    pairs: list[tuple[int, int]],
    e_in: float,
    delta: float = DELTA_DEFAULT,
    u_cost: float = U_DEFAULT,
) -> dict:
    """Arm 3: exact convex global optimizer for min E[R_st(C)] subject to u*delta*sum(C) <= E[Pi(C)]."""
    # Step 1: unit-conductance global optimum C_hat (Corson gamma_C = 1.0)
    c_hat = optimize_corson(spec.n_nodes, spec.edges, pairs, gamma_c=1.0, total_budget_k=1.0, n_iter=150, seed=0)
    c_hat /= float(np.sum(c_hat))

    # Evaluate unit-scale resistances for each pair in pairs
    r_unit = []
    for s, t in pairs:
        r_eff, _ = solve_flow(spec.n_nodes, spec.edges, c_hat, s, t)
        r_unit.append(r_eff)

    def net_margin(m_tot: float) -> float:
        if m_tot <= 0.0:
            return -1.0
        earn = sum(max(0.0, e_in - r / m_tot) for r in r_unit) / len(r_unit)
        return earn - u_cost * delta * m_tot

    # Scan for feasible m_tot range
    grid = np.geomspace(1e-2, 500.0, 400)
    margins = [net_margin(float(m)) for m in grid]
    pos_idx = [i for i, val in enumerate(margins) if val >= 0.0]
    if not pos_idx:
        return {
            "feasible": False,
            "cond": np.zeros(len(spec.edges)),
            "m_tot": 0.0,
            "loops": 0,
            "mean_R_train": float("inf"),
        }

    # Bisect upper root (largest viable m_tot -> minimum dissipation within budget)
    lo = float(grid[pos_idx[-1]])
    hi = float(grid[min(len(grid) - 1, pos_idx[-1] + 1)]) if pos_idx[-1] + 1 < len(grid) else lo * 2.0
    while net_margin(hi) >= 0.0 and hi < 1e6:
        lo = hi
        hi *= 2.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if net_margin(mid) >= 0.0:
            lo = mid
        else:
            hi = mid
    m_max_viable = lo
    cond = m_max_viable * c_hat
    loops, n_act = count_loops(spec.n_nodes, spec.edges, cond, C_LOOP)
    return {
        "feasible": True,
        "cond": cond,
        "c_hat": c_hat,
        "m_tot": float(m_max_viable),
        "loops": loops,
        "n_act": n_act,
        "mean_R_train": float(np.mean(r_unit) / m_max_viable),
    }


def benchmark_literature_check() -> dict:
    """Reproduce Corson (2010) tree (steady) vs. loop (fluctuating) transition on 8x8 grid."""
    n, edges = build_grid(8, 8)
    steady_pair = [(0, 63)]
    moving_pairs = [(0, i) for i in range(1, n)]
    res = {}
    for label, pairs in [("steady_single", steady_pair), ("moving_sink", moving_pairs)]:
        res[label] = {}
        for gamma_c in [0.25, 0.5, 0.75, 0.9]:
            c = optimize_corson(n, edges, pairs, gamma_c=gamma_c, total_budget_k=10.0, n_iter=120, seed=1)
            loops, n_act = count_loops(n, edges, c, thresh=1e-2)
            res[label][str(gamma_c)] = {"loops": loops, "n_act": n_act}
    return res


def exhaustive_s1_steady_states(spec: GraphSpec, e_in: float = 9.0) -> dict:
    """Enumerate all 512 edge subsets of S1 (2x3 grid) for fixed job (0, 5)."""
    m_edges = len(spec.edges)
    s, t = spec.fixed_job
    viable_topologies = []
    # Also solve fixed-point conductances for each topology where (0,5) is connected
    for mask in range(1, 1 << m_edges):
        active = np.array([(mask >> i) & 1 for i in range(m_edges)], dtype=float)
        # Solve unit-scale flow on active edges iteratively to find local-rule fixed point:
        # C_e = (alpha/delta)*phi* |Q_e|^{4/3} -> scale-invariant direction + scalar amplitude!
        c = active.copy()
        r_eff, _ = solve_flow(spec.n_nodes, spec.edges, c, s, t)
        if not math.isfinite(r_eff):
            continue
        # Fixed-point direction under local rule: iterate C <- active * |Q(C)|^{4/3}, normalized
        for _ in range(100):
            _, q = solve_flow(spec.n_nodes, spec.edges, c, s, t)
            c_next = active * (np.abs(q) ** EXP_FLOW)
            norm = float(np.sum(c_next))
            if norm <= 1e-15:
                break
            c_next /= norm
            if np.max(np.abs(c_next - c)) < 1e-10:
                c = c_next
                break
            c = 0.5 * c + 0.5 * c_next
        # Check which edges actually survived fixed-point iteration (> 1e-6)
        surv_mask = 0
        for i in range(m_edges):
            if c[i] > 1e-6:
                surv_mask |= (1 << i)
        if surv_mask != mask:
            continue  # collapses to a smaller subset
        # Unit-sum effective resistance R_unit on this exact support
        r_unit, q_unit = solve_flow(spec.n_nodes, spec.edges, c, s, t)
        # Budget condition: u*delta*M <= e_in - R_unit/M  => u*delta*M^2 - e_in*M + R_unit <= 0
        disc = e_in * e_in - 4.0 * U_DEFAULT * DELTA_DEFAULT * r_unit
        if disc >= 0.0:
            m_low = (e_in - math.sqrt(disc)) / (2.0 * U_DEFAULT * DELTA_DEFAULT)
            m_high = (e_in + math.sqrt(disc)) / (2.0 * U_DEFAULT * DELTA_DEFAULT)
            loops, n_act = count_loops(spec.n_nodes, spec.edges, c, thresh=1e-6)
            viable_topologies.append({
                "mask": mask,
                "n_edges": n_act,
                "loops": loops,
                "r_unit": round(r_unit, 4),
                "m_low": round(m_low, 4),
                "m_high": round(m_high, 4),
                "e_crit": round(2.0 * math.sqrt(U_DEFAULT * DELTA_DEFAULT * r_unit), 4),
            })
    return {
        "e_in": e_in,
        "total_subsets": 1 << m_edges,
        "distinct_fixed_point_topologies": len(viable_topologies),
        "topologies": viable_topologies,
    }


def closure_scans(specs: dict[str, GraphSpec]) -> dict:
    s1 = specs["S1"]
    l1 = specs["L1"]
    e_scan_s1 = []
    for e_in in [2.0, 3.0, 4.0, 5.0, 5.5, 5.8, 5.95, 6.05, 6.2, 6.5, 7.0, 8.0, 10.0, 12.0]:
        out = run_dynamics(s1, [s1.fixed_job], e_in=e_in, t_total=200.0)
        e_scan_s1.append({
            "e_in": e_in,
            "survived": out["survived"],
            "m_tot": round(out["m_tot"], 4),
            "loops": out["loops"],
            "collapse_time": out["collapse_time"],
            "mean_earn": round(out["mean_earn_train"], 4),
        })

    # Edge-of-closure decline dynamics around E_crit = 6.0 on S1
    edge_runs = []
    for e_in in [5.8, 5.95, 5.99, 6.01, 6.05]:
        out = run_dynamics(s1, [s1.fixed_job], e_in=e_in, t_total=400.0)
        edge_runs.append({
            "e_in": e_in,
            "survived": out["survived"],
            "collapse_time": out["collapse_time"],
            "m_tot": round(out["m_tot"], 4),
            "history_sample": out["history_m"][::2],
        })

    du_scan_s1 = []
    for d in [0.1, 0.25, 0.5, 0.75, 1.0]:
        for u in [0.5, 1.0, 2.0, 3.0]:
            out = run_dynamics(s1, [s1.fixed_job], e_in=8.0, t_total=200.0, delta=d, u_cost=u)
            du_scan_s1.append({
                "delta": d,
                "u": u,
                "u_delta": round(d * u, 4),
                "survived": out["survived"],
                "m_tot": round(out["m_tot"], 4),
                "collapse_time": out["collapse_time"],
            })

    e_scan_l1 = []
    for e_in in [10.0, 14.0, 18.0, 20.0, 22.0, 24.0, 28.0, 32.0, 40.0]:
        out = run_dynamics(l1, [l1.fixed_job], e_in=e_in, t_total=150.0)
        e_scan_l1.append({
            "e_in": e_in,
            "survived": out["survived"],
            "m_tot": round(out["m_tot"], 4),
            "loops": out["loops"],
            "collapse_time": out["collapse_time"],
        })

    return {
        "s1_e_scan": e_scan_s1,
        "s1_edge_decline": edge_runs,
        "s1_du_scan": du_scan_s1,
        "l1_e_scan": e_scan_l1,
    }


def compare_arms_and_payoff(spec: GraphSpec, e_in: float, tau_switch: float = 1.0, n_seeds: int = 5) -> dict:
    """Run all 4 arms + controls + demand-shift payoff/feedback on one GraphSpec."""
    fixed_records = []
    change_records = []

    for seed in range(n_seeds):
        # Arm 1: Self-maintaining
        a1_fix = run_dynamics(spec, [spec.fixed_job], e_in=e_in, t_total=60.0, seed=seed, jitter_init=True)
        a1_chg = run_dynamics(
            spec, spec.train_pairs, e_in=e_in, t_total=60.0, tau_switch=tau_switch,
            seed=100 + seed, stochastic_order=True, jitter_init=True,
        )

        # Controls for Arm 1
        c1_fix = make_controls(spec, a1_fix["m_tot"], a1_fix["cond"])
        c1_chg = make_controls(spec, a1_chg["m_tot"], a1_chg["cond"])

        h1_fix = evaluate_held_out(spec.n_nodes, spec.edges, a1_fix["cond"], spec.held_pairs)
        hc1a_fix = evaluate_held_out(spec.n_nodes, spec.edges, c1_fix["ctrl_a_all"], spec.held_pairs)
        hc1b_fix = evaluate_held_out(spec.n_nodes, spec.edges, c1_fix["ctrl_b"], spec.held_pairs)

        h1_chg = evaluate_held_out(spec.n_nodes, spec.edges, a1_chg["cond"], spec.held_pairs)
        hc1a_chg = evaluate_held_out(spec.n_nodes, spec.edges, c1_chg["ctrl_a_all"], spec.held_pairs)
        hc1a_act_chg = evaluate_held_out(spec.n_nodes, spec.edges, c1_chg["ctrl_a_act"], spec.held_pairs)
        hc1b_chg = evaluate_held_out(spec.n_nodes, spec.edges, c1_chg["ctrl_b"], spec.held_pairs)

        # Payoff & feedback test on shift_pairs (first shift_pair primary)
        shift_results = {}
        for sp in spec.shift_pairs:
            fresh = run_dynamics(
                spec, [sp], e_in=e_in, t_total=40.0, seed=seed,
                init_cond=np.full(len(spec.edges), C_INIT), init_balance=spec.b_test,
            )
            from_fix = run_dynamics(
                spec, [sp], e_in=e_in, t_total=40.0, seed=seed,
                init_cond=a1_fix["cond"], init_balance=spec.b_test,
            )
            from_chg = run_dynamics(
                spec, [sp], e_in=e_in, t_total=40.0, seed=seed,
                init_cond=a1_chg["cond"], init_balance=spec.b_test,
            )
            shift_results[f"{sp[0]}-{sp[1]}"] = {
                "fresh": {
                    "survived": fresh["survived"],
                    "t_viable": fresh["t_viable"],
                    "upkeep_to_viable": fresh["upkeep_to_viable"],
                    "end_balance": round(fresh["balance"], 4),
                    "m_after": round(fresh["m_tot"], 4),
                    "loops_after": fresh["loops"],
                },
                "from_fixed": {
                    "survived": from_fix["survived"],
                    "t_viable": from_fix["t_viable"],
                    "upkeep_to_viable": from_fix["upkeep_to_viable"],
                    "end_balance": round(from_fix["balance"], 4),
                    "m_after": round(from_fix["m_tot"], 4),
                    "loops_after": from_fix["loops"],
                },
                "from_changing": {
                    "survived": from_chg["survived"],
                    "t_viable": from_chg["t_viable"],
                    "upkeep_to_viable": from_chg["upkeep_to_viable"],
                    "end_balance": round(from_chg["balance"], 4),
                    "m_after": round(from_chg["m_tot"], 4),
                    "loops_after": from_chg["loops"],
                },
            }

        fixed_records.append({
            "m_tot": a1_fix["m_tot"],
            "loops": a1_fix["loops"],
            "survived": a1_fix["survived"],
            "held_conn": h1_fix["connected_frac"],
            "held_cond": h1_fix["mean_conductance"],
            "held_med_R": h1_fix["median_R"],
            "ctrl_a_cond": hc1a_fix["mean_conductance"],
            "ctrl_b_cond": hc1b_fix["mean_conductance"],
        })
        change_records.append({
            "m_tot": a1_chg["m_tot"],
            "loops": a1_chg["loops"],
            "survived": a1_chg["survived"],
            "held_conn": h1_chg["connected_frac"],
            "held_cond": h1_chg["mean_conductance"],
            "held_med_R": h1_chg["median_R"],
            "ctrl_a_all_cond": hc1a_chg["mean_conductance"],
            "ctrl_a_act_cond": hc1a_act_chg["mean_conductance"],
            "ctrl_b_cond": hc1b_chg["mean_conductance"],
            "ctrl_a_all_med_R": hc1a_chg["median_R"],
            "ctrl_b_conn": hc1b_chg["connected_frac"],
            "shift": shift_results,
        })

    # Arm 2 (Free structure), Arm 3 (Outside planner), Arm 4 (Fixed material) - deterministic / single representative
    a2_fix = run_dynamics(spec, [spec.fixed_job], e_in=e_in, t_total=60.0, free_structure=True)
    a2_chg = run_dynamics(spec, spec.train_pairs, e_in=e_in, t_total=60.0, tau_switch=tau_switch, free_structure=True)
    c2_chg = make_controls(spec, a2_chg["m_tot"], a2_chg["cond"])

    a3_fix = run_outside_planner(spec, [spec.fixed_job], e_in=e_in)
    a3_chg = run_outside_planner(spec, spec.train_pairs, e_in=e_in)

    # Arm 4 matched in total conductance to Arm 1 changing-world mean M_tot
    mean_m_chg = float(np.mean([r["m_tot"] for r in change_records]))
    a4_fix = optimize_corson(spec.n_nodes, spec.edges, [spec.fixed_job], gamma_c=GAMMA_CORSON, total_budget_k=1.0)
    a4_fix *= mean_m_chg / max(1e-12, float(np.sum(a4_fix)))
    a4_chg = optimize_corson(spec.n_nodes, spec.edges, spec.train_pairs, gamma_c=GAMMA_CORSON, total_budget_k=1.0)
    a4_chg *= mean_m_chg / max(1e-12, float(np.sum(a4_chg)))

    def summarize(recs: list[dict], keys: list[str]) -> dict:
        out = {}
        for k in keys:
            vals = [r[k] for r in recs if isinstance(r[k], (int, float, bool)) and math.isfinite(float(r[k]))]
            if vals:
                out[k] = {
                    "mean": round(float(np.mean(vals)), 4),
                    "std": round(float(np.std(vals)), 4),
                    "min": round(float(np.min(vals)), 4),
                    "max": round(float(np.max(vals)), 4),
                }
            else:
                out[k] = {"mean": float("inf"), "std": 0.0, "min": float("inf"), "max": float("inf")}
        return out

    # Summarize shift results across seeds
    shift_summary = {}
    for sp in spec.shift_pairs:
        sp_key = f"{sp[0]}-{sp[1]}"
        shift_summary[sp_key] = {}
        for arm_key in ["fresh", "from_fixed", "from_changing"]:
            sub = [r["shift"][sp_key][arm_key] for r in change_records]
            surv_rate = float(np.mean([1.0 if x["survived"] else 0.0 for x in sub]))
            tvs = [x["t_viable"] for x in sub if x["t_viable"] is not None]
            ups = [x["upkeep_to_viable"] for x in sub if x["upkeep_to_viable"] is not None]
            eb = [x["end_balance"] for x in sub]
            ma = [x["m_after"] for x in sub]
            la = [x["loops_after"] for x in sub]
            shift_summary[sp_key][arm_key] = {
                "surv_rate": round(surv_rate, 3),
                "t_viable_med": round(float(np.median(tvs)), 3) if tvs else None,
                "t_viable_iqr": round(float(np.percentile(tvs, 75) - np.percentile(tvs, 25)), 3) if len(tvs) >= 2 else 0.0,
                "upkeep_med": round(float(np.median(ups)), 3) if ups else None,
                "end_balance_mean": round(float(np.mean(eb)), 3),
                "m_after_mean": round(float(np.mean(ma)), 3),
                "loops_after_mean": round(float(np.mean(la)), 3),
            }

    return {
        "graph": spec.name,
        "e_in": e_in,
        "tau_switch": tau_switch,
        "arm1_fixed": summarize(fixed_records, ["m_tot", "loops", "survived", "held_conn", "held_cond", "held_med_R", "ctrl_a_cond", "ctrl_b_cond"]),
        "arm1_changing": summarize(change_records, ["m_tot", "loops", "survived", "held_conn", "held_cond", "held_med_R", "ctrl_a_all_cond", "ctrl_a_act_cond", "ctrl_b_cond", "ctrl_a_all_med_R", "ctrl_b_conn"]),
        "arm2_free_fixed": {
            "m_tot": round(a2_fix["m_tot"], 4),
            "loops": a2_fix["loops"],
            "held": evaluate_held_out(spec.n_nodes, spec.edges, a2_fix["cond"], spec.held_pairs),
        },
        "arm2_free_changing": {
            "m_tot": round(a2_chg["m_tot"], 4),
            "loops": a2_chg["loops"],
            "held": evaluate_held_out(spec.n_nodes, spec.edges, a2_chg["cond"], spec.held_pairs),
            "ctrl_a_all": evaluate_held_out(spec.n_nodes, spec.edges, c2_chg["ctrl_a_all"], spec.held_pairs),
        },
        "arm3_planner_fixed": {
            "feasible": a3_fix["feasible"],
            "m_tot": round(a3_fix["m_tot"], 4),
            "loops": a3_fix["loops"],
            "held": evaluate_held_out(spec.n_nodes, spec.edges, a3_fix["cond"], spec.held_pairs),
        },
        "arm3_planner_changing": {
            "feasible": a3_chg["feasible"],
            "m_tot": round(a3_chg["m_tot"], 4),
            "loops": a3_chg["loops"],
            "held": evaluate_held_out(spec.n_nodes, spec.edges, a3_chg["cond"], spec.held_pairs),
        },
        "arm4_fixed_material_single": {
            "m_tot": round(float(np.sum(a4_fix)), 4),
            "loops": count_loops(spec.n_nodes, spec.edges, a4_fix, C_LOOP)[0],
            "held": evaluate_held_out(spec.n_nodes, spec.edges, a4_fix, spec.held_pairs),
        },
        "arm4_fixed_material_changing": {
            "m_tot": round(float(np.sum(a4_chg)), 4),
            "loops": count_loops(spec.n_nodes, spec.edges, a4_chg, C_LOOP)[0],
            "held": evaluate_held_out(spec.n_nodes, spec.edges, a4_chg, spec.held_pairs),
        },
        "shift_payoff": shift_summary,
    }


def feedback_threshold_probe(spec: GraphSpec, e_in_train: float, e_in_probes: list[float]) -> dict:
    """Q4 test: does retained changing-world structure survive on a new demand at lower E_in than fresh,
    and keep more structure afterwards?"""
    a1_chg = run_dynamics(
        spec, spec.train_pairs, e_in=e_in_train, t_total=60.0, tau_switch=1.0,
        seed=0, stochastic_order=False,
    )
    sp = spec.shift_pairs[0]
    rows = []
    for e_probe in e_in_probes:
        fresh = run_dynamics(
            spec, [sp], e_in=e_probe, t_total=50.0, seed=0,
            init_cond=np.full(len(spec.edges), C_INIT), init_balance=spec.b_test,
        )
        ret = run_dynamics(
            spec, [sp], e_in=e_probe, t_total=50.0, seed=0,
            init_cond=a1_chg["cond"], init_balance=spec.b_test,
        )
        rows.append({
            "e_probe": e_probe,
            "fresh_survived": fresh["survived"],
            "fresh_m_after": round(fresh["m_tot"], 4),
            "fresh_loops": fresh["loops"],
            "fresh_balance": round(fresh["balance"], 4),
            "retained_survived": ret["survived"],
            "retained_m_after": round(ret["m_tot"], 4),
            "retained_loops": ret["loops"],
            "retained_balance": round(ret["balance"], 4),
        })
    return {"graph": spec.name, "pair": sp, "e_train": e_in_train, "probes": rows}


def main() -> None:
    t0 = time.time()
    specs = make_specs()

    print("1. Literature benchmark check (Corson 2010 on 8x8 grid)...", flush=True)
    lit_check = benchmark_literature_check()

    print("2. Exhaustive S1 steady-state enumeration...", flush=True)
    s1_enum = exhaustive_s1_steady_states(specs["S1"], e_in=9.0)

    print("3. Closure scans (S1 and L1)...", flush=True)
    closure = closure_scans(specs)

    print("4. Main 4-arm & payoff experiments across small graphs (S1, S2, S3)...", flush=True)
    small_runs = []
    for name in ["S1", "S2", "S3"]:
        for e_in in specs[name].e_in_levels:
            small_runs.append(compare_arms_and_payoff(specs[name], e_in=e_in, tau_switch=1.0, n_seeds=10))
    # Switching rate sensitivity on S1
    tau_runs_s1 = [
        compare_arms_and_payoff(specs["S1"], e_in=9.0, tau_switch=tau, n_seeds=10)
        for tau in [0.2, 5.0]
    ]

    print("5. Main 4-arm & payoff experiments on L1 (10x10 grid)...", flush=True)
    l1_runs = []
    for e_in in specs["L1"].e_in_levels:
        l1_runs.append(compare_arms_and_payoff(specs["L1"], e_in=e_in, tau_switch=1.0, n_seeds=5))
    tau_runs_l1 = [
        compare_arms_and_payoff(specs["L1"], e_in=30.0, tau_switch=tau, n_seeds=5)
        for tau in [0.2, 5.0]
    ]

    print("6. Disordered 100-node graphs L2 (5 seeds)...", flush=True)
    l2_runs = []
    for gseed in range(5):
        g_l2 = build_disordered_planar(gseed, n_nodes=100)
        l2_runs.append(compare_arms_and_payoff(g_l2, e_in=30.0, tau_switch=1.0, n_seeds=3))

    print("7. Q4 feedback threshold probes (S1 and L1)...", flush=True)
    fb_s1 = feedback_threshold_probe(specs["S1"], e_in_train=9.0, e_in_probes=[3.5, 4.0, 4.5, 5.0, 6.0, 7.5, 9.0])
    fb_l1 = feedback_threshold_probe(specs["L1"], e_in_train=30.0, e_in_probes=[8.0, 10.0, 12.0, 16.0, 20.0, 24.0, 30.0])

    # Sensitivity to loop threshold C_loop on representative L1 run
    l1_rep = run_dynamics(specs["L1"], specs["L1"].train_pairs, e_in=30.0, t_total=60.0, tau_switch=1.0, seed=100)
    loop_sens = {
        str(th): count_loops(specs["L1"].n_nodes, specs["L1"].edges, l1_rep["cond"], thresh=th)[0]
        for th in [1e-3, 1e-2, 1e-1]
    }

    elapsed = round(time.time() - t0, 2)
    payload = {
        "elapsed_seconds": elapsed,
        "literature_check": lit_check,
        "s1_exhaustive": s1_enum,
        "closure": closure,
        "small_runs": small_runs,
        "tau_runs_s1": tau_runs_s1,
        "l1_runs": l1_runs,
        "tau_runs_l1": tau_runs_l1,
        "l2_runs": l2_runs,
        "feedback_probes": {"S1": fb_s1, "L1": fb_l1},
        "loop_threshold_sensitivity_L1": loop_sens,
    }

    out_path = Path(__file__).resolve().parent / "results_summary.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Done in {elapsed}s. Wrote {out_path}")


if __name__ == "__main__":
    main()
