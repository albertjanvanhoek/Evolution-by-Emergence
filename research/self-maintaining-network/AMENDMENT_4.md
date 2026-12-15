# Amendment 4: repaired accounting, reruns, a direct test of the vortex, and fixes to the first run

**Status:** frozen before any code or run (15 December 2026). Earlier results are kept as history, with their corrections marked.

**Who:** the assistant. Not independent (working agreement 7). This amendment answers an external review ([verification/audits/2026-12-15-pr176](../../verification/audits/2026-12-15-pr176/RESPONSE.md)).

## The author's decisions (15 December 2026)

Asked how to proceed after the review, the author chose:
- repair the model, then rerun;
- allow opposite flows to cancel, with pricing that accounts for it;
- run the reviewer's direct test of the self-financing vortex after the repair;
- fix and rerun the first run's broken parts.

## Part 1: the repaired network model (`emergence4.py`)

Everything not listed is as in `emergence3.py` (variant 3b: memory keeps without growing, τ = 30).

1. **Joint volumes.** Each step, the volumes x_j (0 ≤ x_j ≤ 1) of all served jobs are set together, to maximise total payment minus total transport loss:

   maximise Σ_j f p_j x_j − xᵀGx, where G_jk = Σ_e q_je q_ke / C_e.

   Here q_je is job j's unit flow on link e. Flows add up on shared links, so opposite flows cancel, and the loss is exactly Σ_e (Σ_j x_j q_je)² / C_e. This is the network's dispatch, as a grid operator would set it. Solved by bounded quasi-Newton (L-BFGS-B), warm-started.
2. **The sender pays transport losses.** The loss on each link is split exactly among the jobs using it: job j's share on link e is x_j q_je Q_e / C_e. This can be negative when a job reduces the loss, and the shares sum exactly to the loss. The seller of each job pays its share from that job's payment. At the joint optimum every job's payment covers its share at least twice over: for 0 < x_j < 1, f p_j = 2(Gx)_j; for x_j = 1, f p_j ≥ 2(Gx)_j. So no loss goes unfunded. Any numerical shortfall is recorded, and the run fails its check if the total exceeds 10⁻⁶.
3. **Carriers bill realised upkeep.** After owners have paid their (throttled) upkeep, each seller owes each other owner the realised upkeep on that owner's links, in proportion to the seller's share of the absolute flow on each link, plus 10%. A seller short of money, or a free rider, leaves debt. Policing works as before, on debt above 5.
4. **Keyed randomness.** The jobs and seasons come from the world stream, as in Amendment 3. The processing order at each step is drawn from a stream keyed only by the seed and the step. Each exploration draw comes from a stream keyed by seed, step and network, and new links go to the free frontier edges with the highest keyed priority. So two arms differ only through the intervention and its consequences, not through a shifted sequence of random numbers.
5. **Separate outcomes.** Per network:
   - **solvent:** balance above 0;
   - **owns links:** at least one active link;
   - **serves:** delivered volume above 0 at some step in the last 10 time units;
   - **functioning:** owns links and serves (the primary survival outcome);
   - **delivered volume:** Σ x_j per unit time;
   - **unique contracts served;**
   - **unmet demand:** open jobs not served.

   The old "alive" flag is kept only for exploration and reseeding.
6. **Energy residual.** Every step records physical loss, funded loss, upkeep requested and realised, transfers and debts. Two identities are checked every step: physical loss equals funded loss plus shortfall, and the change in balances equals revenue + transfers in − transfers out − funded loss − upkeep − exploration − leak.
7. **Reproducibility.** Single-threaded numerical libraries are set before import. The Python, NumPy and SciPy versions are recorded. JSON is strict (no Infinity; disconnected values are null). The exact final state is recorded. Tolerance policy for reruns: survival and functioning counts must match exactly; medians within 1%.

**Regression tests** (`python emergence4.py --check`), which must pass before any run:
- **one job:** volume = min(1, p/2R);
- **three identical jobs on one path:** joint volumes, total payment ≥ loss, and each job's payment ≥ its loss share;
- **two opposite equal jobs:** both at volume 1, zero net flow and zero loss;
- **an insolvent carrier:** its links are still usable, it pays no transport loss, and no loss goes unfunded;
- **excluded routes:** a shut-out network cannot route over its partner's links;
- **energy residual:** zero (within 10⁻⁶) over a full run in every four-network arm.

## Part 2: reruns on the repaired model

**R3 (the Amendment 3 design), 20 seeds, π = 3 unless stated:**
- one network, π ∈ {3, 4}, memory (τ = 30, keep) against none;
- durability test as before (grow to 200, stop exploring, lean season from 210 to 240), memory against none;
- four networks, six arms:
  - **main:** memory, open, free rider at a random seat, policing;
  - **no memory;**
  - **no policing;**
  - **honest open:** no free rider;
  - **honest policed:** no free rider, policing on;
  - **solo.**

**Primary paired contrasts** (20 worlds, median difference and worlds higher / lower / tied):
1. honest open against solo: functioning networks, delivered volume (mean, time 200 to 400), total savings (mean, time 200 to 400);
2. memory against none: functioning networks, structure kept through lean seasons (one network: lowest conductance in a season as a share of the level before it, per seed), and for the durability test, conductance at 240 over all 20 seeds;
3. free rider: its seat's savings at 400 against the same seat in honest open, with and without policing; and the other three networks' combined savings at 400 against honest open;
4. policing with honesty: honest policed against honest open (should be nearly identical; checks that policing does nothing when nobody defects).

**R2 (the Amendment 2 sanity checks), 20 seeds, one network:**
- the first run's growth rule against the efficient rule (A1);
- exploration share η ∈ {0, 0.05, 0.2, 0.5} (A3);
- pay π ∈ {2.2, 3, 4} (B).

Measures: functioning at 400, delivered volume, savings, and peak sites reached in one connected piece.

## Part 3: the direct test of the vortex

The question: when a network spends part of what it saved on exploring, does the gain pay for itself and for another round?

- **Enrolment:** one network, π ∈ {3, 4}, seeds 0 to 39. Every network functioning at clone time t_c = 30 is enrolled. All enrolled pairs are scored, deaths included.
- **Clone at t_c.** Both branches share the state, the world and the keyed randomness.
  - **Spend:** at once, spend half of the balance above the reserve on extra new links (frontier edges by a keyed priority).
  - **Keep:** hold the same amount.

  After t_c both branches follow the same policy.
- **Measured at t_c + 20 and t_c + 40:**
  - reach: the share of 30 fixed held-out pairs (drawn once per graph from a keyed stream, 2 to 8 steps apart) connected through the network's links, and their mean conductance;
  - delivered volume over the window;
  - liquid balance;
  - cumulative net income since t_c (revenue − loss − upkeep);
  - exploration spending in the second window (t_c + 20 to t_c + 40), which comes only from the network's own surplus.
- **Self-financing criterion, per pair:** by t_c + 40, the spend branch's extra cumulative net income over the keep branch is at least the tranche (the investment paid back), **and** its exploration spending in the second window is at least the keep branch's (it finances a further round).

**Predictions:**
- (a) the spend branch reaches more held-out pairs at t_c + 20 in most pairs;
- (b) the investment is paid back by t_c + 40 in fewer than half of the pairs.

**Counts against cumulative self-financing:** the full criterion is met in fewer than half of enrolled pairs. **Counts for it:** met in more than half.

## Part 4: fixes to the first run (`firstrun_v2.py`)

`simulate.py` and its results stay unchanged. `firstrun_v2.py` replaces the faulty parts and reruns the first study's pipeline into `results_summary_v2.json` (strict JSON).
1. **L2 graphs:**
   - relax the random points with a bounded step (no point moves more than 0.005 per iteration; walls reflect);
   - build a real Delaunay triangulation;
   - check that positions are distinct (minimum separation above 10⁻⁴), the edge count is at most 3n − 6, and the graph is connected;
   - store the coordinates and edges;
   - keep the landmark and pair rules unchanged.
2. **S1 steady states:**
   - on every support, solve the steady-state equations of the local rule at the balance cap, C_e = (α φ(B_max)/δ)|Q_e|^(4/3), by root-finding from 40 starts;
   - keep the distinct solutions with residual below 10⁻¹⁰;
   - classify stability by the eigenvalues of the update map's Jacobian;
   - report the budget condition separately.
3. **The outside planner:** maximise the net margin over total material exactly (golden-section search on log material, then a check), instead of a 400-point grid. The shape iteration runs to convergence (change below 10⁻⁹, at most 5,000 iterations).
4. **The literature benchmark:** iterate to convergence (same rule). Report loops above the plotting threshold separately from electrical connectivity of the destinations.
5. **Closure:**
   - report the static bound 2d√(uδ) and the local rule's survival threshold separately;
   - the latter from a scan of E from 5.90 to 6.30 in steps of 0.01 on S1, 400 time units each;
   - also report the best stationary path cost under the cap.

Everything else in the first pipeline is rerun unchanged. The report lists every changed number. Remaining fidelity issues are listed, not fixed: arm 2's deterministic schedule, arm 4's scaling, and the settling criteria.

## Limits known before running

- The joint dispatch is a central operator. A market of separate sellers might not reach it.
- "Sender pays losses" is one choice of who pays. Others would change who gains.
- One world size, one wear rate, one cost, one memory length.
