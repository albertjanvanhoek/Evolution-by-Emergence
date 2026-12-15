# Results of Amendment 5: needs that kept things create

*Status: provisional. The same assistant planned, built, ran and read this (working agreement 7). It needs an outside check.*

Plan: [AMENDMENT_5.md](AMENDMENT_5.md), with four addenda written before the main run. Code: `emergence5.py`. Tables: `emergence5_report.py`, which writes `emergence5_summary.csv` and `emergence5_report.txt`. Raw results: `emergence5_results.json`. Pilots: `pilot5.py`, `pilot5b.py`.

Run: `python3 emergence5.py --check`, then `python3 emergence5.py` (about 31 minutes on two cores), then `python3 emergence5_report.py`.

## What was asked

The author asked to "update and improve the vortex" and to "reread all the latest PRs to make sure you include the latest insights". From #177 (D71) came the key idea: going on needs kept things that create new needs, with `R = v·θ ≤ v`.

The redesign:
- puts that loop into the flow-network world;
- keeps outside demand in a small home market;
- lets each newly connected destination (a kept site) create `v` needs.

When asked to approve 2.5 hours, the author replied: "Do we need such long runs? We need to make sure this will actual bring what we hope". A pilot then showed:
- outcomes settle by time 100, and `v` = 4 is at the ceiling;
- **the vortex test, as designed, could not enrol a single network**, because networks owned every reachable edge and money was abundant.

The author chose "Growth now, then rework vortex (Recommended)". This file reports the growth run. The reworked vortex test then ran (Addendum 5); see below.

## In short

- **The books balance** in all 340 runs: no unfunded loss, identity gap 1.3·10⁻¹⁰.
- **Kept things that create needs drive growth, and one need per kept thing is not enough.**
  - With `v` = 0.5 or 1, no network reaches 200 kept sites (0 of 102 functioning runs).
  - With `v` = 1.5, 47 of 51 do; with `v` = 2, all 51.
  - Median kept sites at time 150: 33, 54, 115–120, 245–252 and 311–312 for `v` = 0, 0.5, 1, 1.5 and 2.
- **What stops growth here is overlap, not fading and not money.**
  - Needs are almost always met (θ = 0.97 to 1.00), so need life `L` makes no difference.
  - What shrinks the loop is that more and more needs land on sites already kept: the share of met needs that open a new site falls from 0.89 at `v` = 0.5 to 0.48 at `v` = 2. This is #177's dilution in another form.
- **Aimed search changes almost nothing**, because finding the answer was never the bottleneck. At `v` = 1 it cannot lift the network over the threshold (0 of 17), consistent with #177's `R` ≤ `v`.
- **One frozen prediction failed: G4.** The run-averaged `R̂` was the wrong measure; see below.
- **The start-up lottery remains:** the same 3 of 20 seeds (7, 12 and 17) never served anything, at every setting.
- **The vortex test, reworked so that money is the limit, supports self-financing where kept things create needs.**
  - At `v` = 2, an investment in expansion paid itself back within 40 time units and funded at least as much further exploration in 10 of 17 pairs. At `v` = 0, in 5 of 26.
  - The investment brought growth forward. It did not take the network further (V1 failed).

## Checks

All regression tests passed before the run:
- with no home market and `v` = 0, the code reproduces Amendment 4 exactly, field by field;
- need counts are right and keyed;
- outside jobs stay in the home market;
- clones create identical needs;
- aimed search picks the right edge;
- the books close.

Over 340 runs, the largest values were: unfunded loss 0, identity gap 1.3·10⁻¹⁰, books residual 7.4·10⁻⁹.

**Reproduction.** `emergence5_spotcheck.py` reruns 10 random runs with the current code and compares them field by field: all 10 identical, start-up casualties included. A bug fix made later for the vortex rework, which stops exploration from overspending with costly links, is active only in that costly-link world (Addendum 5).

## Growth (G): 20 seeds per cell, to time 150

| `v` | functioning | go on (≥ 200 kept sites) | median kept sites at 50 / 100 / 150 | range at 150 | θ | share of met needs opening a new site |
|---|---|---|---|---|---|---|
| 0 | 17 of 20 | 0 | 18 / 28 / 33 | 28–39 | – | – |
| 0.5 | 17 of 20 | 0 | 32 / 46 / 54 | 45–65 | 0.97–1.00 | 0.89 |
| 1 | 17 of 20 | 0 | 75–82 / 103–111 / 114–120 | 91–170 | 0.97–1.00 | 0.80 |
| 1.5 | 17 of 20 | 15–16 (0.88–0.94) | 240–246 / 243–252 / 245–252 | 195–282 | 0.99–1.00 | 0.62 |
| 2 | 17 of 20 | 17 (1.00) | 309–310 / 310–311 / 311–312 | 290–340 | 0.99–1.00 | 0.48 |

Ranges over the three need lives (`L` = 25, 50, 100) are given where the values differ. `L` changed almost nothing.

## The frozen predictions (Addendum 4)

| | Prediction | Result |
|---|---|---|
| G1 | `v` = 0: none goes on | held, **by construction** (Addendum 2) |
| G2 | `v` = 0.5 and 1: at most 5% go on, every `L` | **held**: 0% in all six cells |
| G3′ | share at (2, 100) ≥ share at (1.5, 25); at `v` = 1.5 the share does not fall with `L` | held (0.88, 0.94, 0.94). But `L` hardly matters here, so this tests little |
| G4 | "`R̂` > 1" agrees with "goes on" in ≥ 85% of functioning runs | **failed**: 58% (204 runs) |
| A1′ | aimed ≥ random at `v` = 1.5; at `v` = 1 at most 5% go on | held: 16 of 17 against 16 of 17, and 0 of 17 |

**Why G4 failed: my measure was wrong.** `R̂` averaged the loop over the whole run. In a finite world every burst of growth ends when new needs land on places already kept, so the run-averaged `R̂` is below 1 even in runs that went far: the median is 0.92 at `v` = 1.5 and 0.97 at `v` = 2. This is the same reason an epidemic's average reproduction number over its whole course is below 1 even when it started explosively. What matters is `R` at the start.

**An estimate of `R` at the start** (exploratory, written after the run, `emergence5_early_R.py`). This is `v` × (opened / resolved) at the first sample with at least 20 resolved needs:

| `v` | 0.5 | 1 | 1.5 | 2 |
|---|---|---|---|---|
| median early `R` | 0.44 | 0.83 | 1.03 | 1.07 |

"Early `R` > 1" agrees with "goes on" in 84% of 195 runs. In 30 runs, early `R` ≤ 1 but the network still went on. The estimate is coarse: by the time 20 needs are resolved, the burst is already well under way (160–185 kept sites at `v` = 1.5 to 2). So this suggests a threshold near `R` = 1 at the start, but does not establish it.

## Aimed search (A), `L` = 50

| `v` | go on, aimed | go on, random | median kept sites, aimed / random | paired: aimed higher / lower / tied |
|---|---|---|---|---|
| 1 | 0 of 17 | 0 of 17 | 120 / 115 | 3 / 3 / 11 |
| 1.5 | 16 of 17 | 16 of 17 | 252 / 252 | 6 / 0 / 11 |

Aimed search helps a little at most. Needs are met anyway (θ ≈ 1), so improving the search cannot help much. And at `v` = 1 it cannot lift `R` above `v`.

## What this says about the vortex

In this world, the loop that keeps growth going is **needs creating needs**. It runs only if each kept thing creates clearly more than one need (here between 1 and 1.5). It stops when new needs mostly land where the network already is.

Money was never the limit in these runs. Networks at `v` = 2 held tens of thousands in savings, which is why the planned vortex test could not be run. Whether investing money pays for itself is a separate question, answered below in a world where money is the limit.

## The vortex run (Addendum 5)

After the growth run, the author approved the reworked vortex test ("Yes please").

**Set-up:**
- the home market's links are already built, and new links cost 30 times more (κ = 30), so money limits expansion;
- one network, `v` ∈ {0, 2}, `L` = 50, seeds 0 to 39;
- clone at time 30. "Spend" invests half the money above the reserve in new links at once; "keep" holds it;
- enrolled if functioning, with a tranche of at least 10 links and at least 10 free edges.

Code: `emergence5.py --vortex`. Table: `emergence5_vortex_report.py` → `emergence5_vortex_report.txt`. Raw: `emergence5_vortex_results.json`. The run took 5 minutes.

| | `v` = 0 | `v` = 2 |
|---|---|---|
| functioning at clone time | 40 of 40 | 40 of 40 |
| enrolled | 26 (14 had too small a tranche) | 17 (18 had too few free edges, 5 too small a tranche) |
| kept sites at clone time, enrolled (median) | 14 | 71 |
| links bought (median, range) | 15 (10–34) | 82 (18–169) |
| **paid back by t_c + 40** (extra net income ≥ amount spent) | **5 of 26** | **14 of 17** |
| extra net income / amount spent (median, range) | 0.08 (−3.97 to 4.27) | 4.62 (−7.20 to 31.63) |
| second-window exploration, spend ≥ keep | 14 of 26 | 13 of 17 |
| **self-financing criterion** (both) | **5 of 26 (19%)** | **10 of 17 (59%)** |
| more kept sites at t_c + 40 (spend / equal / keep) | 5 / 18 / 3 | 7 / 8 / 2 |
| bought links used by at least one contract by t_c + 40 (median share) | 0.56 | 1.00 |
| contracts per bought link by t_c + 40 (median) | 12.5 | 618 |

**The frozen predictions:**
- **V2 held.** The self-financing criterion was met in more than half the pairs at `v` = 2 (10 of 17) and in fewer than half at `v` = 0 (5 of 26). By the plan's rule, this **counts for cumulative self-financing in this world**: where kept things create needs, money invested in expansion pays itself back within 40 time units and finances at least as much further exploration, in most pairs.
- **V1 failed.** At t_c + 40 the spend branch had more kept sites in only 7 of 17 pairs at `v` = 2 (8 tied). By then both branches had reached about 309 kept sites. The investment got the network there **earlier**, not further. Before the run I had written that in this world money limits speed, not reach (Addendum 5).

**What the investment buys.**
- At `v` = 2 every bought link was used, each by a median of 618 contracts within 40 time units. This is #167's condition for a kept bridge (reuse × saving > upkeep) met many times over.
- At `v` = 0 about half the bought links were used, and the median investment returned 8% of its cost.

**Where this result is limited:**
- **Selection.** At `v` = 2, the networks that could not enrol had mostly expanded already (median 302 kept sites at clone time, against 71 for the enrolled). The result applies to networks still early in their growth.
- **Spread.** At `v` = 2 one pair lost 7.2 times its investment, and 2 more did not earn it back. The gains range from 0.2 to 31.6 times.
- **The world was chosen to make the question askable:** an established home market, κ = 30, clone at 30 (two pilots, enrolment only, Addendum 5). Another κ or clone time could change the numbers.
- **Not a test of reach.** Here investment speeds growth up; it does not open what would otherwise stay closed. Whether it could, needs a world where needs alone cannot carry the network everywhere.

**Reproduction:** `emergence5_vortex_spotcheck.py` reruns 6 random pairs (4 enrolled, 2 not); all 6 are identical, field by field.

## Limits

- `v` is put in by hand. A need has no content beyond its pay and distance.
- One world size, one wear rate, one cost. The home market is a chosen outside support.
- The "goes on" threshold (200 kept sites, half the world) is a chosen cut. The table gives the full distributions.
- The early-`R` analysis was written after seeing the results.
- The same assistant planned, built, ran and read this (working agreement 7).
