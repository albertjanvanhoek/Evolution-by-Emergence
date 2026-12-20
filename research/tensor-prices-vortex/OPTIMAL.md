# The best strategy in a compact vortex, in plain verbs

9 December 2026. **Status: exact optimal strategies for one small declared model, found by working backwards from the end of the horizon. Not a result about people or science.** Written at the author's request: "With the language sorted it must be possible to calculated/find an optimal strategy - and optimize it and translate it into normal verbs" (D62).

Code: [scripts/optimal_strategy.py](scripts/optimal_strategy.py). Output: [results/optimal_strategy.json](results/optimal_strategy.json). Runs in under a second and is in CI.

## 1. The model

One node, one period at a time, one action per period. The actions are the plain verbs of [PLAIN_VERBS.md](PLAIN_VERBS.md):

| Verb | Carrier | What it does | Cost |
|---|---|---|---|
| *save* | node | nothing; surplus is kept | 0 |
| *cross* | node and edges | give up a wrong belief | 6 once, then a tie loss τ per period |
| *bridge* | edge and node | first combination of two fields | D, the distance (BRIDGE.md: no route is cheaper) |
| *extend* | edge and node | one more combination next to the existing ones | 2 if they are kept as sources (BRIDGE.md), else D |
| *release* | node | stop keeping the combinations as sources | 0; source upkeep stops |

**Each period:** surplus = base income + 3 per combination − upkeep h per kept combination − τ after crossing − the node's own share of being wrong before crossing. The fund gains the surplus, pays for actions and cannot go below zero. At most 6 combinations fit in the gap.

**Two goals:**
- *own*: the node's total surplus minus its spending over the horizon;
- *collective*: the same, minus the share of being wrong that falls on others.

The best strategy for each goal is found exactly. It is then compared with the simple rules of DYNAMICS.md and CROSSING.md:
- cross by the static accounting;
- bridge when affordable and it pays back in time;
- extend when affordable;
- release when the gap is full.

## 2. The best strategy, in plain verbs

Read each line as "in this model, the best you can do is …".

1. **Save until you can afford the bridge; do not spend before.** The wait is the bridge's cost divided by the surplus: 2, 4 and 10 periods for distances 4, 8 and 20.
2. **Bridge only if the horizon lets it pay back.** With 6 periods left, never bridge. With 10, bridge, but skip the last extension.
3. **After the bridge, extend every period while keeping the bridge as a source.**
4. **Release as soon as nothing more will be reused.** In the baseline, release right after the gap is full. If keeping is free, never release.
5. **If keeping costs more than a combination earns, release at once and pay full price for every later step.** With upkeep 3.5 against a value of 3, the best strategy releases right after the bridge and still earns 601.5. The simple rule (keep while extending) goes bankrupt and earns 0. With upkeep 2, release after three extensions and pay full price for the last two (627 against 623).
6. **When a belief must be crossed first, count what crossing unlocks, not only what it costs.** The static accounting of CROSSING.md looks at the belief alone. It never crosses once the tie loss reaches 3, and earns 80 (at a tie loss of 3). The best strategy crosses even at a tie loss of 12, because crossing opens the bridge. Its earnings: 543.5 at a tie loss of 3, 150.5 at 12.
7. **Cross only when you can build on the other side at once.** In every case where the node's own goal crosses, it saves until it can afford crossing and the bridge back to back, then does both in consecutive periods. Crossing early and then waiting only pays the tie loss for nothing. (One exception under the collective goal, at a tie loss of 3: it crosses one period before it can bridge, because each period on the wrong belief also costs others.)
8. **Do not cross if the horizon is too short for the growth to pay back the ties.** With a tie loss of 5, the node's own goal does not cross within 10 or 14 periods, and does cross within 20.
9. **A trap.** If being wrong eats the node's whole surplus, its fund never grows, so it can never afford to cross. No strategy escapes; only help from outside could. This is a different lock-in from the one in CROSSING.md: there, ties make crossing unattractive; here, poverty makes it unaffordable.

## 3. Where the node's own goal and the collective goal disagree

In most cases they agree. Where they differ, the collective goal crosses earlier or crosses where the node's own goal does not:

| Case | Own goal | Collective goal |
|---|---|---|
| Tie loss 3, horizon 40 | crosses at period 7 | crosses at period 6 |
| Tie loss 14, horizon 40 | **does not cross** | crosses at period 24 |
| Tie loss 5, horizon 14 | **does not cross** | crosses at period 8 |
| Tie loss 16, horizon 40 | does not cross | does not cross |

So there is a band in which keeping the wrong belief is the best choice for the node itself, but crossing is best once the cost to others is counted. **That band is where repair, regulation or shared help is needed**: the node will not cross on its own account, but everyone is better off if it does. This is the cost-externalization pattern of the core, now as a computed gap between two optimal strategies.

## 4. How good are the simple rules?

- **For the bridge loop, nearly optimal.** In the baseline and most variations the rules of DYNAMICS.md give exactly the optimal plan. They lose a little at moderate upkeep (623 against 627) and at a short horizon (54.5 against 56.5). They fail badly when upkeep exceeds value (0 against 601.5), because they keep sources while extending whatever the upkeep.
- **For crossing, far from optimal.** The static accounting of CROSSING.md ignores the growth that crossing unlocks. That makes it stay put in every case with a tie loss of 3 or more; at a tie loss of 3 it earns 80 where 543.5 was possible. So CROSSING.md's threshold (P3) describes a node that cannot see what lies across. Once growth on the other side is counted, the threshold moves a long way.

## 5. What this shows and does not show

**Shows, in this model:**
- the best strategy can be computed exactly and written as a short list of plain verbs;
- most of it matches the simple rules, which is a check on them;
- the two places it differs are informative: release when upkeep is high, and count what crossing unlocks.

**Does not show:**
- **Anything about real choices.** One node, one gap, six combinations, chosen values, and a world in which the best strategy is known because everything is deterministic and known in advance. Real decisions are made under uncertainty, which this model leaves out.
- **That the collective goal is right.** It only counts the share of being wrong that falls on others. Ties lost by others, and others' own crossings, are not counted.
- **That these verbs are the creed.** Lines 1 to 8 read like advice: save, wait until you can build, keep what will be reused, let go of what will not, count what change unlocks. That they sound like the repository's conduct is a match in words. It is worth an outside reader's attention, not a derivation.

## Where I'm unsure or disagree

The optimum is exact for the model, so the risk is not in the computation but in the model. Two choices matter most:
1. **Crossing is one action with a fixed price.** In reality it may be gradual or partial.
2. **The node knows the future.** It knows what the gap holds and that the bridge will work. A node that is unsure whether crossing will open anything would cross less. That is perhaps the most realistic reason the static accounting of CROSSING.md describes behaviour well, even though it is not optimal when the future is known.

A next step would add that uncertainty and compute the best strategy again.
