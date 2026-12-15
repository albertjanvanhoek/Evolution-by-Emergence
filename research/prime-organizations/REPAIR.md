# Can a failure distinguish equally priced shapes?

Take the optimal odd polygons of [ACCESS.md](ACCESS.md). Keep the original coordinates and units after a loss. A change in the set of recipients changes the task. We therefore separate three questions.

1. How far does the **geometric price** fall when a site is dropped?
2. How much **new wire capacity** must be bought to serve the remaining sites if the old capacity between survivors stays usable?
3. What if the failed role must be **restored at the same site**?

Only the last two require a procurement rule. None models energy harvesting, recursive self-production or survival.

## Geometry alone

Every side has length $s=2\sin(\pi/(2n))$. At vertex $i$ let $\theta_i$ be the exterior turn. The two sides combine into a chord of length $2s\cos(\theta_i/2)$. Deleting the vertex reduces the price by

$$
\Delta_i=H(S)-H(S\setminus\{i\})=s[1-\cos(\theta_i/2)].
$$

This also holds for a triangle with the two survivors treated as a segment. The turns average $2\pi/n$. Since $1-\cos(\theta/2)$ is strictly increasing and strictly convex for $0<\theta<\pi$, only the regular shape minimizes both the largest drop and the uniform mean drop among price maximizers. The first assertion uses the maximum turn. The second uses Jensen's inequality.

The ordered drops determine the shape up to congruence, since each gives its turn and the side length is known. Discarding the order can lose information.

## An explicit wire budget

Here is a separate model motivated by the tensor question. Buy nonnegative, divisible capacities $c_{ab}$ between pairs of sites at Euclidean cost $\sum c_{ab}|a-b|$. Every nontrivial cut of the recipients must carry total capacity at least one. All available sites are recipients. No relays, additional resources or refunds appear. Assume the loss occurs before the capacities are used.

For recipients in convex position the exact optimum of this model is $H$.

- **Lower bound.** Project onto any direction. For almost every position between the extreme projections, a line normal to this direction separates the recipients into two nonempty sets. Integrating the cut constraint over positions shows that the sum of capacity times absolute projected edge length is at least the projected width. Integrating over a half-turn gives twice the cost on the left and the hull perimeter on the right.
- **Construction.** Put half a unit on every boundary edge. Each cut crosses at least two of these edges. For two survivors use two parallel halves on their one segment.

The model has an asymptotic tensor interpretation. For a graph of independent binary pair resources, [Vrana and Christandl, Theorem 1 and §3](https://arxiv.org/abs/1603.03964) give the minimum cut as the asymptotic rate of shared GHZ bits under stochastic local operations and classical communication. Clear denominators for rational capacities, take many copies and divide back. In particular a cycle of unit edges achieves rate two asymptotically. This interpretation allows success probabilities to become very small. It supplies no one-shot delivery guarantee, reliability level or engineering energy cost. It also supplies no upper bound for the full simultaneous-error setting of the [December preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026).

A useful control is the purchase of whole binary wires for one exact copy. A connected graph suffices via a spanning tree and local equality maps, and a disconnected graph fails a cut. The unit triangle then costs two. This explains why the resource and time assumptions matter.

## Bypass and restoration give different answers

Start with the half-capacity boundary cycle. Lose a site and its two incident links. The surviving stock has value $H-s$. Serving the survivors costs at least $H-\Delta_i$ in total, so one must buy at least $s-\Delta_i$. Buying half a unit along the exposed chord attains this bound. Hence the exact **bypass** cost is

$$
b_i=s-\Delta_i=s\cos(\theta_i/2).
$$

For any set of losses with at least two survivors, complete the cycle in the original cyclic order. The missing half-edges cost exactly the survivor price less the retained stock, by the same lower bound and construction.

For **same-site restoration**, the target again costs $H$ in total. Restoring the two missing halves attains the lower bound of $s$ new expenditure for every shape and every lost vertex. This comparison holds the recipient set fixed. Charging a fabrication cost for the lost device would require another assumption.

Two deductions for bypass with one loss follow immediately.

- The regular polygon **minimizes the worst cost** but **maximizes the average cost** under uniform failure. Each nonregular shape has a smaller minimum turn and strict Jensen inequality gives the mean comparison.
- All nonregular maximizers have exactly the **same worst cost** $\sin(\pi/n)$. Their turns are positive integer multiples of $\pi/n$ by the signed directions, with mean two in those units. A nonconstant list must contain a one. The regular worst cost is $s\cos(\pi/n)$.

## Nine sites and the effect of budget

Both shapes have price 1.562833599. The second arises by reversing directions 0, 3 and 6. The triangle in its diameter graph records unit distances. Only the boundary cycle carries capacity in this example.

| Shape | Exterior turns | Largest price drop | Mean bypass | Worst bypass | Restore any site |
|---|---|---:|---:|---:|---:|
| Regular | 9 × 40° | 0.020945 | 0.326352 | 0.326352 | 0.347296 |
| Triangle-based | 3 × 80°, 6 × 20° | 0.081252 | 0.316695 | 0.342020 | 0.347296 |

The largest price drop in the second shape is 3.879 times as large. That ratio has no direct interpretation as a ratio of repair costs.

For a uniformly chosen loss, a bypass budget of 0.30 covers 3 of 9 cases in the second shape and zero in the regular shape. At 0.33 the same comparison becomes 3 of 9 against 9 of 9. These budgets illustrate the crossing. They were chosen after deriving the costs. Neither shape can restore the failed role for either budget.

## Twenty-one sites and the effect of location

Ten optimal shapes give only nine distinct histograms of one-site costs. Here is the collision. Digits are consecutive exterior turns in units of $\pi/21$. Repeat each block three times. Mask integers use bit zero for direction zero.

| Shape | Mask | Repeated block | Adjacent pairs affordable at 0.21 |
|---|---:|---|---:|
| A | 148617 | 3231221 | 0 of 21 |
| B | 313747 | 3321212 | 3 of 21 |

Each has six ones, nine twos and six threes. Under uniformly chosen single loss **every possible budget** gives the same coverage in both shapes. The cyclic order differs. Only B has consecutive threes.

For two adjacent losses with successive exterior angles $a,b$, the bypass is half a chord spanning three original sides. Summing the three edge vectors gives

$$
b_{i,i+1}=\frac{s}{2}\sqrt{3+2\cos a+2\cos b+2\cos(a+b)}.
$$

A pair of threes costs 0.209389. The next cheapest pair in these shapes costs 0.213723. Hence the separation holds throughout an interval around 0.21. All pairs here are adjacent along the boundary and chosen with equal probability. The example tests sensitivity to location with a changed set of recipients. Full restoration after losing any adjacent pair costs $3s/2$ in either shape.

## Proposed test in EbE

Hold the original roles fixed. Specify which processors, stored instructions, links and matter are lost and what the survivors can actually build before a deadline. Use identical input histories and disturbances for the two layouts. Record whether all roles and the capacity to repeat the repair are restored before the next cycle, with all work charged. Include the equal-cost same-site model as a control. If adding those physical constraints leaves equal recovery probabilities, the geometric multiplicity alone has supplied no survival advantage. This is a proposed test, independent of the simulations in [PR 176](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/176).

[The follow-up](REBUILD.md) adds an explicit full-generation transport rule and compares two deadlines. The equal-cost result here concerns wire procurement alone. The extra cost there is delivering the bodies.
