# Results of Amendment 4: repaired accounting, reruns, and a direct test of the vortex

*Status: provisional. The same assistant built, ran and read these results (working agreement 7). They need an outside check. The first-run repair (Part 4) is reported separately in [RESULTS_FIRSTRUN_V2.md](RESULTS_FIRSTRUN_V2.md).*

Plan: [AMENDMENT_4.md](AMENDMENT_4.md), frozen before code and runs. Code: `emergence4.py`. Tables: `emergence4_report.py`, which writes `emergence4_summary.csv` and `emergence4_report.txt`. Raw results: `emergence4_results.json`.

Run: `python3 emergence4.py --check`, then `python3 emergence4.py` (about 15 minutes on two cores), then `python3 emergence4_report.py`.

## In short

- **The repaired books balance.**
  - No loss went unfunded in any of the 420 runs.
  - The per-step identity held to 2·10⁻¹¹.
  - Within every test and seed, the world history was identical across arms.
  - The reviewer's energy leak (163.57 lost in one Amendment 3 run) is gone.
- **Collaboration still helps.** Four honest open networks against four solo networks, in 20 paired worlds:
  - more networks functioning in 16 worlds, fewer in 0 (median +2 of 4);
  - more savings in 17, less in 2.
  - Delivered volume is only slightly higher: 11 higher, 6 lower.
- **Policing still turns free riding from a gain into a loss.**
  - Without policing, the free rider ends with more than the same seat in an honest world in 17 of 20 worlds (median +487), and the other three networks lose (median −507).
  - With policing, it ends with less in 13 of 20 (median −2,791), and the others gain (median +310).
  - When nobody defects, policing changes nothing: 20 of 20 worlds identical.
- **Memory does little.**
  - In one network, it keeps more structure through the lean seasons in every seed where they could be measured (9 of 9 seeds, median +0.08 to +0.10 of the pre-season level).
  - It changes survival in no world.
  - In the durability test, no network is still functioning at the end, with or without memory.
- **A single network is still a lottery,** as in Amendment 3b: 4 of 20 functioning at pay 3, 5 of 20 at pay 4. The other 16 never earned anything (see below).
- **The vortex test could barely be run in this world.**
  - At pay 4, every network that was still functioning at time 30 already owned the whole grid, so there was nothing to buy.
  - At pay 3, 3 of 8 had no money above the reserve.
  - In the **5 pairs where money was actually spent**, the investment paid for itself by t_c + 40 in 3. The full self-financing criterion held in 1.
  - By the frozen rule the test *counts against* cumulative self-financing (4 of 16). But 3 of those 4 passes are pairs with no tranche at all, and most failures are pairs where nothing could be invested. The honest reading is that this world is too small to answer the question.

## Checks

All regression tests passed before the run:
- one job;
- three jobs on one path;
- opposite flows;
- an insolvent carrier;
- excluded routes;
- the energy residual in all six four-network arms;
- shared world histories.

Over all 420 runs, the largest values were:
- unfunded loss 0;
- identity gap 1.8·10⁻¹¹;
- books residual 1.8·10⁻⁹.

**Reproduction** (`emergence4_spotcheck.py`). A random sample of 12 runs and 4 vortex pairs was rerun in a separate process. Every field came out identical to the main run.

My first attempt at this check loaded numpy before the module, so the linear algebra ran multi-threaded. Then 9 of the 16 differed, by at most 1.1·10⁻⁵ relative. No outcome changed: functioning, survival and the vortex criterion were all the same. The results reproduce exactly when run as the scripts run them. They are stable to rounding, within the plan's tolerance (counts exact, medians within 1%).

**Two slips of mine, recorded:**
1. An edit to the time labels, made after the code was frozen but before any study results existed, accidentally commented out the balance in the time series. I noticed it while writing the report script, stopped the run, restored the field (commit "restore the balance in the time series"), and reran everything from the start.
2. The plan says "the exact final state is recorded". The code records each network's final balance and total conductance, but not every link's conductance. The runs can be reproduced exactly, but the per-link state is not stored.

## Part 2: R3 reruns

### One network, memory against none (20 seeds)

| pay | functioning, memory | functioning, none | lean seasons: lowest level as share of level before (median) |
|---|---|---|---|
| 3 | 4 of 20 | 4 of 20 | 0.54 against 0.43 |
| 4 | 5 of 20 | 5 of 20 | 0.66 against 0.58 |

- Survival is the same in all 40 pairs.
- In every seed with a measurable season (4 at pay 3, 5 at pay 4), memory kept more structure in the lean season.
- Where both survive, memory delivers slightly more volume (higher in 4 and 5 seeds, never lower) and ends with slightly less savings.

### Durability (grow to 200, stop exploring, forced lean season 210–240)

- **No network is functioning at the end, in either arm.**
- Four seeds had grown a network by time 200 (conductance 55–74). In the lean season it fell to 6–17 by time 240.
- Memory kept more at 240 in 4 of the 5 seeds with any structure, and less in 1.

So memory slows the loss, but does not prevent it. Once exploration stops, nothing rebuilds reach after the season.

### Four networks, six arms (20 seeds, pay 3)

| arm | functioning (of 80) | volume, 200–400 (median) | savings, 200–400 (median) | unpaid debt (median) |
|---|---|---|---|---|
| main (memory, policing, free rider) | 46 | 20.35 | 15,554 | 10 |
| no memory | 48 | 18.61 | 15,116 | 11 |
| no policing | 49 | 21.10 | 17,066 | 3,144 |
| honest open | **53** | 21.02 | 17,044 | 0 |
| honest policed | **53** | 21.02 | 17,044 | 0 |
| solo | **17** | 19.55 | 15,274 | 0 |

**Primary contrasts** (median difference; in how many of 20 worlds higher / lower / tied):
1. **Honest open against solo:**
   - functioning +2 (16 / 0 / 4);
   - volume +0.03 (11 / 6 / 3);
   - savings +238 (17 / 2 / 1).
2. **Memory against none (main against no memory):**
   - functioning 0 (2 / 4 / 14);
   - volume +0.53 (15 / 2 / 3);
   - savings −72 (8 / 11 / 1).
3. **The free rider** (its seat's savings at 400 against the same seat in honest open):
   - with policing: −2,791 (5 / 13 / 2);
   - without: +487 (17 / 1 / 2).

   The other three networks' combined savings:
   - with policing: +310 (12 / 6 / 2);
   - without: −507 (1 / 17 / 2).
4. **Honest policed against honest open:** identical in all 20 worlds.

**Concentration:** the richest network holds more than half the savings in 61 of 99 runs with savings left. Amendment 3b: 58 of 84.

**Against Amendment 3b:** the direction of every R3 contrast is the same as before the repair. The free rider's gain without policing is smaller (+487 against +1,738) now that carriers bill the upkeep actually spent. The loss under policing is larger.

## Part 2: R2 reruns (one network, 20 seeds)

| check | functioning (of 20) | peak sites reached (median) |
|---|---|---|
| efficient rule / first run's rule | 4 / 1 | 38 / 37.5 |
| exploration η = 0 / 0.05 / 0.2 / 0.5 | 0 / 4 / 4 / 3 | 5 / 23 / 38 / 43.5 |
| pay 2.2 / 3 / 4 | 2 / 4 / 5 | 37 / 38 / 38 |

- The efficient rule keeps more networks functioning: 3 more, 0 fewer.
- **Without exploration no network functions, and none grows beyond its starting links.**
- Every exploration level reaches more sites than none, in 20 of 20 seeds.

### Why most single networks fail (diagnosis made after the run)

The 16 networks that failed at pay 3 **never earned anything**: their revenue is exactly 0. Each followed the same course:
1. It spent its start-up money (about 18 of 20) on exploration links and touched 34–42 of 144 sites.
2. It served no job, because a job is served only if the network has a live link at the job's start and a path to its end.
3. Its unused links faded, and it was gone by time 19–33.

One network served briefly and died at 94. The four survivors served early and then grew to cover the whole grid.

This is the same lottery as in Amendments 2 and 3b. The repair did not cause it. It comes from how small the start-up money is compared with the chance of landing on a job.

## Part 3: the vortex test

| | pay 3 | pay 4 |
|---|---|---|
| enrolled (functioning at t_c = 30) | 8 of 40 | 8 of 40 |
| money actually spent on links | 5 pairs (3 had no money above the reserve) | 1 pair, 0.8 (7 owned the whole grid) |

**Why pay 4 is empty:** at t_c = 30, 7 of the 8 enrolled networks owned all 264 links of the grid; the eighth had 2 free edges left. A network that already owns everything cannot buy anything more.

**The 5 pairs at pay 3 where money was spent:**

| seed | spent | extra net income by t_c + 40 | paid back | second-round exploration (spend / keep) | criterion |
|---|---|---|---|---|---|
| 1 | 12.4 | +44.2 | yes | 47.2 / 45.6 | **yes** |
| 9 | 15.6 | +286.1 | yes | 76.8 / 77.6 | no |
| 10 | 16.0 | −130.8 | no | 31.2 / 29.6 | no |
| 19 | 11.6 | +31.4 | yes | 48.0 / 50.8 | no |
| 21 | 22.4 | +6.1 | no | 43.2 / 46.0 | no |

All 10 branches were still functioning at t_c + 40.

**The frozen predictions and criterion**, over all 16 enrolled pairs:
- **(a) The spend branch reaches more held-out pairs at t_c + 20 in most pairs: wrong.** More in 0, equal in 16.
  - The held-out reach was already 0.93 to 1.0 at t_c in both branches, so the measure could not rise.
  - Held-out conductance was higher in the spend branch at t_c + 20 (median 0.062 against 0.056 at pay 3).
- **(b) The investment is paid back by t_c + 40 in fewer than half the pairs: true by the frozen bar** (the full tranche): 6 of 16.
  - Those 6 are the 3 real paybacks and 3 pairs with a tranche of 0, which pass trivially.
  - Against the amount actually spent it is 13 of 16. But 10 of those 13 are pairs where nothing was spent, so the bar is passed trivially.
- **Self-financing criterion, frozen bar (the tranche):** met in 4 of 16: seed 1 at pay 3, plus 3 pairs with a tranche of 0. By the plan's rule this **counts against** cumulative self-financing.
  - The code's own `criterion` field uses the amount spent and gives 11 of 16. I report the frozen bar as primary.
  - Both numbers are dominated by pairs with no investment.

**What this does and does not show.** In the only 5 pairs where the question could be asked:
- the investment paid for itself within 40 time units in 3;
- in 1 it also financed at least as much further exploration.

That is too few pairs, and too mixed, to support or reject a self-financing loop. The design needs:
- a world larger than the networks can fill by t_c;
- enrolment of networks with money above the reserve;
- a reach measure that is not already saturated.

I propose this as a follow-up (open question in D70). It is not run here.

## Limits

- All the limits listed in the plan remain:
  - a central dispatch;
  - one choice of who pays losses;
  - one world size, wear rate, cost and memory length.
- Results are from 20 worlds per arm, and from 5 informative vortex pairs.
- This is a constructed world. Effects are exact only within it, and nothing here measures reality (D69).
