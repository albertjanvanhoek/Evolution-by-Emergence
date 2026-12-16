# Timing, turnover and permanent losses

[Study](README.md) · [Plan](PLAN.md) · [Observation limits](PROBES.md)

## Assumptions

A state $X$ is a subset of a finite, nonempty role set $S$, with
$n=|S|$. A role represents an available capacity. $F(X)$ is the set
of **new** capacities that can be supplied jointly in one step. All old
instances expire unless we explicitly extend their lives. Assume

$$
F(\varnothing)=\varnothing,\quad F(S)=S,\quad
X\subseteq Y\ \Longrightarrow\ F(X)\subseteq F(Y).
$$

For each output $i$, record all inclusion-minimal nonempty input sets
$P$ with $i\in F(P)$. Call each $P\to i$ a route. Finiteness and
monotonicity give an exact representation. The output is enabled when
at least one such set is present in full. Different outputs can reuse
the same input simultaneously. This is a Boolean description. It omits
budgets, competition, inhibition, extra stocks and costs of coordination.
A role can use a copy of itself as an input in two of the survey classes.

A group $X$ can renew itself in one step when $X\subseteq F(X)$.
Here $S$ is minimal when no nonempty proper group can do so. This
condition is tested on the unmodified map. It rules out a first arrival
at $S$ by ordinary renewal from a proper start. The last group before
that arrival could already reproduce every one of its members. An
ordinary process may still circulate through proper states forever.

A loss deletes certain outputs, input roles or routes. Each permitted
step after a loss therefore has $X_{t+1}\subseteq F(X_t)$. This
inequality is the only intervention property needed in the first proof.

## Recurrence bound

**Claim.** In any $n$ consecutive nonempty states of a minimal system,
each role occurs at least once. This holds even with the losses above.

Suppose a role is missing during this interval. Let $R$ be all other
roles. Start at $Z_0=R$ and iterate

$$
Z_{j+1}=F(Z_j)\cap R.
$$

These sets decrease by monotonicity. A nonempty plateau would be a
proper group that can renew itself. Hence $Z_{n-1}$ is empty. The
first state in the proposed window is contained in $Z_0$. Every next
state is contained in the next $Z_j$, since it omits the missing role.
This contradicts a nonempty last state.

A directed ring with a single active role per step requires all $n$
states to see every role. Conversely, if $S$ contains a self-renewing
proper group, keep only its outputs in each step. An infinite history
can then omit a role. Thus minimality is necessary for this bound to
hold over **all** loss histories. This is a statement about recurrent
functions. It does not imply continuous presence of every participant.

## From taking turns to working together

Let $X_t=F^t(X_0)$ be an ordinary history that never reaches empty.
For assembly give each new instance two rounds of activity including
its first. Count the initial instances as newborns. Let $Y_t$ be all
active roles during this intervention. A new copy produced while an
old one is present receives its own two rounds.

$$
Y_0=X_0,\quad Y_1=X_0\cup F(X_0),\quad
Y_{t+1}=F(Y_t)\cup F(Y_{t-1})\quad(t\ge1).
$$

**Claim.** If $n\ge2$ then $Y_t=S$ for some $t\le 2n-3$. After first
reaching full presence, use ordinary renewal again. Since $F(S)=S$,
the next generation replaces all roles and needs no further extension.

**Proof.** At time $t$ the extended process contains at least

$$
\bigcup_{j=\lfloor t/2\rfloor}^{t}X_j .
$$

Check $t=0,1$ directly. For the inductive step, monotonicity means
that applying $F$ to a set containing several $X_j$ supplies at least
all their successors $X_{j+1}$. Apply this separately to $Y_t$ and
$Y_{t-1}$. The two index intervals are consecutive or overlapping,
and together run from $\lfloor(t+1)/2\rfloor$ to $t+1$.
At $t=2n-3$ the interval contains $n$ ordinary states, enough by
the recurrence bound. In fact the proof only needs that window to
remain nonempty.

**Sharpness.** On an $n$-role directed ring, $F$ permutes the roles
and preserves unions exactly. Begin with a singleton. The displayed
union is then an equality, and fewer than $n$ consecutive positions
cannot cover the ring. This proves sharpness for every $n\ge2$.
[Examples through size 12](data/rings.csv)

### What the bound omits

- **Founders alone.** On a ring of at least three roles, keeping the
  initial instance one more round makes two roles coexist. From there
  ordinary renewal simply rotates the two. Full presence never follows.
- **A dying start can be rescued.** Let B make A and require A and B
  together to make B. Beginning at B, the ordinary states are B, A,
  empty. One extra round for the founder gives AB, which renews itself.
  Survival before the intervention is sufficient for the theorem and
  is unnecessary for this example.
- **A single extra round per instance can be insufficient for dying
  starts.** With A from B, B from C and C from A together with C, begin
  at C. Giving every instance two rounds leads through C, BC, AB, AB,
  A, A and empty. Unlimited retention reaches C, BC, ABC. The two
  occurrences of AB in the first history have different remaining
  lifetimes. Recurrence must be assessed with ages included.
- **There is a cost assumption.** Holding a role longer may consume
  resources, crowd out other actions or change the rules. None of these
  effects is in the theorem. Two independent self-renewers also show
  why minimality matters. Either can persist alone without producing
  the other, however long its lifetime.

The three timing regimes were applied to every nonempty proper start.
The table reports starts, so different starts on a single map count
separately. Success means reaching full presence and then retaining
it under ordinary renewal.

| Roles | Ordinary fate | Starts | Founders only | Two rounds per instance | Retain everything until full |
|---|---|---:|---:|---:|---:|
| 2 | Survive | 2 | 2 | 2 | 2 |
| 2 | Die | 6 | 2 | 2 | 2 |
| 3 | Survive | 276 | 270 | 276 | 276 |
| 3 | Die | 2,940 | 759 | 873 | 963 |
| 4 | Survive | 40,874 | 39,326 | 40,874 | 40,874 |
| 4 | Die | 215,564 | 64,834 | 124,786 | 135,370 |

[Start census](data/starts.csv) · [First witnesses in enumeration order](data/witnesses.csv)

## An activity and its alternatives

A permanent block gives a fixed monotone map $G\le F$. Starting at
$S$, survival is equivalent to leaving at least one route for every
output. If each output has a route, $G(S)=S$. If a role loses all
routes, it never returns and recurrence forces extinction. A block
that kills a full start also kills every smaller start by monotonicity.
The converse can fail.

**Phase independence for permanent blocks.** Let $x$ be on an ordinary
cycle and let $y=F^j(x)$ be another phase. If starting at $y$ under $G$
eventually gives empty, then $G^j(x)\subseteq y$ also eventually gives
empty. This works from every phase. A temporary interruption applies
$G$ only once, then restores $F$. The comparison no longer follows.

**A miss while active.** Let A come from B, B from C, C from D, and
D from AB or AC. The ordinary cycle is ABC, ABD, ACD, BCD.
Skip B making A once at ABC. The resulting BD alternates with AC
indefinitely. Skip it at ABD instead. The resulting CD leads through
BC, AB, AD, C, B, A and empty. B was present and producing A in
both phases. The permanent block kills the cycle from every phase.

In the four-role class, 3,888 cycle–route pairs have opposite outcomes
for a single miss at different **enabled** phases. None did so in the
smaller classes. The count includes 720 pairs with a single route to
the output and 3,168 with alternatives. At three roles, 216 of the 273
cycle–route pairs with an alternative were fatal to block permanently.
The corresponding four-role count is 21,648 of 40,404. These totals
include routes that never fire on that cycle. Restricting the
denominators to active routes gives 228 and 34,908 respectively.
[Breakdown](data/routes.csv)

## Enumeration and checks

[renewal.py](renewal.py) enumerates a role's possible sets of routes
as nonempty collections of nonempty input sets with no member contained
in another. Every allowed monotone Boolean map has exactly one such
description per role. At three available inputs there are 18 choices
per output. At four roles we exclude a role's own input, leaving
$18^4=104{,}976$ maps. We enumerate all choices for two and three
roles including their own inputs. The classes are labelled and differ
in their restrictions. They have no population weights.

[run.py](run.py) filters minimal maps directly, then tests all proper
nonempty starts. It keeps every nonempty cycle below full presence once
per map up to rotation. Each route is blocked from every phase and
from full presence. A phase is active if all required inputs are present,
even if another route could also supply the output. A block of all
routes to one output is a separate control. Finding a repeated state
under ordinary rules certifies the future. With extra lifetimes the
calculation tracks the state and the roles eligible to carry over.

[test_timing.py](test_timing.py) generates the three classes independently
using truth tables, checks minimality by permanent removal, and compares
the **sets** of minimal maps. A separate countdown implementation checks
the timing algorithm on every three-role map and every nonempty start.

Earlier work studies [persistence of activations in Boolean networks](https://arxiv.org/abs/2204.10702)
and [perturbations of periodic orbits in conjunctive networks](https://arxiv.org/abs/1603.04415).
Our question combines temporary overlap, minimality and route removal.
The arguments above are included in full. We make no claim of priority.
The repository's [generative closure](../../formalization/cumulative-accessibility/CumulativeAccessibility/GenerativeClosure.lean)
retains earlier inputs, corresponding to the unlimited-retention
comparison here.

## Reproduction

Python 3.12 or 3.13, standard library. Run from `research/renewal-timing/`.

```sh
python3 -B -m unittest -v
work="$(mktemp -d)"
python3 -B run.py "$work/data"
python3 -B hidden.py "$work/data"
python3 -B probes.py "$work/data"
python3 -B figure.py "$work/data" > "$work/overlap.svg"
diff -ru data "$work/data"
diff -u overlap.svg "$work/overlap.svg"
```

For the unaggregated records run `python3 -B run.py "$work/all" --full`
and `python3 -B hidden.py "$work/all" --full`. The extra files list each
start, cycle–route pair and record–route pair. A blank hit time means
the augmented dynamics repeated without reaching full presence.
The [workflow](../../.github/workflows/renewal-timing-check.yml) regenerates all
committed tables and the diagram. The program and proof use no input
from an unmerged branch.
