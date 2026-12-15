# The first run, repaired (Amendment 4, Part 4)

*Status: provisional. These results were made by the same assistant that wrote the faulty first run (agreement 7). They need an outside check.*

`simulate.py` and `results_summary.json` stay as they were. `firstrun_v2.py` replaces the parts the external review found faulty ([REVIEW.md](../../verification/audits/2026-12-15-pr176/REVIEW.md)). It reruns the whole first pipeline into `results_summary_v2.json`. `firstrun_v2_compare.py` compares the two files. It writes every changed number to `firstrun_v2_changes.csv` and a summary to `firstrun_v2_compare.txt`.

Run: `python3 firstrun_v2.py --check`, then `python3 firstrun_v2.py`, then `python3 firstrun_v2_compare.py` (about 2 minutes in all).

## Reproduction check

Wherever the repair touched nothing, the rerun gives the first run's numbers exactly. That covers:
- the closure scans (388 numbers);
- the feedback probes (132);
- the loop-threshold check (3);
- every arm except the planner on S1, S2, S3 and L1.

Changes outside arm 3 on those graphs: **0**. The changed numbers are all in arm 3 and in the rebuilt L2 graphs.

## 1. The L2 graphs are now planar

The first run's generator produced graphs with up to 1,119 edges on 100 nodes. A planar graph on 100 nodes has at most 294. The new graphs are built in three steps:
- a relaxation in which no point moves more than 0.005 per step, with reflecting walls;
- a Delaunay triangulation;
- checks on the result.

| seed | edges (max 294) | crossings | smallest separation | pieces |
|---|---|---|---|---|
| 0 | 289 | 0 | 0.044 | 1 |
| 1 | 287 | 0 | 0.043 | 1 |
| 2 | 287 | 0 | 0.044 | 1 |
| 3 | 284 | 0 | 0.041 | 1 |
| 4 | 284 | 0 | 0.038 | 1 |

On the new graphs the self-maintaining network still survives in every run, for both fixed and changing jobs. It carries more material than before (changing jobs: 6.9–10.5, against 4.9–5.7) and has 1.0–2.3 independent loops on average.

The shift test has the same pattern as before. Structure grown for changing jobs survives a new landmark pair in 3 of 3 seeds on every graph. On the new interior pair it dies in 3 of 3 seeds on every graph, while a fresh start survives.

The first run's "33–75% saving" measure is not repaired here. It was the artefact found in Amendment 1, and it is still reported in the JSON but should not be read.

## 2. S1 steady states

The first run listed 6 supports, found by one fixed-point iteration per support. The repair works on all 127 supports. On each it solves the steady-state equations at the balance cap, C = (α φ(B_max)/δ)|Q|^(4/3), from 40 starts, and keeps solutions with a residual below 10⁻¹⁰. Stability comes from the Jacobian.

The repair finds **11 steady states. 4 are stable:**
- the three shortest paths (3 links, each link at C = 5/3);
- one 5-link path.

**All 7 states with a loop are unstable.** Each has one positive eigenvalue, +1/6.

So under the local rule at a fixed job, S1 keeps no loop in any stable steady state.

Budget: at E = 9, 3 of the 4 stable states are within budget. The 5-link path, which needs 11.33 at the cap, is not.

## 3. The outside planner

The shape iteration now runs to convergence. It converged within 10⁻⁹ everywhere except the changing-jobs shape on three L2 graphs, where it stopped after 5,000 iterations with remaining changes of 2.4·10⁻⁶, 2.8·10⁻⁸ and 2.5·10⁻⁷.

The total material is now chosen exactly: a golden-section search on log material, checked against 4,001 grid points.

- **Tangency:** the planner now finds S1 feasible at E = 6.0001 (margin 10⁻⁴ at material 3) and infeasible at 5.9999. The first run called 6.0001 infeasible.
- **The objective changed, as the frozen plan says.** The planner now *maximises the net margin*. The first run took the *largest material still within budget*. Both are in `results_summary_v2.json` (`planner_detail`).
  - Where both runs agree on the old objective (S1, S2, S3, L1), the first run's materials are confirmed, for example 7.854 at S1, E = 9.
  - The margin-maximising planner uses much less material: 3.0 on S1 at every energy, and 10.0 on L1.
- **This weakens the first run's claim that the planner "maintains higher viable conductance and loops".** That held for the largest-within-budget planner. The margin-maximising planner's held-out conductance is close to arm 1's on S1 (0.30 against 0.31, changing jobs). It has 21 loops on L1, not 31–37.
- Feasibility did not change anywhere except the tangency case.

## 4. The literature benchmark (Corson 2010, 8×8 grid)

Iterated to convergence (61 to 1,358 iterations), loops above the plotting threshold of 10⁻²:

| | γ = 0.25 | 0.5 | 0.75 | 0.9 |
|---|---|---|---|---|
| one fixed sink, first run → converged | 0 → 0 | 0 → 0 | 0 → 0 | **12 → 0** |
| moving sink, first run → converged | 0 → 0 | 0 → 0 | 31 → 28 | 49 → 48 |

Two corrections:
- **The 12 loops for one fixed sink at γ = 0.9 were not converged.** The converged network is a tree, as the theory says it should be for a fixed load.
- **Loops are not the same as connectivity.** For the moving sink at γ = 0.25 and 0.5, every destination is still electrically connected. But almost none is connected through links above the plotting threshold: 0% and 3%. "No loops" there means very thin links, not missing ones.

## 5. Closure on S1, three numbers kept apart

- **Static bound** 2d√(uδ) = **6.00** (d = 3 links on the shortest path).
- **Best stationary cost at or below the balance cap** = **6.00**: a stable three-link path at balance 2.
  - My first version of this script computed it only at the cap (6.80). The frozen plan says "under the cap". I corrected it before writing this report.
- **Local-rule survival** (E from 5.90 to 6.30 in steps of 0.01, 400 time units each): everything at 5.99 and below dies; everything from **6.00** up survives.

At the first run's defaults (δ = 0.5, u = 2) the three numbers coincide.

**An extra check, not in the frozen plan.** The reviewer reported a collapse at E = 6.05, at time 14.1. That was at u = δ = 1. I reproduced it: collapse at 14.10. At that setting the cap limits each path link to 5/6, so a stationary path needs 6.10. But the local rule survives only from **6.63**: 6.62 dies at 29.5, 6.63 lives. The network has to survive its own start, thin links on all seven edges and a small balance, before it can afford its path.

So the reviewer's point holds in general: local survival is not static feasibility. It does not show at the first run's default setting.

## What is still not fixed

Listed as the plan says, not fixed:
- arm 2 still uses a deterministic schedule without jitter;
- arm 4 is still scaled to arm 1's mean material;
- the settling criteria, including the artefact upkeep-to-viable measure, are as in the first run.

## What changes in the first run's claims

The supersession notice at the top of [RESULTS.md](RESULTS.md) stands. Its four items are now resolved:
1. **The 33–75% saving:** an artefact (Amendment 1). Not repaired.
2. **The L2 graphs:** now planar. The headline L2 findings survive: survival, few loops, and the shift pattern.
3. **The S1 list and the planner:**
   - the S1 list was incomplete (11 steady states, not 6), but its conclusion for loops gets *stronger*: no loop is stable;
   - the planner was wrong at the tangency; the margin objective changes its comparisons.
4. **Static threshold and local survival:** separate in general (6.10 against 6.63 at u = δ = 1). They coincide at the defaults.
