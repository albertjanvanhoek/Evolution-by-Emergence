# How fast does a capacity become available?

Imagine watching two hospitals acquire exactly the same services, in the same order, on the same dates. You even know how many other activities each team supports. Someone proposes reorganizing the work for the next hospital. Would the change help?

In one small network below it brings **eight** services online by round two instead of six. In another it leaves only **four**. The entire record of what became available agrees. What differs is **which method made which service possible**.

[Try the two networks](explore.html) by downloading the HTML file and opening it locally. Switch between A and B at nine slots, then move one connection or lower the budget. The [proof guide](PROOFS.md) links to the four Lean modules and gives the reproduction commands.

This is a constructed possibility (D110). [D108 / #205](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/205) calls the organization of accessible moves *geometry*. [D109 / #206](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/206) asks when a particular shared upgrade arrives under different funding rules. Here we fix a list of functions and ask how the organization of present work changes the rate at which that list becomes available. All times and costs below are model quantities.

## Two clocks

A round is one opportunity for a batch of work. All rounds last equally long. A completed function stays available. It can enable other work from the next round onward. The second clock ticks **once per distinct function acquired**. Four methods of producing the same service give one service tick. A method can itself be a function worth tracking. We report final services separately so that adding intermediates cannot by itself count as better service.

Let $S_t$ be the set already available after $t$ rounds. Write

$$
C_t=|S_t|,\qquad v_t=C_{t+1}-C_t,\qquad a_t=v_{t+1}-v_t.
$$

Before a round, $F_t$ is the set of distinct functions that can be completed now but are still missing. We have $k$ parallel slots. Each completion uses one slot and we fill every usable slot. The batch of $v_t=\min(k,|F_t|)$ completions makes $u_t$ **previously unavailable offers** ready. Count joint effects once. Exclude anything already available or already offered.

Suppose adding a function never withdraws an offer. Then the next round inherits every unfinished offer and adds the new ones. Lean proves

$$
v_{t+1}=\min(k, |F_t|-v_t+u_t),\qquad
a_t>0\quad\Longleftrightarrow\quad v_t<k\ \text{ and }\ u_t>v_t.
$$

The first condition is spare capacity to do work. The second is a property of the dependencies and this batch. If either fails there is no immediate increase at the same budget. If neither round hits the limit, $a_t=u_t-v_t$. When there is a backlog, a round can open very little new work and still be followed by a full round.

In the special case where any one incoming edge is sufficient and all offers fit, **the first arrival of a function is its shortest directed distance from the starting set**. Speed counts how many functions lie in the next distance layer. This connects the two clocks to #205. A general rule may instead require several prerequisites together. With two keys that can both be made in round one, starting with either key alone saves no time on the target. Starting with both saves one round. The time value of the first key depends on what else is present.

## Same stock and speed, opposite acceleration

One seed enables four early methods. Each offers two out of eight services. The first method also offers a gate. The gate enables four late methods, each covering the six services its early partner leaves out. One supplier suffices for a service. There are 18 functions and 41 edges. Each service always has four incoming edges. Each labelled node has the same in-degree and out-degree in both arrangements.

In **overlap**, the four early methods all offer the same two services. In **spread**, they offer four disjoint pairs. With nine slots, every offer fits.

| After round | Functions, overlap | Functions, spread | Services, overlap | Services, spread |
|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 0 |
| 1 | 5 | 5 | 0 | 0 |
| 2 | 8 | 14 | 2 | 8 |
| 3 | 12 | 18 | 2 | 8 |
| 4 | 18 | 18 | 8 | 8 |

At round one even the identities of the five available functions agree. Both just acquired four. One batch has opened two services plus the gate. The other has opened eight plus the gate. The next speeds are **3 and 9**, giving accelerations **−1 and +5**. No rule seeing just the first two stocks, degrees by label and slot count can always predict the sign. Reducing the budget to four turns +5 into zero.

Six services arrive two rounds sooner, saving twelve service-rounds of waiting. If one of the eight services is needed with equal probability, the chance it is ready by round two rises from 1/4 to 1 and the mean wait falls by 1.5 rounds. The probability here comes entirely from the assumed choice of service. The network runs deterministically.

More generally, for a fixed catalogue $U$ containing the observed stocks, let $W_H(f)$ count dates $0,\ldots,H-1$ on which $f$ is missing. Under retention this is its arrival time capped at $H$. Counting the same function–date pairs two ways gives

$$
\sum_{t=0}^{H-1}|S_t|+\sum_{f\in U} W_H(f)=H|U|.
$$

This explains why the final inventory misses a benefit, and why a later slowdown may record early success. Spread has zero additions in round four because it has finished. The measured gain depends on which functions matter and when they are needed. Redundancy could protect against failures, which are absent here.

## Can the network use what it observes?

Give the network a pilot project. It stores one bit, whether fewer than eight services arrived by round two. A later project starts again from the seed. If the bit is set, each team applies a fixed local rule to its assignments for that project. Otherwise the assignments stay put. Specifically, number teams $i=0,\dots,3$ and services $j=0,\dots,7$. A change sends $j$ to $j$ XOR $2i$ in row $i$. The late partner again covers the complement. Applying the change twice restores the original.

On the narrow family above, with the four service pairs relabelled by a common XOR shift, the change swaps overlap and spread. If the later project preserves the pilot's type, feedback delivers all eight services in two rounds. If it reverses the type, the same feedback needs four. The sensor, memory and possible action are supplied. The bit is computed from what happened.

Compare two equally weighted pilot types, using the same shifts and reversals in both. Any schedule fixed without the pilot result averages three rounds per later project across this pair. It may win in one world. Both approaches pay for the pilot. Charge feedback a setup cost $c$ and upkeep $h$ per later project. With $n$ later projects, $f$ of the opposite type to the pilot and a price $p$ per round, **feedback strictly lowers average cost exactly when**

$$
c+nh+2pf<pn.
$$

For $p=10$, $c=12$, $h=2$, one stable reuse costs 34 against 30. Four reuses cost 100, 120 or 140 with zero, one or two reversals respectively, against 120. A shortcut can save time and still cost too much. If either member of a pair related by the reassignment is equally likely whatever the bit, the action merely swaps their scores. It has zero average benefit even before charging for it.

## When the whole history is insufficient

Allow each early method to supply **any** two services. A and B below have identical labelled stocks at every date without intervention, including after both have finished. The graphs also agree on every labelled degree. In a repeat of each project the very same reassignment has opposite effects.

![Two networks each deliver six services by round two. The same change reduces A to four and raises B to eight.](reorganization.svg)

Lean proves that **no decision rule using that entire passive record and the degree list can always choose the better of these two actions**. The record leaves out which dependencies overlap. A description of the assignments, or a suitably informative intervention, can distinguish the worlds. This limit concerns observations of the stated kind. It says nothing against forecasting from richer data.

How special are the witnesses? The Python check enumerates all $\binom{8}{2}^4=614{,}656$ assignments of unordered pairs to four labelled teams. Use nine slots, repeat exactly the same assignment as in the pilot, and score services by round two. The baseline keeps the wiring. Costs are excluded here.

| Decision on the repeat | Better | Same | Worse | Sum of service gains |
|---|---:|---:|---:|---:|
| Always reassign | 207,740 | 199,176 | 207,740 | 0 |
| Reassign when pilot coverage is below eight | 207,740 | 201,608 | 205,308 | +6,912 |
| Simulate both from the wiring and take the better | 207,740 | 406,916 | 0 | +294,216 |

The simple rule's advantage almost disappears even with perfect repetition. The last row is a benchmark with exact knowledge of the wiring and dynamics. Its advantage by construction is the option to abstain when the change would hurt. These are counts of designs, with no claim about how common they are in society.

With imperfect simulations, suppose the model can understate the existing score by at most $\varepsilon$ and overstate the alternative by at most $\varepsilon$. A predicted gain strictly exceeding the opportunity cost **plus** $2\varepsilon$ then guarantees a net gain. Equality can give a tie. The error bounds need separate evidence.

## Can acceleration last?

With retained functions and a stationary rule completing all offers, a fixed finite catalogue is exhausted or stuck within $|U|-|S_0|$ rounds. Even an infinite catalogue cannot support strictly rising integer speeds forever under a fixed slot limit. After $H$ consecutive increases, at least $v_0+H$ slots are needed. Acceleration can resume later.

A construction shows what can suffice. Start at $(0,0)$ on an unbounded grid. Each acquired point offers its neighbours one step right and one step up. By round $t$ the network has exactly the points with $i+j\le t$. Its next layer contains $t+2$ points. Suppose each retained function supplies one usable slot per round after maintenance, with one additional outside slot. Lean verifies the budget covers each layer and

$$
C_t=(t+1)(t+2)/2,\qquad v_t=t+2,\qquad a_t=1.
$$

Freeze the initial two slots and the first two speeds become 2 and 2 instead of 2 and 3. This separates making more work possible from supplying the means to do it. The model assumes an unbounded set of targets and that retained work can finance later work. Neither follows from interdependence alone.

## What to measure next

For a real service network, specify the service, quality threshold, price ceiling and deadline in advance. Record which inputs are jointly necessary, which are substitutes, when each is ready and how many jobs can actually run together. Test the predicted effect of a specific change on a later project, including setup, upkeep and losses elsewhere. Compare predictions from service histories alone with predictions that also use the dependency map. A map that fails to improve those forecasts after costs would count against its practical value here.

The results establish possibilities and limits within chosen rules. They do not establish that more functions imply greater welfare, that all useful functions persist, or that a network will discover how to improve its own learning.
