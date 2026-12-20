# Can the system deliver what it needs to make a successor?

**For an independent implementation, read [only the brief](BRIEF.md) until the design is fixed.** This note contains a worked counterexample. It does not report an experiment with a self-producing network.

[The Arithmetic of Staying Alive](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/Individual_essays/The%20artihmetic%20of%20staying%20alive.tex) gives the robot one cycle to replace itself. In the [earlier service example](../vortex-building-costs/README.md) a planner can buy an upgrade and leave a working asset standing. That example cannot test the robot's central condition. The robot's old machinery expires, including what brought in the resources.

The essay itself identifies a limitation of its arithmetic. Resources are treated as interchangeable and available wherever needed. Put just two locations back into the accounting and a new question appears. **Can a helper increase total slack while reducing how much of the next generation can be made?**

## 1. The helper frees a resource at one site and ties it up at another

Use the essay's totals. A harvests 10 and costs 6 to replace. A helper B cuts the incumbent's replacement bill to 3 and costs 2 itself. The pair AB therefore has slack 5 instead of 4. We now make an additional assumption about **where** those costs fall. The location split and transport capacities below are illustrative and were chosen to expose the issue.

All harvest arrives at a collector. The current network can carry at most 4 units from there to a workshop before it expires. A complete replacement must include the working connection, collector, workshop and their local controls. Their costs are bundled into the site bills. No old component or unspent harvest persists. There is no cost-free permanent conveyor. This calculation assumes a working production recipe for each bill. It does not supply that recipe.

| Current machine making a copy | Required at collector | Required at workshop | Total slack | Maximum extra deliverable at workshop after renewal |
|---|---:|---:|---:|---:|
| A | 4 | 2 | 4 | 2 |
| AB | 1 | 4 | 5 | 0 |

A can replace itself and deliver two extra units of work at the workshop. AB must use the whole connection just to replace itself. Conversely AB can do five extra units of work at the collector, which A cannot. **One opportunity opens and another closes.** The sets of possible extra jobs cross. Measuring only the extra unit of total slack would miss the loss.

If the connection could carry 8 in both designs at the same stated costs, every extra load feasible for A would also be feasible for AB, and some more would be feasible. This comparison varies a capacity parameter across worlds. It does not grant an in-cycle upgrade.

## 2. Establishment, replacement and reproduction

Suppose a new B can first help after it is complete. A making the first AB must therefore pay the old bill of 6 plus 2 for B, split as 4 and 4. With harvest 7 and capacity 4, A can renew A, and a pre-existing AB can renew AB. Yet A cannot make the first AB. A successor's eventual savings cannot pay for its own first appearance.

With harvest $H$, transport capacity $M$ and a complete exact-copy bill $(a,b)$, the greatest number of complete bills that can be paid in parallel, assuming additive costs, one divisible resource and no other constraint, is

$$
N=\left\lfloor \min\left(\frac{H}{a+b},\frac{M}{b}\right)\right\rfloor .
$$

| Harvest | Capacity | A bills payable | AB bills payable | Consequence under these assumptions |
|---:|---:|---:|---:|---|
| 10 | 3 | 1 | 0 | A can renew. AB falls short at the workshop despite five units of total slack. |
| 10 | 4 | 1 | 1 | Both can renew once. |
| 10 | 8 | 1 | 2 | AB can pay for an additional complete copy. |
| 12 | 4 | 2 | 1 | AB has more total slack and can pay for fewer complete copies. |

One complete bill represents replacement, since the parent expires. A second paid bill is a resource condition for reproduction. Only a working descendant that can itself renew after separation passes the reproduction test. The table assumes fixed designs, no fallback to another form, and no free help from new components during assembly. It makes no prediction about actual offspring numbers, population growth or selection.

[The small check](check_accounting.py) enumerates payments and deliveries for the examples and 351 integer combinations. Run it from the root with `python3 research/self-rebuilding-network/check_accounting.py`. It does not implement or test the proposed dynamics.

## 3. A general accounting test for one divisible resource

Let the present machine have sites $V$, usable harvest $h_i$ at each site and directed delivery capacities $u_{ij}$ during the cycle. A specified complete successor requires $c_i$ at each site, including the cost of the parts that will collect and deliver next time. Write $h(S)$ and $c(S)$ for sums on $S$. Use lossless, reroutable flow. An optional job requires nonnegative amounts $a_i$. Define

$$
b(S)=h(S)+\sum_{i\notin S,\ j\in S}u_{ij}-c(S).
$$

**The successor and the job together can be supplied exactly when $a(S)\le b(S)$ for every subset $S$ of sites.** At $S=V$ this is the essay's total slack test. A single smaller region with a shortfall can prevent renewal even when the total looks ample.

To see sufficiency, connect a source to each site with capacity $h_i$ and each site to a sink with capacity $c_i+a_i$. Keep the current delivery arcs. A cut with $S$ on the sink side has capacity at least total demand precisely when the displayed inequality holds for $S$. Apply [max-flow/min-cut](https://courses.csail.mit.edu/6.854/20/Notes/n06-flow.html). This is a feasibility bound. A local mechanism might fail to realize the routing.

For a feasible replacement, define the greatest optional amount deliverable anywhere within a chosen set of sites $S$, freely split among them,

$$
L(S)=\min_{T\supseteq S}b(T).
$$

The upper bound follows from every larger region. For equality, start with any routing that pays the replacement bill. Freeze the final payments, keep the residual network of the harvest and transport arcs, and connect the sites in $S$ to a new sink by unrestricted arcs. A finite cut has all of $S$ on its sink side $T$. In the residual graph the incoming capacity of $T$ equals its original incoming capacity including harvest minus the net flow into it, $c(T)$. Hence the minimum cut is $L(S)$. Residual reverse arcs permit rerouting the original supply while keeping every required payment intact.

**A precise comparison.** On a fixed set of sites with the same units and tasks, a replacement-feasible design preserves every feasible extra load of another exactly when its $L(S)$ is at least as large for **every** $S$. Necessity follows by maximizing over loads confined to each $S$. For sufficiency, any feasible load obeys $a(S)\le L(S)$ for every $S$, and $L(S)\le b(S)$. Strict increase for at least one set then gives strict expansion. An increase only at $V$ proves a larger total and leaves all other sets to check.

This is an application of standard flow theory. See also [Federgruen and Groenevelt (1988)](https://business.columbia.edu/faculty/research/polymatroidal-flow-network-models-multiple-sinks) on feasible supply vectors with multiple sinks. No claim of mathematical priority is made. The equivalence need not survive lossy transport, incompatible materials, indivisible components, time ordering inside a cycle, or routing restricted by local information.

## 4. Why this matters for the vortex

The [core](../../CORE.md) describes a process that keeps paying for its own rebuilding. [EndogenousBudgetWitness.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/EndogenousBudgetWitness.lean) gives an explicit trajectory where a stipulated uptake gain changes a response budget from 4 to 5. [ProcessIdentity.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/ProcessIdentity.lean) treats turnover and continuity. Neither example by itself constructs and checks a whole successor through its parent's delivery network.

Even a perfectly self-renewing machine need never widen its options. If the present machine can produce an exact working replacement every cycle under the same conditions, repeating that operation is already a surviving path. A necessity claim must explain why that path fails or what additional criterion is being studied. Reproductive competition is a different question from the survival of a single lineage.

The proposed test asks whether the system can repeatedly use what it has freed to make a successor that can do more after meeting its own obligations. The counterexample gives the test a way to fail even when the ledger improves.
