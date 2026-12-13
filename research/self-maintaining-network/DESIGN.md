# Frozen Experimental Design (Section 8)

This document freezes the model equations, currency accounting, parameter ranges, graphs, held-out pairs, thresholds, settling rules, and failure criteria **before any simulation run**, as required by Section 8 of [BRIEF.md](BRIEF.md).

---

## 1. Model Equations and Literature Basis

Let $G = (V, E)$ be an undirected graph with $|V| = N$ nodes, $|E| = M$ edges of unit length $L_e = 1$ (Corson 2010, arXiv:0905.4947, p. 1), and non-negative edge conductances $C_e(t) \ge 0$.

1. **Flow and effective resistance** (Ronellenfitsch & Katifori 2016, arXiv:1606.00331v4, Eqs. 1–3, p. 2; Katifori et al. 2010, arXiv:0906.0006v1, Eqs. 2–3, p. 2):
   For an active unit demand $I = 1$ between source $s$ and sink $t$ ($\mathbf{S} = \mathbf{e}_s - \mathbf{e}_t$), let $G_{\text{act}}$ be the subgraph of edges with $C_e > 0$. If $s$ and $t$ lie in the same connected component of $G_{\text{act}}$, nodal potentials $\mathbf{p}$ solve Kirchhoff's law on that component:
   $$L(C)\, \mathbf{p} = \mathbf{e}_s - \mathbf{e}_t, \qquad Q_e = C_e (p_i - p_j)$$
   with total transport power dissipation equal to the effective resistance (Corson 2010, Eq. 1, p. 1):
   $$R_{st}(C) = p_s - p_t = \sum_{e \in E} \frac{Q_e^2}{C_e}$$
   If $s$ and $t$ are in different connected components of $G_{\text{act}}$, then $R_{st}(C) = \infty$ and $Q_e = 0$ on all edges.

2. **Local adaptation drive** (Ronellenfitsch & Katifori 2016, Eq. 4, p. 2; SM Eqs. 11, 14, pp. 2–3):
   Each edge requests conductance rebuilding based solely on its local flow $|Q_e|$ and the single shared balance signal $\phi(B)$:
   $$r_e^{\text{want}} = \alpha |Q_e|^{2\gamma}, \qquad r_e^{\text{req}} = \phi(B)\, r_e^{\text{want}}, \qquad \phi(B) = \frac{B}{B_{\text{ref}} + B}$$
   with $\gamma = 2/3$ ($2\gamma = 4/3$, corresponding to the concave cost exponent $\gamma_C = 1/\gamma - 1 = 1/2$ in Corson 2010 / Katifori et al. 2010 / Ronellenfitsch & Katifori 2016 SM p. 3).

3. **Wear and physical failure** (Tero et al. 2007, p. 555; Ronellenfitsch & Katifori 2016, Eq. 4 with background $c = 0$):
   Every edge decays at rate $\delta > 0$:
   $$\frac{dC_e}{dt} = r_e - \delta C_e$$
   Any edge whose conductance drops below the pinch-off threshold $C_{\text{dead}} = 10^{-4}$ is physically severed ($C_e \leftarrow 0$). No link is barred from growing, including direct links between $(s,t)$.

---

## 2. Currency, Earnings, Upkeep, and Budget Closure

All quantities are measured in one currency: **energy** (power $\times$ time).

- **Gross energy supply per unit delivered flow:** $E_{\text{in}} > 0$.
- **Net energy earnings rate** (gross payout minus transport dissipation):
  $$\Pi(C; s, t) = \begin{cases} \max\big(0,\, E_{\text{in}} - R_{st}(C)\big) & \text{if } s, t \text{ connected in } G_{\text{act}}, \\ 0 & \text{otherwise.} \end{cases}$$
- **Upkeep cost:** rebuilding one unit of conductance on any edge costs $u > 0$ units of energy. Total requested spend in a step $\Delta t$ is $U_{\text{req}} \Delta t = u \left(\sum_e r_e^{\text{req}}\right) \Delta t$.
- **Strict budget conservation (physical shortfall):** Available energy in step $\Delta t$ is $B_{\text{avail}} = B(t) + \Pi(C; s, t)\, \Delta t$.
  - If $U_{\text{req}} \Delta t \le B_{\text{avail}}$, then $r_e = r_e^{\text{req}}$ and $B(t + \Delta t) = \min\!\big(B_{\max},\, B_{\text{avail}} - U_{\text{req}} \Delta t\big)$.
  - If $U_{\text{req}} \Delta t > B_{\text{avail}}$, rebuilding is throttled proportionally:
    $$r_e = r_e^{\text{req}} \cdot \frac{B_{\text{avail}}}{U_{\text{req}} \Delta t}, \qquad B(t + \Delta t) = 0$$
  Thus, no structure is created from nothing; a shortfall physically throttles rebuilding, weakens links via $-\delta C_e$, raises $R_{st}$, and further lowers $\Pi$.

---

## 3. Experimental Arms (Section 4)

All four arms run on the same graphs, same demand schedules, and same energy supply $E_{\text{in}}$:

1. **Arm 1 — Self-maintaining:** Full model of Sections 1–2 ($\delta > 0, u > 0$, budget-closed).
2. **Arm 2 — Free structure:** Identical local rule ($\alpha, \gamma, B_0, E_{\text{in}}$) with $\delta = 0$ and $u = 0$ (links never wear and upkeep costs nothing) run for the same duration $T_{\text{train}}$.
3. **Arm 3 — Outside planner:** Global optimizer knowing the demand set $\mathcal{P}$ in advance, choosing static conductances $\{C_e \ge 0\}$ to minimize mean dissipation $\mathbb{E}_{(s,t)\in\mathcal{P}}[R_{st}(C)]$ subject to the self-funding upkeep budget $u \delta \sum_e C_e \le \mathbb{E}_{(s,t)\in\mathcal{P}}[\Pi(C; s, t)]$ (with infeasibility if no $C$ satisfies the budget constraint).
4. **Arm 4 — Fixed material:** Standard optimal-network solution (Corson 2010, Eq. 6, p. 2) minimizing $\mathbb{E}[R_{st}(C)]$ under fixed $\sum_e C_e^{\gamma_C} = K^{\gamma_C}$ ($\gamma_C = 1/2$), also rescaled to match Arm 1's total conductance $M_{\text{tot}} = \sum_e C_e$ for direct structural comparison.

**Equal-material controls for reach (Section 5):** For any network with total conductance $M_{\text{tot}} = \sum_e C_e$:
- **Control (a):** Uniform conductance $C_e = M_{\text{tot}} / M$ over all $M$ edges of the host graph (and also reported over active edges $C_e > C_{\text{loop}}$).
- **Control (b):** Best network for the primary trained flow $(s_0, t_0)$ alone with total conductance $\sum_e C_e = M_{\text{tot}}$ (all $M_{\text{tot}}$ concentrated evenly along a shortest path between $s_0$ and $t_0$).

---

## 4. Graphs, Held-Out Pairs, and Demand Schedules

### Small Networks
- **S1 ($2 \times 3$ grid, $N = 6, M = 9$):** Nodes indexed row-major $0..5$ ($2$ rows $\times$ $3$ cols; $512$ edge subsets, $15$ spanning trees for exhaustive steady-state enumeration).
  - Fixed job: $(0, 5)$ (Manhattan distance $d = 3$).
  - Changing world: cyclic switching across $\mathcal{P}_{\text{train}} = \{(0, 5), (2, 3), (0, 3), (2, 5)\}$ ($d \in \{2, 3\}$).
  - Held-out pairs $\mathcal{P}_{\text{held}}$: $\{(0, 2), (3, 5), (1, 4), (0, 4), (1, 5)\}$.
  - Demand-change payoff pairs: $(1, 4)$ and $(0, 2)$.
- **S2 ($2 \times 4$ grid, $N = 8, M = 10$):** Nodes indexed row-major $0..7$.
  - Fixed job: $(0, 7)$ ($d = 4$).
  - Changing world: $\mathcal{P}_{\text{train}} = \{(0, 7), (3, 4), (0, 4), (3, 7)\}$.
  - Held-out pairs $\mathcal{P}_{\text{held}}$: $\{(0, 3), (4, 7), (1, 6), (2, 5), (1, 5)\}$.
  - Demand-change payoff pairs: $(1, 6)$ and $(0, 3)$.
- **S3 (8-node wheel/chorded ring, $N = 8, M = 14$):** 7-rim ring plus center node $0$ connected to all $7$ rim nodes ($1..7$), testing non-grid small topology.
  - Fixed job: $(1, 4)$ ($d = 2$ through center, $3$ along rim).
  - Changing world: $\{(1, 4), (2, 5), (3, 6), (4, 7), (5, 1), (6, 2)\}$.
  - Held-out pairs: $\{(1, 2), (2, 3), (3, 4), (1, 3), (2, 4), (0, 3), (0, 6)\}$.
  - Demand-change payoff pairs: $(1, 3)$ and $(2, 4)$.

### Larger Networks ($N = 100$)
- **L1 ($10 \times 10$ square grid, $N = 100, M = 180$):** Nodes $(r, c)$ with index $10r + c$.
  - Fixed job: $((2,2), (7,7))$ ($d = 10$).
  - Changing world: $\mathcal{P}_{\text{train}} = \{((2,2),(7,7)),\, ((2,7),(7,2)),\, ((1,4),(8,5)),\, ((4,1),(5,8)),\, ((1,1),(8,8)),\, ((1,8),(8,1))\}$ ($d \in [10, 14]$).
  - Held-out pairs $\mathcal{P}_{\text{held}}$ (10 unseen pairs): $((2,2),(2,7))$, $((7,2),(7,7))$, $((2,2),(7,2))$, $((2,7),(7,7))$, $((3,4),(6,5))$, $((4,3),(5,6))$, $((0,4),(9,5))$, $((4,0),(5,9))$, $((2,4),(7,5))$, $((1,6),(8,3))$.
  - Demand-change payoff pairs: $((2,2),(2,7))$ and $((3,4),(6,5))$.
- **L2 (100-node disordered planar graphs, 5 seeds):** 100 points relaxed on $[0,1]^2$ with $1/r^2$ repulsion (Ronellenfitsch & Katifori 2016 SM p. 6) and Delaunay triangulation edges. For each seed, 6 outer-ring landmark nodes at angles $k\pi/3$ ($k=0..5$) define 1 fixed antipodal job $(L_0, L_3)$, 6 changing-world pairs ($(L_0,L_3), (L_1,L_4), (L_2,L_5), (L_0,L_2), (L_2,L_4), (L_4,L_0)$), and 8 held-out pairs (adjacent landmark pairs $(L_k, L_{k+1})$ plus 2 interior center-crossing pairs).

---

## 5. Parameter Ranges, Thresholds, and Settling Criteria

- **Core parameters:** $\alpha = 1.0$, $\gamma = 2/3$, $\delta = 0.5$, $u = 2.0$, $B_{\text{ref}} = 2.0$, $B_{\max} = 10.0$ (small) / $25.0$ (large), $B_0 = 5.0$ (small) / $15.0$ (large), $C_{\text{init}} = 0.5$, $C_{\text{dead}} = 10^{-4}$, $\Delta t = 0.05$.
- **Closure scan (S1):**
  - $E_{\text{in}} \in \{2.0, 3.0, 4.0, 5.0, 5.5, 5.8, 5.95, 6.05, 6.2, 6.5, 7.0, 8.0, 10.0, 12.0\}$ at $(\delta=0.5, u=2.0)$.
  - $(\delta, u)$ grid: $\delta \in \{0.1, 0.25, 0.5, 0.75, 1.0\} \times u \in \{0.5, 1.0, 2.0, 3.0\}$ at $E_{\text{in}} = 8.0$.
  - Edge-of-closure decline runs up to $T_{\max} = 400$ near $E_{\text{crit}}$.
- **Main experiments (Arms 1–4, fixed vs. changing world):**
  - Small graphs (S1, S2, S3): $E_{\text{in}} \in \{7.5, 9.0, 12.0\}$, $T_{\text{train}} = 60.0$, switching period $\tau_{\text{switch}} \in \{0.2, 1.0, 5.0\}$, 10 seeds (random initial conductance jitter $\pm 10\%$ and stochastic job order).
  - Large graphs (L1, L2): $E_{\text{in}} \in \{24.0, 30.0, 40.0\}$, $T_{\text{train}} = 60.0$, $\tau_{\text{switch}} \in \{0.2, 1.0, 5.0\}$, 5–10 seeds.
- **Payoff and feedback test (Q3/Q4):**
  - After $T_{\text{train}}$, reset balance to equal $B_{\text{test}} = 5.0$ (small) / $15.0$ (large) for both the retained network and a fresh network ($C_e = C_{\text{init}}$), then run the unseen target pair $(s_{\text{new}}, t_{\text{new}})$ for $T_{\text{adapt}} = 40.0$.
  - Measure: time to viability $t_{\text{viable}}$ (first time $\Pi \ge u \delta \sum_e C_e$ continuously for $\ge 2.0$ time units, or $\infty$ if never viable), cumulative upkeep spent to viability, net balance at $T_{\text{adapt}}$, and retained total conductance $M_{\text{tot}}^{\text{after}}$ and loops $L^{\text{after}}$ (feedback).
- **Thresholds & settling:**
  - Active-link threshold for topology/loop count: $C_{\text{loop}} = 10^{-2}$ (sensitivity reported at $10^{-3}$ and $10^{-1}$). Loops $L = |E_{\text{act}}| - |V_{\text{act}}| + \text{components}$.
  - Settling criterion: $\max_e |\Delta C_e| / \Delta t < 10^{-5}$ (steady) or cycle-to-cycle $\max_e |C_e(t) - C_e(t - K\tau_{\text{switch}})| < 10^{-3}$ (periodic).
  - Survival criterion: at end of run, $M_{\text{tot}} > 10^{-2}$ and $\mathbb{E}[\Pi] > 0$.

---

## 6. Pre-Committed Failure Criteria (Section 6)

We will test and report explicitly against every criterion in Section 6 of [BRIEF.md](BRIEF.md):

1. **No closure:** No $(E_{\text{in}}, \delta, u)$ region where Arm 1 survives with the local rule (stop if triggered).
2. **Reach is only material:** Held-out reach $R_{ab}$ (and fraction of finite-$R_{ab}$ pairs) in changing-world Arm 1 never improves over both equal-material Controls (a) and (b).
3. **Retained structure never pays:** Retained Arm 1 is never faster or cheaper (in total energy including upkeep) to adapt to a new demand than a fresh network with the same $B_{\text{test}}$.
4. **Only the smallest network:** Positive effects observed in S1–S3 vanish in L1–L2 ($N = 100$).
5. **No loss of reach under one fixed job:** Fixed-job Arm 1 keeps or gains held-out reach beyond material relative to Controls (a)/(b) or relative to initial/changing-world networks (if observed, flag as unexpected and audit).
