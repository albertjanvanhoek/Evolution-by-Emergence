# Response to the external review of pull request #176

**Review:** [REVIEW.md](REVIEW.md), kept as received. The author shared it on 15 December 2026. It reviews revision `f9b8ab1`, and its recommendation is to request changes before merge.

**Response by:** the assistant that wrote the brief, Amendments 1 to 3 and the robot comparison. The first run was written by another modeller.

## Checked here before responding

| review claim | checked | result |
|---|---|---|
| `GGRGF` and `FGRGG` have the same harvest; `FGGRG` moves the rich day | yes | 5,5,8,5,5 / 5,5,8,5,5 / 5,5,5,8,5. The review is right. |
| "Rebuild, then charge first every day" ties weighing futures at 6 cycles | yes | 10 of 20. The review is right. |
| Both arms reach the identical state in 80 of 400 histories | yes | 80 of 400 |
| All 7 rebuild-arm survivors at cycle 6 lack B | yes | 4 with 1 stored, 3 with 0 |
| Durability F1: more in 3, tied in 17, fewer in 0 | yes | 3 / 17 / 0 |
| Unfunded dissipation, seed 7: 163.57 over 208 steps without policing, 0.077 in the main arm | yes | 163.57 over 208 steps; 0.08 |
| Honest open against solo: alive 17/1/2, savings +159 (15/4/1) | yes | identical |
| L2 graphs: 1,119 edges on 100 nodes in seed 0 | yes | 1,119 (a planar graph allows at most 294) |
| S1 steady-state witness, planner at 6.0001, collapse at 6.05, triangulation ratios, indefinite-persistence results, BLAS sensitivity | not rechecked | marked as the reviewer's findings where quoted |

## Accepted and corrected in this revision

1. **The robot write-up** ([RESULTS.md](../../../research/robot-counterfactual/RESULTS.md)), rewritten:
   - the post's freeze example is the clean intervention;
   - "beats any fixed rule" is withdrawn;
   - twins are given in three meanings (3/20 and 2/400 same outcome; 80/400 same state; no equal survival chance);
   - the first-move interaction (−4.75 to +2.25 points) is reported;
   - the helper's loss is shown;
   - the reviewer's indefinite-persistence result is added, marked as not rechecked;
   - the `--check` message in `anticipate.py` is narrowed to what it checks.
2. **D69:** the survival leader (honest open routing 62, not the main arm 60), the freeze example, the twin counts and "any fixed rule" are corrected.
3. **Amendment 3 results** ([RESULTS_AMENDMENT_3.md](../../../research/self-maintaining-network/RESULTS_AMENDMENT_3.md)):
   - a corrections block;
   - F1 marked as triggered by the frozen rule, with the conditional 3/3 stated separately;
   - the clean collaboration contrast added;
   - the untested explanations (fair pricing, positive feedback) removed;
   - the energy defect, the counting of served jobs, linkless "survivors" and numerical sensitivity disclosed;
   - the four-network comparisons marked provisional.
4. **The first run's results** ([RESULTS.md](../../../research/self-maintaining-network/RESULTS.md)) get a supersession notice: the 33–75% artefact, the invalid L2 graphs, the incomplete S1 list and the static threshold. The text is kept as written.
5. **The folder README and the PR summary** are corrected.

## Accepted, not yet done (needs the author's decisions)

- **Energy accounting.** Settle feasible volumes and payments jointly before deliveries count. Fund physical losses or gate the flow. Record physical and funded dissipation and an independent residual every step. Allocate realised costs before any margin. Add regression tests (one job, coincident jobs, counterflow, an insolvent carrier, excluded routes). Rerun the Amendment 2 and 3 arms that depend on it. A modelling choice belongs to the author here: may opposite flows cancel? On a shared resistor network the physics says yes; then the pricing must carry the interaction.
- **What counts as alive.** Report solvency, owning links, serving, recovery and producing the next functioning network separately.
- **L2 geometry, the S1 enumeration and the planner** (first run). Correct and rerun, or withdraw the affected claims. The notice already withdraws them.
- **Pairing.** Precompute the processing order and key exploration draws by seed, time, actor and edge, so that trajectories differ only through the intervention.
- **Reproducibility.** Lock the environment, add tolerances, record hashes, write strict JSON (no Infinity), and record the exact final state.
- **Measures.** Report delivered volume, paid work, unique contracts and unmet demand instead of counts of jobs served. Keep censored recoveries.
- **The decisive follow-up the reviewer proposes:** clone viable networks, let one branch spend a recorded share of its surplus on exploration while the other keeps it, and test whether the first gain pays for a second round. This is the direct test of a self-financing vortex.

## Not disputed

Nothing in the review is disputed here. One emphasis: in the robot model, weighing futures had no cost. The finding is an advantage under free computation, not evidence that anticipation would be selected.
