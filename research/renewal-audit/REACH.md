# Can complete information about access tell us what will be renewed?

D91 · Written argument and finite checks · [Example](README.md) · [Source index](INVENTORY.md)

**Two networks can agree on everything available or obtainable from every starting group, yet disagree on whether they continue.** The example uses the two rule tables in [#187](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/README.md#L18-L50). It takes a particular reading of access. We can state the result directly in terms of the work the network does.

## What disappears when we count

Let $X$ be the roles present at the start of a round. Let $F(X)$ be the roles for which a **fresh** instance is produced. All original instances expire at the end of the round. The set of roles either on hand or produced during that round is

$$
A(X)=X\cup F(X).
$$

For any two rules $F,G$ the following equivalence holds.

$$
\forall X,\ X\cup F(X)=X\cup G(X)
\quad\Longleftrightarrow\quad
\forall X,\ F(X)\setminus X=G(X)\setminus X.
$$

Remove $X$ from both sides to go right. Take the union with $X$ to go left. The missing information is exactly which roles **already present** were produced again. No prices or resource accounts enter this identity.

In #187 the only changed output is B when the current state is BC. Both networks make A. Only the second makes a new B. Both give $A(BC)=ABC$. The full tables of $A$ agree because the other seven inputs give the same fresh outputs.

| Start at BC | Already present | Fresh output | Present or made | After the originals expire |
|---|---|---|---|---|
| First network | BC | A | ABC | A, then empty |
| Second network | BC | AB | ABC | AB, then AC and AB in turn |

In particular, even knowing the **identities** of all accessible roles for **every** starting group cannot decide persistence here. Counts lose at least as much information. Observing the next round directly would distinguish these networks.

### When the information suffices

Suppose no route producing a role uses that role as an input. For every role $z$, removing $z$ from the starting set then leaves the production of $z$ unchanged. Hence

$$
z\in F(X)\quad\Longleftrightarrow\quad z\in A(X\setminus\{z\}).
$$

The complete access table now recovers the entire renewal map. This requires access observations from **all** starting sets. [#187's four-role example](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/PROBES.md#L45-L68) still has ambiguity with no self-input because loss experiments from one recurring cycle reach only some of those sets. The restriction on experiments is a separate source of ignorance.

### Finite check

I grouped [#187's labelled minimal maps](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/renewal.py#L18-L61) by their complete table of $A$. Within each group I compared the set of starts from which ordinary renewal never reaches empty. An ambiguous table has at least two such sets. These counts are an exploratory calculation made for this review.

| Roles | May an input help make its own replacement? | Minimal maps | Different access tables | Tables ambiguous for survival |
|---|---|---:|---:|---:|
| 2 | Yes | 4 | 4 | 0 |
| 3 | Yes | 536 | 76 | 25 |
| 3 | No | 27 | 27 | 0 |
| 4 | No | 18,317 | 18,317 | 0 |

All maps are monotone, send empty to empty, renew the full set and have no nonempty proper group able to renew all its members in one step. The 25 is a count of **tables**, with no probability attached. Self-input can require partners, as in BC producing B. The table counts give no frequency for living systems.

## How this applies to the superseded draft of #188

[The author's objection to the first draft](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/90e38ce43735d7e928cd15173cdeaf2bc0ea9efc/DIALOGUE.md#L1465-L1470) calls for network evolution and hysteresis. The [subsequent revision](LOOP.md) models activity and changing links directly. The argument below concerns only the first draft, now in the history of the branch. It explains what would be lost if the network were summarized by that measure of access.

[`Route.kept`](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/90e38ce43735d7e928cd15173cdeaf2bc0ea9efc/formalization/ebe-model/EbEModel.lean#L98-L109) treats a held capacity as a route of cost zero. At fixed repertoire and unchanged slack, altering edges **whose destinations are already held** cannot affect `AccessibleWithin` at any budget or `ReachableNow`.

**Argument.** Take any old route. If it uses no altered edge, it still works. Otherwise start again at the destination of the last altered edge. This capacity is held, so the remaining suffix still works from it at zero initial cost. Costs are nonnegative, so the new route costs no more. Reverse the comparison for the other direction. This uses the fixed repertoire along a route. It need not preserve exact route costs, and it says nothing about how a capacity will be replaced.

**One explicit translation.** Represent $X$ by a list without duplicates. Give each role upkeep 1 and set uptake to the length of the list plus the number of roles in the system. This provides the same slack in both networks, enough for one unit per possible output. For each enabled nonempty input group $P\subseteq X$ making $z$, offer a unit-cost edge from each member of $P$ to $z$. Check the entire group when defining the edge. All other edges are absent. This uses [the existing repertoire argument](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/90e38ce43735d7e928cd15173cdeaf2bc0ea9efc/formalization/ebe-model/EbEModel.lean#L52-L73).

All sources of edges are already held. Thus budget zero gives $X$ and every positive integer budget gives exactly $X\cup F(X)$. Under this translation the two examples agree for **every repertoire and every budget**, including current slack. Their edges still differ. The counterexample concerns observations of access. The model can retain the distinction in the edges themselves or by distinguishing present from next-generation targets.

Two smaller checks matter when applying this model.

- [The five-capacity example](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/90e38ce43735d7e928cd15173cdeaf2bc0ea9efc/formalization/ebe-model/EbEModel.lean#L218-L290) already reaches `c` at cost 6 with slack 8. After keeping `b` it reaches `c` at cost 2 with slack 10. This is an efficiency gain and an opening at budget 2. At the actual slack, `c` was reachable on **both** sides. The last theorem establishes reach after the change. The comment that it becomes reachable now overstates the contrast.
- For unchanged uptake, let $d,d'$ be finite minimum old and new route costs, $m$ the added upkeep and $s$ old slack. A change from unreachable to reachable now requires exactly $d'+m\le s<d$. The [two formal implications](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/90e38ce43735d7e928cd15173cdeaf2bc0ea9efc/formalization/ebe-model/EbEModel.lean#L166-L192) retain the relevant budget conditions. The [introductory shorthand](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/90e38ce43735d7e928cd15173cdeaf2bc0ea9efc/formalization/ebe-model/EbEModel.lean#L29-L36) omits them. Saving more than upkeep makes the interval nonempty. For instance, $d=6$, $d'=2$, $m=1$ allows an opening at slack 3, 4 or 5. At slack 2 neither route fits.

These are readings of the statements and a written deduction. [The first draft’s workflow](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/runs/49805893610) passed its own Lean audit. It did not check this deduction.

## A test for one evolving network

Track the old and new instances separately even when their role names agree. At each step record which participants jointly produced each successor, what expired and what changed in the links. A list of individually possible outputs also needs a joint feasibility check if they compete for the same resources.

A useful comparison is to bring two histories back to identical **external conditions** and the same active participants while allowing their retained connections to differ. Observe fresh production. Then selectively erase or restore the changed connection and repeat. If the outcomes differ only while a temporary input is present, persistence of the change has failed. If the connection already worked before the encounter, the history exposed an existing ability. Reversing the external conditions over a range and allowing time to settle separates an establishment–maintenance difference from a short delay.

[The older work on hysteresis](CONTEXT.md#where-the-network-can-carry-its-history) supplies the relevant controls. A resource account can be calculated from observed flows afterwards. There is no need to give the network an internal accountant.

## Reproduce

Run [check_reach.py](check_reach.py) with Python 3.10 or later, passing the path to the [pinned #187 source directory](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/README.md). The script imports that checkout and uses only the standard library. The printed role count is followed by the self-input flag, the map count, the table count and the number of ambiguous tables.

```sh
python3 -B check_reach.py /path/to/research/renewal-timing
```

The check constructs the unit-cost edges, computes reachable targets and verifies the union formula. A second calculation using [truth tables and permanent role blocks](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/test_timing.py#L13-L43) gave the same tables and survival outcomes in all four classes. It iterated each start for $2^n$ steps. With $2^n$ possible states and empty absorbing, any history still alive then has repeated a nonempty state.
