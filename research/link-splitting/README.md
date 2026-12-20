# Links that make nodes

*D94 · 18 December 2026 · Exploration on top of the network of [#188](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/188) and the results of [#191](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/191). Simulations, one small Lean lemma. Not reviewed. No claim of priority.*

**Question.** #191 proves that a fixed finite network, once input stops, must repeat its activity. Open-ended change therefore needs something the proof excludes, such as new nodes. Can a strong link make new nodes, and does that let the network keep producing new structure?

The idea came from an analogy with the strong force: pulling two quarks apart stores energy in the link until it breaks into a new pair. The physics is inspiration here, not evidence.

## The rule

The #188 update is unchanged: a node is on next step if its active neighbours send at least its threshold; pairs active together gain `g`, other links fade by `f` down to zero; both updates read the old state. Added:

- **Splitting.** A link above the cap `H + g - 1` breaks.
  - *snap:* `i-j` becomes `i-k` and `l-j` (two new nodes, the pieces separate);
  - *bridge:* `i-j` becomes `i-k-j` (one new node, the pieces stay connected).
  - Each new link gets half the old strength minus a `cost`.
- **Possible links.** Links exist only where they were created. Under #188's rule every pair of co-active nodes links, so snapped pieces reconnect at once.
- **Variation** (optional). A new node inherits its parent's threshold, shifted by one with a small probability, and in some runs its sign (excitatory or inhibitory).
- **Competition** (optional): a limit on each node's total link strength; inhibitory nodes; or at most `K` nodes active per step.

All runs use gain 9, fade 1, threshold 5 and the AB, -, -, AC start of #191, which drifts to all-on without splitting.

## What was found

| Setting | Outcome |
|---|---|
| #188's rule, every pair may link | One growing all-on blob (158 nodes, about 12,000 links after 28 steps) |
| Possible links, low cost | Explosion: identical copies doubling |
| Possible links, high cost | Extinction |
| Snap, new nodes on, cost 3 or 4 | **Turnover.** 38,063 nodes made in 3,000 steps, 8 to 18 active. The live form repeats with period 5 (cost 3) or 2 (cost 4). No new form after step 46. |
| Turnover plus inherited thresholds | Lower thresholds win; 40,000 to 60,000 active within about 50 steps |
| Plus a per-node limit | Knife-edge: no split up to 24; a few splits then frozen at 25 to 27; explosion from 28 |
| Plus inhibition (snap) | Still explodes: inhibition cannot reach across separated pieces |
| Plus at most 60 active (snap) | Bounded endless turnover, one or two threshold types survive, no new forms after the first 1,000 steps |
| Bridge, inhibition and at most 60 active | Bounded (60 active, about 300 to 440 alive), about 6,000 new whole forms per 1,000 steps through 4,000 steps. Local kinds saturate: one-link neighbourhoods stop after the first 1,000 steps, two-link neighbourhoods fall from about 860 to about 20 per 1,000 steps. |

**Reading, with its limits.** Splitting turns surplus strength into new nodes, but in every setting tried here it gives copying, freezing or dying, not lasting novelty. Only the combination of connected pieces, inhibition and shared scarcity keeps changing, and what keeps changing is the combination of a fixed set of local kinds, not new kinds. The null-model test below shows that this novelty is no greater than noise produces. All results are for one parameter point and split rules chosen in this exploration. The form comparison uses colour refinement, which can merge different forms.

## Tested against null models (D94, second step)

[null_and_exact.py](null_and_exact.py) repeats the bounded regime (bridge, inhibition, at most 60 active) for 3,000 steps and three seeds per condition. Forms and local kinds are now counted exactly up to isomorphism.

| Condition | New whole forms per 500 steps, last block | Local kinds within one link, total | Within two links, total |
|---|---|---|---|
| Real: slots go to the highest drive | 649 to 694 | 43 to 45 | 353 to 372 |
| Random: slots go to eligible nodes at random | 869 to 879 | 48 to 51 | 494 to 526 |
| Noise: slots go to any live node, ignoring the network | 565 to 596 | 58 | 862 to 875 |
| Frozen: no randomness from step 500 | extinct in all three runs (steps 538, 731 and 1,102) | | |

- **The exact counts equal the colour-refinement counts** in every run, so the earlier counts did not merge different forms at this sampling (forms every 5 steps, kinds every 25).
- **The stream of new forms is not a product of selection.** Without ranking by drive there are more new forms, and with activity that ignores the network there are about as many. The earlier reading, that only the combination keeps changing, does not survive this test.
- **Without randomness the network dies.** From step 500, stopping mutation alone ended 2 of the 4 runs that reached step 500 (by step 3,000); making ties deterministic alone ended none of those 4; stopping both ended all 4. Persistence here depends on a steady supply of variation.
- After the first 1,000 steps, new one-link kinds almost stop in every condition (0 to 2 per 500 steps), so the vocabulary of local kinds is nearly fixed in all of them.

So, in this model, splitting with competition gives bounded, varied turnover that lasts only while it is fed variation, and its novelty is no greater than noise produces. These are simulations at one parameter point with split rules chosen in this exploration.

## Heritable rules and space (D94, third step)

[rules_and_space.py](rules_and_space.py). Every run first repeats the first 500 steps of the bounded regime with the same seed, so all conditions of a seed start from the same population. Seeds 1, 2, 3 and 5 (seed 4 dies before step 500). A run is stopped as exploded above 20,000 links or 3,000 live nodes.

**Heritable rules.** Each node carries its own gain, fade and split cost, inherited with small changes. After the warm-up every run exploded:

| Condition | Steps until explosion | Mean of active nodes at the end |
|---|---|---|
| Real | 67 to 244 | threshold about 1.0, fade 0.02 to 1.65, cost 0.03 to 1.3, gain 10.0 to 17.5 |
| Random | 130 to 351 | threshold 1.0 to 1.95, fade 0.02 to 0.67, cost 0.08 to 2.8, gain about 9.4 to 10.4 |
| Noise | 1,261 to 1,369 | threshold about 1.1, fade 0.0, cost about 3, gain about 9 |

Thresholds fall to the minimum and fade falls towards zero in every condition. Nodes whose links do not fade are never removed, so they accumulate even without selection. Ranking by drive makes the runaway faster and pushes cost down. In the runs that last past 500 steps, new one-link kinds almost stop after the first 500 (0 or 1 per 500 steps). In this model, when the rules themselves can change, forgetting is lost and the bounded regime destroys itself.

**Space.** Nodes sit on a ring of 400 sites, children within 3 sites of a parent, and at most a fixed number of nodes may be active per block of the ring (60 in all). At the start, nodes are laid out along the ring in breadth-first order over their links.

| Blocks | Real | Random | Noise |
|---|---|---|---|
| 20 sites, 3 active | extinct after 10 to 13 steps | extinct after 12 to 29 | all ran 1,000 steps |
| 80 sites, 12 active | extinct after 136 to 952 | extinct after 80 to 935 | all ran 1,000 steps |
| 400 sites, 60 active (one block, as before) | all ran 1,000 steps | | |

Local competition kills activity that comes from the network; the smaller the blocks, the faster. Only activity forced onto random nodes survives it. In this model the persistent structure needs a large, coherent active set, and local limits break it up.

So neither test produced new kinds of parts. Heritable rules ran away, and local competition starved the network. These results hold for one parameter point, the rule and placement choices made here, and four seeds.

## Fixed laws, heritable use of links (D94, fourth step)

[use_rules.py](use_rules.py). Gain, fade, threshold and split cost are now fixed laws. Only how an active node spreads its strength over its links is inherited: it sends `S * w^a / sum(w^a)` along a link of strength `w`, where `S` is its total strength. Its total output stays as in #188; `a = 1` is exactly #188, larger `a` favours the strongest links, smaller `a` spreads evenly. Same warm-up and conditions as before, plus **fixed**: `a` stays 1. Fourteen seeds survived the warm-up (of 19 tried); noise was run for four.

| Condition | Survived 2,500 steps | Final mean `a` in runs that lasted 1,000 steps or more |
|---|---|---|
| Fixed (`a` = 1) | 7 of 14 | 1 in all 11 |
| Real (slots go to the highest drive) | 3 of 14 | below 0.6 in 9 of 10 (0.004 to 0.52); 1.03 in one |
| Random (slots at random) | 4 of 14 | below 0.6 in 1 of 7; 0.82 to 1.63 in the others |
| Noise | 4 of 4 | 0.60 to 1.28 |

- **The laws hold.** No run exploded. Fixing forgetting removed the runaway of the previous step.
- **Selection has a direction here.** Ranking by drive pushes nodes to spread their strength evenly (`a` below 0.6 in 9 of 10 long runs, against 1 of 7 with random slots; Fisher exact p = 0.004). This is the first test in this exploration where selection does something the null conditions do not.
- **The direction does not help the whole.** Survival is 3 of 14 with it against 7 of 14 without (p = 0.24, so not a clear difference either way). What makes a node likelier to be switched on next step does not make the network last longer.
- **No new kinds.** New one-link kinds almost stop after the first 500 steps, as before.
- **The bounded regime is fragile on its own.** With `a` fixed at 1 it died out in 7 of 14 seeds within 2,500 steps. The earlier null-model runs, which all survived, were three seeds.

One reading for EbE: selection on what activates a part next is not selection on what keeps the whole going, and here it pulls the parts towards a habit that does not help the whole. This reading is the assistant's and rests on 14 seeds at one parameter point.

## Relation to existing results

This exploration should have started from these modules (agreement 7, D42). They were found afterwards.

- [FiniteGenerativeSaturation](../../formalization/cumulative-accessibility/CumulativeAccessibility/FiniteGenerativeSaturation.lean) proves that a retained process inside a fixed finite set of distinguishable states can expand its repertoire only finitely often (`no_infinite_strict_expansion_in_finite_universe`). The fourth-step finding that new one-link kinds almost stop is a concrete instance: with node labels fixed, the set of one-link kinds that can occur at a given degree is finite. The D93 eventual-periodicity result is a related finite-state statement for one network rule.
- [DynamicVortex](../../formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean) records that repeated retained novelty needs an unbounded envelope of distinguishable states. None of the rules tried here widens what a node or a link can be, so none supplies such an envelope.
- [EmergentCapacity](../../formalization/cumulative-accessibility/CumulativeAccessibility/EmergentCapacity.lean), [GenerativeClosure](../../formalization/cumulative-accessibility/CumulativeAccessibility/GenerativeClosure.lean) and [ConstructiveRecursiveEmergence](../../formalization/cumulative-accessibility/CumulativeAccessibility/ConstructiveRecursiveEmergence.lean) already formalise a new capacity, retained organisation becoming parent material, and a capacity that helps generate further capacities.
- [CommonsTakers](../../formalization/cumulative-accessibility/CumulativeAccessibility/CommonsTakers.lean) and [CommonsVortex](../../formalization/cumulative-accessibility/CumulativeAccessibility/CommonsVortex.lean) treat parts whose own gain and the whole's balance diverge. The fourth-step finding, that selection on what activates a part does not help the network last, is an observation of that kind in simulation. No mapping between the two has been made.

What this exploration adds is not the abstraction but concrete negative evidence in one network rule: splitting, competition, heritable rules, space and heritable use of links did not produce an unbounded envelope.

## Formal

[SplitTrigger.lean](../../formalization/ebe-model/EbEModel/SplitTrigger.lean) proves, under the bounds of `FiniteActivity`, that a link above the cap joins two nodes that are active then and at every later step, whatever the later input (`above_cap_persists`, `split_only_locked`). So the first split responds only to saturation and cannot interrupt a rotation. The splitting rule itself grows the node set and is not formalised. The lemma was written without a local Lean toolchain; CI checks it.

## Reproduce

```sh
python3 research/link-splitting/link_splitting_explore.py   # regimes and turnover, about 20 s
python3 research/link-splitting/competition_explore.py      # competition rules, about 30 s
python3 research/link-splitting/null_and_exact.py real 1      # one condition and seed; also random, noise, frozen
python3 research/link-splitting/rules_and_space.py warm rules real 1   # or: warm space real 1 (block size set in the file)
python3 research/link-splitting/use_rules.py real 6           # fixed, real, random or noise; any seed
```

## Open

- Find a deterministic witness for the turnover regime and formalise it.
- Ask what a new local kind would need: a new verb, in the words of D93's conversation.
