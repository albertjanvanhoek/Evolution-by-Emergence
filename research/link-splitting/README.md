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

## Formal

[SplitTrigger.lean](../../formalization/ebe-model/EbEModel/SplitTrigger.lean) proves, under the bounds of `FiniteActivity`, that a link above the cap joins two nodes that are active then and at every later step, whatever the later input (`above_cap_persists`, `split_only_locked`). So the first split responds only to saturation and cannot interrupt a rotation. The splitting rule itself grows the node set and is not formalised. The lemma was written without a local Lean toolchain; CI checks it.

## Reproduce

```sh
python3 research/link-splitting/link_splitting_explore.py   # regimes and turnover, about 20 s
python3 research/link-splitting/competition_explore.py      # competition rules, about 30 s
python3 research/link-splitting/null_and_exact.py real 1      # one condition and seed; also random, noise, frozen
```

## Open

- Give fragments a place (neighbours, space) so competition is local.
- Find a deterministic witness for the turnover regime and formalise it.
- Ask what a new local kind would need: a new verb, in the words of D93's conversation.
