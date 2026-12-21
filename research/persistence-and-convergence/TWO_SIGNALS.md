# Can the first link pay for itself?

[D114 · The conjecture](README.md) · [Run the calculation](check.py)

**After six rounds, a surviving pair has probability $73/74$ of communicating both ways. A starting pair has probability $73/512$ of getting that far.** Both figures come from the same model.

## Work backwards from the task

A sees a bit $x$ and must report $y$. B sees $y$ and must report $x$. Each round brings a fresh pair of independent fair bits. The two partners must answer simultaneously. They may agree on a strategy in advance. A link sends its owner's bit reliably before the answers are due. There are no other signals.

A pair succeeds when both answers are right. For each wiring, score the best pair of local decision rules by its fraction of successes over the four equally likely cases.

| Available links | Best joint score | A strategy attaining it |
| --- | ---: | --- |
| Neither | $1/2$ | Each reports its own bit. Both are right whenever the bits match. |
| A to B | $1/2$ | B knows the answer. A still guesses. |
| B to A | $1/2$ | A knows the answer. B still guesses. |
| Both | $1$ | Each reports the bit received. |

If A has no route from B, the cases $(x,0)$ and $(x,1)$ look identical to A and demand opposite answers. A is right at most half the time, so the pair is right at most half the time. The same argument applies to B. This is the two-person case of the information constraint in [`every_solution_needs_a_route`](../anchored-correctability/lean/AnchoredEvolution/SCAPClock.lean).

The **mutual dependence** is a premise. The **need for two routes** follows from it and the requirement of perfect joint performance. Change B's task to reporting its own bit. The single link from B to A now suffices. This argument concerns access to evidence. It leaves questions of fair contributions and the rules of the commons open.

## Run forwards from no links

At each step choose one of the two directions with equal probability, independently of previous choices. Propose adding that link if absent, or removing it if present. The evaluator knows the exact scores of both wirings and can try the proposal for free. Each wiring gets its best decision rules immediately. There is no bonus for communication.

- **Keep only improvements.** Neither first link raises the joint score. The empty wiring remains empty for ever.
- **Also keep ties.** From empty, either first link is accepted. At the second step the pair completes the exchange or removes the first link, with equal probability. Once both are present the pair rejects either deletion.

In the second case, if the pair can try edits safely, every two steps give a fresh chance of one half to finish. After $2k$ steps the probability of having both links is $1-2^{-k}$. From either one-link start the next edit leads to both or neither, so the same limiting result holds from all four starts.

Even a small price changes the result. Deduct $c$ per link from the score, with $0<c<1/4$. The three values are $1/2$, $1/2-c$ and $1-2c$. Both links together still score highest. The first link now makes the pair worse off, so even the rule that accepts ties stays at empty. Allowing the two links to be tried together would cross that barrier.

## Put survival on the same clock

Return to free links and accept ties. Before each proposed edit, require the pair to solve one fresh case with its current wiring. A wrong joint answer ends that pair's history permanently. The evaluator still knows the exact scores. Only the risk of operating during the search has changed.

Starting empty, the pair must survive twice to make two edits. Each case succeeds with probability $1/2$. Half of those surviving the two cases add the missing link, and half return to empty.

| After two rounds from empty | Probability |
| --- | ---: |
| Both links | $1/8$ |
| Empty and still alive | $1/8$ |
| Lost | $3/4$ |

Pairs with both links now answer correctly for ever under these assumptions. Only the empty, live fraction starts another attempt. After $k$ two-round attempts the probability still waiting is $8^{-k}$. The probability of reaching both links is

$$
H_{2k}=\sum_{j=1}^{k}8^{-j}=\frac{1-8^{-k}}{7}.
$$

| Rounds | Reached both if protected | Reached both while exposed | Exposed, still waiting | Exposed, lost | Both among exposed survivors |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | $1/2$ | $1/8$ | $1/8$ | $3/4$ | $1/2$ |
| 4 | $3/4$ | $9/64$ | $1/64$ | $27/32$ | $9/10$ |
| 6 | $7/8$ | $73/512$ | $1/512$ | $219/256$ | $73/74$ |

In the limit $H_{2k}$ tends to $1/7$. Among survivors the fraction $H_{2k}/(H_{2k}+8^{-k})$ tends to one. The pair with both links is equally reliable in both settings. How often it comes into existence depends on what happens **before it works**.

## Did selection help the pair discover the arrangement?

Run the same proposals and cases, this time keeping every edit regardless of score. Compare this control with the rule that keeps improvements and ties. **Up to the first appearance of both links, the two histories agree exactly.** Every edit available before that moment either ties the current score or raises it. Only after both links exist can the two rules disagree.

| Exposed to failure for six rounds | Ever acquired both links | Alive with both at round six |
| --- | ---: | ---: |
| Keep improvements and ties | $73/512$ | $73/512$ |
| Keep every edit | $73/512$ | $9/512$ |

To check the last cell, take two rounds under the control. A pair starting empty ends with both links with probability $1/8$ as before. A pair starting with both survives the first case for sure, loses one link, survives the next case with probability $1/2$ and replaces the link with probability $1/2$. So its chance is $1/4$. Each starting state is equally likely to end empty as to end with both. From round two onwards, the mass in either live state therefore multiplies by $1/8+1/4=3/8$ every two rounds.

Here selection for performance explains why the geometry **stays**. The supply of edits and the ability to survive the intermediate step explain how it **appears**. A count at round six mixes the two effects.

## What this checks

Run from the repository root with Python 3.10 or later.

```sh
python3 research/persistence-and-convergence/check.py
```

The script enumerates every local binary decision table for each wiring, repeats the calculation with one-way dependence, and propagates exact probabilities for all four wirings and loss. It checks the formulas at every even round through 40, the strict rule and a cost of $1/8$. In the control it tracks every pair that ever reached both links, including those subsequently lost. The limits follow from the geometric series above.

This example isolates the formation of a relation. It grants the task, the set of possible links, reliable messages, an exact evaluator and costless changes in the main calculation. Once a pair has both links it faces no damage to them. Whether a system can pay for search, repair a route, or restore its ability to repair after further change requires a different test. See [D101](../second-loss/README.md) for a case in which the last distinction matters.
