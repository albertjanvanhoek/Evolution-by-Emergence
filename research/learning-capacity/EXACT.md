# How long can the first test matter?

**Post-run analysis of D76.** The [plan](PLAN.md) called for a 12-round estimate and checkpoints through 24 rounds. The proof and enumeration below came after that run. They apply to the stated 12-terminal controller at harvest 43 and copy price one. The argument about substitution below has a wider conditional scope. No part of this note has been formalized in Lean.

## Result

Let A be the first acquired test. Condition on the founder successfully identifying A. Compare two machines on the same sequence of further plates, drawn independently and uniformly with replacement. Keep A in one and erase it in the other. Both can learn from then on. Let $D_t$ count distinct useful wirings issued in the next $t$ rounds, excluding A even if discovered again. Put

$$
G_t = \mathbb{E}[D_t^{\rm keep} - D_t^{\rm erase}\mid \text{founder success}].
$$

**The maximum over all nonnegative integer horizons is $G_{12}=0.3208683627\ldots$** under these assumptions. Also $G_t\to0$. This is an upper bound on the mean difference. An individual history can gain several extra methods or lose ground.

The simulation estimate of 0.297 and this exact value use the same discovery score. The simulation includes only 1,288 enrolled starts. The calculation here gives equal weight to all 21 possible successful founders. The two procedures are checks on the same model.

## Reachable states

A state is an ordered list of up to two paid probe IDs, oldest first. All other working memory expires. The state and a plate determine the pulse sequence and successor. On failure keep the current list. On success move the issued ID to the end and keep the last two distinct IDs. There are exactly seven available pulses for every state at the primary prices. A full core is always rebuilt.

Starting at the empty list, close the set of states under all 66 inputs, inserting a new state only on its first appearance. By induction on path length this procedure visits every reachable state. Conversely, every state inserted has a witnessing path. The finite worklist terminates. The [state summary](data/reach.json) and [set-based check](test_results.py) give the following counts.

| Property | Count |
|---|---:|
| Empty list | 1 |
| One probe reachable from the seed | 21 |
| Ordered two-probe lists reachable | 1,260 |
| Total reachable lists | 1,282 |
| Distinct plates identifiable somewhere in this graph | 36 |
| Plates identifiable from every reachable state | 10 |

Every reachable plate uses two of terminals 0 through 8. All 36 such pairs occur. This reflects the lexicographic priority of the controller. A bare controller that varied its tie order could put any given pair first and identify it with two positive responses. No physical law excludes the other 30 pairs.

The fixed two-probe designer identifies 30 distinct plates. With one fixed menu it faces the same decision tree each round. The learner can reach six more across different menus. The union over possible states is different from the set of tasks it can do at once.

## An integer calculation with a bound on every later round

For each reachable wiring $z$, omit starts for which $A=z$. Such starts cannot contribute that wiring to either score. All 66 possible probes pass the [usefulness check](data/probes.csv) at these prices. No wiring outside the reachable 36 can be issued.

Let $d^z_t(s)$ be the number of erased histories ending in state $s$ that **have yet to issue** $z$, minus the corresponding number of kept histories. At time zero add one to the empty state and subtract one from the one-probe state $(A)$ for each eligible A. Let $K_z(s,s')$ count the inputs taking state $s$ to state $s'$ without issuing $z$. A failed trial on plate $z$ remains in the count. An issue of $z$ removes the history, even if its menu would stay unchanged.

$$
d^z_{t+1}=d^z_t K_z,\qquad
G_t = \frac{\sum_{z,s}d^z_t(s)}{21\cdot 66^t}.
$$

The sign follows by subtracting the probabilities of never having issued $z$. The denominator includes all 21 successful founders because an excluded founder contributes zero for that $z$. Linearity of expectation suffices. Simulating the joint distribution of the two branches is unnecessary for their mean difference.

Define an upper bound by retaining only positive entries,

$$
U_t=\frac{\sum_{z,s}\max(d^z_t(s),0)}{21\cdot 66^t}.
$$

Every $K_z$ has nonnegative entries and row sums at most 66. For a signed row $d$, the positive part of $dK_z$ is bounded componentwise by $d_+K_z$. Summing gives $G_{t+k}\le U_{t+k}\le U_t$ for every $k\ge0$. This handles all future times even when $G_t$ is still increasing.

[Integer enumeration](data/bound.csv) gives a unique maximum through round 32 at round 12,

$$
G_{12}=\frac{46033438865466365084270}{143465184518195954405376}.
$$

The upper bound at round 32 is $U_{32}=0.2924656412\ldots<G_{12}$. The comparison uses integers. This proves the claimed all-horizon maximum conditional on the enumerated transitions. The cutoff of 32 was chosen after the simulation to bound the tail. It does not impose a biological lifetime.

**Second calculation.** For each $z$ work backwards from zero. Let $F^z_t(s)$ be the number of length-$t$ futures from $s$ with at least one successful issue of $z$. Each input that issues $z$ immediately admits $66^{t-1}$ arbitrary suffixes. Every other input contributes the previous count from its successor. Subtract the empty-state count from the corresponding one-probe count for each eligible founder. The integer numerator agrees at every horizon from 0 to 32. The two implementations share the environment. The checks include a separate reconstruction of all reachable decision trees from explicit sets of candidate pairs.

## Why the lead vanishes

From any reachable list the consecutive plates {0,1}, {2,3} both succeed. They leave the same ordered list in both branches. A run of these two plates occurs eventually with probability one. For example, among $k$ disjoint two-round blocks the chance of no such block is $(1-66^{-2})^k$. Once the machines agree, they make identical future transitions on the same input sequence.

The earlier cumulative counts could still differ. To see why those also converge, start from that common list. The [closure check](exact.py) reaches all 36 wirings from there. For each such wiring, prefix a finite route to its issue by the common two plates. This creates a finite input word that succeeds from every state. Under independent draws with full support each such word eventually occurs with probability one. There are only 36. Both branches therefore issue all 35 eligible wirings eventually, and the bounded expected difference tends to zero. This argument would need revisiting with correlated inputs, a changing controller or new terminals.

## When upkeep eats the saving

One joint pulse on a pair can be simulated by at most two single pulses and their logical OR. A decision tree need never use the same noiseless test twice on one path. Remove one joint test, substitute those two singles where required, and continue along the original branch. The transformed tree takes at most one extra pulse along any path. This assumes the controller can implement the alternative tree and combine the two answers at the stated price.

Let $V(S,q)$ be the largest number of candidates that can be uniquely identified with a menu $S$ and $q$ pulses. Consequently,

$$
V(S\cup\{a\},q)\le V(S,q+1).
$$

For verification, let $f(P,q)$ be the optimum for a candidate set $P$. It is one for a singleton and zero for a larger set at depth zero. For positive depth take the maximum over splitting tests of the sum of the two child optima at depth $q-1$. The child policies can be chosen separately. This proves the recurrence used by [the decision-tree calculation](machine.py). Permuting the terminal names preserves the optimal count. With two distinct probes there are just two cases, touching and disjoint.

With harvest $H$ and copy price $h$, the pulse budget for $r$ probes is

$$
q_r=\max\{0,\lfloor (H-12-(r+1)h)/4\rfloor\}.
$$

If the refund for removing one test buys one pulse, optimal single-round coverage cannot increase strictly from adding that test. For two successive strict increases in optimal coverage with a nested menu we need $q_0=q_1=q_2>0$. In particular, if $2h\ge4$ at least one step loses a pulse whenever $q_2>0$. At zero available pulses no identification is possible here. A cost of two per copy therefore already precludes both strict optimal gains, at any harvest.

This concerns optimal coverage. The planned P1 comparisons use a particular greedy controller and a selected set of fresh tasks. The [observed pattern](data/frontier.csv) for that controller is a separate finite result. At the primary prices the two additions together cost less than one pulse and the seven-pulse optimum increases twice for disjoint probes. The reason is structural. A disjoint second probe can test two additional terminals. A touching probe has the same price and adds no optimal coverage at that deadline.
