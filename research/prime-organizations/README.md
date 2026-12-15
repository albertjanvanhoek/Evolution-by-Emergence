# How many organizations have the same price?

*Research note · 15 December 2026 · D72 · open for independent review*

At 13 sites there is one optimal shape. At 15 there are five. At 17 there is one again. Yet the price rises smoothly across all three sizes. **Arithmetic changes how many ways there are to attain the price. It also constrains which of those ways can be reached from one another under a specified rule.**

Here an organization means an unlabelled arrangement of sites in the plane. Translations, rotations and reflections count as the same shape. All sites share one binary index, and the largest separation is one. We ask for the **largest** geometric price across placements. The [December tensor preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) assigns this index half the perimeter of its convex hull. This gives 1.5 on the unit equilateral triangle. Maximizing a resource requirement is quite different from optimizing survival.

## What is established

For **odd** site counts $n\ge3$, the maximum is $n\sin(\pi/(2n))$, approaching $\pi/2$. Exactly one shape attains it if and only if $n$ is prime. This is classical [Reinhardt polygon geometry](https://arxiv.org/abs/1203.4107). Six and ten show why the odd-size restriction matters. Both are composite and have just one optimal shape.

The reason is visible in the boundary. Begin with the edge vectors of a regular polygon. Reverse a subset and sort the vectors by direction. They close again precisely when the reversed vectors themselves sum to zero. At a prime size the only choices are none or all, which give congruent shapes. At 15, every fifth vector forms a closed triangle. Reversing those three changes the shape and keeps the price. In fact all optimal shapes at a fixed odd size have identical projection widths in **every** direction after alignment.

**Exactness matters.** Give the price any positive tolerance and every odd size, including a prime, has infinitely many near-optimal shapes. Compress the regular polygon a little perpendicular to one of its diameters. That pair still spans one unit, and the price changes continuously. A physical prediction would need a way to tell nearby shapes apart.

## What we derive here

Allow a step to change at most $k$ of those edge directions. Require an optimum at each endpoint. Count a shape as reachable if some finite sequence of allowed steps leads to it from the regular shape.

![All five optimal 15-gons. Four connect by steps reversing three directions. The fifth needs five.](fifteen.svg)

At 15 sites, the solid links reach four shapes. The dashed link makes the fifth accessible. The lines inside the polygons show the pairs at unit distance. The links **between** polygons represent changes of shape. The number of reversed vectors is an explicit mathematical choice. Moving even a few vectors could involve many sites.

**For odd composite sizes the smallest prime factor sets the first possible change. The largest prime factor sets the threshold for reaching every optimum when the size has at most three distinct prime factors.** For more factors we establish the lower bound on that threshold. [Proof and constructive procedure](ACCESS.md).

| Sites | Maximum price | Distinct shapes | Reachable with 3 reversals per step | Least budget to connect all |
|---:|---:|---:|---:|---:|
| 3 | 1.500000 | 1 | 1 | 0 |
| 9 | 1.562834 | 2 | 2 | 3 |
| 13 | 1.566977 | 1 | 1 | 0 |
| 15 | 1.567927 | 5 | 4 | 5 |
| 17 | 1.568562 | 1 | 1 | 0 |
| 21 | 1.569332 | 10 | 9 | 7 |
| 25 | 1.569763 | 4 | 1 | 5 |
| 27 | 1.569910 | 23 | 23 | 3 |
| 45 | 1.570477 | 777 | 612 | 5 |
| 105 | 1.570738 | 559,285,120 | 245,492,244 | 7 |

The [small census](census.csv) enumerates all odd sizes from 3 to 45. For 105 we count by symmetry. A single shape already connects to itself at budget zero.

### The case worth checking independently

At $105=3\times5\times7$, a budget of five reaches 436,193,013 shapes. Seven reaches all 559,285,120. Among all shapes, **313,766,796 have no nontrivial rotational symmetry**. [Hare and Mossinghoff](https://arxiv.org/abs/1405.5233) established a lower bound of 249,597,286 for this last count, leaving the exact value open in that paper.

[The 105-site calculation](COUNT105.md) gives a candidate exact value with two reproducible integer computations. One groups the sites into seven layers of fifteen, the other into five layers of twenty-one. Both use the same geometric correspondence. An independent reviewer should check that correspondence and the symmetry quotient, and audit the literature before any novelty claim.

[A direct check](parts105.py) also recovers all eight published subcounts for largest parts 20 through 27, covering 45,713 sporadic shapes. This checks a subset of the full count.

### How many alternatives can a small reversal budget reach?

At 195 sites five reversals per step reach 99.40110% of the optima. Yet over three quadrillion remain inaccessible. For sizes $3\times5\times r$ with increasing prime $r$, the accessible fraction tends to zero with three reversals and to one with five. Reaching every shape still requires $r$. [Proof for any three distinct odd primes](LARGER.md).

## What this tells us about rebuilding

Two nine-site shapes have the same price. In a model with divisible wire capacity, restoring the missing role at its original site costs exactly the same in both. If the task is to bypass the lost site, a tight budget can favour the triangle-based shape and a larger one can favour the regular shape.

At 21 sites two different shapes agree on **every** single-site bypass budget under uniform loss. Lose two neighbours together and a budget of 0.21 handles 3 of 21 pairs in one shape and none in the other. The difference lies in which turns sit next to each other. [Derivations, assumptions and proposed fixed-role test](REPAIR.md).

This is a way to ask what a price fails to reveal about a structure. It leaves the energy and self-production questions in [PR 167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167) and [PR 176](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/176) open.

### Full replacement under a deadline

The [follow-up design](DESIGN.md) keeps every role mandatory. Survivors harvest once and build a whole new generation before they expire. Charge for all bodies, all boundary wiring and squared travel distance for each delivery. In this model, given one production slot, **every odd composite size from 15 upward has an equally priced shape that never costs more than the regular polygon to rebuild after up to three losses and sometimes costs less**. The first possible difference is three consecutive losses. With two slots the advantage disappears because replacements can help.

![Same losses at 15 positions. The budget of 5.5 covers the three-reversal shape only.](rebuild.svg)

At this budget the alternative survives six of fifteen possible contiguous shocks. If the same uniformly chosen block is lost every cycle, its chance of persisting indefinitely is 40%. If an independent block is chosen each cycle, that chance is zero. [Proof, exact thresholds and limiting assumptions](REBUILD.md).

[Changing shape also costs work](MOTION.md). At 15 sites the five-reversal target is the cheapest to reach from the regular shape under squared travel. The three-reversal target costs almost three times as much to reach directly. The reversal count alone cannot price motion. These are consequences of explicit transport and capacity assumptions. They do not establish that physical robots can execute the schedule.

### What happens when size itself can change?

Start with one regular 17-site network. Let daughters inherit their layout or occasionally change size or shape. Every parent must pay for its entire next generation. Only at 15 sites is there an extra layout. **Exchanging one equally priced option for another changes whether extinction is certain** under the specified branching process at cap 9 and harvest parameter 12.250 to 12.255.

![One extra option at 15 sites changes the chance of indefinite survival from zero to at least 0.028 percent.](population/survival.svg)

The [counterfactual and proof](population/SURVIVAL.md) use the same size proposals and the same number of layouts in both populations. The resource interval was chosen after exploring the model. The survival bounds assume independent future patches for complete daughters.

The broader [planned comparison](population/DESIGN.md) found **no robust preference for composite sizes**. After 100 generations, averaging over 19 resource caps, exact alternatives raise the composite share by 0.19 percentage points relative to regular rings. Giving every size the same three construction rules lowers it by 0.72 points. With free delivery, changing the number of exact layouts alone leaves the entire process of sizes unchanged. [Results, proof and reproducible tables](population/RESULTS.md).

### Under a shared ceiling

With one shared resource flow instead of a fresh patch for every daughter, every population settles at one daughter per network on average. The extinction-versus-survival contrast above becomes a 0.08% difference in how many networks the flow carries. A price on holding a choice among layouts in common outweighs the small gain from having alternatives, unless few producers must know the choice. [Design, results and limits](ceiling/README.md) (D75).

## Reproduce

From the repository root with Python 3.10 or later, standard library only, run

```sh
cd research/prime-organizations
python3 -m unittest -v
python3 polygons.py
python3 count105.py
python3 check105.py
python3 parts105.py
python3 -c 'from count105 import family; family()'
python3 rebuild.py
python3 repair_figure.py > /tmp/ebe-rebuild.svg
python3 figure.py > /tmp/ebe-fifteen.svg
python3 -m population.report /tmp/ebe-population
python3 -m population.certificate
python3 -m population.figure > /tmp/ebe-survival.svg
```

[polygons.py](polygons.py) prints the census. It uses cyclotomic divisibility for closure, groups words under all congruences, computes minimum distances between groups and searches the resulting graph. Each turn is an integer multiple of $\pi/n$, so even the count of distinct one-site histograms is exact. The census uses floating point only for displayed prices. The separate distance checks and transport calculations also use floating point. The search grows exponentially. Use the dedicated [first](count105.py) and [second](check105.py) counts for 105.

[test_polygons.py](test_polygons.py) checks the census, both large counts, the nine- and 21-site witnesses, and sample three-axis paths generated by [reconfigure.py](reconfigure.py). The sampled paths check the construction. Exhaustive traversal at 105 is unnecessary for the count. [figure.py](figure.py) draws the graph directly from the five computed classes.

[test_rebuild.py](test_rebuild.py) checks full restoration across shocks, both timing assumptions, the large-part counts and the movement comparisons. [rebuild.py](rebuild.py) prints the [thresholds](rebuild.csv). [repair_figure.py](repair_figure.py) draws the matched shock. The family command prints the [larger counts](family.csv).

These are mathematical arguments and reproducible computations. They have not been formalized in Lean, independently reviewed or tested against a physical system.
