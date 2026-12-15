# Measuring shared access and its consequences

## 1. Count outcomes, keep prices

Fix a panel of $N$ origins and a set of functional goals for each origin.
Keep a record of what counts as success. Let $d_t(i,g)$ be the minimum
work for an allowed procedure that meets the time and reliability standards.
Use infinity if none exists. Let $M_t$ be the cost of keeping the shared
system for a period. With one request in the period, define

$$
F_t(B)=\{(i,g)\mid M_t+d_t(i,g)\le B\},\qquad C_t(B)=|F_t(B)|/N.
$$

Here paths are known and reliable. In a search task the price must also
pay for finding and verifying a route, using only the information available
to the actor. One shared budget answers one possible request. A throughput
study would have to schedule simultaneous requests and charge shared
expenses once across them.

At positive $B$, $C_t(B)/B$ is a menu size per unit of budget. For elapsed
time $\tau$, report $(C_{t+\tau}-C_t)/\tau$ and, for positive starting
capacity, $(C_{t+\tau}/C_t)^{1/\tau}-1$. Show the distribution across
origins. An expanding population or a newly enumerated goal list can
change the mean on its own. Freeze a reference panel for comparison and
report additions separately. A newly affordable pair can have had a finite
previous cost or have been impossible at every price. The ring models
only the finite case.

For any two menus $F,F'$ the identity
$N\Delta C=|F'\setminus F|-|F\setminus F'|$ follows by cancelling their
intersection. For a cost reduction that leaves the count unchanged at
one cutoff, keep the full curve. Its area satisfies

$$
A_t(B)=\int_0^B C_t(b)\,db
=\frac{1}{N}\sum_{i,g}\max(0,B-M_t-d_t(i,g)).
$$

Each affordable pair contributes the length of its interval below $B$.
For integer work and integer $B$, summing $C_t(b)$ for $b=0,\dots,B-1$
gives the same area. $A_t(B)/B$ weights these cutoffs uniformly. It is
a sensitivity measure, without any claim this is the population's budget
distribution. On the ring at $B=20$ and fee 1, adding a link opens 26
pairs but loses 32. The area still rises by 1.875 units per origin.

A demand-weighted alternative sums fixed weights over $F$ and divides by
their total. It can rise even when the number of options is constant.

**Lineage.** The [capability approach](https://plato.stanford.edu/entries/capability-approach/)
motivates asking what people can actually do with resources. This count
assigns equal weight to goals and makes no welfare claim. Transport
research already counts opportunities within travel budgets and averages
across cutoffs, including [Tomasiello et al. (2023)](https://doi.org/10.1016/j.apgeog.2023.103007).
No priority claim is made for those measures.

EbE's [TransitionAccessibility](../../formalization/cumulative-accessibility/CumulativeAccessibility/TransitionAccessibility.lean)
defines routes, free budgets and paid access. [GenerativeClosure](../../formalization/cumulative-accessibility/CumulativeAccessibility/GenerativeClosure.lean)
lets retained material become available to later rounds. This model
retains built links but may lose paid access when upkeep rises.
[DynamicVortex](../../formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean)
asks for stronger conditions, including endogenous financing. We supply
a budget and an externally installed first link. The calculations below
are finite mathematical examples and executable checks.

## 2. A test of reuse

Let $F_0$ be the initial menu and $F_1$ the menu with a temporary link.
All message costs are identical in the two seeded arms, even if we vary
the budget. The difference is permission for builders to use that link.
There is also an unseeded control which saves the temporary link's fee.

[network.py](network.py) stores each permanent diameter as one bit.
The background is either empty or contains the link from 4 to 12.
The proposed sites are 1 to 7, omitting 4 if already in the background.
One site is drawn uniformly each period, with replacement. All three arms
see the same draw. Existing sites take up the draw. Each seeded arm pays
for the temporary link until withdrawal. From the gross budget subtract
4 plus a fee $m$ for each installed diameter. A project can be built if
the remainder covers 2 plus four times the shortest permitted distance
between its ends, and next upkeep fits. It enters service next period.
The main rule accepts every such project. There is no borrowing, income
from messages or carryover. The primary setting has $B=23,m=1$.

After $h$ offers, withdraw the temporary link and fee. Let $A$ and $Z$
be the resulting menus for reuse and the chosen control in one matched
history, $P=A\setminus Z$, $Q=Z\setminus A$ and $D=|F_1\setminus F_0|$.

$$
R_{\rm net}(h)=\frac{\mathbb E[|P|-|Q|]}{D},
\qquad
R_{\rm new}(h)=\frac{\mathbb E[|P\setminus(F_0\cup F_1)|]}{D}.
$$

$D$ counts gross initial openings. This avoids a large ratio from almost
cancelling initial losses and gains. Small positive denominators still
matter. Both ratios are undefined when $D=0$, even if the absolute effect
is nonzero. Novelty is relative to the original two menus and the paired
control at evaluation. It does not mean first occurrence in all history.
The net difference in means needs no pairing assumption. The separate
counts of gains, losses and novel pairs do depend on the pairing.

### Exact computation

One state contains the three permanent link sets. Start with multiplicity
one. Add a state's multiplicity to its successor for every eligible offer,
including self-transitions. After $h$ periods the total is $k^h$ for $k$
offer sites. Divide after counting. In the limit each state with $r>0$
offers that change it leaves eventually. Each of those offers is equally
likely to be the first change. Propagate mass with weight $1/r$ in order
of increasing total installed links. This works because every change adds
a bit and none can be lost before withdrawal.

At the first period on the bare ring only sites 1 and 7 are affordable
via the temporary link. They give 50 gains each after withdrawal, of
which 14 lie outside the original menus. Thus the mean net gain is
$100/7$ and the mean outside gain is 4. In the limit the reusable arm has
five permanent diameters. With the temporary one still up the remaining
work would be 13, below the 14 required even by a neighbouring site.
The control still has none. Withdrawal releases one unit. Some original
messages now cost too much. There are exactly 32 losses in the limit.

**The current service does not identify future access.** In both seeded
arms the initial graph for messages is identical edge for edge, including
prices. Every initial delivery test therefore agrees at every cutoff.
Yet the probability of building a permanent link in period one is $2/7$
in one arm and zero in the other. The expected service after withdrawal
differs already after one offer. Any summary computed only from current
message routes must assign these arms the same value. Recording the
construction options distinguishes them.

### Exploratory analysis after the sign reversal

[choice.py](choice.py) computes $H(S,b)$, the count deliverable in graph
$S$ with $b$ work left after upkeep, using the same menu function. Write
$S_a,S_z$ for the final networks and $b_a,b_z$ for their free work.
Add and subtract $H(S_a,b_z)$ inside each difference. The two terms are

$$
[H(S_a,b_z)-H(S_z,b_z)]+[H(S_a,b_a)-H(S_a,b_z)].
$$

The first compares routes at the control's bill. The second prices the
difference in upkeep on the reusable network. Reversing this order can
allocate the interaction differently. This is an accounting identity on
the actual histories. It does not remove upkeep during construction.

The follow-up values the **option to decline** under a fixed objective.
For each arm let $T(s,j)$ be the next permanent state under automatic
building, given offer $j$. Value the final menu after withdrawal in pairs.
With $V_0(s)$ equal to that count, backward induction gives

$$
V_h(s)=\frac1k\sum_j\max\{V_{h-1}(s),V_{h-1}(T(s,j))\}.
$$

The decision sees the current offer. Future offers are still averaged.
The two seeded arms pay the same at the same state and every build
available to the message-only arm is available to the reusable arm.
The latter can imitate any policy of the former, so its optimal value
cannot be lower. **That weak inequality follows from the design.** Strict
advantage and its size require calculation. The unseeded control has a
different bill, so the argument need not apply there. The policy maximises
the number of terminal alternatives. It assigns no value to interim use,
fairness, costs of planning or unused budgets.

## 3. Two checks against the package study

The three inputs are [pinned to the same revision of #179](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/5016bda7bfd1475222f0f64ad37a9a09383f2c9e/research/package-vortex).
[observations.py](observations.py) checks SHA-256 digests. The replay uses
the published snapshots, without reconstructing the underlying builds.

### Directed dependency reach

Use the reported mean number of distinct nodes reachable by following
dependency links, excluding the source. The observed value estimates a
mean from 2,000 sources per date. The generated means cover every source.
Fit ordinary least squares to the logarithm of each series on the
recorded year and separately on log node count. The annual percent is
$100(\exp(\text{slope on year})-1)$. Fitted rates need not equal endpoint
growth. Repeated dates are dependent. The ranges below are minima and
maxima of twelve synthetic draws, without an inferential interpretation.

| Series | Dates | Observed annual rate | Uniform older targets | Observed elasticity | Uniform elasticity |
|---|---:|---:|---:|---:|---:|
| All packages | 18 | 19.28% | 27.40–29.60% | 0.725 | 0.973–1.045 |
| Live packages | 12 | 11.43% | 13.26–13.97% | 0.730 | 0.829–0.871 |

The simulated histories treat each increment as new vertices and their
outgoing edges. Use eight roots for all packages and eleven for live
ones, per the [amendment](AMENDMENT.md). Within each interval assign
either the quotient or one more arc per arrival, putting the remainder
first. Sample distinct targets from all older vertices. The same artificial
outdegrees also admit two extremes.

* Link every arrival only to roots. Each source reaches exactly its own
  outdegree, the smallest possible number given distinct targets.
* Include the immediately preceding non-root whenever possible. Spend
  remaining arcs on roots in rotating order. Number vertices from zero.
  With $L_i$ cumulative edges up to vertex $i$, reach cannot exceed
  $\min(i,L_i)$ since each reached vertex needs an incoming edge and
  must be older. The chain reaches all earlier non-roots and adds unused
  roots until they run out. It attains this bound at every vertex.

At the last all-package snapshot those constructions give mean reach
4.18 and 16,479.00 with identical node totals, arc counts and synthetic
outdegrees. These are bounds under the constructed ordering. Real
packages can be revised, form cycles or stop being live. Their target
choices depend on functions, compatibility, age and maintainers. The
generated graphs preserve none of those restrictions. High dependency
reach can also mean work required to install something.

### Ranking

On the 18-name panel used in [#183](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/183),
assume unit inspection cost and a single target. An order reaches exactly
$b$ names after $b$ checks for $0\le b\le18$. If $a$ names score higher
than the target and $k$ tie including it, the chance of a hit is
$\min(1,\max(0,(b-a)/k))$. Weight by the target year's paper–tool matches
in domain `all`. At five checks, coverage increases from 54.48% to 62.43%.
At eight checks it is equal. The observations overlap across tools and
do not record use or costs. Updating the order is free here.

A target of rank $j$ is missed at exactly $j$ cutoffs among 0 through
17. Summing misses gives total checks. The four totals in the order of
[ranking.csv](data/ranking.csv) are 1,182,359, 1,078,109, 1,087,541 and
1,067,622. Only the first two rules use past information alone. The
other two are hindsight comparisons.
