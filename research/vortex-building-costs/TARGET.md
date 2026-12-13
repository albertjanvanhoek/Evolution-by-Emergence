# Where the question started

## Pricing a destination

In [the binary-wire model of PR 167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d3045bd77e2e95ac3cb8d4535db533e31b8b1dc7/research/tensor-prices-vortex/BRIDGE.md), local linear maps are free and a purchased wire costs the distance between its endpoints. A label shared at endpoints 0 and 2 can be extended to 1 without increasing its original mean-width price, yet the least additional work is one. The midpoint has no free tap.

Here is another way to recover the exact **single destination** cost. Take any finite metric on the sites. One or more independent shared binary labels have nonempty holder sets $H_i$. Deliver all labels to $z$ while preserving the original copies. Put each site at the auxiliary coordinate $f_z(x)=d(x,z)$. This is a new valuation of the same transaction. The sites cannot physically move.

Every wire of cost $d(x,y)$ receives a value at most that by the reverse triangle inequality. On a line the mean-width price of a shared bit equals the span of its holders. Adding $z$ extends the span from $[\min f_z(H_i),\max f_z(H_i)]$ to $[0,\max f_z(H_i)]$. By additivity and monotonicity this certifies

$$
K\ge\sum_i \min_{x\in H_i} d(x,z).
$$

A wire from each nearest holder attains the bound. Keep only matching values at that holder, retain the original value and deliver the other end. Labels already at the target cost zero. At coincident auxiliary coordinates repeated copies of one label can be inserted or deleted locally. The valuation argument uses the preprint's Theorem 1.1. The equality itself needs no preprint.

**Direct proof.** Across the cut consisting of sites with distance at most $r$ from $z$, crossing wires must number at least the labels with no holder inside that cut. This follows by flattening rank, which multiplies under products and cannot increase under local maps. Integrate over $r\ge0$. Each bought wire contributes $|f_z(x)-f_z(y)|$, and each missing label contributes its nearest-holder distance. This is the same bound.

[target.py](target.py) checks the five discrete examples and three geometric examples from [the earlier run](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d3045bd77e2e95ac3cb8d4535db533e31b8b1dc7/research/tensor-prices-vortex/results/bridge_checks.json). It also repeats the exploratory comparison on three independent labels at four fixed sites. There are $15^3=3375$ ordered nonempty holder assignments, including overlaps and labels already at the destination. For each, the program compares the span increment to the cheapest of 84 wire multisets of up to three wires satisfying all seven cut demands. This is a floating-point consistency check of the cut relaxation. The proof covers all basket sizes.

## Two limits

First, require one label to reach two new vertices of a unit equilateral triangle from the third, on these three sites alone. A connected pair of wires suffices and is necessary by cuts, so the cost is 2. Under **any** Euclidean placement that does not increase wire prices, half the triangle perimeter is at most 1.5. The single-destination equality does not extend to this task.

Second, do not add savings calculated under changing valuations as if they were cash earned under a fixed price. Repricing an unchanged structure for a different future target is not a payment. For instance, adding the midpoint in the first example changes the price of reaching a subsequent site at 1.1 from 0.9 to 0.1. That difference is a potential saving on a particular job. It enters the operating account only if the job is performed and the saving can actually be retained.

This distinction led to pricing both [construction and service](NETWORK.md) on the same network with a single currency. The physical example changes the allowed operations. No theorem converts a tensor price into electrical energy.
