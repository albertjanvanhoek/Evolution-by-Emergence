# A vortex in three connections

*D93 · 18 December 2026 · A mathematical example in the network of [#188](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/188). No claim of priority or empirical validation.*

**Can a network preserve a choice while every link disappears in turn?** Yes, for three labelled nodes under this rule. The order in which the links return preserves one bit of history. A second example shows how the same activity can recur while the network acquires a different response.

[Illustrated note](EbE-Three-Node-Vortex.pdf) · [Offline viewer](viewer.html) · [Python checks](ebe_vortex.py) · [Lean witnesses](../../formalization/ebe-model/EbEModel/ThreeNodeVortex.lean) · [Return map](../../formalization/ebe-model/EbEModel/ReturnMap.lean) · [Finite networks](../../formalization/ebe-model/EbEModel/FiniteActivity.lean)

The PDF records the exploratory calculation before formalisation. Its page 6 describes the status at that time. The proof guide below records what Lean now checks. Download `viewer.html` and open it locally to step through either direction and the transition. It needs no server or network.

## A direction survives

Start with silent nodes A, B and C and zero weights. Apply threshold input to AB, then no input twice, then threshold input to AC. Call the resulting state step 0. No input follows. In [EbEModel.step](../../formalization/ebe-model/EbEModel.lean#L76-L104) active neighbours supply the drive for the next activity. Each pair active together gains $g$ and all other links lose $f$, down to zero. Both updates read the old state.

With gain 5, fade 1 and threshold 1, the active sets are

$$
AC,\ B,\ A,\ BC,\ A,\ C,\ AB,\ C,\ B,\ AC.
$$

At step 0, AC is active but has weight zero. The old AB connection wakes B while AC rebuilds. B wakes A. A can now wake both B and C just as AB vanishes. At step 3 the same arrangement has different labels. Three such handovers restore the entire state.

Change only the last pulse to BC. The initial weights still equal $(3,0,0)$ in AB, AC, BC order. The new history runs the other way. With labels fixed, no full state in one orbit ever occurs in the other. The direction is recoverable from activity and weights together. A reset that preserves only those initial weights would erase the distinction.

For weights $(a,b,c)$, join consecutive $(a-c,b-c)$ by straight lines. Both paths avoid the origin. The signed crossing totals on the positive horizontal ray are $+1$ and $-1$. The viewer draws the equivalent projection using axes 120 degrees apart. The orientation convention depends on the drawing. The opposite orders are intrinsic once the labels are fixed.

## When repeating activity changes the next response

With gain 9, fade 1 and threshold 5, consider the three visits to A alone one step after BC.

| Step | AB | AC | BC | Active next |
|---:|---:|---:|---:|:---|
| 4 | 3 | 6 | 9 | C |
| 13 | 4 | 7 | 10 | C |
| 22 | 5 | 8 | 11 | BC |

For the two completed turns starting at 3 and 12, each link gains 9 once and loses 1 eight times. The differences return as the mean rises. The path in weight space is a finite polygonal helix.

At 22, **any** one node on its own can activate both others in one update. This counterfactual property fails at 23 and 24 and holds permanently from 25. On the observed path all three stay on from 24. Holding A active at 22 and lowering only AB to 4 delays first joint activation to 27. Restoring all three weights to their values at 13 delays it to 33.

This test of a new response differs from the base model's predicate `Emergent`, which asks whether two parents suffice together while neither suffices alone.

## The exact boundary

For the AB then AC history above and positive integer gain $g$, fade $f$ and common threshold $h$, the four cases exhaust the possibilities. The activity at a BC return depends on the old connection, so the step at which the state is sampled matters.

| Condition | Result | Lean theorem |
|---|---|---|
| $g < h+4f$ | Silent from step 6 at the latest | `silent_regime` |
| $h+4f \le g < h+6f$ and $g \le 8f$ | Least period nine from step 3 | `closed_regime` |
| $h+4f \le g < h+6f$ and $g > 8f$ | First all active at $6+9K$, then forever | `drift_regime` |
| $g \ge h+6f$ | First all active at step 6, then forever | `direct_regime` |

In the drifting case,

$$
K=\left\lceil\frac{h+6f-g}{g-8f}\right\rceil.
$$

The distinction can remain invisible in activity for arbitrarily long. For any positive integer $m$, fix $f=m$ and $h=4m$. Compare gains $8m$ and $8m+1$. The first rotates indefinitely. Their activities first differ at step $18m-4$. One step later all three nodes stay active in the second network.

## Proof guide

All three modules import the original model directly or through the witness file. In particular `Frame` stores three independent weights and activity, and `realise` identifies its update with the full directed state produced by `EbEModel.step`. The finite tables are checked transition by transition, starting from the actual pulses.

| Module | Key results | Scope |
|---|---|---|
| [ThreeNodeVortex](../../formalization/ebe-model/EbEModel/ThreeNodeVortex.lean) | `cycle_rows`, `cycle_period`, `first_return`, `distinct_histories`, `opposite_turns` | Both infinite orbits, least period, disjoint states and the signed crossing calculation for the specified projection |
| Same | `renewal`, `removal_ends_rotation` | Every link reaches zero and rebuilds. Each node goes quiet. Deleting any one node and its links at any time gives a blank state within eight ticks. |
| Same | `drift_return`, `response_times`, `intervention` | Exact times, singleton tests and changes to the first joint activation under the two weight interventions |
| [ReturnMap](../../formalization/ebe-model/EbEModel/ReturnMap.lean) | `full_lap`, `at_return`, the four regimes above, `long_imitation` | All positive integer settings for the specified schedule, including arbitrarily late first disagreement |
| [FiniteActivity](../../formalization/ebe-model/EbEModel/FiniteActivity.lean) | `clipping_exact`, `periodic_activity`, `split_weights` | Any finite covered node set, blank start, bounded natural thresholds, positive gain, natural fade. Periodicity assumes outside input eventually stops. |
| Same | `growing_witness`, `pair_loss` | The base loop has unbounded true weights. A blank-start two-node system with positive thresholds and no further input falls silent if its only link vanishes. |

### Why the general result works

Let $H$ bound all thresholds. Clip weights after every update at $H+g-1$. On first exceeding this level the previous weight was at least $H$ and both endpoints were active. The reverse weight is equal, so the two endpoints can now keep one another active indefinitely. Clipping therefore preserves activity exactly, even during the input history.

Once the input stops, the clipped state evolves deterministically among finitely many possibilities. It must eventually repeat. In the original network the edges between permanently active nodes grow by $g$ per step. Every other edge is eventually periodic. This allows unbounded reinforcement alongside repetitive activity. A forced interruption can still expose how much strength accumulated. The proof does not cover such interventions.

## Reproduce

From the repository root, with the pinned Lean toolchain and Python 3.10 or later, run

```sh
cd formalization/ebe-model
lake build
lake env lean Audit.lean
cd ../..
python3 research/three-node-vortex/ebe_vortex.py
python3 research/three-node-vortex/ebe_vortex.py --trace 9 1 5 --steps 26
python3 research/three-node-vortex/ebe_vortex.py --trace 5 1 1 --steps 9 --reverse
```

[Audit.lean](../../formalization/ebe-model/Audit.lean) prints the axiom dependencies of 63 public results, including the 26 from #188. The Python checks compare a directed matrix with a separate three-weight implementation. They replay 27 deletions, all 4,096 four-step histories at $(5,1,1)$ and 55,296 triples for the specified AB then AC history. At the first setting the history counts are 965 silent, 348 sustained pairs, 2,567 all on, 108 turns each way. These counts describe the enumeration.

## What remains open

The nodes and the update rule persist throughout. Losing each link at a different time does not establish physical self-rebuilding or survival after every trace is erased. Neither the crossing count nor the new response measures the surplus and search expansion in [DynamicVortexTurn](../../formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean). The finite-network result concerns this specific update rule. Learning would need a separate test of whether a retained change helps on a new problem.

The PDF gives the background references and a proposed transfer test. [#189](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/189) studies related questions about renewal and support. Independent review remains open.
