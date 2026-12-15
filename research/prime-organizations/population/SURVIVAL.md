# Can one equally priced alternative change whether a lineage persists?

*D72 · exploratory counterfactual · 15 December 2026*

**Yes, in the branching model below.** Start each population with one regular 17-site network. Every size has a regular ring. Only size 15 has a second option. Switch that one option and leave its probability unchanged. In one case extinction is certain. In the other there is a strictly positive chance of descendants in every generation.

![Compared with the regular ring, one option is cheaper in six losses and ties in nine. The other is cheaper in ten and costlier in five. Only the latter population has a positive probability of indefinite survival.](survival.svg)

We searched near a transition after seeing the [100-generation results](RESULTS.md). The resource interval and the extra layouts were chosen to find a counterexample. This establishes a possibility under specified rules. It says nothing about how often these conditions arise in nature.

## The controlled change

Use the [population design](DESIGN.md) with cap $K=9$ and a harvest parameter in the closed interval

$$
12.250 \le H \le 12.255.
$$

A parent with $n$ sites loses three consecutive positions at random. It proposes one blueprint and has $U H\min(n-3,9)$ work units, where $U$ is uniform on $[0,1]$. It can build zero, one or two complete daughters of that blueprint. Each daughter costs one unit for each body, one per length of boundary and the sum of squared distances to the closest surviving producers. All parents expire. Daughters face independent shocks and harvests on fresh patches.

The odd sizes 7 through 29 are available. Each parent keeps its layout with probability 0.85. It has probability 0.05 each of redrawing at its size, moving down two sites or moving up two. Invalid moves keep the layout. Draw uniformly among the target size's options. At 15 sites this gives exactly the same proposal probabilities in the two cases, even conditional on the parent's type. Every other size has one option.

Use the [edge construction](../ACCESS.md). Reverse the indicated edges of the regular 15-gon, numbered from zero, then sort by direction and close the polygon.

| Additional option at 15 | Reversed edge indices | Mask | Delivery work to copy itself after one contiguous triple loss |
|---|---|---:|---|
| A | 0, 5, 10 | 1057 | 6 cases at 5.338 and 9 at 5.827 |
| B | 0, 3, 6, 9, 12 | 4681 | 10 cases at 5.338 and 5 at 5.956 |

The reversed edges close as a triangle or a pentagon. Both shapes and the ring have diameter $1/(2\sin(\pi/30))$, perimeter 15 and geometric price 7.5 at this scale. The unit-diameter price of each is $15\sin(\pi/30)$. The work to make all bodies and links is 30. The ring requires another 5.827 in deliveries for any of the fifteen losses. Values are rounded for display.

**A never costs more than the ring to copy itself. B sometimes does.** B has lower mean delivery work, and changing layout also has a cost. Survival depends on the whole set of transitions. The calculation charges for each transfer between parents and daughters, including those of different sizes. For the two comparisons we check every fixed choice of which vertex on the extra shape points along the positive horizontal ray. Regular rings are invariant under that relabelling. Reflecting the entire configuration preserves the costs and permutes the uniform shocks. No one can realign a target after seeing the damage.

## What changes in the long run?

At $H=12.25$, with the original vertex convention, the chances of at least one descendant at generation 100 are **2.505% for A and 2.596% for B**. That finite difference alone cannot tell us whether either family can continue indefinitely. The following bounds hold over the whole interval above.

| Available layouts | Probability of descendants in every generation from the 17-site founder |
|---|---:|
| Rings alone | 0 |
| Rings and A | 0 |
| Rings and B | At least 0.028% |
| All 51 exact layouts, original vertex convention | At least 0.027% |

These are lower bounds in the positive cases. Infinite survival means that the family never vanishes. Every individual still dies. The model supplies indefinitely many independent future patches and complete recipes. A shared resource ceiling, correlated shocks, another deadline or the cost of discovering a blueprint could change the conclusion.

## Why the bounds work

Let $q_{ij}$ be the probability of proposing type $j$ from type $i$. For a particular loss, write $C$ for the bill of one daughter and $R$ for the largest possible harvest. Then $p_1=(1-C/R)_+$ and $p_2=(1-2C/R)_+$ are the chances of at least one and at least two daughters conditional on that proposal and loss. Angle brackets average over all starting positions of the loss.

Define the mean offspring matrix $M$ and the map $F$ taking survival probabilities one generation further back by

$$
M_{ij}=q_{ij}\langle p_1+p_2\rangle,\qquad
F_i(s)=\sum_j q_{ij}\langle p_1s_j+p_2s_j(1-s_j)\rangle.
$$

Two daughters share their blueprint. With independent futures, their chance of at least one surviving family is $2s_j-s_j^2$. Thus $F$ is increasing in every coordinate on the unit cube. It also increases with harvest and decreases with bills.

**Extinction.** At the upper harvest endpoint the [checker](certificate.py) supplies strictly positive weights $v$ with $Mv\le 0.9998v$. From type $i$ the expected total weight at generation $t$ is at most $0.9998^t v_i$. Every nonempty generation has weight at least $\min_j v_j>0$. Its probability therefore tends to zero. The same bound holds at all smaller harvests.

**Survival.** At the lower harvest endpoint the checker supplies $0\le v\le1$ with $F(v)\ge1.00003v$. Starting with the all-ones vector, monotonicity gives $F^t(\mathbf 1)\ge v$ for every $t$. The events of reaching successive generations are nested, so their intersection has probability at least $v_i$. The same lower bound holds at all larger harvests. A zero component at size seven is allowed. From the 17-site founder the bound with B is exactly $7015281062/(2500\times10^{10})$ before rounding down for the table.

The interval combines these two one-sided statements. Its endpoints are convenient witnesses. We have not located the exact transitions.

## What to check independently

Run `python3 -B -m population.certificate` from `research/prime-organizations`. The proposed vectors came from numerical iteration. Verification uses only integer intervals and rational inequalities. A mistake in a proposed vector can make the check fail. The proof does not rely on convergence of the iteration.

1. The checker uses the integer masks and directions from [polygons.py](../polygons.py). It computes the side length as $\sin(\pi/(2n))/\sin(\pi/30)$, then reconstructs, centres and rotates each polygon with outward rounding. Each interval endpoint is an integer in units of $10^{-15}$.
2. Machin's identity and adjacent alternating sums bound $\pi$. The sine and cosine polynomials on $[-\pi,\pi]$ have degrees 33 and 32. The remainder is bounded by $4^{33}/33!<10^{-15}$ for both. Integer square roots enclose the normalizing radius.
3. For each delivery, take the minimum over **all** surviving producers separately for lower and upper endpoints. To bound expected numbers from above use lower bills. To bound survival from below use upper bills. Use rational proposal weights, all loss positions and no rounding in the comparisons.
4. The maximum upper ratios $M_i v/v_i$ are below 0.99912 for rings and 0.99976 with A. For positive coordinates the minimum lower ratios $F_i(v)/v_i$ exceed 1.000038 with B and 1.000069 with all layouts. The displayed decimal ratios are only diagnostics. [Tests](test_population.py) also compare the separate floating-point calculation with these geometric enclosures.

The underlying model and proof still need independent review. The certificate checks inequalities for the specified geometry and birth process. It cannot verify the cost law or the availability of the layouts. At zero delivery price the two populations have identical size histories in distribution by the [size argument](RESULTS.md#when-multiplicity-has-exactly-zero-effect).
