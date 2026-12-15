# Amendment 5: a vortex test that can answer, with needs that kept things create

**Status:** frozen before any code or run (15 December 2026). D73 in [DIALOGUE.md](../../DIALOGUE.md) (first numbered D72; renumbered to clear a clash with #178, a cross-reference change only).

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

## Addendum 1 (15 December 2026, before the main run; forced by the regression test)

**What happened.** The last regression test, one growing run at `v` = 2 on the 20 × 20 grid, did not finish in 20 minutes. A watchdog showed why. Under the frozen rule every newly served job created `v` new needs. A need whose ends lie inside the area the network already covers is served in the very next step, at no search cost. So with `v` > 1 the open jobs doubled every step: 2,359 to 3,876 in one step at time 34.6. The dispatch then stalled.

**Why the frozen rule was wrong for this test.** #177's loop assumes that meeting a need takes search. Under the frozen rule, needs inside the covered area were met for free, so kept things could multiply without the network reaching anything new.

**Change.** A kept thing is now a **newly connected destination**: the first served job ending at a site where this network has never delivered before. That site creates a Poisson number of needs, mean `v`, once. The draws are keyed by seed and site. Everything else in a need is as frozen: it starts at that site, ends 2 to 8 steps away, has mean life `L`, and pays π per step.

**Consequences:**
- The number of kept things is bounded by the world (400 sites), so runs stay finite.
- #177's bound still holds: each kept thing creates `v` needs on average, and each need can create at most one kept thing, so `R` ≤ `v`.
- `R̂` is redefined accordingly: `R̂ = v × (needs that opened a new site) / (needs resolved by 400)`. `θ` (needs met / resolved) is still reported.

The predictions, outcomes, seeds and criteria are unchanged.

## Addendum 2 (15 December 2026, before the main run; forced by the timing test)

**What happened.** After Addendum 1, three timing runs (seed 4) went to time 400:
- `v` = 4, `L` = 100;
- `v` = 2, `L` = 50, aimed search;
- `v` = 0, `L` = 50.

All three had a connected reach of 400, the whole world, by time 100, **including `v` = 0**. The surplus from the home market keeps buying thin exploration links. They fade below the threshold in about 10 time units, but are replaced as fast. So connected reach measured exploration spending, not structure the network keeps.

**What I saw.** These runs also showed the kept sites (destinations delivered to): 41 at `v` = 0, 327 at `v` = 2 and 388 at `v` = 4. I record this because it reveals the direction of G3 for one seed before the main run.

**Change.** The primary measure of reach is now **kept sites**: the sites this network has delivered to at least once (Addendum 1's kept things).
- "Goes on" means at least 200 kept sites, half the world, by time 400.
- V1 compares kept sites at t_c + 40.
- Connected reach is still reported, as a secondary measure, with this caveat.

**Consequence for G1.** Outside jobs end only in the home market (41 sites). So at `v` = 0 the kept sites cannot exceed 41, and G1 now holds **by construction**. It is reported, but it is no longer a test.

The other predictions, seeds and criteria are unchanged.

**Cost.** The timing runs took 17 s (`v` = 0), 37 s (`v` = 2) and 184 s (`v` = 4, `L` = 100). The full design projects to about 2.5 hours on two cores, above the 90-minute limit, so the author is asked before the main run.

## Addendum 3 (15 December 2026, before the main run): a pilot for informativeness

**Why.** Asked to approve 2.5 hours, the author replied: "Do we need such long runs? We need to make sure this will actual bring what we hope". The assistant answered that it can make sure the test is *able* to answer, not that it answers yes. It ran a pilot on seeds 900 to 911, which the main run never uses (`pilot5.py`, `pilot5_results.json`, 275 seconds).

**Growth** (`L` = 50, seeds 900 to 904, to time 200). Kept sites at 200 among the 3 seeds that survived the start:

| `v` | 0.5 | 1 | 1.5 | 2 | 4 |
|---|---|---|---|---|---|
| kept sites | 48–75 | 114–137 | 225–266 | 309–333 | 389–395 |

- Kept sites settle by time 50 to 100 in every case.
- `v` = 4 is at the ceiling and is the most expensive (89–106 s per run).
- Seeds 900 and 902 died before serving anything, at every `v`: the start-up lottery.

**Vortex** (`v` ∈ {0, 2}, seeds 900 to 905). **No pair enrolled.** At t_c = 50 every functioning network had at most 8 free edges next to it (0 or 1 at `v` = 2). The balances at `v` = 2 were 76,000 to 101,000. Exploration had already bought every reachable edge, and money was abundant. So, as designed, the vortex test cannot be run in this world either.

**What this shows before any main run:**
- Here growth is limited by needs, not money.
- A self-financing loop can only be tested where money is the bottleneck.

**Decision:** pending the author.

## Addendum 4 (15 December 2026, before the main run): the trimmed growth run

**The author's decision:** "Growth now, then rework vortex (Recommended)". The options were written by the assistant, which also marked its recommendation.

**Design** (replaces experiments G, A and V above for this run):
- **G:** `v` ∈ {0, 0.5, 1, 1.5, 2} × `L` ∈ {25, 50, 100}, 20 seeds (0 to 19), to time **150**. `v` = 4 is dropped (at the ceiling in the pilot), and `v` = 1.5 is added.
- **A:** aimed search at `v` ∈ {1, 1.5}, `L` = 50, the same 20 seeds, to time 150 (`v` = 2 is dropped there, because random search already went far beyond 200 in the pilot).
- **"Goes on":** at least 200 kept sites by time 150. Kept sites are reported at 50, 100 and 150.
- **V (vortex):** not run now. It will be reworked so that money is the limit, piloted, and brought to the author before its main run.

**Predictions for this run:**

| | Prediction | Status |
|---|---|---|
| G1 | `v` = 0: none goes on | true by construction (Addendum 2) |
| G2 | `v` = 0.5 and 1: at most 5% of functioning networks go on, in every `L` | unchanged |
| G3′ | The share at (2, 100) is at least the share at (1.5, 25), and at `v` = 1.5 the share does not fall as `L` rises | replaces G3. Set **after** the pilot, which showed `v` = 1.5 at `L` = 50 only (225–266 kept sites at time 200) |
| G4 | "`R̂` > 1" agrees with "goes on" in at least 85% of functioning runs | unchanged |
| A1′ | Aimed search makes at least as many networks go on as random search at `v` = 1.5, and at `v` = 1 at most 5% go on (search cannot lift `R` above `v`) | replaces A1. Set after the pilot |

**Cost:** about 340 runs, an estimated 20 to 30 minutes on two cores.

## Addendum 5 (15 December 2026, before the vortex run): a vortex test where money is the limit

**Growth run done** (Addendum 4; results in [RESULTS_AMENDMENT_5.md](RESULTS_AMENDMENT_5.md)). It showed that money was never the limit. Networks at `v` = 2 held tens of thousands in savings.

**Two pilots, on seeds 910 to 915, enrolment only.** The spend and keep branches were **not** run, so the pilots could not show the answer.
1. **New links cost κ = 10, 30 or 100 times more** (`pilot5b.py`, `pilot5b_results.json`). Every network died at every κ: with costly links a newborn network cannot reach a single job. The pilot also exposed a bug of mine. Exploration rounds its number of links up at random, and with costly links that overspent the balance, down to −15.
2. **The same, with the home market's links already built** (`pilot5b.py --established`, `pilot5c_results.json`). Every network functioned. Networks that could enrol (tranche ≥ 10 links, ≥ 10 free edges, functioning), out of 6:

| κ | `v` = 2, clone at 30 | `v` = 0, clone at 30 | `v` = 2, clone at 50 | `v` = 0, clone at 50 |
|---|---|---|---|---|
| 10 | 2 | 5 | 0 | 5 |
| 30 | **5** | **2** | 1 | 4 |
| 100 | 2 | 0 | 4 | 0 |

At κ = 10 money still overflows (most own the whole grid). At κ = 100 the `v` = 0 networks are too poor. **κ = 30 with the clone at 30** is where both arms can enrol and money limits how fast a network can expand.

**Changes to the code** (defaults reproduce the earlier runs):
- `kappa`: the price factor of building a new link, for exploration and for the vortex spend;
- `start_market`: the home market's links start built (an established network);
- `cap_spend`: exploration never buys beyond the money above the reserve (the bug fix). It is on only when κ ≠ 1.
  - I first applied the cap everywhere. A reproduction check then showed that the 3 sampled start-up casualties changed slightly (one link fewer bought), and the regression test against Amendment 4 failed when the vortex run started. That failure stopped the run before any pair was run.
  - At κ = 1 the overshoot cannot take the balance below zero (the reserve is at least 1, and a link costs 0.4), so the cap is needed only in the costly-link world.
  - With the cap limited to κ ≠ 1, the earlier runs reproduce exactly (`emergence5_spotcheck.py`).

**The vortex run:**
- κ = 30, home market built, `L` = 50, `v` ∈ {0, 2}, seeds 0 to 39, clone at t_c = 30;
- enrol if functioning, tranche ≥ 10 links (≥ 120), and ≥ 10 free edges;
- "spend" buys links with the whole tranche at once; "keep" holds it;
- measured at t_c + 20 and t_c + 40 (the exploratory t_c + 100 is dropped to save time).

**Predictions** (V1 and V2 as frozen above, with kept sites as the reach measure, per Addendum 2):
- **V1:** at `v` = 2 the spend branch has more kept sites at t_c + 40 in more than half the enrolled pairs; at `v` = 0, in fewer than half.
- **V2:** the self-financing criterion (extra net income by t_c + 40 ≥ the amount spent, **and** second-window exploration ≥ the keep branch's) is met in more than half the pairs at `v` = 2, and in fewer than half at `v` = 0.
- **Too small:** if fewer than 10 pairs enrol at `v` = 2, no verdict.

**Cost:** an estimated 40 to 50 minutes on two cores. To be approved by the author before the run.

## Limits known before running

- `v` is put in by hand. Needs have no content beyond their pay and distance.
- One network, one world size, one wear rate, one cost. The home market is a chosen outside support.
- The aimed search's strength is chosen.
- As in Amendment 4, the dispatch is central and the sender pays losses.
- The same assistant plans, codes, runs and reads (working agreement 7).
