# Results: Can a Self-Maintaining Network Widen What It Can Reach?

> **Notice (15 December 2026): parts of this file are superseded. It is kept as written.**
> - **The 33–75% saving on adapting to a new pair is a measurement artefact.** The viability test charged upkeep on links that decay at no cost ([AMENDMENT_1.md](AMENDMENT_1.md)).
> - **The L2 graphs are not planar, so the L2 results, including the 8–43× reach figure, are invalid.** Seed 0 has 1,119 edges on 100 nodes, where a planar graph has at most 294, and many nodes share coordinates. With a corrected triangulation, the reviewer's sensitivity check gave ratios of 0.21 to 2.33 (not rechecked here).
> - **The S1 list of steady states is incomplete,** and the outside planner misses feasible states (for example, it calls S1 infeasible at energy 6.0001; reviewer's findings, not rechecked here).
> - **The closure threshold 2d√(uδ) is a static bound,** not the survival threshold of the local rule. The reviewer reports that a run at 6.05 collapses (not rechecked here).
>
> See the external review and response in [verification/audits/2026-12-15-pr176](../../verification/audits/2026-12-15-pr176/RESPONSE.md).


**Code:** [`simulate.py`](simulate.py) (run `python simulate.py`, elapsed `172.64 s` on Python 3.13 + NumPy, fixed seeds, frozen specification in [`DESIGN.md`](DESIGN.md)).
**Literature check:** [`LITERATURE.md`](LITERATURE.md).

> **Note on graph typo in `DESIGN.md`:** `DESIGN.md` listed `S1` ($2 \times 3$ grid) as $M = 9$ edges; a $2 \times 3$ rectangular grid actually has $M = 7$ edges ($2^7 = 128$ edge subsets). All 128 subsets were exhaustively checked.

---

## 1. Literature Benchmark Check (Section 2)

Reproducing Corson (2010) Eq. (6) on an $8 \times 8$ square grid ($N = 64$, $K = 10$):

| Regime | $\gamma_C = 0.25$ | $\gamma_C = 0.50$ | $\gamma_C = 0.75$ | $\gamma_C = 0.90$ |
|---|---|---|---|---|
| Steady single pair $(0, 63)$ | $L = 0$ ($n_{\text{act}} = 0^*$) | $L = 0$ ($n_{\text{act}} = 14$) | $L = 0$ ($n_{\text{act}} = 14$) | $L = 12$ ($n_{\text{act}} = 56$) |
| Moving sink $(0, i)_{i=1..63}$ | $L = 0$ ($n_{\text{act}} = 0^*$) | $L = 0$ ($n_{\text{act}} = 2$) | $L = 31$ ($n_{\text{act}} = 94$) | $L = 49$ ($n_{\text{act}} = 112$) |

\*At $\gamma_C = 0.25$ ($K = 10$), individual active conductances fall below the $10^{-2}$ threshold or concentrate on single-step links; at $\gamma_C = 0.50$–$0.75$, steady flow yields a loopless shortest path ($L = 0$, 14 edges from $(0,0)$ to $(7,7)$), while moving sinks generate dense loops ($L = 31$ at $\gamma_C = 0.75$, $L = 49$ at $\gamma_C = 0.90$), matching Corson (2010, Fig. 2) and Katifori et al. (2010).

---

## 2. Question 1 — Closure and Mode of Failure

### Exhaustive steady-state enumeration on S1 ($2 \times 3$ grid, $M = 7$, $E_{\text{in}} = 9.0$)
Out of all $128$ non-empty edge subsets, **$6$ distinct fixed-point topologies** exist for the local rule on fixed job $(0, 5)$:
- **3 loopless shortest paths** ($n_{\text{edges}} = 3, L = 0$, $R_{\text{unit}} = 9.0$, $E_{\text{crit}} = 6.0$): viable conductance range $M_{\text{tot}} \in [1.1459, 7.8541]$.
- **2 five-edge single-loop configurations** ($n_{\text{edges}} = 5, L = 1$, $R_{\text{unit}} = 9.1072$, $E_{\text{crit}} = 6.0356$): $M_{\text{tot}} \in [1.1619, 7.8381]$.
- **1 six-edge outer ring** ($n_{\text{edges}} = 6, L = 1$, $R_{\text{unit}} = 9.0$, $E_{\text{crit}} = 6.0$): unstable symmetric saddle that breaks to one of the 3 shortest paths under any asymmetry.

### Closure boundary and edge-of-closure dynamics
- **S1 ($d = 3$, $\delta = 0.5, u = 2.0$, analytical path threshold $E_{\text{crit}} = 2d\sqrt{u\delta} = 6.0$):**
  - $E_{\text{in}} \le 5.95$: **100% collapse** ($M_{\text{tot}} = 0$).
  - $E_{\text{in}} \ge 6.05$: **100% survival** ($M_{\text{tot}} = 3.4131$ at $E_{\text{in}} = 6.05$, saturating at $M_{\text{tot}} = 5.0$ for $E_{\text{in}} \ge 7.0$, $L = 0$).
  - $(\delta, u)$ scan at $E_{\text{in}} = 8.0$: survives whenever $u\delta \le 1.5$ ($M_{\text{tot}} = 24.94$ at $\delta=0.1$ down to $2.50$ at $\delta=1.0, u=1.0$), and collapses for $u\delta \ge 2.0$ ($\delta=0.75, u=3.0 \to t_{\text{collapse}} = 15.2$; $\delta=1.0, u=2.0 \to 15.15$; $\delta=1.0, u=3.0 \to 8.80$).
- **Edge-of-closure dynamics on S1 ($T_{\max} = 400$):**
  - $E_{\text{in}} = 5.80$: collapses at $t = 35.6$.
  - $E_{\text{in}} = 5.95$: lingers near $M_{\text{tot}} \approx 3.18 \to 2.03$, then collapses at $t = 92.05$.
  - $E_{\text{in}} = 5.99$: lingers on a slow plateau ($M_{\text{tot}} = 3.43 \to 3.11 \to 2.98 \to 2.81$ from $t = 0$ to $160$), then **collapses abruptly** to $0.0073 \to 0$ at $t = 199.45$.
  - $E_{\text{in}} = 6.01$: settles smoothly to $M_{\text{tot}} = 3.1783$ ($B = 2.2527$).
  **Answer to Q1:** Closure exists in a sharp parameter region ($E_{\text{in}} > 2d\sqrt{u\delta}$). Failure at the boundary is a **saddle-node tipping point**: near $E_{\text{crit}}^-$, the network declines slowly along a long plateau before collapsing suddenly once it slips below the unstable lower branch.
- **L1 ($10 \times 10$ grid, $d = 10$, analytical $E_{\text{crit}} = 20.0$):** Collapses for $E_{\text{in}} \in \{10, 14, 18, 20\}$ ($t_{\text{collapse}} = 130.5$ at $E_{\text{in}} = 20.0$); survives for $E_{\text{in}} \in \{22, 24, 28, 32, 40\}$.

---

## 3. Question 2 & Question 3 — Four-Arm Comparison and Equal-Material Controls

Summary across small graphs (**S1, S2, S3**, 10 seeds each) and $100$-node graphs (**L1**, 5 seeds; **L2** disordered planar across 5 graph seeds $\times$ 3 seeds each). Here `conn` is the fraction of held-out pairs with finite $R_{ab}$, `G` is mean held-out conductance $\langle 1/R_{ab} \rangle$ (with $1/\infty = 0$), and `L` is independent loops above $C_{\text{loop}} = 10^{-2}$.

### 3.1 Fixed job vs. Changing world in Arm 1 (Self-maintaining, $\tau_{\text{switch}} = 1.0$)

| Graph & $E_{\text{in}}$ | Arm 1 Fixed: $M_{\text{tot}}$ / $L$ / `conn` / $G$ | Arm 1 Changing: $M_{\text{tot}}$ / $L$ / `conn` / $G$ | Ctrl (a) all-edge $G$ | Ctrl (a) active $G$ | Ctrl (b) `conn` / $G$ |
|---|---|---|---|---|---|
| **S1** ($E=9.0$) | $5.00$ / $0.00$ / $0.50$ / $0.500$ | $3.21 \pm 0.57$ / $0.80 \pm 0.40$ / $1.00$ / $0.307 \pm 0.089$ | **$0.487$** | $0.352$ | $0.40$ / $0.214$ |
| **S2** ($E=9.0$) | $6.58$ / $0.00$ / $0.30$ / $0.312$ | $3.94 \pm 0.71$ / $0.30 \pm 0.46$ / $0.64 \pm 0.29$ / $0.100 \pm 0.048$ | **$0.399$** | $0.130$ | $0.20$ / $0.066$ |
| **S3** ($E=9.0$) | $3.33$ / $0.00$ / $0.00$ / $0.000$ | $4.52 \pm 0.04$ / $1.00 \pm 0.00$ / $0.71$ / $0.424 \pm 0.051$ | **$0.578$** | $0.452$ | $0.00$ / $0.000$ |
| **L1** ($E=30.0$) | $18.52$ / $0.00$ / $0.04$ / $0.009$ | $9.53 \pm 7.96^*$ / $1.80 \pm 1.94$ / $0.32 \pm 0.26$ / $0.029 \pm 0.029$ | **$0.042$** | $0.030$ | $0.12$ / $0.038$ |
| **L1** ($E=40.0$) | $18.52$ / $0.00$ / $0.04$ / $0.009$ | $20.11 \pm 1.53$ / $4.20 \pm 2.04$ / $0.54 \pm 0.05$ / $0.052 \pm 0.020$ | **$0.089$** | $0.061$ | $0.20$ / $0.080$ |
| **L2** seed 0 ($E=30$) | $5.56$ / $0.00$ / $0.00$ / $0.000$ | $4.85 \pm 1.00$ / $1.00 \pm 0.00$ / $0.75 \pm 0.10$ / **$0.294 \pm 0.077$** | $0.022$ | $0.345$ | $0.00$ / $0.000$ |
| **L2** seed 1 ($E=30$) | $5.56$ / $0.00$ / $0.00$ / $0.000$ | $5.60 \pm 0.49$ / $1.00 \pm 0.82$ / $0.67 \pm 0.16$ / **$0.105 \pm 0.061$** | $0.012$ | $0.235$ | $0.00$ / $0.000$ |
| **L2** seed 2 ($E=30$) | $5.56$ / $0.00$ / $0.12$ / $0.232$ | $5.29 \pm 0.31$ / $1.67 \pm 0.47$ / $0.75 \pm 0.00$ / **$0.345 \pm 0.030$** | $0.011$ | $0.359$ | $0.12$ / $0.221$ |
| **L2** seed 3 ($E=30$) | $5.56$ / $0.00$ / $0.08$ / $0.154$ | $5.68 \pm 1.09$ / $0.00 \pm 0.00$ / $0.67 \pm 0.12$ / **$0.601 \pm 0.030$** | $0.014$ | $0.594$ | $0.12$ / $0.237$ |
| **L2** seed 4 ($E=30$) | $5.56$ / $0.00$ / $0.00$ / $0.000$ | $5.37 \pm 0.36$ / $0.67 \pm 0.47$ / $0.67 \pm 0.12$ / **$0.122 \pm 0.101$** | $0.013$ | $0.290$ | $0.00$ / $0.000$ |

\*At $E_{\text{in}} = 30.0, \tau_{\text{switch}} = 1.0$, L1 changing-world survived in $60\%$ of seeds ($3/5$); at $\tau_{\text{switch}} = 0.2$ or $E_{\text{in}} = 40.0$, survival was $100\%$. On S2 at $E = 7.5$, fixed-job collapsed ($0\%$) while changing-world survived $80\%$ ($M_{\text{tot}} = 2.95$); on L1 at $E = 24.0$, fixed-job survived $100\%$ while changing-world collapsed ($0\%$) because longer diagonal pairs in $\mathcal{P}_{\text{train}}$ ($d=14$) exceed single-job $E_{\text{crit}} = 20$.

**Sensitivity to switching rate $\tau_{\text{switch}}$ and loop threshold:**
- Fast switching ($\tau = 0.2$) preserves closure and loops: on S1 ($E=9$), `surv = 1.0, L = 1.00, G = 0.335`; on L1 ($E=30$), `surv = 1.0, L = 4.60 ± 0.80, conn = 0.52, G = 0.045`.
- Slow switching ($\tau = 5.0$, slower than wear lifetime $1/\delta = 2.0$) lets links decay between switches, triggering collapse: on S1 ($E=9$), `surv = 0.6, L = 0.00, conn = 0.40`; on L1 ($E=30$), `surv = 0.6, L = 0.80 ± 0.40, conn = 0.32`.
- Loop count on representative L1 changing-world run is invariant across $C_{\text{loop}} \in \{10^{-3}, 10^{-2}, 10^{-1}\}$ ($L = 5$ at all three thresholds).

### 3.2 Arms 2, 3, and 4 Comparison (representative changing-world runs)

| Graph & $E_{\text{in}}$ | Arm 1 (Self-maint.) $M$ / $L$ / $G$ | Arm 2 (Free) $M$ / $L$ / $G$ (Ctrl a $G$) | Arm 3 (Planner) feas / $M$ / $L$ / $G$ | Arm 4 (Fixed mat. $\gamma_C=0.5$) $M$ / $L$ / $G$ |
|---|---|---|---|---|
| **S1** ($E=9.0$) | $3.21$ / $0.8$ / $0.307$ | $89.99$ / $2$ / $10.95$ ($13.65$) | True / $8.18$ / $1$ / $0.950$ | $3.21$ / $0$ / $0.201$ |
| **S3** ($E=9.0$) | $4.52$ / $1.0$ / $0.424$ | $105.83$ / $7$ / $13.13$ ($13.54$) | True / $7.48$ / $7$ / $0.928$ | $4.52$ / $1$ / $0.403$ |
| **L1** ($E=40.0$) | $20.11$ / $4.2$ / $0.052$ | $442.01$ / $81$ / $2.277$ ($1.951$) | True / $34.52$ / $37$ / $0.167$ | $20.11$ / $1$ / $0.070$ |
| **L2** seed 0 ($E=30$) | $4.85$ / $1.0$ / $0.294$ | $670.37$ / $1020$ / $9.983$ ($3.015$) | True / $29.42$ / $27$ / $1.979$ | $4.85$ / $0$ / $0.202$ |

- **Arm 2 (Free structure):** Because $\delta = 0, u = 0$, nothing wears out and all initial loops stay ($L = 81$ on L1, $897$–$1020$ on L2), inflating $M_{\text{tot}}$ by $20\times$–$130\times$. Once normalized by `ctrl_a_all`, Arm 2's apparent reach gain disappears on S1–S3 and shrinks to $1.17\times$ on L1.
- **Arm 3 (Outside planner):** Knows all demands globally and maintains higher viable conductance and loops ($L = 31$–$37$ on L1, $G = 0.167$), and can survive where local switching fails (S2 fixed vs changing at $E=7.5$, L1 changing at $E=24$ is infeasible for Arm 3 too: `feas=False`).
- **Arm 4 (Fixed material, $\gamma_C = 0.5$):** Matched to Arm 1's total conductance $M_{\text{tot}}$, Arm 4 prunes closer to trees ($L = 0$–$1$) and reaches lower $G$ on S1, S3, and 4/5 L2 seeds ($0.187$–$0.353$), whereas on L1 ($E=40$) Arm 4 achieves slightly higher $G$ ($0.070$ vs $0.052$) with only $L = 1$ loop.

---

## 4. Question 3 & Question 4 — Payoff of Retained Structure and Feedback

### 4.1 Demand-shift payoff ($B_{\text{test}} = 5.0$ small / $15.0$ large, $T_{\text{adapt}} = 40.0$)

| Graph & Shift Pair | Fresh: `surv` / $t_{\text{viable}}$ / upkeep / $M_{\text{after}}$ / $L_{\text{after}}$ | From Fixed: `surv` / $t_{\text{viable}}$ / upkeep / $M_{\text{after}}$ / $L_{\text{after}}$ | From Changing: `surv` / $t_{\text{viable}}$ / upkeep / $M_{\text{after}}$ / $L_{\text{after}}$ |
|---|---|---|---|
| **S1** ($E=9$) `1-4` | $1.0$ / $0.0$ / $3.50$ / $1.67$ / $0.0$ | $0.5$ / $0.0$ / $3.26$ / $0.83$ / $0.0$ | $1.0$ / $0.0$ / $7.44$ / $5.00$ / $0.0$ |
| **S3** ($E=9$) `1-3` | $1.0$ / $0.0$ / $5.27$ / $2.65$ / $1.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ | $1.0$ / $0.0$ / $6.68$ / $3.33$ / $0.0$ |
| **L1** ($E=40$) `22-27` (backbone) | $1.0$ / $2.10$ / $32.91$ / $9.26$ / $0.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ | **$1.0$ / $0.00$ / $20.58$ ($-37\%$) / $10.74$ / $0.0$** |
| **L1** ($E=30,\tau=0.2$) `22-27` | $1.0$ / $3.05$ / $39.99$ / $9.26$ / $0.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ | **$1.0$ / $0.00$ / $26.82$ ($-33\%$) / $12.96$ / $0.0$** |
| **L1** ($E=40$) `34-65` (interior) | $1.0$ / $1.95$ / $23.69$ / $6.62$ / $1.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ |
| **L2** seed 0 `53-68` (landmark) | $1.0$ / $6.10$ / $21.26$ / $3.70$ / $0.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ | **$1.0$ / $0.00$ / $7.74$ ($-64\%$) / $3.70$ / $0.0$** |
| **L2** seed 2 `2-97` (landmark) | $1.0$ / $5.95$ / $27.21$ / $3.70$ / $0.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ | **$1.0$ / $0.00$ / $8.00$ ($-71\%$) / $3.70$ / $0.0$** |
| **L2** seed 3 `97-99` (landmark) | $1.0$ / $5.85$ / $14.53$ / $1.85$ / $0.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ | **$1.0$ / $0.00$ / $3.69$ ($-75\%$) / $1.85$ / $0.0$** |
| **L2** seed 2/3/4 interior pairs | $1.0$ / $6.1$–$6.2$ / $23.7$–$33.1$ / $3.7$–$5.6$ | **$0.0$** / — / — / $0.0$ / $0.0$ | **$0.0$** / — / — / $0.0$ / $0.0$ |

### 4.2 Feedback probes (Q4: survival threshold & retained structure on new pair)
Probing the new pair (`1-4` on S1, `22-27` on L1) across decreasing $E_{\text{probe}}$:
- **S1 (`1-4`):** Fresh survives down to $E_{\text{probe}} = 3.5$ ($M_{\text{after}} = 1.667$, direct 1-edge path), whereas retained changing-world **collapses** for $E_{\text{probe}} \le 5.0$ and only survives for $E_{\text{probe}} \ge 6.0$ ($M_{\text{after}} = 3.12 \to 5.00$, $L_{\text{after}} = 0$). Why: outer-corner training pruned the direct shortcut `(1,4)`, forcing the retained network onto a 3-edge perimeter detour ($E_{\text{crit}} = 6.0 > 2.0$).
- **L1 (`22-27`):** Fresh survives at $E_{\text{probe}} = 10.0$ ($M_{\text{after}} = 5.24$) and $12.0$ ($M_{\text{after}} = 9.18$), whereas retained changing-world **collapses** at $E_{\text{probe}} \le 12.0$ and survives only for $E_{\text{probe}} \ge 16.0$ ($M_{\text{after}} = 11.86 \to 12.96$, $L_{\text{after}} = 0$). Again, the retained network pruned the 5-edge shortest path and had to maintain a 7-edge retained corridor ($E_{\text{crit}} = 14.0$) while paying upkeep on decaying off-job links.
- **Loop persistence:** In **every** demand-shift test across S1–S3, L1, and 9/10 L2 shifts, $L_{\text{after}} = 0.0$: once demand settles on one new pair, upkeep prunes away all retained loops.

---

## 5. Assessment Against Pre-Committed Failure Criteria (Section 6)

1. **No closure:** **Not triggered.** Closure holds cleanly over $E_{\text{in}} > 2d\sqrt{u\delta}$ (S1: $>6.0$, L1: $>20.0$) with sharp saddle-node collapse below threshold.
2. **Reach is only material:** **Triggered on regular grids (S1–S3, L1); NOT triggered against all-edge uniform spread on 100-node disordered graphs (L2).**
   - On grids (S1, S2, S3, L1), changing-world Arm 1 never exceeds all-edge uniform spread (`ctrl_a_all`) or active-edge uniform spread (`ctrl_a_act`) in mean held-out conductance $G$, even though it keeps far higher connectivity (`conn = 0.54`–$1.00$) than fixed-job Arm 1 and `ctrl_b` (`0.00`–$0.40$).
   - On 100-node disordered graphs (L2), concentrating scarce conductance on the changing-world backbone beats `ctrl_a_all` by **$8\times$–$43\times$** in $G$ and beats `ctrl_b` on all 5 seeds, though it still trails `ctrl_a_act` on $4/5$ seeds (winning slightly only on seed 3: $0.601$ vs $0.594$).
3. **Retained structure never pays:** **Rejected on backbone shifts; triggered on untrained interior shifts and low-$E_{\text{in}}$ probes.** On L1 (`22-27`) and all 5 L2 landmark shifts, retained changing-world adapts at $t_{\text{viable}} = 0$ with **$33\%$–$75\%$ lower upkeep** than a fresh network (while fixed-job fails $100\%$). On interior untrained pairs (`34-65` on L1, interior pairs on L2) and slow switching ($\tau = 5.0$), retained changing-world fails ($0\%$ survival) while fresh survives ($100\%$).
4. **Only the smallest network:** **Not triggered.** Closure, fixed-job pruning, changing-world loop retention ($L = 4.2$–$4.6$), backbone shift savings ($33\%$–$75\%$), and interior-node collapse all hold in the $100$-node networks (L1 and L2).
5. **No loss of reach under one fixed job:** **Not triggered.** Fixed-job Arm 1 consistently prunes to $L = 0$ and disconnects $50\%$–$100\%$ of held-out pairs across S1–S3, L1, and L2.

---

## 6. Plain Reading of What Happened

In this self-maintaining transport model, **paying upkeep from inside forces a sharp specialization–reach trade-off**:
1. Under **one fixed job**, pruning unused links is mandatory to stay lean and never fails to eliminate loops ($L = 0$), destroying off-path reach.
2. Under **a changing world**, provided fluctuations switch faster than the wear timescale ($\tau_{\text{switch}} < 1/\delta$), the network retains loops and a shared backbone that cuts adaptation upkeep by **$33\%$–$75\%$** for unseen demands *along that backbone*, and on sparse $100$-node disordered graphs beats uniform spreading across the whole graph by **$8\times$–$43\times$**.
3. However, **hypotheses 3 and 4 only half-hold**: retained structure **cannot** rescue untrained interior pairs (which were pruned away), **loses** to spreading the same material over the active subgraph (except marginally on L2 seed 3), and **cannot preserve its extra loops once demand stops changing**—upkeep eats the unused loops back down to $L = 0$, and pruned shortcuts can actually make the retained network *harder* to keep alive at marginal energy ($E_{\text{probe}}$) than a fresh network.
