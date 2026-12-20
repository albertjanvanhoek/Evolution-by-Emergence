# Can one acquired test help a machine acquire another?

D76 · 15 December 2026 · design before the run

A machine rebuilds itself from a fixed flow. It learns how an unfamiliar component is wired. It can then make a copy that acts as an experiment on the next component. Does this happen twice? Does the lead survive when a copy deprived of the first test is free to learn on its own?

This is a finite mechanism study. The same investigator designed and will implement it. I have seen [#170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170), the two removals proposed in [#171](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/171), the rebuilding briefs, and the results through [#180](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/180). There is no independent or blinded confirmation. Freeze this plan first, then commit code and small checks before looking at study outcomes. Record any departures.

## A world in which an answer can become a question

A raw plate has two hidden contacts among 12 terminals. Each unordered pair is equally likely. The environment supplies a fresh independent unknown plate each round. It supplies no calibration or answer. There are 66 possible wirings.

A pulse on a set of terminals returns one bit. Does at least one of the contacts respond? The machine can pulse any single terminal. A calibrated plate can be copied, turned round and used to pulse its two terminals together in one operation. For example, after resolving {2,7}, a machine can ask a later plate whether it touches {2,7}. That answer can be uninformative. All later plates still come from the same distribution. No learned object increases the budget or earns a bonus.

The restriction is physical **by assumption**. A primitive switch can energize only one line per tick. The copier can reproduce a verified plate. It cannot freely design a parallel switch. I will therefore test a competing machine with manufactured switches. Two separate single pulses can always simulate a joint pulse, so the possible benefit is bounded. An opaque plate cannot be carried forward. The learner retains only the wiring of probes it rebuilds. It receives no future answers from earlier rounds.

The controller keeps every pair consistent with the responses. At each pulse choose the test that maximizes the smaller side of the split. Break ties by singles first in ascending order, then by ascending lexicographic contact pair. A unique remaining pair constitutes discovery. Guessing earns nothing. The same decision circuit serves all arms. The protocol is fixed. Acquiring a method means gaining an executable measurement on a future unknown. A change to the rule for choosing tests would be a stronger claim.

## What has to be paid each round

One machine has a collector at a source and an assembly bench across a single feed. The feed transports the whole harvest without loss. At the bench a finite controller, local contacts and a copier do the work. Every component, including the controller and the feed, expires. Only an existing complete machine can harvest or build. The supplied seed contains the four required parts and no probes. A successor first works next round. There is one successor slot and no carry of work or trial records. Unused work dissipates. Loss of a required part is absorbing.

| Produced part or action | Destination | Work | Lifetime |
|---|---|---:|---|
| Collector | Source | 3 | One generation |
| Feed and return path | Link | 2 | One generation |
| Controller with single switches, state register and split logic | Bench | 4 | One generation |
| Copier and assembly actuators | Bench | 3 | One generation |
| Copy a learned test with its wiring record | Bench | h | One generation |
| One experiment, including selection, signal, readout and filtering | Bench | 4 | One pulse |
| Issue a verified new test | Bench | h | Available next generation |

This is a lumped work model. The prices cover the stated operations by convention. There is no separate fit to gate counts, spatial transport or tensor values. Material blanks and stable physical laws are assumed. The controller handles a fixed, finite set of possibilities, with parallel logic priced the same for each pulse. Charge construction before exploration. Below 12 work the core fails. Otherwise rebuild it and copy the current probes, newest first if necessary. Only paid copies enter the round's search menu. A machine can keep two. An exact discovery costs a further h to issue, even for a duplicate. Retain the newest two distinct probes in order of last successful discovery, discarding the oldest copy on overflow. A failure to identify leaves the paid copies in place. Allow enough work to issue before spending on pulses. A failed trial spends its actual pulses and has no issue fee.

Primary harvest is 43. The 12-unit body, two one-unit copies and one one-unit issue leave seven pulses, the first integer depth with at least 66 binary leaves. This intentionally allows seven pulses even in the richest repertoire. A refund may buy no whole pulse at this setting. Sweep every integer harvest 12 through 68 and h in {0,1,2,3,4,8}, including budgets at which the refund buys another pulse. No favourable setting found later can replace the primary result. At constant inflow the chosen core-first policy makes survival easy. The research question concerns paid learning **conditional on renewal**. There is no separate selection for survival here.

## Test 1. Two removals and a clean handover

Enumerate every ordered triple of **distinct** plates A, B, C. This restriction is for scoring fresh tasks only. The controller always starts each problem with all 66 possibilities and never sees the restriction. Include failed starts in the overall count.

1. With only singles, try to learn A. On success, compare two copies with the same new problem B. Retain A in one and erase it in the other, refunding its future copying cost. Both may use every single switch. Record gains (only retain succeeds), losses (only erase succeeds), ties and failures. Previously paid work stays spent.
2. On the histories where A made the difference for B, compare AB with A on the same fresh C. Separately, erase A and compare B alone with the empty machine on C. Refund each removed copy. A strict chain needs all three paired wins on the same triple. Check that the successor carrying C is complete. Confirm that restoring a deleted test restores its effect.
3. Score the net gain at each fork as wins minus losses over **all** eligible cases at that fork. Also report the count of strict chains over all starting triples, with a complete example and reverse cases when available. Conditioning on a B win selects the mechanism and cannot estimate its population frequency on its own.

**P1.** At the primary prices there is a strict chain and all three net gains are positive. One empty comparison, a zero or negative gain, or no strict chain counts against this. Report the entire price grid. Call the effect price-sensitive if it fails at any h from 1 to 4 at the primary harvest.

**Strategy check.** Compute the exact maximum number of identifiers resolvable by any binary decision tree at the affordable depth for empty, one, two touching and two disjoint probes. Count only singleton leaves. Solve recursively by splitting the candidate set, allowing an alternative policy in each arm. Check the first and both second contrasts in average optimal coverage for the relevant menu types. This check uses the full uniform universe, which includes repeats. Do not equate an individual greedy failure with impossibility for every policy.

## Test 2. Can a deprived copy catch up?

Use 4,096 independent pseudo-random histories at the primary prices. Use the same stream for every arm within a history. Draw a founder problem and 24 further plates with replacement. Use SHA-256 of the UTF-8 string `D76/seed/round/retry` with decimal seed 0–4095, round 0–24, retry starting at 0. Take the unsigned big-endian digest modulo 66 in lexicographic pair order, rejecting the top incomplete block. No tuning on these histories.

At the first boundary, keep or erase the founder's learned A. Both branches can then learn, forget, substitute, and rediscover A freely under the same bills. On a failed start both go on empty. Include all histories in the population comparison. Also give the effect **per successfully acquired A**, with the enrolled count.

A useful new method is a paid probe which, when alone in a rebuilt machine, resolves strictly more fresh targets than singles alone after upkeep (enumerate the 65 other plates). Count each distinct useful method issued after the fork once, excluding the founder target even on rediscovery. This measures cumulative production. Report useful probes still present separately. A difference in counts can be negative. A copied probe is never counted again as a discovery. Measure the actual pulse, issue, upkeep and rebuilding bills and unused work. Outcomes are read after 1, 2, 4, 8, 12 and 24 further rounds.

**P2.** At 12 further rounds the kept branch has produced **more than one additional distinct useful method per acquired A**. Require the lower end of the paired mean ± 1.96 sample standard errors to exceed one. Below one even at the upper end counts against it. Otherwise report unresolved. These intervals describe Monte Carlo precision for this world. This is a finite causal contrast. Shared ancestry, finite space and substitution preclude reading it as an unrestricted branching rate.

**P3.** At the primary prices, over rounds 1–12, the learning branch calibrates more plates than both (i) a controller keeping no learned tests and (ii) a designer with two permanent, disjoint, manufactured probes {0,1} and {2,3}. Each control also issues a verified plate on success, then discards it. The designer pays the same recurring copy fee and starts the comparison with the two probes available. Compare all 4,096 histories. Require both paired lower bounds to exceed zero, otherwise superiority is unestablished. This is deliberately a strong alternative explanation. Also report a one-probe replacement for A, disjoint from A, in the first fork. Under uniform draws an arbitrary new pair may offer the same average leverage.

## Limits fixed in advance

This is an opportunity to refute a particular implementation of a stronger idea. New plates come from outside. The overlap law, reversibility of a calibrated plate, base switches, two slots, exact feedback, learner and prices are supplied. There is no uncontrolled growth in world size, discovery of a new physical law, open-ended learning, or measured price of knowledge. The conditions for using one answer as a later experiment do much of the explanatory work. A result here cannot settle those conditions in nature or in the software archive of #179.
