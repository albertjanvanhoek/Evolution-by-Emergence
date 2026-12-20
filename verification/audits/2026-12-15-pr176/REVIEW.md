# Review of Evolution by Emergence PR #176

**Recommendation — request changes before merge.**  
15 December 2026 · [Pull request #176](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/176) · [reviewed revision f9b8ab1](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/f9b8ab1704d4f6a1f9833d0334b361374310fba8) · 15 commits, 31 changed files · base [#175](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/175)

## What I would keep

The robot experiment yields an exact answer to a narrow version of the twin question. Two initial choices can lead to **the very same living state**. From then on they have identical prospects under the shared rule. There is also a precise distinction between surviving longer and having a way to persist indefinitely.

The network study has a strong result about **coexistence**. In the cleanest comparison, with no free rider, open routing kept more participants alive than solo routing in 17 of 20 paired worlds. The direction survives a stricter test of structural continuity. The physical accounting needs repair before interpreting that difference as the benefit of self-financing cooperation.

| Priority | Finding | Action before acceptance |
|---|---|---|
| Blocking | The network can deliver flow whose physical energy cost is never paid. Joint jobs violate the individual pricing argument. | Make flows affordable before delivery, test the physical residual and rerun affected arms. |
| Blocking | The original planar graphs are invalid. The steady-state list is incomplete and the planner misses feasible states. | Withdraw the affected general claims or correct the implementations and rerun. |
| High | In the durability test, three entities are classified alive per arm after every link has vanished. The published F1 verdict changes the denominator. | Report accounts, continuity and function separately. Score all 20 seeds. |
| High | The robot report reverses which freeze intervention preserves the harvest schedule. D69 also misstates the survival leader. | Correct the examples, denominators, comparative claims and tests. |
| High | Several comparisons change more than their labels imply. Output, fairness and causal feedback are overstated. | Use the paired contrasts below and constrain the interpretation to measured outcomes. |
| Medium | Four-network results can depend materially on numerical environment. | Record the environment, add acceptance tolerances and report stability across implementations. |

## 1. D69 — the robot and its twin

I ran both programs, regenerated the supplied CSV byte for byte and independently reconstructed all 4,400 data rows. I then solved the decision problem by grouping complete weather histories by their observed prefixes. This counts surviving leaves directly. A decision at a prefix must apply to all its possible continuations. A clairvoyant may choose separately for each leaf. All four main policy comparisons agree with the PR.

### 1.1 The original freeze example is valid under fixed harvest

[Robot results, lines 19–32](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/robot-counterfactual/RESULTS.md#L19-L32) · [Weather and transitions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/robot-counterfactual/robot_counterfactual.py#L87-L122) · [D69](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/DIALOGUE.md#L1511-L1534)

The five letters describe cycles 2–6. Ordinary G and frozen F each yield 5. Only R yields 8. Therefore the natural intervention on scrap availability holds the rich day fixed.

| History | Harvest over cycles 2–6 | Frozen cycle | Rich cycle | A alive at cycle 6 |
|---|---|---:|---:|---|
| GGRGF | 5, 5, 8, 5, 5 | 6 | 4 | Rebuild only |
| FGRGG | 5, 5, 8, 5, 5 | 2 | 4 | Store only |
| FGGRG | 5, 5, 5, 8, 5 | 2 | 5 | Neither |

Swapping the two equal-harvest days isolates the timing of scrap access. Moving F to the front while preserving the relative order of non-F letters is a different intervention. It delays the rich day by one cycle. The storing lineage needs that energy in cycle 4. **Restore the original reversal**, describe both interventions, and test the harvest vectors as well as the outcomes. The headline describes an example. Four of the 20 first seasons give a rebuild-only win.

### 1.2 There are three different meanings of a twin

For the baseline capacity of two, the exact paired counts are as follows.

| Horizon | Distinct histories | Store only | Rebuild only | Both survive | Neither |
|---|---:|---:|---:|---:|---:|
| Cycle 6 | 20 | 3 | 4 | 3 | 10 |
| Cycle 11 | 400 | 25 | 6 | 2 | 367 |

1. **Equal endpoint.** D69's 60/400 is the cycle-6 overlap, or 3/20 repeated across second seasons. At cycle 11 the overlap is 2/400. Equal binary outcomes can conceal different remaining resources.
2. **Identical state and future.** If the next day is R, the storing arm has 10 units and pays 6 for A and 2 for B. It keeps 2. The rebuilding arm has 8, pays 3 and 2, and keeps 2 after discarding 1. Both enter cycle 3 with A, B and two units. No later transition of the shared policy reads the opening choice. By induction they agree for every common continuation. This happens in **80/400** histories. Both cycle-11 joint survivors come from these 80. The other 78 also share their eventual fate.
3. **Equal ex ante viability.** The two opening choices have different survival probabilities at both horizons. The 50% and 45% in D69 refer to optimized continuations at cycle 6. Neither number establishes equality. A model in which two paths converge supplies an existence example within its own rules. It cannot establish a second history of the physical world.

The [original essay](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/Individual_essays/The%20artihmetic%20of%20staying%20alive.tex#L34-L50) asks for continuous self-production. The robot code honors uninterrupted succession of A. It adds a battery, known plans, a weather process and the ability to reconstruct B from scratch. Call this an exact solution of a **specified extension** of the [6, 3 and 2 example](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/Individual_essays/The%20artihmetic%20of%20staying%20alive.tex#L102-L117). B itself may go extinct while A continues. If the object is the partnership, score uninterrupted A+B separately. In the baseline rebuild arm all seven cycle-6 survivors lack B at that point.

### 1.3 The advantage of anticipation depends on the comparator

[Decision code](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/robot-counterfactual/anticipate.py#L34-L87) · [Reported interpretation](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/robot-counterfactual/RESULTS.md#L34-L55)

The recursion uses the right order of information. The robot observes today's weather, then chooses one feasible successor, without reading tomorrow. It knows the exact seasonal composition, the remaining counts and the deadline. The optimization and memory are free. The first-move oracle receives the full future for one decision and is then locked into the original continuation. It is a useful restricted benchmark.

| Capacity | Horizon | Store, B-first thereafter | Rebuild, B-first thereafter | Optimize after storing | Optimize after rebuilding | Clairvoyant |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 6 | 30% | 35% | 45% | 50% | 70% |
| 2 | 11 | 6.75% | 2% | 12.25% | 14.5% | 31% |
| 3 | 6 | 30% | 50% | 55% | 65% | 85% |
| 3 | 11 | 9% | 25% | 21.75% | 41.5% | 75.25% |

At capacity 2 and cycle 11 the effect of rebuilding first changes from **−4.75 percentage points** under the shared baseline to **+2.25 points** with optimized continuation. Changing the continuation after storing alone buys 5.5 points. This interaction is the strongest finite-horizon result.

The claim about beating any fixed rule fails. With capacity 2, rebuild B initially and then charge first every day. This achieves **10/20**, tying the optimizer at cycle 6. The PR's own sensitivity table contains this tie. At capacity 3, a one-bit rule also ties the six-cycle optimum. Build B initially, charge first until the seasonal freeze is seen, then prioritize B from that day onward. Reset the bit each season. At cycle 11 this gives **125/400** versus 100/400 under the better published baseline and 166/400 under optimization. The finite-horizon optimum can itself be stored as a deterministic table.

Report improvement over the two specified baselines. Make clear which information is available and price the controller before claiming selection for anticipation. The two cycle-11 ratios are 2.15 and 1.66. The [check function](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/robot-counterfactual/anticipate.py#L103-L114) verifies 20 comparison cells and the top action. It omits the alternate weather example, most sensitivity rows and the nonwinning action values. Narrow its success message or add the missing assertions.

### 1.4 New result from this review — duration versus indefinite persistence

This section extends the independent seasons indefinitely, keeping the PR's weather distribution and default costs. These deductions and the capacity sweep are reviewer analyses outside the frozen runs.

- **Capacity 2.** Even with a full battery, F leaves at most one unit after making A. B is absent. The next G leaves at most zero and the following G kills the lineage. Two of 20 orders begin FGG. Even clairvoyant survival through $n$ seasons is bounded above by $0.9^n$.
- **Capacity 3.** Two consecutive freezes leave at most one unit and no B. The next two ordinary days are fatal. In disjoint pairs of seasons, the first ends in F and the second begins FGG with probability $4/20$ times $2/20$, or 0.02. Survival through $2n$ seasons is at most $0.98^n$.

**Both tested capacities imply eventual extinction with probability one**, including under perfect foresight. This leaves the finite-horizon gains intact.

I also enumerated the set of season-boundary states from which a robot can guarantee survival for every future order, observing each day before acting. Start with all live states. Keep a state if, for every possible next symbol, some feasible action can handle every subsequent symbol and finish the season back in the current set. Iterate to a fixed point. With integer battery capacities 2–5 the set is empty. At **capacity 6** it contains precisely A alone with 6, or A+B with 3, 4, 5 or 6.

The constructive check is simple. Start with B and at least 3. Prioritize B. An ordinary day preserves charge, a rich day adds 3 up to capacity, and a freeze consumes 3. Either order of the rich day and the freeze leaves at least 3 by season end. On the common history `RFGGG FGGGR`, prioritize charging at cycles 2 and 6 only, otherwise prioritize B after the initial intervention. The store and rebuild arms reach A+B with 3 and 4 respectively at cycle 11. Both can now survive every future ordering. This is a reachable guarantee **conditional on the state reached**. Neither initial choice guarantees entry. See `horizon.py` in the checks archive.

## 2. D68 — energy, survival and the counterfactuals

### 2.1 Blocking accounting failure

[Amendment 2 volume rule](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/AMENDMENT_2.md#L83-L94) · [A2 implementation](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence.py#L205-L270) · [A3 implementation](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3.py#L122-L195) · [Bookkeeping checks](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3.py#L271-L289)

The rule chooses each volume $x_j$ independently to maximize $p_j x_j-R_j x_j^2$. The simulator then squares the **sum of signed flows** on each link. In symbols, for unit-route flow $q_{je}$ it charges

$$D=\sum_e\frac{(\sum_j x_j q_{je})^2}{C_e}.$$

This expression contains interactions absent from the individual optimizations. On two series links of conductance 0.2, resistance is 10 and payment per unit is 6. Three identical jobs each take 0.3. Together they earn 5.4 and dissipate 8.1 before upkeep. Two opposite jobs can instead earn 3.6 at zero net flow and zero modeled dissipation. Netting may be appropriate for a fungible commodity. Its interaction costs must then enter dispatch and pricing. In the 3b rerun, seed 3 showed **107 steps** of aggregate revenue below calculated dissipation in the main arm alone.

A second issue directly affects self-financing. After paying transfers, the code deducts `min(diss_k, B)` and records only that deduction. Flow and revenue have already been credited. The existing assertion correctly reconciles the recorded money. It can pass while physical losses go unfunded. A separate diagnostic summed the positive difference between required and debited transport energy at every step.

| Variant 3b, four networks | Worlds with a shortfall / 20 | Steps with a shortfall | Unfunded energy, summed |
|---|---:|---:|---:|
| Main policy | 6 | 198 | 5.24 |
| No memory | 5 | 211 | 4.28 |
| No policing | 8 | 891 | 218.59 |
| No free rider | 2 | 100 | 10.51 |
| Solo | 0 | 0 | 0 |

In seed 7 without policing, 163.57 units disappear over 208 steps, against 0.077 in the main arm. This error is uneven by policy. Its effect on rankings still needs a corrected run.

Pricing also clips negative contributions to zero. At unit conductance, opposite flows +1 and −0.5 give actual cost 0.25, yet positive-only contributions sum to 0.5 before owner exclusions or premium. Bills use requested maintenance before the affordability throttle. A carrier's actual cost plus 10% is therefore an interpretation that the formulas do not guarantee.

**Repair.** Specify whether opposite jobs can cancel. Jointly settle feasible quantities and payment before recognizing deliveries. Record physical dissipation, funded dissipation, external subsidies if any, realized upkeep, deferred obligations and the independent residual every step. Test one job, coincident jobs, counterflow, an insolvent carrier and excluded routes. Allocate total realized costs with an explicit identity before applying margins. Rerun the affected contrasts.

The original and Amendment 1 have a related boundary choice in [simulate.py](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L506-L532) and [amendment.py](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/amendment.py#L73-L101). They floor net earnings at zero when resistance exceeds payment but still let unit flows drive reinforcement. Define who funds that loss, or gate the flow. A model of externally supplied trial flows is legitimate if the boundary is explicit.

### 2.2 What, exactly, is alive?

[Definition](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/AMENDMENT_3.md#L51-L59) · [Restart, death and logging](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3.py#L207-L259) · [A2 predecessor](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence.py#L294-L340)

The network can retain its identity, home and control over its funds without owning any links. If exploration is enabled it can start again from the home. Even that possibility is unavailable when exploration is off or the bare balance is between 0.4 and 1 inclusive. The death test still accepts such a bare account. This is a material difference from the robot, which cannot act after it fails to build its next A.

I checked all 4,000 updates in every four-network 3b run. The instrumented version reproduced all 100 local final balance vectors to the saved rounding and every alive flag. Here continuity means at least one owned link after every update. It is a weak structural test. Disconnected fragments qualify.

| Four-network policy | Code marks alive / 80 | Owns a link at end / 80 | Never linkless / 80 |
|---|---:|---:|---:|
| Main policy with policing and free rider | 60 | 58 | 57 |
| No memory | 56 | 54 | 54 |
| Unpoliced free rider | 50 | 49 | 48 |
| Open, no free rider | 62 | 61 | 59 |
| Solo | 21 | 17 | 16 |

The clean comparison remains large. Count the **20 worlds** as paired units. Four interacting participants share each history. In the forced durability test, both versions of 3b report three living accounts and **zero functioning networks** at the end. Amendment 2 had already identified the analogous issue in its durability test.

For the next analysis, separate financial solvency, structural continuity, the ability to perform a defined service, successful recovery after an interruption, and production of the next functioning constructor. The present reach variable counts vertices incident to an owned edge, even across islands. Reaching 144 does not establish a connected 144-site service. The network is a useful model of financing link renewal. The stronger self-production claim requires specifying which capacity actually makes the next capacity and what permanently ends that process.

### 2.3 The durability verdict and a cleaner intervention

[Unchanged predictions and F1](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/AMENDMENT_3.md#L61-L76) · [Addendum](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/AMENDMENT_3.md#L84-L94) · [Published verdicts](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS_AMENDMENT_3.md#L59-L107)

The original growth-on-memory rule produced 0/40 single-network survivors and 0/80 in the main four-network arm. Without memory the figures are 9/40 and 56/80. Keep the negative result. At seed 1 and price 3, total conductance rises from 78.4 to 905.0 between labels 75 and 85. Revenue varies from 230 to 313 across those snapshots. Overgrowth is a plausible mechanism. It is a result for this rule, time constant, cap on growth and price environment.

The revised rule was chosen after observing that failure and frozen before its own run. That sequence is disclosed. It uses exponential smoothing with a time constant of 30, so an observation still has about 37% of its initial weight after 30 units. The effective duration above the maintenance threshold depends on the history. The code also caps requested growth at $(\delta+1)C$ before applying the memory floor. Include that cap in the equations.

**At the prespecified durability endpoint, 3b retained more conductance in 3 of 20 seeds, tied in 17 and lost in zero.** The median paired difference is zero. F1 literally triggers because a majority retained no more. If failure before the season makes the contrast scientifically uninformative, mark the population test inconclusive and explicitly add the conditional 3/3 result. The plan gave no direction for early survival. Identical survival in the 40 single-network pairs does not establish zero cost.

Both original arms also differed before the downturn. I reran the three eligible histories with identical 3b states through the instant before 210. Exploration stopped at 200. I switched off only the memory maintenance floor at 210 in one branch. In another I removed the downturn, keeping the floor. All branches had the same jobs. These are exploratory checks. Each measure below uses the actual update boundary.

| Seed | Conductance at 240, memory | Floor off at 210 | No downturn | Steps serving at least one job during the 300 downturn steps, on / off | Such steps after the downturn, on / off |
|---|---:|---:|---:|---:|---:|
| 1 | 0.327 | 0 | 49.377 | 203 / 148 | 0 / 0 |
| 4 | 2.017 | 0 | 70.139 | 300 / 209 | 480 / 0 |
| 10 | 2.056 | 0.015 | 48.355 | 266 / 300 | 0 / 420 |

With memory, savings at 240 were lower in all three pairs by about 149, 171 and 157. **Seed 10 preserved more material and provided less service.** With exploration disabled, all three lost every link by 400 even without the downturn. The downturn sharply accelerated structural loss in these histories. Eventual loss in this test cannot be attributed to the downturn alone.

Random seasons give better support for a narrower finding. The minimum conductance ratio averaged within each eligible price–seed pair is higher with memory in all nine pairs, from five distinct seeds. The eligible seasons actually match within these pairs. The advantage holds in 20/22 individual season comparisons under the PR's indexing and 21/22 using the preceding sampled point. Two nonrecoveries are excluded from recovery averages. Preserve them as censored events and report the fraction recovered by a common deadline.

[Report code](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3_report.py#L30-L47) uses `floor(start) - 1`, one sample early for noninteger starts. State variables are recorded after an update under the start label. [Endpoint code](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3_report.py#L82-L98) reads the last saved conductance, labeled 399, whereas the flags and final balance use all 4,000 steps. Store the initial state, timestamp updated states at the end of each step and record the exact final state separately.

### 2.4 Which policy comparisons survive the audit?

[Design](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/AMENDMENT_3.md#L17-L49) · [Actual arms](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3.py#L262-L268) · [Reported estimates](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS_AMENDMENT_3.md#L67-L108) · [Committed table](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3b_summary.csv)

Below are paired results from the committed 3b CSV. Each cell gives the median of the first arm minus the second, followed by the number of worlds higher / lower / tied. Balances and reported job counts are time averages over 200–400. Alive is measured at 400.

| Comparison | Alive | Reported jobs | Total balance |
|---|---:|---:|---:|
| Honest open minus solo | +2 · 17/1/2 | 0 · 7/1/12 | +159 · 15/4/1 |
| Main policy minus solo | +2 · 16/0/4 | −1.23 · 3/14/3 | −1,182 · 6/13/1 |
| Policed minus unpoliced, same defector | 0 · 6/0/14 | −1.82 · 1/15/4 | −1,648 · 3/14/3 |
| Unpoliced defector minus honest open | 0 · 1/6/13 | 0 · 0/0/20 | −7 · 5/11/4 |
| Main policy minus no memory | 0 · 2/0/18 | −0.075 · 7/10/3 | +769 · 16/2/2 |

- **Collaboration.** The planned main-versus-solo contrast also changes the defector and the policing regime. Its output prediction fails. Compare honest open with solo to isolate the routing arrangement in these data. This yields 62 versus 21 alive and a modest paired advantage in savings. The code chooses the strongest link at the origin first and never tries another seller if that owner cannot serve the destination. The measurable benefit includes that market rule. Check a fallback seller as a sensitivity test.
- **Free riding.** For the same seat, final balance differed from honest open by a median +1,738 without policing, −452 with policing. The direct paired effect of policing on that seat was −2,343, lower in 16 worlds, higher in one and tied in three. The honest arm also disables policing. Here its largest cumulative unpaid total was 3.4974, below the bilateral cutoff of 5. With nondecreasing debt this extra switch would have been inactive in those honest runs. Explicitly include honest-policed in future designs. Total savings include the defector. I checked the other three directly in the local rerun. With an unpoliced defector their combined final balance fell in 16 of 20 worlds relative to honest open, with a paired median change of −1,950. With policing it fell in 12 of 20 relative to honest open, with median change −1,625.
- **Concentration and fairness.** The published 58/84 counts arm-world combinations with total final savings above 1. It pools dependent arms and includes 15/15 solo cases. In honest open, 9/17 exceeded a half, falling to 5/13 among worlds with all four alive. In the 17 jointly eligible policing pairs the top share went up eight times, down eight times and tied once. Random order rules out the necessity of a fixed first actor. Neither the mechanism of concentration nor an improvement in fairness has been identified. Separate inequality among survivors from attrition.
- **Service.** The reported measure counts active routable contracts at sampled instants. A fractionally served job counts as one and may appear in many snapshots. In seed 0, honest open and solo both average 24.757 such jobs using all late steps but deliver 15.042 and 14.336 units of flow. In the local rerun, memory versus no memory increases actual volume in 15 worlds and reduces it in 3, with 2 ties and median change +1.322. The sampled count suggests a different pattern. Report delivered volume, paid work, unique contracts and unmet demand separately.
- **Pairing.** In both A3 runs, job fingerprints, arrival counts and season lists matched in all 80 test–price–seed groups per variant. This is a genuine improvement. [Processing order and exploration](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3.py#L38-L43) share a second random stream with [state-dependent draws](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence3.py#L207-L225). In seed 7, policing versus no policing first changes the processing order at 12.5 and orders differ on 3,738/4,000 steps. Paired external histories are valid. Individual trajectories can also differ through the draw sequence. For an identical-randomness intervention, precompute each step's permutation and generate independent priorities keyed to seed, time, actor and candidate edge. Include arrivals, exact timings and seasons in the saved history digest.

Correct [D69's statement](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/DIALOGUE.md#L1519-L1528) that the main policy had the most survivors. Honest open had **62**, the main policy **60**. In [D68](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/DIALOGUE.md#L1476-L1509), the [README](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/README.md#L1-L13) and PR summary, retain the descriptive policy comparisons and remove untested explanations about fair pricing and the sufficiency of positive feedback. The revised memory advantage is conditional, and the original run was a different intervention.

### 2.5 Amendment 2 — what the exploratory study established

[Plan and predictions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/AMENDMENT_2.md#L48-L75) · [Results](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS_AMENDMENT_2.md#L18-L101) · [Report calculations](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence_report.py#L49-L105)

- The growth examples and the [cap demonstration](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/sanity_cap.py) reproduce. The latter shows how the buffer can buy time in a fixed example. At age 120 the tolerated lean interval is 21.55 uncapped versus 5.20 capped. This motivates an experiment in the new world.
- The intended late surplus comparison was unevaluable because all first-rule networks died. Across the whole run the reported averages are 0.30 versus 0.33. Mark that test unevaluable. The storage durability sanity check failed, triggering the planned F0 limitation on the rest of the study.
- Zero of five at exploration 0.05 and two of five at 0.2 or 0.5 describe the sampled settings. They do not locate a critical threshold. The reported return divides gross revenue after recorded dissipation by exploration outlay. It includes baseline activity and ignores incremental maintenance. Use a matched no-exploration branch and net incremental gains. Blind proposals are an opportunity to discover links. No learning or evolution of the proposal rule was tested.
- [A2 uses one stream for jobs](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence.py#L129-L178) and [exploration](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/emergence.py#L294-L314). Once decisions diverge the subsequent jobs can differ. The early five-seed comparisons also use fixed actor priority. Preserve the A2 figures as history and give A3 precedence for the policy contrasts it actually repeats.
- The vortex test pools overlapping 20-unit windows, requires survival at the future endpoint, and allows progressively less room for growth on a finite grid. A richer survivor can have fewer sites left to add. The pooled and within-run correlations settle neither causal direction. The code already makes excess funds an input to exploration. The unresolved issue is whether the **incremental return actually finances the next round**.

**A decisive follow-up.** At a prespecified early time before saturation, clone each viable network. In one branch let it spend a recorded tranche of its earned surplus on extra exploration. In the other, retain the same tranche in reserve. Match demand and decision randomness. Debit all actual costs. At two further intervals count independently useful routes under held-out demand, intact service, and net liquid balance after wear, losses and renewal. Record whether the first gain pays for a second expansion with no injection. Score all enrolled pairs, including deaths. A gain in coverage that does not finance another round would count against cumulative self-financing.

## 3. Original study and Amendment 1

### 3.1 Blocking geometry error in L2

[Design, line 86](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/DESIGN.md#L86) · [Graph generator](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L74-L163) · [Results and controls](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS.md#L50-L65)

The design specifies a Delaunay triangulation. The implementation uses a clipped repulsive update, an inclusive Gabriel test and extra chords. Multiple nodes end up at identical coordinates. The initial candidate list already exceeds the target edge count. The following counts are direct measurements of the five generated graphs.

| Graph seed | Distinct locations / 100 | Edges | Edges with coincident endpoints |
|---|---:|---:|---:|
| 0 | 21 | 1,119 | 821 |
| 1 | 27 | 996 | 745 |
| 2 | 24 | 1,036 | 778 |
| 3 | 22 | 1,080 | 804 |
| 4 | 22 | 1,085 | 808 |

A simple planar graph with 100 vertices has at most 294 edges. All five violate this bound. The electrical solver uses unit lengths even for geometrically coincident endpoints. Spreading equal material over about a thousand edges strongly dilutes the uniform control. This invalidates the advertised planar interpretation of the 8–43-fold advantage.

**Sensitivity check.** I triangulated the same initial uniform points before the problematic relaxation, retained the landmark-selection algorithm and reran the comparison at energy 30, switching interval 1, three seeds per graph. The five ratios of mean held-out conductance to all-edge uniform conductance were **0.21, 1.50, 2.33, 1.81 and 1.67**. This changes geometry and edge generation together. It illustrates sensitivity and does not replace the specified relaxed-point experiment. Store coordinates and edges, test separation, planarity and connectivity, then rerun the registered design with multiple graph and trajectory seeds.

### 3.2 A missed steady state and a false infeasibility result

[Enumeration](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L715-L770) · [Reported six supports](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS.md#L23-L42) · [Planner](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L637-L697)

The search visits all 127 nonempty masks of seven edges. For each mask it starts one fixed-point iteration. Iteration can move away from a valid unstable equilibrium. Testing that no edges disappear is also insufficient to certify convergence of the equations.

Here is a witness on S1 using the code's edge order. Let $x$ be the root near 0.62276823 of

$$(2x-1)^{-1/3}+x^{-1/3}=2(1-x)^{-1/3}.$$

Set $Q=(1-x,x,2x-1,1-x,1-x,1-x,x)$ and $C_e=(5/3)|Q_e|^{4/3}$. At $B=10$ and input 9, the solver gives resistance 2.36338 and upkeep 3.84613. The remaining 2.79048 is discarded at the cap. The maximum flow residual is $1.1\times10^{-16}$. One actual update changes no conductance and returns balance 10. **All seven edges are active, giving two loops.** The enumeration omits this mask. This refutes completeness while remaining compatible with pruning from generic jittered starts. Solve the coupled balance and flow equations on each support, separate equilibrium from stability, and check residuals. The reported feasible material intervals are budget inequalities, not whole families of dynamic fixed points.

The outside planner fits one shape by iteration and tests 400 log-spaced sizes. It returns infeasible at S1 input **6.0001**. Three unit-conductance edges on a shortest path have resistance 3 and upkeep 3, leaving 0.0001. Handle tangencies explicitly. The planner is a numerical benchmark until global optimality over shapes under clipped revenues is justified.

The [literature benchmark](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS.md#L10-L19) also needs convergence checks. At exponent 0.9 the single-pair solution has 12 loops after 120 iterations. Continuing exactly the same algorithm to 500 leaves zero loops and lowers resistance from 29.24 to 26.28. At exponent 0.25 the moving-sink run has zero edges above the plotting threshold but the solver can reach all 63 destinations. Separate topology thresholds from electrical connectivity.

### 3.3 A budget bound is only part of closure

For a fixed unit flow spanning shortest distance $d$ and total conductance $M$, Cauchy–Schwarz gives $R M \ge (\sum_e |Q_e|)^2 \ge d^2$. A stationary self-funded flow thus needs

$$E\ge R+u\delta M\ge d^2/M+u\delta M\ge 2d\sqrt{u\delta}.$$

The final bound is attained as a static cost on a suitably sized shortest path. The rebuilding rule must also sustain that size. At $u=\delta=1$ the S1 balance cap limits each unit-flow path link to $5/6$. The best stationary three-link path then costs $3(6/5+5/6)=6.1$. A run at 6.05, above the proposed universal threshold of 6, collapses at **14.1**. Report default local survival and static feasibility separately. The long delay at 5.99 is real. Establish the branches and stability before assigning the full network a saddle-node bifurcation.

### 3.4 Design fidelity and reach

[Design](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/DESIGN.md#L46-L57) · [Ranges and criteria](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/DESIGN.md#L90-L118) · [Execution](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L832-L859) · [Other arms](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L925-L946) · [Run matrix](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L1066-L1100)

- Arm 1 samples jobs with replacement and jitters conductances. Arm 2 cycles deterministically once per setting without jitter. The planner uses an equal-weight set. Arm 4 even scales the fixed-job comparison to the changing arm's mean material. Give dynamic arms the same schedules and starts. Provide both dynamic and static comparators with clearly defined budgets.
- The full switching and energy grid was reduced to S1 at 9 and L1 at 30 for both extra switching rates. L2 uses only 30, interval 1 and three runs per graph. No code enforces the stated settling criteria. List deviations and distinguish fixed-duration snapshots from convergence. Correct the S1 edge count, the one-edge S1 training jobs, and the L1 training minimum of eight.
- The [fixed-job verdict](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS.md#L111-L128) ignores the planned warning when fixed demand preserves or improves a reach metric. At input 9, fixed S1 has mean held-out conductance 0.5000 versus 0.3068 changing and 0.3333 for shortest-path control B. On S2 the figures are 0.3123, 0.1002 and 0.1096. Connectivity falls even while this mean rises. Flag both effects. [Control B](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L385-L449) uses one arbitrary shortest path. On S1 the three equal-cost choices give held-out means 0.333, 0.667 and 0.333 with the same material. Report the range or average over ties. Resistance medians also condition on connected pairs.
- [Viability](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/simulate.py#L540-L546) is backdated to the beginning of a qualifying two-unit window while its cost includes the full confirmation period. The test compares earnings with hypothetical upkeep on all material, including links being abandoned. Missing adaptation times condition averages on success. Keep survival beside every conditional estimate. Put a supersession notice above the original 33–75% saving and in the PR body. Amendment 1 already recognized the measurement problem.

### 3.5 Amendment 1 resolves part of the ambiguity

[Plan](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/AMENDMENT_1.md#L25-L62) · [Payoff implementation](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/amendment.py#L168-L200) · [Results](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/RESULTS_AMENDMENT_1.md#L16-L58)

The wear-on, free-rebuilding control and the exponent scan are useful. I reproduced all 1,080 training and 298 payoff records. Of 540 paired starts the paid arm survives 435 and the free arm survives all 540 under the implemented endpoint. Survivor-only comparisons describe a selected set. A marginal difference dominated by death and a small conditional difference in shape can coexist.

- Prediction 2 says no differences at multipliers of 1.6 or higher. There were **4/24** differing cells at 1.6, zero at 2.0. Call this partially supported. The paid survivors spent 85.89% and 90.40% of time at the cap respectively. The growth exponent changes pruning. The wheel at exponent 1 is the acknowledged exception.
- The two positive payoff cells really do favor retention in pre-cap net energy. Both use L1, exponent 1 and the same three seeds at different budgets. The retained advantage over the equal-material start is about 9–22 units. **Every one of the three starts in all six trials finishes at 25.** The entire incremental balance is discarded. This demonstrates a short-run efficiency gain. Reinvestment and cumulative benefit remain untested.
- Only 82 of 108 retained starts receive a same-material comparison. The other 26 have too little material to instantiate the control under the code's rule. Show counts of eligible and omitted comparisons for each cell. The changing arm also changes the mix and distances of jobs. A cost of variability itself requires holding demands or their distribution fixed and changing temporal order.

## 4. Literature, reproducibility and disposition

### Literature checks

The [literature note](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/LITERATURE.md#L3-L31) discloses uneven access. Preserve that disclosure. The [brief](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/BRIEF.md#L19-L38) asks whether internal upkeep has been modeled before. Seven selected references can establish a contrast with those examples. They leave the broader question open.

- A close precedent is [Levinson & Yerra, 2006, p. 183, Eq. 9](https://doi.org/10.1287/trsc.1050.0132). Traffic revenue below maintenance reduces link speed and excess revenue finances improvements. Their links spend the full current revenue without carrying savings across periods. A more precise contribution here concerns shared reserves, dissipative routing, failure and access to unseen jobs.
- [Tero et al., 2007](https://doi.org/10.1016/j.jtbi.2006.07.015) distinguish reinforcement regimes. Two tubes can persist with sublinear reinforcement, and the superlinear case can depend on initialization. Qualify generic shortest-path claims. I verified the [Hu & Cai abstract](https://pubmed.ncbi.nlm.nih.gov/24116821/) and the related equations in [Ronellenfitsch & Katifori](https://arxiv.org/abs/1606.00331). I could not verify the exact original Hu & Cai equation from the primary full text. Mark the equation's provenance and distinguish critical points from minima.
- [Corson](https://arxiv.org/abs/0905.4947) cites earlier stationary results and discusses sensitivity to starting conditions. [Katifori, Szöllősi & Magnasco](https://arxiv.org/abs/0906.0006) distinguish stationary load, fluctuations and damage. Separate those findings from a claim that every dynamic fixed point is loopless. The S1 witness illustrates the distinction.
- In [Varela, Maturana & Uribe, 1974, p. 188, §3](https://doi.org/10.1016/0303-2647(74)90031-8), the wording differs from the passage labeled exact in [the PR](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f9b8ab1704d4f6a1f9833d0334b361374310fba8/research/self-maintaining-network/LITERATURE.md#L82-L94). Paraphrase or give the actual source for that wording. [McMullin, 2004](https://www.eeng.dcu.ie/~alife/bmcm-alj-2004/bmcm-alj-2004.pdf) supports the warning about undocumented bond inhibition. The analogous question here is which capabilities survive a total loss of structure.

### What reproduced

I inspected the PR description, changed documentation, source, report scripts, tables and dialogue additions, including the later D69 commit. I ran the programs in disposable copies. GitHub returned no pull-request or push workflow runs for the reviewed head, and no existing review submissions or inline threads. This is a local audit. I made no repository changes.

| Material | Local result |
|---|---|
| Original | 513 value differences excluding elapsed time, all within a combined absolute or relative tolerance of $10^{-6}$. The summary contains 328 nonstandard Infinity tokens. Encode disconnected values explicitly and use strict JSON. |
| Amendments 1 and 2 | Raw parsed values identical apart from elapsed time. Both CSVs byte-identical. The sanity check also reproduces. |
| Frozen 3 and variant 3b | 220 runs each. All endpoint survivor counts and all single-network and durability CSV rows match. In the four-network summaries, 60/100 and 19/100 rows respectively differ in at least one field. |
| D69 | Both programs' checks passed. Independent enumeration agrees on survival, first-move values and clairvoyance. The regenerated CSV matches the supplied copy byte for byte, including its line endings. |

The GitHub connector supplied the blob identifiers but could not transfer the two large, single-line raw files for 3 and 3b. I regenerated both and compared their summaries with the committed CSVs. I cannot attest to the original raw trajectories byte for byte. The archive includes an optional comparison for a full checkout.

The 3b main-arm median late balance changed from **11,744 to 11,940** locally. The policing contrast moved from −1,648 to −1,027. The concentration count rose from 58 to 59 of 84. In a separate controlled check, changing only the OpenBLAS kernel changed seed 1's no-memory seat balance from 822.79 to 654.39 or 1,455.88. The committed table gives 1,574.93. All four agents survived in each case. This demonstrates numerical sensitivity. It does not identify the original author's environment as the sole cause.

The review used Python 3.12.16, NumPy 2.3.5 and single-thread OpenBLAS 0.3.30 for the main runs. Add a locked environment, a short regression suite for the counterexamples, rerun instructions, hashes, a way to regenerate each quoted statistic and a tolerance policy. Retain the historical outputs with an explicit correction record. The supplementary scripts are exploratory checks devised after reading the results.

### Suggested order of changes

1. Correct D69, the PR summary, the F1 decision and the README. Preserve the sequence of frozen plans, observations and corrections.
2. Add failing regression examples for the planar generator, S1 equilibrium, planner, joint jobs, energy shortfalls and linkless survival.
3. Correct the accounting and geometric models. Rerun only the experiments affected, keeping historical and revised results separate.
4. Present the paired policy comparisons with clearly named endpoints. Treat the real-world twin claim as a separate empirical question requiring a target system, measured interventions, validation on withheld data and uncertainty about alternatives.

**Bottom line.** The robot study establishes that different choices can converge to one state, and that changing the decision rule can reverse the preferred first move. The network study gives credible evidence of coexistence under shared routing within the implemented rules. The evidence for a self-financing expansion cycle remains open.
