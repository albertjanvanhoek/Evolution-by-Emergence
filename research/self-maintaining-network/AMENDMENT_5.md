# Amendment 5: a vortex test that can answer, with needs that kept things create

**Status:** frozen before any code or run (15 December 2026). D72 in [DIALOGUE.md](../../DIALOGUE.md).

**Who:** the assistant. Not independent (working agreement 7).

## Why

The author asked, after Amendment 4: "Yes update and improve the vortex towards (please reread all the latest PRs to make sure you include the latest insights)".

Amendment 4's vortex test could barely be run, for three reasons:
1. demand came from outside and was spread over the whole world, so a surviving network simply filled the grid and nothing was left to buy;
2. the reach measure was already saturated at clone time;
3. many enrolled networks had no money above the reserve.

## What the latest pull requests add

| Source | Insight used here |
|---|---|
| #177 (needs loop, D71) | Going on needs kept things that create new needs. One kept thing leads on average to `R = v·θ` further kept things, where `v` is new needs per kept thing and `θ` the share of needs met before they fade. **`R` can never exceed `v`.** With nearby search the tipping point is `s(v − 1) > d·w`. |
| #177, its latest commit | The author: learning to learn is "an R of learning capacity". In #177's check, search that improves with what is kept delays the stall if it grows more slowly than the stock, and prevents it only if it keeps pace. It never lifts `R` above `v`. |
| #169, #170, #173 | Kept structure pays only in a narrow window, and a fund that is too small cannot learn ("the resource loop never takes off"). |
| #171 | A reserve is needed to survive the start; reuse timing decides whether keeping pays. |
| #167 | Keeping a bridge pays when reuse × saving exceeds upkeep. So reuse of new links is measured directly. |
| #174 | A deadline can force any number of stages, and upkeep size can reverse a gain. So there is no deadline, and the outcome is judged at fixed times. |
| Amendment 4 | In #177's terms our world had `v = 0`: building created no new demand. |

## The model

Everything not listed is as in `emergence4.py` (the repaired accounting).

- **World:** a 20 × 20 grid (400 sites, 760 links). One network, with its home at the centre (10, 10). No lean seasons.
- **Home market (outside support):** outside jobs arrive at rate 0.5 per time unit. Both ends lie within Manhattan distance 4 of home (41 sites), and the ends are 2 to 8 apart. Life: exponential, mean 50. Pay: π = 3 per step of distance.
- **Needs created by kept things:**
  - when a job is served for the first time (its first step with positive volume), it becomes a kept thing;
  - it creates a Poisson number of new needs, mean `v`;
  - each need starts at the served job's destination and ends at a site drawn uniformly among those 2 to 8 steps from it;
  - each lasts an exponential time with mean `L`, and pays π per step of distance like any job.

  The draws are keyed by seed, start, end, and how many times this network has served that start–end pair before. So in a clone, the same history gives the same needs.
- **Search:** exploration as before (a share η = 0.2 of the balance above the reserve buys thin links on free edges next to the network, chosen by keyed priority).
- **Aimed search** (exploratory arm, after the author's "R of learning capacity"):
  - a share `n/(n + 50)` of new links is aimed, where `n` is the number of contracts served so far;
  - an aimed link goes to the free edge next to the network whose outer site is closest to an end of an open, unserved job.

  The share grows with what is kept, but cannot exceed 1. Its strength is chosen, not derived.

## Experiments

1. **G (growth):** `v` ∈ {0, 0.5, 1, 2, 4} × `L` ∈ {25, 50, 100}, 20 seeds each (300 runs), to time 400.
2. **A (aimed search, exploratory):** `v` ∈ {1, 2}, `L` = 50, 20 seeds, aimed against random (the same seeds as G).
3. **V (vortex), `v` ∈ {0, 2}, `L` = 50, seeds 0 to 39:**
   - **Clone at t_c = 50.**
   - **Enrol** if the network is functioning, its tranche (half the balance above the reserve) is at least 4 (ten seed links), and it has at least 10 free edges next to it.
   - **Branches:** "spend" buys links with the tranche at once; "keep" holds it. Both then follow the same policy.

## Outcomes

- **Functioning** (owns links, served in the last 10 time units), as in Amendment 4.
- **Connected reach:** sites in the network's largest connected piece, at times 100, 200, 300 and 400.
- **Goes on:** connected reach at 400 is at least 200, half the world.
- **Needs:**
  - created, met (positive volume before expiry) and faded;
  - `θ` = met / (met + faded), among needs resolved by 400;
  - `R̂ = v·θ`.
- **Vortex**, at t_c + 20 and t_c + 40 (and t_c + 100, exploratory):
  - connected reach;
  - cumulative net income since t_c;
  - needs met;
  - exploration spending in t_c + 20 to t_c + 40;
  - **reuse:** for every link added at the clone, the number of distinct contracts that sent flow over it by t_c + 40.
- **Self-financing criterion, per pair:** by t_c + 40, the spend branch's extra cumulative net income is at least the amount spent, **and** its exploration spending in t_c + 20 to t_c + 40 is at least the keep branch's. The full tranche is also reported as a bar. Enrolment now requires a real tranche, so the two differ only if the network runs out of free edges.

## Predictions (on paper, from #177's `R = v·θ ≤ v`)

| | Prediction |
|---|---|
| G1 | `v` = 0: no network goes on. Median connected reach at 400, among functioning networks, is at most 82 (twice the home market) in every `L`. |
| G2 | `v` = 0.5 and 1: at most 5% of functioning networks go on, in every `L`, because `R` ≤ `v` ≤ 1. |
| G3 | `v` = 2 and 4: more go on with larger `v` and longer `L`. The share at (4, 100) exceeds the share at (2, 25), and at `v` = 2 the share does not fall as `L` rises. |
| G4 | "`R̂` > 1" agrees with "goes on" in at least 85% of functioning runs. |
| V1 | At `v` = 2, the spend branch has the larger connected reach at t_c + 40 in more than half the enrolled pairs. At `v` = 0, in fewer than half: unused links fade. |
| V2 | The self-financing criterion is met in more than half the enrolled pairs at `v` = 2, and in fewer than half at `v` = 0. |
| A1 | Exploratory. Aimed search makes more networks go on at `v` = 2 than random search, but at `v` = 1 at most 5% go on (search cannot lift `R` above `v`). |

## What would count

- **Against #177's account in this world:**
  - G2 fails (networks with `v` ≤ 1 go on); or
  - G4 agrees in fewer than 85% of runs.
- **For cumulative self-financing in this world:** V2 holds at `v` = 2. **Against it:** fewer than half meet the criterion at `v` = 2.
- **Uninformative:** if fewer than 10 pairs enrol at `v` = 2, the vortex test is reported as too small to judge, not as a verdict.

## Order of work and cost

- Code committed before the run. Regression tests, which must pass first:
  - with `v` = 0, the home market as large as the world, a 12 × 12 grid and Amendment 4's defaults, the new code reproduces an Amendment 4 run field by field;
  - needs are created with the right count and are keyed (identical in two clones with the same history);
  - the energy books close (as in Amendment 4).
- **Smoke test** on seeds 900 and 901 only. Any change it forces is recorded in an addendum here before the main run.
- **Expected cost:** about 400 run-equivalents, an estimated 30 to 60 minutes on two cores. If the smoke test projects more than 90 minutes, the assistant asks the author before running.

## Limits known before running

- `v` is put in by hand. Needs have no content beyond their pay and distance.
- One network, one world size, one wear rate, one cost. The home market is a chosen outside support.
- The aimed search's strength is chosen.
- As in Amendment 4, the dispatch is central and the sender pays losses.
- The same assistant plans, codes, runs and reads (working agreement 7).
