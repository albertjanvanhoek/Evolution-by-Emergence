# When can a finite network stop repeating its activity?

*D95 · 18 December 2026 · Follow-up to [D93](../three-node-vortex/README.md) and [PR #191](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/191). Core Lean 4.33.0 and finite simulations. No claim of priority or independent review.*

The old link between A and C can be 4 or 5. Both look equally strong to the three nodes. Yet they lead to different futures. The link fades one unit at a time until it becomes weak enough to admit C. **A distinction the network cannot read now becomes readable later.**

[General theorem](../../formalization/ebe-model/EbEModel/ReturningStrength.lean) · [Three nodes](../../formalization/ebe-model/EbEModel/Handover.lean) · [Two networks](../../formalization/ebe-model/EbEModel/EventOrder.lean) · [Checks](check.py)

## Three nodes, one changed rule

In [the original model](../../formalization/ebe-model/EbEModel.lean), once a link crosses the bound in [FiniteActivity](../../formalization/ebe-model/EbEModel/FiniteActivity.lean), its two ends stay active and the strength never falls back. Unbounded weights can coexist with repeating activity.

Keep exactly the same three nodes, simultaneous updates and weight rule. Co-active pairs gain $g$. Other links lose one down to zero. Replace the activity test with this local rule, identical at every node.

1. Count active neighbours sending positive strength. Exactly one is required.
2. An active node accepts that neighbour. A quiet node accepts only a signal of at most $b$.

During preparation, a pulse forces the selected nodes on at the next step. There is no input afterwards. The two conditions above are modelling choices. The network does not learn them. The original model is unchanged on this branch.

Set $g=1$ and $b=2$. From blank, apply BC, BC, A, A, empty, AC and three empty steps. Take the resulting AB pair as step 0. In AB, AC, BC order its weights are $(1,4,2)$. In the first panel, filled nodes are active.

![Four snapshots of a handover, the two activity schedules, and the number of handovers between consecutive events of the second network](handovers.svg)

At step 2 only A can reach C. The signal has fallen to 2, so C joins. At step 3 A has two senders, B and C each have one. A drops out. All three are still active for the weight update, so the vanished BC link is rebuilt. The new pair is BC. At step 4 the same configuration has returned with the roles rotated and the old link one unit stronger.

Each stage includes the one step of triple activity. Successive stages last **4, 5, 6, 7, ...** ticks. Every link reaches arbitrarily high values and returns to zero arbitrarily late. No node has a timer. The response distinguishes only 0, 1, 2 and 3 or more. The weights themselves need unbounded integer storage for the infinite result.

## The exact criterion

Consider any autonomous history with finitely many binary nodes and natural-valued links. Only two conditions are imposed on the updates along this history.

- **Finite readout** (`ReadsUpTo`). For some fixed $K$, the next activity is determined by the current activity and all weights clipped at $K$. Clipping here describes what can be seen. The underlying weights are left intact.
- **Separate link updates** (`OwnUpdate`). The next value of each link is determined by its own value and the current activity vector. A link can affect another through activity.

The [equivalence in Lean](../../formalization/ebe-model/EbEModel/ReturningStrength.lean#L184-L197) is

$$
\begin{aligned}
&\text{Activity has no eventual period} \\
&\quad\iff \exists e,\quad
  (\forall M\;\exists t,\ w_e(t)>M)\quad\land\quad
  (\forall T\;\exists t\ge T,\ w_e(t)<K).
\end{aligned}
$$

The **same** link must satisfy both conditions. Having one link grow forever while another keeps disappearing does not suffice.

**Why necessary?** Suppose every link is bounded or eventually stays at or above the readout cutoff. There are finitely many links, so one time suffices for all the latter links. After that, keep the exact values of the bounded links and the activity. That finite record determines its own next value. The other links all look permanently saturated. A repeated record therefore forces a periodic tail.

**Why sufficient?** Suppose activity eventually repeats. An edge that visits a finite range arbitrarily late must twice have the same value at the same phase of the repeating activity. Its own update then repeats forever, contradicting unbounded growth. This direction only needs separate link updates.

**Where the assumptions matter.** If the activity can inspect the whole integer, a monotonically increasing weight equal to time can trigger an event at powers of two. It never has to come back down. If links can copy each other directly, one link can count upwards and a second can alternate between zero and copies of that counter under constant activity. These are counterexamples to dropping the respective assumptions.

## The return map and a causal intervention

Describe a pair at entry by its active link $g$, its old link $m$, and the remaining link $g+b-1$. For $g\ge1$, $b\ge2$ and $m\ge g+2b-1$, [handover](../../formalization/ebe-model/EbEModel/Handover.lean#L123-L156) proves

$$
L=m-b+2,\qquad m'=g(m-b+3).
$$

For the first $m-b+1$ ticks the pair stays active. The short residual link has disappeared by the time the old link reaches $b$. There is one overlap tick. Each of the $L$ updates has added $g$ to the outgoing pair's link, which started at $g$. This explains the expression for $m'$.

- At unit gain, $m'-m=3-b$. A window of 2 lengthens the next stage by one. A window of 3 preserves the duration. Larger windows shorten it while the entry conditions hold.
- With gain at least 2, the old weight grows strictly and the entry conditions remain true for the next pair.
- At $g=1,b=2$, compare two entries differing only by one unit on the old link, with $m\ge4$. Each handover is one step longer in the second trajectory. The $k$th complete return to the original pair is delayed by exactly $3k$ steps. The extra unit has an observable consequence long after the original link has vanished.
- With the same unit parameters and a **storage** cap $B\ge4$, the return becomes $m'=\min(m+1,B)$. Once the cap is reached, the whole labelled state returns every $3B$ ticks. This last formula follows by capping the final growth step. The script tests $4\le B\le64$. The general finite-storage result is `bounded_periodic`.

## Is this just the waiting time?

For one triangle, yes. Erase durations and the pair order is always AB, BC, CA, AB. Each handover contains exactly one triple overlap. Elapsed time is where the growing distinction appears.

Run a second triangle in parallel, with the same window and gain 2. From blank, four empty steps then AC, BC, C and two empty steps give AB with weights $(2,5,3)$. The triangles share a tick. They do not communicate. A handover can be recognised from activity alone by observing the triple overlap one step earlier.

| Handover index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Gain 1, step | 0 | 4 | 9 | 15 | 22 | 30 | 39 | 49 |
| Gain 2, step | 0 | 5 | 17 | 43 | 97 | 207 | 429 | 875 |

The first times are $T_n=n(n+7)/2$. The second follow $S_0=0$ and $S_{n+1}=2S_n+2n+5$, so $S_n=7(2^n-1)-2n$. The origin is a shared marker. Delete every tick with no handover and count simultaneous events once. Write a 1 if the second triangle hands over and a 0 otherwise.

**Even this binary event sequence has no eventual period.** For arbitrarily late intervals between consecutive second-triangle events, arbitrarily many first-triangle events fit strictly inside. So the word has infinitely many ones and unbounded gaps between them. The first thirteen gaps contain 1, 2, 3, 4, 7, 8, 12, 18, 24, 36, 49, 70 and 100 first-only events. [EventOrder.lean](../../formalization/ebe-model/EbEModel/EventOrder.lean) connects the schedules to the activity and proves the result with waiting times removed.

This is an observation about two independent histories. It includes a shared time scale and a joint observer. It establishes no increase in the number of local roles or in what either network can do for the other.

## Checks and boundaries

The construction was exploratory. The table counts every possible length-$n$ sequence of subsets of the three nodes, including empty subsets. All sequences have equal weight. For each of the $8^n$ histories we stop external input and check for silence, an isolated active pair, or entry into the proved growing regime in either orientation.

| Preparation steps | Histories | Silent | Fixed pair | Forward rotation | Reverse rotation |
|---:|---:|---:|---:|---:|---:|
| 4 | 4,096 | 2,851 | 1,245 | 0 | 0 |
| 5 | 32,768 | 20,525 | 12,027 | 108 | 108 |
| 6 | 262,144 | 150,367 | 107,001 | 2,388 | 2,388 |
| 10 | 1,073,741,824 | 469,332,691 | 511,258,149 | 46,575,492 | 46,575,492 |

The enumeration combines identical complete states with their multiplicities. At length 10 this leaves 3,002 states. At length 5 a separate direct enumeration agrees. The orientation labels depend on the names of the nodes. These counts describe the chosen preparation scheme only. The six-step cue used for the illustration has three additional settling steps.

[check.py](check.py) also checks 1,800 entries across gains, windows and phases, 59 constant-duration regimes, and the two schedules through 60,000 steps. Five matched controls start from the same labelled state at step 0. Dropping the competition condition yields all-on activity. Dropping the strength limit for joining leaves BC active. A window of 1 or zero fade leaves AB active. Dropping both gates yields all-on activity. These control observations were checked over steps 33 to 128. They do not establish that the gate is unique or minimal.

## What this answers for EbE

[PR #192](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/192) explores creating nodes when a link crosses the original saturation bound. The present construction holds the node set fixed and changes how a node responds to its neighbours. It gives a second way to escape the particular proof of #191. An unlimited stock of possible link strengths was already present. The key change allows a large value to be used later through the time it takes to fade.

The [open-ended capacity result](../../formalization/cumulative-accessibility/CumulativeAccessibility/OpenEndedCapacity.lean) already separates an unbounded space of distinctions from an expanding retained repertoire. Aperiodicity alone establishes neither learning nor open-ended adaptive novelty. The diagrams also omit any energetic cost of storing the weights. We have not tested the additional requirements of [the dynamic vortex account](../../formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean).

A next test would give one network a decision that depends on the other's handovers. Compare performance on unseen histories with the same decision rule receiving a time-shifted event stream, a replay with the same gap distribution, or no signal. Hold memory and time budgets fixed. Improvement only on the training sequence would count against transfer. A successful readout would still leave open how the network acquired the rule.

For background, [Taylor (2019), pp. 209–211](https://www.tim-taylor.com/papers/taylor2019evolutionary.pdf) distinguishes novelty within an existing space from changes to the space itself. Here the available response rules and labels are fixed. No empirical claim about brains, organisms or language models follows.

## Dialogue

**D95. When can accumulated strength matter again?** Open, 18 December 2026. A continuation of D93 in [the dialogue](../../DIALOGUE.md).

- **Assistant, after D93.** "What must a network be capable of changing about itself to escape the limitations of its own dynamics?"
- **Author.** "PLease explore this further - as it seems a very interesting question."
- **Assistant.** I tried keeping the nodes and the link update while changing the response to active neighbours. The old rule makes a sufficiently strong connection irreversible. Under the alternative, two active senders can interrupt each other and a quiet receiver accepts only a weak signal. That lets an old link fade until it helps a new pair form. A difference of one in an old link can delay every later handover even though the link itself keeps disappearing.
- **What was checked.** [The criterion, proofs and controls](#the-exact-criterion) distinguish unbounded strength from the return of unbounded strength to a readable range. Under the finite readout and separate update assumptions, the latter behaviour of a single connection is necessary and sufficient for activity to have no eventual period. One triangle keeps the same pair order. The order of events in two independent triangles together can escape repetition even after all waiting ticks are erased.
- **Where I am unsure.** The observer combines independent sequences. Neither triangle has learned the rule or gained a new role. Can one use the other's timing to improve a decision on a new case? The author's reading is open. D95 is provisional across open branches.

## Reproduce

From the repository root with Python 3.10+ and the pinned Lean toolchain, run

```sh
python3 research/returning-strength/check.py
python3 research/returning-strength/figure.py
cd formalization/ebe-model
lake build
lake env lean Audit.lean
lake env lean HandoverAudit.lean
lake env lean --run ReplayHandover.lean | python3 ../../research/returning-strength/check.py --compare-lean
```

[HandoverAudit.lean](../../formalization/ebe-model/HandoverAudit.lean) covers the 30 additional public theorems and two existing finite-coordinate lemmas now exposed for reuse. The base audit is unchanged. The simulations and the interpretation remain separate from the formal claims.

The last command checks the two implementations against one another. It compares all 32,768 five-step histories at the end of preparation and twelve steps later, plus both network states from step 0 through step 60,000. Each of the 185,538 comparisons checks the labelled active set and all three independent weights.
