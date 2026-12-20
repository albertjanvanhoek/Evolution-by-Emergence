# One model of Evolution by Emergence

*D89 · 16 December 2026 · version 1: a network that changes with use · core Lean, no Mathlib · not yet reviewed*

## Why

The core ([CORE.md](../../CORE.md), [EbECore.lean](../ebe-core/EbECore.lean)) lists about eighty results, proved in many separate settings: different types, different notions of cost, different files. Each result is checked, but no single object holds them all. Since D62, fifteen pull requests have stayed open, and none touches a Lean file. Most built a new quantity in a simulation or on data (R per package, a feedback ratio, a coupled R, reach, collective capability) without naming which formal object it estimates. The author: "We circle around the same things on this repository." and "Work toward one model - one formalization for EbE".

A first draft started from CORE.md's ledger (uptake, upkeep, slack). The author corrected it: "the model is a network model with evolution and hysteresis - there is no ledger" and "there is no ledger in reality outside us", and confirmed the rebuild as "a complex system which includes "emergence"". This version follows that. Nothing in it is a budget. Where something like a ledger appears, it is derived from what the connections do.

## The model

[EbEModel.lean](EbEModel.lean) has one network:

| Part | Meaning |
|---|---|
| nodes | anything that can be active: neurons, people, packages, capacities |
| connections | a whole-number strength from one node to another; strength 0 means absent |
| threshold | a node becomes active at the next step when what reaches it reaches its threshold |
| what reaches a node | input from outside, plus the strength of connections from active nodes |
| change with use | a connection between two nodes active together strengthens by `gain`; any other connection fades by `fade`, down to zero |

A history (`run`) applies this step after step, with outside input that may change over time.

## What follows

All results are close to their definitions. They fix how the parts fit together; what they mean for a real system depends on how its parts are mapped onto nodes and connections.

| Theme | Result | In words |
|---|---|---|
| Variation | `together_forms_connection` | two nodes active together form a connection, even where there was none |
| Selection | `unused_fades`, `unused_for_long_vanishes`, `run_unused_fades` | a connection whose ends are not active together fades, and is gone after a known number of steps |
| The ledger, derived | `periodic_use_keeps_strength`, `rare_use_fades` | a connection used once and then left for `k` steps keeps its strength exactly when one use adds at least what fades in the `k` steps; used more rarely, it fades away |
| Efficiency | `drive_mono`, `stronger_activates_at_least_as_much`, `stronger_needs_less_input` | stronger connections and more active nodes never lower what reaches a node, so they activate at least as much, and the outside input needed to activate a node never rises |
| Hysteresis | `quiet_network_needs_input`, `held_node_stays_active` | from a quiet network a node becomes active only if outside input alone reaches its threshold; a node held by strong enough connections from active nodes stays active with no input at all |
| Emergence | `Emergent` | a node that two others activate together and neither activates alone |

Three computed examples show that every premise can hold:

- **A loop that remembers** (`loop_*`). Two nodes driven from outside for three steps form connections of strength 4 each way. Three steps after the input stops, both are still active. The same two nodes without that history are quiet under the same present input. The state depends on history.
- **Emergence, then less needed** (`fan_*`). Node `z` is emergent from `x` and `y`: each sends 3, together 6, against a threshold of 5. Used together, the connection from `x` grows to 5. Then `x` alone activates `z`. The outside input needed to activate `z` from `x` falls from 2 to 0, and a route that did not exist opens.
- **What is not used fades** (`fading_gone`). A connection of strength 3 that is never used is gone after three steps.

## Three-node rotation and the limit on continued change (D93)

[Illustrated example, proof guide and checks](../../research/three-node-vortex/README.md). Two short pulses from a blank start can select one of two nine-step cycles. Every link vanishes at some phase and is recreated. In a second setting the activity repeats while the links strengthen, until the active nodes can do something different.

- [ThreeNodeVortex.lean](EbEModel/ThreeNodeVortex.lean) checks both directions, deletion at every phase, the counterfactual singleton test and two interventions.
- [ReturnMap.lean](EbEModel/ReturnMap.lean) derives all four regimes for the stated pulse history and proves that the first visible disagreement can be delayed arbitrarily.
- [FiniteActivity.lean](EbEModel/FiniteActivity.lean) proves eventual periodicity of activity under the finite blank-start assumptions once input stops. It classifies the true weights even when some grow without bound.

- [SplitTrigger.lean](EbEModel/SplitTrigger.lean) (D94) shows that a link above the cap joins two nodes that stay active from then on, so a splitting rule acts only on locked pairs. See [the exploration](../../research/link-splitting/README.md).

The 26 results above and 39 additional public theorems are included in [Audit.lean](Audit.lean). The model rule and the separate core audit are unchanged.

## When can activity escape repetition? (D95)

[Result, figure and controls](../../research/returning-strength/README.md). With a finite readout and separate weight updates, activity has no eventual period exactly when some single link becomes arbitrarily strong and also returns below the readout cutoff arbitrarily late. This is a separate extension. The original `step` and the proof in D93 are unchanged.

- [ReturningStrength.lean](EbEModel/ReturningStrength.lean) proves both directions and the finite-storage control.
- [Handover.lean](EbEModel/Handover.lean) changes only the activation test. Each link vanishes repeatedly and is rebuilt. The rotating roles have increasing durations.
- [EventOrder.lean](EbEModel/EventOrder.lean) checks that the joint order of two such independent histories need never repeat even when idle ticks are erased.

After `lake build`, run `lake env lean HandoverAudit.lean` for the additional audit.
## Two clocks: a dead triangle restarted by its partner (D99)

[Study, counts and limits](../../research/two-clocks/README.md). Two D93 triangles, joined by fixed one-way links between single nodes, with a rest rule (a node active now is not active next). Each triangle still changes with use by `step`; the other triangle enters as outside input.

- [TwoClocks.lean](EbEModel/TwoClocks.lean) checks two joint cycles of period nine, in which both triangles renew. Erase either triangle completely, at any of the nine phases of either cycle: six steps later the pair is back on a joint cycle, and stays there. The survivor runs on unchanged. The restored triangle takes the timing that the wiring sets, which is not always the old one. With both triangles dead, nothing starts again.
- This is one coupling with one parameter setting. The links between the triangles are given, not learned, and the rest rule is an added rule.

## Learned clocks: triangles that wire themselves and restore each other (D100)

[Study, counts and limits](../../research/learned-clocks/README.md). The links between two D93 triangles are learned too: they grow when one node fires just before another, shrink when the order reverses, fade slowly, are capped, and stay silent until mature.

- [LearnedClocks.lean](EbEModel/LearnedClocks.lean) checks one learned pair. From no links, 145 steps of learning lead to a 72-step joint cycle with one-to-one wiring, on which both triangles run the D93 orbit. Erase triangle two completely at any phase: within 6 to 65 steps the pair is back on the identical cycle, and stays there.
- The learning rule between triangles is added, not #188's rule, and this is one start of one rule.

## What survives a second loss? (D101)

[Study, counts and limits](../../research/second-loss/README.md) · [Lean witness](EbEModel/SecondLoss.lean). One learned ring of six returns to rotation after losing triangle 0. Erase 1 at the matched time and all activity ends 123 ticks later, even after waiting any number of extra complete periods. Without the first loss the ring recovers. Withholding the first drive from 0 to 1 also restores rotation. The witness preserves the sites, learning mechanism and inter-triangle weights at erasure.

[The D101 review](../../research/second-loss/SCAR.md) relates this vulnerability to D100's neighbour disagreement. [Healing.lean](EbEModel/SecondLoss/Healing.lean) checks a marker of the phase difference and one designed correction with extra messages. From the vulnerable phase the corrected trajectory rejoins the full undamaged state in seven ticks and remains identical. The rule fails to restore other phase arrangements.

The 26 results above and 102 additional public theorems are included in [Audit.lean](Audit.lean). The model rule and the separate core audit are unchanged.

## How it reads the core

| CORE.md | In this model |
|---|---|
| Step 1, existence is paid for | a structure lasts while it is used often enough to outpace fading (`periodic_use_keeps_strength`); "paying" is being used |
| Step 1, forgetting is forced | what is not used fades (`run_unused_fades`) |
| Step 4, a changing world requires reconfiguration | connections follow what is active together; nothing fixes them in advance |
| Step 5, kept changes widen what can be tried | a strengthened connection makes a node reachable from fewer parents (`fan_one_parent_suffices`) |
| Step 7, emergence | `Emergent` |
| (new) hysteresis, lock-in | forming needs more than staying (`quiet_network_needs_input`, `held_node_stays_active`, `loop_*`) |

These are readings, not proofs that the original theorems follow.

## What it says about the empirical work

The efficiency the author described, something possible becoming easier, is here a fall in the input needed to activate a node (`stronger_needs_less_input`). A count of what can be reached at all does not see it. The conda-forge reach study in #179 counted packages reachable at any cost, so it could see new routes but not easier ones. #183's search-order replay and #184's goals within a fixed budget come closer to measuring input needed.

## Not in version 1

1. **R over capacities.** A count of the nodes that a newly formed structure goes on to make activatable. The core's R_E (`EmergenceReproduction.lean`) is the target.
2. **Growth.** New nodes arriving from outside, and nodes lost.
3. **Validation from outside.** What the world answers, separate from what the network does.
4. **Many networks and a commons.** Networks that share nodes or input.

Whether `EbECore.lean` should later be built on this model is the author's decision.

## Check it

```sh
cd formalization/ebe-model
lake build
lake env lean Audit.lean    # prints axioms; no result may depend on sorryAx
```
