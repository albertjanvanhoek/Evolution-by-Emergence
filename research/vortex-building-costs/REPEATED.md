# Finer affordable link strengths near the fastest transition with 04 fixed

**Conditional claim.** This concerns finer strengths of the same type of link, under the selected upkeep charge, resistance-based construction prices, no delay and free removal. It establishes no increase in the repertoire of operations. In [the fractional network](FRACTIONAL.md), fix the five sites, the one paid job, **the strength of 04**, the construction rule, all prices and the starting grant. [The direct-link counterexamples](REVIEW.md) explain why this restriction matters. Use a single gross budget of $1/4$ each time access is measured. For any prescribed finite number $m\ge1$, there is an interval of possible cut times, just above the fastest transition time $T_*$, on which **every** survivor must pass through $m+1$ ordered earning states with the following properties.

* Between consecutive observations all three spoke conductances have increased. Deleting the increases restores the preceding observed configuration. The new state costs more than all funds available at the earlier observation, even counting everything already spent. Some subsequent service earnings were indispensable.
* At every comparison the operating margin is higher. The new state can also afford a specified unvisited target on the test budget after upkeep. The preceding state cannot. The target sizes are fixed before choosing the surviving policy. They can all use the same pair of leaves.
* The intermediate history may be complicated. The result requires ordered observations along it. It does not say that every tiny change helps, that anyone takes the new options, or that growing the same conductances invents new methods.

The important assumption is that at each relevant outlay the best margin has a **unique** network, and along those networks another capability improves strictly. Otherwise a fast alternative could avoid gaining the capability. There is also a cost to being even a little slower, measured in time. Together these facts connect a survival constraint to the access test in [the working theory](../network-vortex-theory/WORKING_THEORY.md).

## 1. Why a fast transition must visit a given range of configurations

Let $G(w)$ be the graph with three equal spokes, no lateral links and construction work $w$, for $K<w<W$. It is the only graph with $D(G)\le w$ that attains the best net margin $r(w)$.

To see uniqueness, [the construction bound](FRACTIONAL.md) is strict in the presence of any lateral conductance. Without lateral links the convex spoke cost is strictly minimized by equality of the three spokes. With fewer than three active links, the separate upkeep comparison gives a strictly lower margin. The best state spends the full bound because its margin increases strictly with spending.

Fix one interior work value $w_j$. Choose any small open intervals about its three positive spoke sizes, and require **zero** lateral conductance. Call this set of graphs $U_j$. There is a closed nontrivial interval $I_j$ around $w_j$ and a number $\eta_j>0$ such that

$$
w\in I_j,\quad D(G)\le w,\quad G\notin U_j
\quad\Longrightarrow\quad
\max(s(G),0)\le r(w)-\eta_j .
$$

Indeed, otherwise take $w_n\to w_j$ and graphs outside $U_j$ approaching the best rate. Pass to a convergent subsequence in the six-dimensional unit box. The construction cost is continuous. The margin is upper semicontinuous because a fee can disappear at zero conductance. The limit therefore attains the best rate and must equal $G(w_j)$. All three spokes are eventually in their prescribed intervals. Even a vanishingly small positive lateral link costs a full extra $h$, so graphs with any such link cannot approach that same net rate. This contradiction proves the gap. Decrease $\eta_j$ if necessary to keep $r-\eta_j$ positive there.

Use $z$ from [the timing proof](THEOREM.md), the grant plus positive margins earned so far. Until $z=W$, it is continuous, nondecreasing and has derivative at most $r(z)$ almost everywhere. If the route earns in $U_j$ for zero time while $z$ crosses $I_j$, the sharper bound above applies almost everywhere on that crossing. Its time to raise $W$ is then at least

$$
T_*+\delta_j,\qquad
\delta_j=\int_{I_j}
 \left(\frac{1}{r(w)-\eta_j}-\frac{1}{r(w)}\right)dw>0.
$$

This follows by integrating the rate bound, including any intervals of zero earnings. Banking cash, paying irrecoverable costs, or using infinitely many switch points cannot reduce the bound.

## 2. Choose the options, then let the competitor choose any route

Choose $m+1$ distinct increasing work values $w_0,\ldots,w_m$ strictly between $K$ and $W$. Write $a(w)$ for the maximum affordable conductance in the trial ending with only the base plus link 12. On the equal-spoke family,

$$
3h+h+a(w)/2+\ln(1+2(1-u(w))a(w))=1/4.
$$

[The transfer calculation](TRANSFER.md) gives this exact test including both upkeep charges and arbitrary detours. The solution is interior and strictly increases with work. At $K$ it already exceeds 0.12, since $u(K)>0.21051$ and [the lower bound on the first purchase](transfer.csv) exceeds 0.1235.

For each $j=1,\ldots,m$ choose $t_j$ strictly between $a(w_{j-1})$ and $a(w_j)$. These specify targets $Y_{12}(t_j)$ common to all routes. By continuity on graphs with precisely the three spokes active, we can choose the $U_j$ small enough that

1. every spoke size and the net margin increase strictly between successive sets,
2. the exact trial cost for $t_j$ exceeds $1/4$ throughout $U_{j-1}$ and is below $1/4$ throughout $U_j$,
3. the work intervals $I_j$ can be shrunk to be disjoint and ordered, with $D(G)>\sup I_{j-1}$ on $U_j$ for $j>0$, and $D(G)>K$ on $U_0$.

For item 2, the commissioning resistance is continuous even at unequal spoke sizes. Direct addition followed by free removal of the spokes is still optimal. For item 3, use $D(G(w_j))=w_j$ and the strict spacing of the finitely many observations. Shrinking a work interval to positive length preserves a positive time penalty.

Choose a cut time with

$$
T_*<T<\min\{4.20,\ T_*+\min_{0\le j\le m}\delta_j\}.
$$

The interval is nonempty. The displayed route already takes less than 4.20, and finite partitions can approach $T_*$ from above. So there are survivors. Every survivor must have earned in each prescribed set for a positive amount of time while crossing the corresponding work interval. Taking such observations in order gives the claimed sequence. In particular at the preceding observation all money ever available is at most $\sup I_{j-1}$, insufficient for even the minimum construction outlay of the next observed state.

None of the targets could have been visited by these times. [Section 4B of the transfer argument](TRANSFER.md) bounds the pre-cut peak of every lateral conductance below 0.09 at **any** deadline at most 4.20 for which the network survives. All selected sizes exceed 0.12. This covers earlier attempts later dismantled. The construction also works for the other two pairs by choosing the same small neighborhoods for all three.

## 3. What makes this result useful, and what would break it

The original job never changes. It never directly rewards construction of the three test targets. In this example earning quickly enough on that job forces the network near a series of configurations that make other things cheaper to build. The separate access trials keep the money fixed, so the improvement on that test comes from retained structure. At equal spokes, a lateral link itself would do no work on the original service. A nearby asymmetric configuration can have a small benefit from that link.

This is a finite statement for each chosen deadline. It does not give a numerical deadline for eight forced gains in access. At 4.20 we established eight necessary **earning stages** and one necessary comparison of **access** with the base. The number of forced comparisons in this note comes from tightening the deadline and distinguishing ever smaller conductance intervals. The targets are different strengths of the same kind of link, with bounded total range. Fixed precision, a minimum useful gain, a positive time per update, a different commissioning law or an equally fast route with different transfer effects could change the conclusion. Even here a fixed controller suffices, and permanent solvency permits the network to stop.

A test in another system would first measure two things separately. At comparable expenditure, how much earning rate is lost when the candidate enabling structure is absent? At comparable gross resources, does that structure make an unused task feasible after upkeep? An equally fast route without the transfer would defeat the first part of this explanation. A trial whose gain vanishes at fixed resources would defeat the second.
