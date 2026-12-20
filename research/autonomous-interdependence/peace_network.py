"""
Autonomous interdependence and peace: a toy network model.

Each node regulates itself (produces, stores, consumes) but cannot stay
viable on its own production when it is specialised: it needs what others make.
Nodes share along network edges, may extract (capture), and may break an edge by
seizing a neighbour's stock when the gain looks larger than what they think
they would lose.

The model is used to test three conditions for a network that stays without
breaks (see README.md):
  (a) flows close into loops (little net transfer towards some nodes),
  (b) no node has high leverage over the rest,
  (c) perceived dependence P is close to actual dependence D.

Part of the decision rule is put in by hand (a node attacks when G > P + c0),
so the effect of misperception (c) is partly by construction. What the model
can show beyond that is how specialisation, extraction and concentration
change D, P, G and the flows, and with them the break rate and collapse.
"""
import numpy as np

DEFAULTS = dict(
    N=40, R=4, T=500, burn=100, k_mean=6.0,
    Q=1.15,            # production capacity per node per step (need = 1.0)
    need=0.25,         # need per channel per step
    h=0.8,             # specialisation: 0 = everyone makes everything, 1 = one channel each
    spec_gain=0.15,    # productivity gain of full specialisation (assumption): Q * (1 + spec_gain * h)
    q=0.0,             # concentration: share of each channel's production held by one node
    mu=0.0,            # under-perception of dependence: P = (1 - mu) * D * noise
    sigma_p=0.3,       # perception noise (lognormal)
    tau=0.0,           # extraction rate of extractive nodes (share of neighbour stock per step)
    n_extract=4,       # number of extractive nodes (used when tau > 0)
    kappa=0.9,         # sharing rate along edges
    xmax=10.0,         # storage cap per channel
    decay=0.05,        # share of stock that spoils each step (surplus cannot be hoarded forever)
    sigma_shock=0.25, p_disaster=0.01, disaster_len=20, disaster_factor=0.2,
    health_rate=0.1,   # speed at which unmet need builds up as damage ("health" = damage, 0..1)
    erosion=0.5,       # production capacity lost at full damage
    H=20.0,            # horizon (steps) for expected forgone inflow
    ema=0.05,          # memory of flows
    beta=2.0,          # need makes loot worth more: value = loot * (1 + beta * damage)
    gamma=1.0,         # weight of grievance (what j has been taking from i by extraction)
    c0=0.3,            # fixed cost of an attack
    take=0.3, destroy=0.5, dmg_target=0.05, dmg_attacker=0.02,
    cooldown=50,       # steps an edge stays broken
    conflict=True,
    wiring="random",   # "random", or "complementary": edges only between nodes with different main channels
)


def make_graph(rng, N, k_mean, R=4, wiring="random"):
    p = k_mean / (N - 1)
    A = rng.random((N, N)) < p
    A = np.triu(A, 1)
    A = A | A.T
    idx = np.arange(N)
    A[idx, (idx + 1) % N] = True          # ring keeps the graph connected
    A[(idx + 1) % N, idx] = True          # (ring neighbours always have different main channels)
    np.fill_diagonal(A, False)
    if wiring == "complementary":
        ch = idx % R
        same = A & (ch[:, None] == ch[None, :])
        for i, j in zip(*np.where(np.triu(same, 1))):
            A[i, j] = A[j, i] = False
            while True:                       # rewire to a node with another main channel
                k = rng.integers(N)
                if k != i and ch[k] != ch[i] and not A[i, k]:
                    A[i, k] = A[k, i] = True
                    break
    return A


def make_capacity(p):
    N, R, Q, h, q = p["N"], p["R"], p["Q"], p["h"], p["q"]
    Q = Q * (1 + p["spec_gain"] * h)
    c = np.full((N, R), Q * (1 - h) / R)
    c[np.arange(N), np.arange(N) % R] += Q * h
    if q > 0:
        tot = c.sum(0)
        c *= (1 - q)
        for r in range(R):
            c[r, r] += q * tot[r]       # node r becomes the dominant producer of channel r
    return c


def complementarity(c, need):
    """Mean over ordered pairs of K_ji = sum_r surplus_j,r * deficit_i,r."""
    surplus = np.clip(c - need, 0, None)
    deficit = np.clip(need - c, 0, None)
    K = surplus @ deficit.T            # K[j, i]
    N = c.shape[0]
    return (K.sum() - np.trace(K)) / (N * (N - 1))


def new_state(p, A):
    N, R = p["N"], p["R"]
    return dict(
        x=np.full((N, R), 8 * p["need"]),
        health=np.zeros(N),
        dis=np.zeros(N, dtype=int),
        active=A.copy(),
        cool=np.zeros((N, N), dtype=int),
        ema_in=np.zeros((N, N)),     # ema_in[i, j] = remembered flow from j to i
        ema_ext=np.zeros((N, N)),    # ema_ext[i, j] = remembered extraction: taken from i by j
        alive=np.ones(N, dtype=bool),
    )


def copy_state(s):
    return {k: v.copy() for k, v in s.items()}


def step(s, p, c, A, extr, rng, rec=None):
    N, R = p["N"], p["R"]
    x, health, alive = s["x"], s["health"], s["alive"]

    # 1. production with shocks; unmet need in the past erodes capacity
    eps = np.exp(p["sigma_shock"] * rng.standard_normal(N) - p["sigma_shock"] ** 2 / 2)
    hit = (rng.random(N) < p["p_disaster"]) & (s["dis"] == 0)
    s["dis"][hit] = p["disaster_len"]
    factor = np.where(s["dis"] > 0, p["disaster_factor"], 1.0)
    s["dis"] = np.maximum(s["dis"] - 1, 0)
    mult = eps * factor * (1 - p["erosion"] * health) * alive
    x += c * mult[:, None]

    # 2. sharing: diffusion from higher to lower stock along active edges
    E = s["active"] & alive[:, None] & alive[None, :]
    deg = E.sum(1)
    w = p["kappa"] / (2 * (1 + np.maximum(deg[:, None], deg[None, :])))   # stable diffusion weights
    diff = x[:, None, :] - x[None, :, :]                       # i minus j
    f = (w * E)[:, :, None] * np.clip(diff, 0, None)           # f[i,j,r]: i -> j
    x += f.sum(0) - f.sum(1)
    flow = f.sum(2)

    # 3. extraction: extractive node k pulls tau * stock from each active neighbour j
    if p["tau"] > 0 and extr.any():
        g = p["tau"] * x[:, None, :] * (E & extr[None, :])[:, :, None]   # g[j,k,r]: j -> k
        g /= np.maximum(1, (E & extr[None, :]).sum(1))[:, None, None]  # cannot take more than tau in total
        x += g.sum(0) - g.sum(1)
        flow = flow + g.sum(2)
        ext = g.sum(2)
    else:
        ext = np.zeros((N, N))

    x *= (1 - p["decay"])
    np.minimum(x, p["xmax"], out=x)

    # 4. consumption and health
    short = np.clip(p["need"] - x, 0, None)
    shortfall = short.sum(1) / (R * p["need"])
    np.clip(x - p["need"], 0, None, out=x)
    health[:] = np.where(alive, (1 - p["health_rate"]) * health + p["health_rate"] * shortfall, health)

    # 5. memory of flows
    s["ema_in"] = (1 - p["ema"]) * s["ema_in"] + p["ema"] * flow.T
    s["ema_ext"] = (1 - p["ema"]) * s["ema_ext"] + p["ema"] * ext

    attacks = []
    if p["conflict"]:
        D = p["H"] * s["ema_in"]                                   # expected forgone inflow from j
        P = (1 - p["mu"]) * D * np.exp(p["sigma_p"] * rng.standard_normal((N, N)) - p["sigma_p"] ** 2 / 2)
        stock = x.sum(1)
        grievance = s["ema_ext"]                                     # what j has been taking from i
        loot = p["take"] * (1 - p["destroy"]) * stock               # what i would end up with
        G = loot[None, :] * (1 + p["beta"] * health[:, None]) + p["gamma"] * p["H"] * grievance
        U = np.where(E, G - P - p["c0"], -np.inf)
        j_best = U.argmax(1)
        u_best = U[np.arange(N), j_best]
        for i in rng.permutation(np.where(u_best > 0)[0]):
            j = j_best[i]
            if not s["active"][i, j]:
                continue
            loss = p["take"] * x[j]
            x[j] -= loss
            x[i] += loss * (1 - p["destroy"])
            health[j] = min(1.0, health[j] + p["dmg_target"])
            health[i] = min(1.0, health[i] + p["dmg_attacker"])
            s["active"][i, j] = s["active"][j, i] = False
            s["cool"][i, j] = s["cool"][j, i] = p["cooldown"]
            attacks.append((i, j, D[i, j], P[i, j], G[i, j]))

    # 6. broken edges heal after cooldown
    cooling = s["cool"] > 0
    s["cool"][cooling] -= 1
    s["active"] |= A & (s["cool"] == 0)

    if rec is not None:
        rec["F"] += flow
        rec["short"] += shortfall.mean()
        rec["collapsed"] += (health > 0.5).mean()
        rec["health"] += health
        act = E & A
        rec["Dmean"] += (p["H"] * s["ema_in"])[act].mean() if act.any() else 0.0
        rec["attacks"].extend(attacks)
        rec["steps"] += 1
        rec["prod"] += (c * mult[:, None]).sum()
    return attacks


def net_transfer_share(F, A):
    """Split the net flow on edges into a loop part and a net-transfer (gradient) part.

    Y_ij = F_ij - F_ji is the net flow from i to j. The net-transfer part is the
    closest flow of the form phi_i - phi_j (a 'downhill' flow towards low-phi
    nodes, i.e. towards net receivers); the rest closes into loops. Returns the
    share of ||Y||^2 explained by the net-transfer part (0 = pure loops).
    """
    Y = F - F.T
    W = (A | (F + F.T > 0)).astype(float)
    np.fill_diagonal(W, 0)
    L = np.diag(W.sum(1)) - W
    b = (Y * W).sum(1)                       # net outflow of each node
    phi = np.linalg.pinv(L) @ b
    Gd = (phi[:, None] - phi[None, :]) * W
    num = (Gd ** 2).sum()
    den = ((Y * W) ** 2).sum()
    return num / den if den > 0 else 0.0


def transfer_direction(F, damage):
    """Correlation between a node's net inflow and its strength (1 - mean damage).

    +1: net transfer flows to the strong (capture); -1: to the needy (solidarity).
    """
    b = F.sum(0) - F.sum(1)
    st = 1 - damage
    if b.std() == 0 or st.std() == 0:
        return 0.0
    return float(np.corrcoef(b, st)[0, 1])


def imbalance_index(F):
    inflow, outflow = F.sum(0), F.sum(1)
    return np.abs(inflow - outflow).sum() / max(F.sum(), 1e-12)


def run(params=None, seed=0):
    p = dict(DEFAULTS)
    if params:
        p.update(params)
    rng = np.random.default_rng(seed)
    A = make_graph(rng, p["N"], p["k_mean"], p["R"], p["wiring"])
    c = make_capacity(p)
    extr = np.zeros(p["N"], dtype=bool)
    if p["tau"] > 0:
        extr[rng.choice(p["N"], p["n_extract"], replace=False)] = True
    s = new_state(p, A)
    rec = dict(F=np.zeros((p["N"], p["N"])), short=0.0, collapsed=0.0, health=np.zeros(p["N"]),
               Dmean=0.0, attacks=[], steps=0, prod=0.0)
    for t in range(p["T"]):
        step(s, p, c, A, extr, rng, rec if t >= p["burn"] else None)
    n = rec["steps"]
    att = rec["attacks"]
    out = dict(
        breaks_per_node_100=len(att) / p["N"] / n * 100,
        unmet_need=rec["short"] / n,
        collapsed=rec["collapsed"] / n,
        sharing_share=rec["F"].sum() / max(rec["prod"], 1e-12),
        D_mean=rec["Dmean"] / n,
        imbalance=imbalance_index(rec["F"]),
        net_transfer_share=net_transfer_share(rec["F"], A),
        transfer_direction=transfer_direction(rec["F"], rec["health"] / n),
        K=complementarity(c, p["need"]),
    )
    ch = np.arange(p["N"]) % p["R"]
    same_edge = A & (ch[:, None] == ch[None, :])
    out["share_edges_same_channel"] = same_edge.sum() / A.sum()
    if att:
        out["share_attacks_same_channel"] = np.mean([ch[a[0]] == ch[a[1]] for a in att])
    if p["q"] > 0 and att:
        out["share_attacks_by_dominant"] = np.mean([a[0] < p["R"] for a in att])
        out["share_attacks_on_dominant"] = np.mean([a[1] < p["R"] for a in att])
    if p["tau"] > 0 and att:
        out["share_attacks_on_extractors"] = np.mean([extr[a[1]] for a in att])
    if att:
        a = np.array([(d, pp, g) for _, _, d, pp, g in att])
        out["attacker_D_mean"] = a[:, 0].mean()
    return out


def leverage(params=None, seed=0, t0=300, window=100):
    """Leverage L_k: extra loss of health summed over all other nodes when node k drops out.

    The network is run with conflict to t0, then continued for `window` steps
    without conflict, once as it is and once for each node removed, with the
    same random shocks. Returns the vector L (length N).
    """
    p = dict(DEFAULTS)
    if params:
        p.update(params)
    rng = np.random.default_rng(seed)
    A = make_graph(rng, p["N"], p["k_mean"], p["R"], p["wiring"])
    c = make_capacity(p)
    extr = np.zeros(p["N"], dtype=bool)
    if p["tau"] > 0:
        extr[rng.choice(p["N"], p["n_extract"], replace=False)] = True
    s = new_state(p, A)
    for _ in range(t0):
        step(s, p, c, A, extr, rng)
    pc = dict(p, conflict=False)

    def cont(remove):
        st = copy_state(s)
        if remove is not None:
            st["alive"][remove] = False
        r2 = np.random.default_rng(seed + 10_000)
        hsum = np.zeros(p["N"])
        for _ in range(window):
            step(st, pc, c, A, extr, r2)
            hsum += st["health"]
        return hsum / window

    base = cont(None)
    L = np.zeros(p["N"])
    for k in range(p["N"]):
        hk = cont(k)
        mask = np.arange(p["N"]) != k
        L[k] = (hk[mask] - base[mask]).sum()
    return L
