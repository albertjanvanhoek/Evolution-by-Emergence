# Rebuild the same roles before the deadline

*D72 follow-up · 15 December 2026 · mathematical model, open for review*

**At 15 sites, one of the five equally priced layouts costs less than the regular layout to rebuild after six of the fifteen possible three-neighbour shocks. It ties for the other nine. A second production slot removes this advantage.** This result depends on how copies travel and when a new copy can start producing. Equal price alone cannot supply either rule.

![The same three missing roles in two layouts. After mandatory costs, 5.5 units cover only the layout on the right.](rebuild.svg)

The damaged positions are roles 0, 1 and 2 in cyclic order in each layout. The arrows show the deliveries to lost positions. The other twelve roles also get new bodies, produced in place. The longest delivery is shorter on the right. The example uses a budget inside the interval derived below. A common role shock need not be the same physical patch of space.

## 1. Budget and counterfactual

The [design](DESIGN.md) was committed before the comparisons. The analytic extension to all odd sizes, the 15-site repair example, the fixed-location history and the spending comparison below followed the calculations. All are exploratory. [The earlier bypass calculation](REPAIR.md) asked what it costs to serve fewer recipients. Here all original roles have to be back by the deadline.

Take an exact price maximizer of odd size $n\ge5$ and diameter one. All sides have length $s=2\sin(\pi/(2n))$. These are extra assumptions about how work is done.

- After $k$ losses, each of the $n-k$ survivors harvests $h$ units once. Pool the work budget without a transfer fee. No savings carry forward.
- Pay $b$ per body, **including** the bodies made at surviving positions, and $w$ per length for the entire boundary wiring. A copy sent distance $d$ also costs $a d^2$, with $a>0$. This is a declared transport law. The tensor price does not derive $a,b,w,h$.
- Every survivor has the recipe and can make several copies in parallel. In one slot only the original survivors can produce. With a second slot, the first replacements can also produce. There is no extra harvest or idle cost. This intervention lengthens the deadline.
- At the deadline the old generation expires. The new one must have all positions, wiring and production capabilities. A single shortfall ends the history. No births can occur if every producer is lost.

In units of one side-length delivery the available transport work is

$$
B_k=\frac{(n-k)h-nb-wns}{a s^2}.
$$

With one slot and lost set $D$, the exact minimum required transport work in those units is

$$
W(D)=\sum_{i\in D}\min_{j\notin D}
        \frac{\lVert v_i-v_j\rVert^2}{s^2}.
$$

Each lost role needs a delivery and the separate minima are jointly feasible by the parallel-capacity assumption. Success means $B_k\ge W(D)$. With two slots [the code](rebuild.py) tries every first batch, then uses the enlarged producer set for the remaining roles.

This is a best-case feasibility model for a population that replaces itself. Feedstock, recipes, scheduling and access to a common pool are assumed. Costs of maintaining those conditions, travel obstacles, congestion and local control are absent. It does not show that an autonomous material system can implement the schedule.

## 2. Why the third loss is the first interesting one

For one or two losses every lost site has a surviving immediate neighbour. The same holds for any three losses except a contiguous block. A side is a shortest inter-site distance, as proved below. Thus the cost is exactly one per lost site in those cases.

For a contiguous triple centred at $i$, the two outer roles cost one each. The middle role must be supplied across two sides. If the exterior turns of the outer roles are $\theta_{i-1}$ and $\theta_{i+1}$, the shorter of the two chords goes around the larger turn. Write $t_j=n\theta_j/\pi$, a positive integer by the [edge description](ACCESS.md), and $m_i=\max(t_{i-1},t_{i+1})$. Then

$$
W_i=2+4\cos^2\!\left(\frac{\pi m_i}{2n}\right).
$$

With two slots, produce the outer roles first. One can supply the centre in slot two. Three side-length deliveries attain the lower bound of three for **every** triple. A linear price $a d$ gives $2+2\cos(\pi m_i/(2n))$ for one slot in units of $a s$, retaining the ordering. The comparison works for any common strictly increasing distance charge with zero charge at zero.

### Why a more distant producer cannot undercut the chord

For any boundary edge $uv$ of a maximizer there is a vertex $z$ with $|z-u|=|z-v|=1$. Indeed the corresponding edge of the regular difference body is the translate $[u-z,v-z]$ and both endpoints lie on the unit circle. Each vertex therefore has an antipode at distance one.

Fix a site $x$ and such an antipode $y$. Along either boundary arc from $x$ to $y$, distances to $x$ are nondecreasing. To see this, orient an edge $uv$ along that arc. Its opposite vertex $z$ cannot lie strictly inside the arc from $x$ to $y$. Otherwise a diameter from $z$ to an interior endpoint of the edge would have four distinct endpoints with $xy$ and would not cross it. Two such disjoint diameter segments are impossible. The two diagonals of their convex quadrilateral would have a combined length strictly greater than two, by the triangle inequality at their intersection. This contradicts diameter one.

The perpendicular bisector of $uv$ meets the boundary at its midpoint and $z$. Hence $x$ is on the side of $u$ or on the bisector, giving $|x-u|\le |x-v|$. This proves the monotonicity on each arc. In particular a closest surviving producer occurs among the first survivors encountered in the two directions around the boundary, and no distinct positions are closer than a side.

## 3. What factorization buys under this rule

**Proposition.** Among exact planar price maximizers of odd size $n\ge5$, a nonregular layout that weakly improves on the regular one for every loss of at most three roles and strictly improves for some exists exactly for composite $n\ge15$. This statement assumes one production slot and the cost and capacity rules above.

**Proof.** The regular polygon has all $t_j=2$. An alternative can cost more on a triple exactly when both outer turns equal one in these units. It is cheaper whenever either turn exceeds two. Therefore the exact test is whether two ones occur two places apart in the cyclic list. Every nonregular optimum has at least one turn above two, since the mean is two and an equilateral equiangular polygon is regular.

For odd composite $n\ge15$ let $p$ be its smallest prime factor and $q=n/p\ge5$. Reverse the $p$ regular edge vectors with indices $0,q,\ldots,(p-1)q$. They sum to zero. This uses the [least possible number of reversals](ACCESS.md). In each angular period of $2q$ units the even directions lose zero and gain the odd direction $q$. Sorting gives one gap of four where zero was removed, two adjacent gaps of one where $q$ was inserted, and all other gaps two. The period contains $q$ turns. Since $q\ge5$, no two ones are two places apart, including across periods. Each of the $p$ fours improves exactly two triples, with no overlap. Hence **$2p$ out of $n$ contiguous triples get cheaper**, and all other shocks of up to three roles tie.

At nine sites the only alternative has repeating turns $(4,1,1)$, with ones two places apart across blocks. The [exact census](census.csv) checks both classes, also obtained directly from the three independent groups of three bits in the closure equation. For odd primes there is no distinct exact optimum. This proves the claim.

**Worst-case limit.** No optimum strictly improves the worst triple cost. If $h_+$ turns exceed two, at least $h_+$ ones must offset the excess. Since $n$ is odd, $2h_+<n$. Each high turn helps only two centres, leaving a centre with $m_i\le2$. Thus the regular worst cost is minimal, and the constructed layouts tie it. In particular, if every triple remains possible each cycle, these layouts do not lower the budget for guaranteed persistence.

**Size of the effect.** For the construction, the budget interval giving extra successes is

$$
2+4\cos^2(2\pi/n)\ \le B_3 <\ 2+4\cos^2(\pi/n).
$$

Its width is $4\sin(3\pi/n)\sin(\pi/n)$, asymptotic to $12\pi^2/n^2$ in side units. At fixed diameter the absolute width is smaller by the factor $a s^2$, hence of order $n^{-4}$ for fixed $a$. If three sites are drawn uniformly without regard to adjacency, the improved fraction is $2p/\binom n3$. Both effect size and shock distribution matter.

## 4. Same marginal shocks, different histories

At 15 sites the construction reverses directions 0, 5 and 10 (mask 1057). There are six costs of 5.338261 and nine of 5.827091 for a contiguous triple. The regular layout always costs 5.827091. Choose $B_3=5.5$ after inspecting that interval. For example, set $a=b=w=1$ and $h=(15+15s+5.5s^2)/12$ in both layouts.

| One-slot history at 15 sites | Regular | Mask 1057 |
|---|---:|---:|
| One uniformly located contiguous triple | 0 | 6/15 |
| Fresh independent uniform block for ten cycles | 0 | $(6/15)^{10}\approx0.000105$ |
| Draw one uniform block once, repeat it for ten cycles | 0 | 6/15 |
| Draw one uniform block once, repeat it forever | 0 | 6/15 |

These are survival probabilities under the stated probability laws. A fully restored generation resets the system. If each cycle independently succeeds with probability $u$, survival through $T$ cycles is $u^T$. With the same block repeated and the same budget, the first outcome repeats. Both protocols have the **same marginal loss distribution every cycle**. For independent uniform blocks the probability of lasting forever at this budget is zero in both layouts. With two slots both survive every listed history because $5.5\ge3$.

The 6/15 statement means six possible persistent patterns among fifteen. It assumes no worsening wear, no extra uncertainty and exact replacement. It cannot be read as a real robot survival estimate.

## 5. Checks that push against the result

- **Nine sites.** Draw any three positions uniformly. Of 84 triples, 75 cost three in both layouts. The remaining nine cost 5.532089 in the regular layout. The alternative has six costs of 4.347296 and three of 5.879385. At $B_3=5$ survival over ten independent cycles is about 32.2% versus 69.5%. At $B_3=5.7$ it is 100% versus 69.5%. The ranking reverses.
- **Twenty-one sites.** The two shapes with identical one-site [bypass histograms](REPAIR.md) still differ under full replacement. Among 21 contiguous triples, mask 148617 costs 5.801938 for nine and 5.911146 for twelve. Mask 313747 costs 5.801938 for twelve, 5.911146 for six and 5.977662 for three. Neither dominates. Two slots remove the difference.
- **Precision.** The arithmetic existence statement concerns exact equal-price layouts. Compressing a prime-sized polygon perpendicular to one diameter preserves that diameter, changes the price and weakly shortens every delivery. If approximate prices suffice, improvements can occur at prime sizes too.
- **What the comparison identifies.** A paired change of layout at fixed size can change success. Prime size limits the menu of exact layouts. There is no general causal estimate of the effect of primality on survival.

The [complete threshold table](rebuild.csv) gives counts of shocks for every distinct cost in the tested protocols. A budget covers all rows for the same protocol whose cost is at most that budget. The two illustrative nine-site budgets and the fifteen-site budget are examples selected to show the intervals. Differences were computed over every shock, without sampling.

See [MOTION.md](MOTION.md) for what it costs to *get to* a layout in the first place.
