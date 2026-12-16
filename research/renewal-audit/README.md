# What has to come back for a network to continue?

D91 · 16 December 2026 · Open research note

**Can a network make a relation that later keeps it going?** In [the four-node example](SUPPORT.md), two nodes first meet after all outside input has ended. Two rounds later they can do without both original supporters. Erasing just one direction of their new link then ends the pair. With faster fading the same four roles keep returning forever without that meeting. [Lean checks both histories](Support.lean) against the original model of #188.

The result also puts a limit on the model. Once a group can keep all its members active together, continued uncapped strengthening at positive gain eventually makes any two of them sufficient to keep each other active. A larger group can lose its original interdependence through the very rule that helped it form.

**A connection can do the work that keeps the network going and still fade under the network's learning rule.** In [the network revision of #188](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L91-L104), sending activity on to the next node and being active at the same time are different events. The rule strengthens links on the second event. The difference matters for the alternating pair in #186.

[Origin of a new pair](SUPPORT.md) · [Two-node calculation](LOOP.md) · [What access misses](REACH.md) · [Earlier work](CONTEXT.md) · [Lean inventory](INVENTORY.md) · [96 core results](CORE.csv)

## How a pair starts

After two rounds of outside help the pair in #188 falls silent. After three it can continue indefinitely. At step 3 both histories have connections of strength 4 in each direction and receive no more help. In the first history the connection became strong enough just as both endpoints went silent. In the second they can still use it.

[The derivation and timing controls](LOOP.md) give the exact condition for a symmetric pulse applied to this initially silent pair. With threshold $\theta>0$ and gain $g>0$, the minimum is $1+\lceil\theta/g\rceil$ rounds. The update rule and the possibility of co-activation are given. The relation itself forms during the history.

That answers when this pair becomes self-sustaining. The next question is which parts of an established relationship must return. **A role can be missing now, indispensable over time, and replaceable in how it is performed.** One existing three-role example exhibits all three properties.

## Take one role away

Use the second network in [#187](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/README.md). Every instance lasts one round. The letters name capacities. B or C can make a new A. A and B together make C. A and C together can make B, and in this version B and C together can also make B. All enabled outputs are supplied. There is no storage, rivalry or cost in this calculation.

Begin with ABC, which renews itself. Remove A once. The pair BC makes AB. The pair AB makes AC. From then on AB and AC alternate. **A returns immediately, yet the three never work together again.** Removing B once or C once enters the same cycle. Repeat the removal of A, this time preventing its return. BC is followed by B and then the empty state. Permanent loss of B or C also ends the process.

Did the network survive? Its sequence of work survived the one-time loss. Its ability to keep all three roles present together did not. A census taken much later could find all three roles over two rounds and miss that loss entirely.

### The same rules give different minimum requirements

Each entry lists **all inclusion-minimal starting sets** for the test. A set passes and none of its proper subsets passes. Use ordinary renewal after the starting state, with no further help or removals. The first network lacks only the extra way for BC to make B.

| What must the starting group be able to do? | First network | Second network |
|---|---|---|
| Produce B in the next round | AC | AC or BC |
| Keep some work going indefinitely | AB or AC | AB, AC or BC |
| Have all three together again at a positive time | ABC | ABC |

The [eight-state replay](INVENTORY.md#replay-the-example) checks the table. The empty set and A alone produce nothing. B alone and C alone produce only A. Both systems alternate AB and AC, and both keep ABC. Only the output from BC differs. It is A in the first system and AB in the second.

This is a way to use [`EmergentUnder`](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/EmergentCapacity.lean#L32-L79). Fix the rules as context, use proper subsets as parts and choose a row as the capacity. Lean proves that two minimal realizations of one capacity in the same context cannot contain each other. In row one, AC and BC both qualify in the second network. ABC can produce B, yet fails the minimality test for that job. In row three ABC itself qualifies. Applying the definition to histories here is a written interpretation. The replay is a finite calculation.

A consequence is easy to miss. In the second network **the intersection of the three minimal starting pairs is empty**. Yet **every continuing history has to bring back all three roles**. Taking the intersection of sufficient starting groups would answer the wrong question about continuing dependence.

## Why a complete map of access can miss the difference

At BC both networks have B and C and can make A. A measure that reports everything on hand or obtainable therefore says ABC in both cases. When the old B expires, only one network has made a replacement. **The very fact that B is already present hides the work of renewing B.**

[The comparison with the earlier access model](REACH.md) shows that in one explicit translation the two networks have identical accessibility from every group at every budget. Across 536 minimal three-role maps allowing roles to help produce their own replacements, 25 of the 76 distinct access tables gave conflicting answers about survival. The same note gives the condition under which full observation recovers the renewal map.

## Which verb comes first?

There are three events to date separately.

1. **The ability becomes available.** A way for BC to supply B occurs in the second rule table from the outset. Both histories on AB and AC hide it. Even all sequences of losses from that cycle leave it hidden under [the stated monotonicity assumptions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/PROBES.md#L7-L62).
2. **The partners first meet.** Let B stay one extra round as AB makes AC. This gives ABC. Both systems now stay at ABC. Seeing that alone cannot tell us whether BC can do the job. Temporarily bringing BC together without A reveals the difference in one step.
3. **The action becomes necessary.** From ABC, block AC making B. The first system goes through AC, A and empty. The second keeps renewing ABC. BC is now the sole way of supplying B. The brief extension has ended.

The timing intervention explains how a previously unused possibility can become indispensable. It leaves the origin of the ability open. I previously folded successful renewal into the meaning of emergence. [The counterexample on main](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/EmergencePersistenceBridge.lean#L340-L365) allows an emergent capacity to go unretained.

## What would settle the origin question?

**Can the work of a network bring into existence a way of doing a necessary job that was previously unavailable, and then keep that way working after the original support disappears?**

[The new example](SUPPORT.md) settles the question for activation under a fixed rule with changing weights. It also shows a limit on creation from a blank start. Every node needs an outside signal for its own first activation, while the first interaction of two previously active nodes can arise from inside the network. The stronger question about paying for and rebuilding the mechanisms remains open.

There is a direct check on that claim in the three-role example. Give both histories the **same BC input without A**, once before the overlap and once after, using separate copies. Keep the outside conditions fixed. In the second network both probes already give AB. In the first both give A. There is no acquired ability in either history. The overlap changes which inputs meet. This follows directly from the [fixed maps](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/hidden.py#L1-L11) and [transition rule](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/renewal.py#L46-L72).

For a positive case, follow one alleged change from its first cost through its reconstruction by successors. Hold timing, resources and current participants fixed across copies. Remove only the putative retained change in one copy. Check whether a previously unavailable route now works, whether its removal undoes the gain, and whether cheaper existing substitutes do just as well. If the route already worked on the earlier matched probe, classify the result as assembly. If the benefit disappears when all costs are charged, report the subsidy. A stronger claim about cumulative progress needs a later, previously unvisited task as well.

Start with what happens to the connections. The [earlier work on hysteresis](CONTEXT.md#where-the-network-can-carry-its-history) distinguishes the conditions for forming a relation from those for keeping it. This is where [the earlier tests of paid reuse](CONTEXT.md#who-pays-for-the-first-act) and [the existence review](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/research/existence/README.md#L20-L48) meet. A fixed rule can sustain a network indefinitely in a stable setting. The origin of new rules is a separate problem.
