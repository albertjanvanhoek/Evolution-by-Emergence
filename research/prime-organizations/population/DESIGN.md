# Can repeated rebuilding select network sizes?

*D72 · 15 December 2026 · design recorded before the population calculations*

The [fixed-role examples](../REBUILD.md) and [geometric census](../census.csv) are already known. The same investigation proposes and implements this comparison. This is a deterministic exploration of a mathematical model. An external test and an independent reviewer would still be needed.

## Question and decision rule

Allow heritable size changes. Do nonregular geometries shift the fraction of descendants at **odd composite sizes** beyond what the same budgets and size changes do with regular rings alone? Does the direction survive when all sizes have the same number of design options?

Primary contrast at generation 100, in percentage points, is the share of networks at composite sizes with the exact catalogue minus the share with regular rings only. Compute it separately at each integer resource cap from 8 to 26 inclusive, then take the unweighted mean of those 19 differences. Give each environment the same weight. Report the full range and individual sizes. Also report growth and survival, including when a share describes a dying population.

A positive mean is an effect in this model. Call the **direction robust across the chosen controls** only if it stays positive with an equal menu for every size, with a different scale convention, with both alternative harvest rates and when starting from a common prime-sized founder. A sign reversal rules out that robustness claim. A zero transport price in the exact catalogue must reproduce the matched regular result to numerical precision. No significance tests. A shift in this finite collection cannot establish universal selection for composite sizes.

## One generation

1. A parent has $n$ sites in boundary order. From a uniformly chosen start, three consecutive sites are lost. Each surviving site can fabricate in parallel and holds the recipe. No old body or link survives the deadline.
2. Before checking affordability, the parent proposes **one** blueprint. With probability 0.85 inherit unchanged. With probability 0.05 each, redraw at the same size, propose size $n-2$, or propose size $n+2$. A proposal outside the range becomes exact inheritance. For a redraw or valid size change, draw uniformly among the target size's options. No choice uses the shock, a growth estimate or the size's primality. There is no fallback to a cheaper blueprint.
3. Harvest a common pool $U H\min(n-3,K)$ with $U$ uniform on $[0,1]$, independent for each parent and generation. $K$ limits simultaneous harvesting. Use $H=12$ with sensitivities 9 and 15. No reserve, borrowing or transfer between parents.
4. Deliver each new body from its closest surviving producer in one slot. Pay $C=m+L+a\sum_j d_j^2$ per complete daughter of size $m$, with perimeter $L$, delivery distances $d_j$ and $a=1$. Charge the entire boundary wiring, every body and every delivery. All original bodies expire, including on failure. Only complete daughter networks count. Each has the full recipe and its own next harvest.
5. Produce zero, one or two identical daughters as the pool permits, charging $C$ for each. The two-copy limit represents production capacity. Assume two available noninteracting recipient layers in the same footprint and independent future resource patches. No extra interlayer distance is charged. The global stock of patches is unconstrained. This is a branching population, without competition for one shared world budget. Recipe formation, routing, matter supply and coordination are assumed available.

The parent proposal and shock are independent. Integrate over proposals, loss positions and harvest analytically. Use a finite-type branching recurrence for expected counts and survival from one founder. A normalized expected count is the fraction in the aggregate of replicate populations. It is not the expected fraction conditional on survival of one family. Do not normalize the population back into existence after failures.

## Sizes, layouts and controls

Use every odd size 7 through 29. Begin with a single founder drawn uniformly over sizes then uniformly within size. Measure the **number of daughter networks** at each size, not the number of bodies. For a common-founder check start every lineage as a regular 17-gon. Restrict conclusions to the finite size window and the tested time horizon.

- **Regular.** Only regular polygons. This retains effects of $n$ on harvesting, perimeters, delivery and the size boundaries.
- **Exact.** Every unlabelled maximum-price layout from the earlier census method, counted once. This supplies a complete mathematical menu, not a local way to invent the layouts.
- **Equal menu.** Three templates at every size. Use a circle, a unit-width Reuleaux triangle and a unit-width regular Reuleaux pentagon. Place the $n$ roles at equal arclength intervals, starting at a corner for the latter two. Apply the same rule whether or not a corner falls on a sample. Accept the result without imposing price optimality. This supplies no primality test but the two curved templates privilege particular symmetries.
- **Proposal bias.** As a diagnostic on the exact menu, accept each size change with the additional factor $\min(1,g_m/g_n)$ where $g_j$ is its number of options. A rejection inherits the parent. With equal output per proposal this gives equal stationary weight per layout. Check both this stationary law and the primary size-uniform law. Keep the primary founder distribution for paid comparisons.
- **Transport off.** Repeat exact and regular with $a=0$. Match the alternative harvest rates, founder and scaling comparisons to their own regular controls.

Centre each polygon at its vertex mean, put vertex zero on the positive horizontal ray and keep boundary order. Use the existing representative order for the catalogue and a common orientation for all programs. The local coordinate frame is inherited. No free post-shock alignment. Primary footprint diameter is that of a unit-side regular 15-gon. The alternative scaling fixes mean boundary side length one instead.

Report results as conditional on this menu, physical cost law and mutation rule. Do not equate dominance in the catalogue with discovery of its shapes. Any further comparison prompted by results will be identified as exploratory.
