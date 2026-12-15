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

The author chose "Growth now, then rework vortex (Recommended)". This file reports the growth run. The vortex rework is under way (Addendum 5).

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

## Checks

All regression tests passed before the run:
- with no home market and `v` = 0, the code reproduces Amendment 4 exactly, field by field;
- need counts are right and keyed;
- outside jobs stay in the home market;
- clones create identical needs;
- aimed search picks the right edge;
- the books close.

Over 340 runs, the largest values were: unfunded loss 0, identity gap 1.3·10⁻¹⁰, books residual 7.4·10⁻⁹.

**Reproduction.** The results were made at commit `550fc20`. A later bug fix for the vortex rework stops exploration from buying beyond the money above the reserve. `emergence5_spotcheck.py` reruns 10 random runs with the current code:
- the 7 networks that ever served are identical field by field;
- the 3 start-up casualties end with slightly different leftovers (one link fewer bought);
- no outcome changes.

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

Money was never the limit in these runs. Networks at `v` = 2 held tens of thousands in savings, which is why the planned vortex test could not be run. Whether investing money pays for itself is a separate question. It needs a world where money is the limit; that is Addendum 5.

## Limits

- `v` is put in by hand. A need has no content beyond its pay and distance.
- One world size, one wear rate, one cost. The home market is a chosen outside support.
- The "goes on" threshold (200 kept sites, half the world) is a chosen cut. The table gives the full distributions.
- The early-`R` analysis was written after seeing the results.
- The same assistant planned, built, ran and read this (working agreement 7).
