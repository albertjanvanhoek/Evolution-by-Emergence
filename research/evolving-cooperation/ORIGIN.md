# Who performed the first act of renewal?

16 December 2026 · A question raised after [D89](README.md) · Open

The first robot in [The Arithmetic of Staying Alive](../../Individual_essays/The%20artihmetic%20of%20staying%20alive.tex)
could already rebuild itself. In [#186](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/186)
both partners could already work for each other. We measured how their
chances of survival changed. We left the first exchange unexplained.

**What is the smallest history that makes a relation capable of
renewing the conditions for its own recurrence?** Two lists may answer
different parts of this question. What had to happen once to get the
network started? What must keep happening after the founders are gone?

## One extra round

A and B are two different capacities. Each can make a fresh instance
of the other using ordinary resources from the surroundings. Both
normally expire at the end of one round. The act is the same in both
directions, “make the other”. We count the two roles separately.

| Starting condition | Now | Next round | Two rounds later | Three rounds later |
|---|---|---|---|---|
| Neither present | Empty | Empty | Empty | Empty |
| A alone | A | B | A | B |
| A alone, with one extra round of life for the founder | A | A and B | A and B | A and B |
| Both present | A and B | A and B | A and B | A and B |

In the second row there is only one active role at any instant.
Over two rounds there is reciprocal dependence. Whether that counts as
the network existing depends on the timescale and the identity we follow.
In the third row a single overlap creates the first simultaneous pair.
The old A then disappears. Neither role subsequently needs that extra
lifetime. No new kind of act had to be invented at the point of assembly.

The example takes the ability to make the other as given. It separates
the origin of the **pair** from the origin of those **abilities**. It
does not explain the ultimate origin of either ability. An act can be
possible in an older setting before it takes on a maintenance function
in a new one. An initial encounter might also enable the first act at
the very moment a relation forms.

## A small result about origin

Fix a finite set $S$ of roles and a round length. Mark a role present
when the ability to carry it out is available. Let $F(X)\subseteq S$
be the roles that can be supplied together next round from the roles
now present in $X$. Specify in advance how to recognise each role.

Assume full turnover, the same rules each round and the same ordinary
environmental supplies. No hidden stock, temporary helper or uncounted
intermediate can carry an ability across rounds. Extra outputs can be
discarded. Assume $F(\varnothing)=\varnothing$ and monotonicity,
so extra available roles cannot prevent a feasible renewal.
The model permits simultaneous production of the listed outputs.
Scarce shared inputs or competing schedules can violate this assumption.

Call a nonempty group $X$ able to **renew all its own roles in one
round** if $X\subseteq F(X)$. It can repeat this by retaining those
outputs. Call $S$ **minimal** when it can do this and no proper nonempty
subset can. Minimality concerns inclusion, not the fewest roles among
all possible systems. A solitary self-renewer is allowed in this test.

**Claim. Under these assumptions a minimal group cannot first reach
simultaneous presence of all its roles from a proper subset through
those same renewal rules alone.**

Take the round immediately before the first full group. Its roles $T$
must be a proper subset. They cannot be empty. They produced all of
$S$, hence also every member of $T$. In symbols,

$$
\varnothing\ne T\subsetneq S,\qquad T\subseteq S\subseteq F(T).
$$

So $T$ could already renew all its own roles. This contradicts
minimality. The last step suffices, however long the history. This part
uses the definition and the empty-state assumption, even without
monotonicity. It is a conditional deduction. Observing an origin calls
for examining those premises.

For example, A could initially renew itself and make B. Later A could
lose its independent means of renewal while B takes over that job. The
group becomes irreducibly interdependent **after** it has formed.
Alternatively a founder can last longer, as in the table. These
histories give the same present dependence. A current dependency diagram
cannot identify which history happened.

## Which verb is indispensable?

A test of necessity must leave room for substitutes. Specify the
outcome before labelling anything essential. Here the stringent
outcome is extinction of *all* the remaining roles after a permanent
block. A missed performance and a permanent loss of capacity have
different consequences.

**Removal test.** In this model, given $F(S)=S$, minimality is equivalent
to the following observable prediction. Permanently suppress any one
role. Beginning with all the others, none remain after at most
$|S|-1$ renewal rounds.

To see this, write $R$ for the remaining roles, start at $X_0=R$ and
set $X_{t+1}=F(X_t)\cap R$. The first step can only shrink the set.
Monotonicity repeats this inclusion at every step. A nonempty plateau
would renew all its own roles, contradicting minimality. At least one
role must therefore disappear each round until none remain. Conversely,
if a proper nonempty subset could renew itself, block a role outside
that subset. Monotonicity keeps the subset present throughout. This
proves the equivalence.

The test removes a whole capacity, including alternative providers.
If one actor disappears and another can still perform the same
function, the block has not been achieved. If A independently renews
itself and B, removing B leaves A. There is a network, but the pair
fails the minimality test. Permanent blocking also differs from the
alternating history above, where the absent role can return.

## In what sense are numbers a shadow of multiplication?

Suppose A supplies $p$ units of B's next capacity per unit of A, and B
supplies $q$ of A's per unit of B. With linear conversion and no storage,

$$
a_{t+1}=q b_t,\qquad b_{t+1}=p a_t,\qquad
a_{t+2}=qp\,a_t,\qquad b_{t+2}=pq\,b_t.
$$

Following the causal chain around once **composes the two acts**.
For scalar linear maps composition is multiplication. A broken direction
makes the round-trip product zero. The measured amount is a consequence
of the operations and the initial state. For nonlinear actions the more
general expression is $g(f(a_t))$.

Even the product loses information. With $p=2$ and $q=1/2$ the product
is one. Starting at $(1,2)$ renews both exactly. Starting at $(1,1)$
produces $(1/2,2)$. If both need at least one unit at every round, that
second history fails before completing the return. The same product
can accompany persistence or failure. A steady count of two can also
come from two independent self-renewers. To distinguish them, interrupt
a direction and see what can still be rebuilt.

## Small exhaustive check

[The check](test_origin.py) enumerates every labelled monotone Boolean
rule table with no output at empty and every role available from full.
It compares the definition with the permanent removal test. For each
minimal case it follows every proper start until extinction or recurrence.

| Roles | Maps | Minimal for simultaneous renewal | Minimal maps with some indefinitely recurring proper start |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 2 | 16 | 4 | 1 |
| 3 | 5,832 | 536 | 94 |

All maps passed the equivalence check. No proper start in a minimal
map reached full presence. The last column counts alternating or other
periodic histories that persist without reaching full presence. The
counts describe this finite class, with no sampling model for nature.

Run `python3 -B test_origin.py` for the counts and
`python3 -B -m unittest -v test_origin` for regression checks.

## Where this leaves the question

The repository's [generative closure](../../formalization/cumulative-accessibility/CumulativeAccessibility/GenerativeClosure.lean)
keeps earlier outputs available for reuse. Removing automatic retention
changes what can be assembled. The distinction between getting started
and maintaining a cycle has precedents in
[autocatalytic set theory](https://pmc.ncbi.nlm.nih.gov/articles/PMC6315399/).
[Montévil and Mossio](https://doi.org/10.1016/j.jtbi.2015.02.029)
analyse how mutually maintained constraints organise a system. The
simple turnover argument here makes no claim to priority.

The next test should record which roles coexist, how long they last
and what supplies them, from before the first joint operation. Compare
a one-time extension of a founder's lifetime with the same extension
after assembly. Then remove one provider, and separately suppress the
function across providers. Measure persistence of the joint state and
persistence of the sequence separately. Decide ahead of time which one
constitutes the network under study.

This argument derives no universal list of verbs, pressure for growing
complexity or law of equal shares. It asks which differences in origin
and renewal would be invisible in a count of the surviving parts.
