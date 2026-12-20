# What can every possible loss tell us?

[Example](README.md) · [Timing assumptions](TIMING.md) · [Follow-up design](FOLLOWUP.md)

This analysis was prompted by the first enumeration. The final section
on one added role was developed **after** the second enumeration.

## Exact information in the record

Fix a labelled recurring cycle $O$ below full presence. Suppose we can
start from any phase, remove arbitrary roles before a transition and
observe the entire next state. Include doing nothing. Call the resulting
table, together with the cycle, a record. Its domain is

$$
D(O)=\{Z:\text{some }X\in O\text{ contains }Z\}.
$$

For two maps with the same ordinary cycle, the following are equivalent.

1. Their tables agree everywhere on $D(O)$.
2. Starting on that cycle, no sequence of role losses distinguishes
   their observed states.

One-step experiments give the first assertion from the second. For
the other direction, compare each perturbed state with the unperturbed
state at the same time. It is a subset at the start. By monotonicity,
its successor is a subset of the next ordinary state. Further removals
only shrink it. Induction keeps both runs in the record domain and
their observations identical, even for losses chosen in response to
earlier observations.

Moreover, if $Z$ is observable, every subset of $Z$ is observable.
For each output one can therefore identify all its **minimal** input
sets contained in any observed state. In this representation all
routes capable of firing on the cycle are known. Shared routes may
also be disabled at will and the same induction applies. One cannot
infer which provider actually did the work if several were available.

The argument requires monotone production. With inhibition, removing
one role might release an action that could never occur during the
ordinary cycle. Hidden memory could also make the same recorded inputs
give different outcomes. With partial observation even the first
equivalence above needs re-examination.

## A pair indistinguishable by any sequence of losses

In [the three-role example](README.md) the ordinary states are AB
and AC. The record contains just empty, A, B, C, AB and AC. The two
missing states are BC and ABC. Adding BC as another way of making B
changes the output at BC. The ABC state still gives ABC under either
rule. Observing the full group undisturbed would miss the difference
as well.

Two ways to see the difference are now available.

- At AB, add C and remove A. At the resulting BC the next state is
  A in the first network and AB in the second.
- Let B stay one extra round, making ABC. Permanently suppress AC
  making B. The first network goes through AC, A and empty. The
  second keeps producing ABC using BC to make B.

[The first examples found by the search](data/twins.csv) include a
four-role version with no self-inputs. For instance, A from B, B from C,
C from D and D from AC gives a cycle AC, BD. An additional AD route to
B can never fire on that cycle. It replaces the loss of C making B
when all are present. The general counterexample therefore does not
require B to contribute to its own production.

## Which records leave an ambiguity?

Every role occurs on the cycle by the [recurrence bound](TIMING.md#recurrence-bound).
Keep only the visible minimal routes. They supply every role from full
presence and reproduce the record. Call their map $V$. If the true
map is minimal, so is $V$, since deleting routes cannot create a
self-renewing proper group. Thus $V$ itself is compatible.

If output $i$ has two visible routes, losing either from full presence
cannot be fatal. Suppose instead there is a sole visible route $Q$.
To determine whether another compatible map can survive its removal
from full presence, try a single proposed extra input $P$ to $i$.

- $P$ must be allowed by the input restrictions and outside $D(O)$.
- $V(P)$ must omit $i$. Otherwise the proposed route is redundant
  in the minimal representation.
- No nonempty proper group $X$ containing $P$ may have
  $X\setminus V(X)=\{i\}$. Such a group would start renewing itself
  after the addition, contradicting minimality.

These conditions are sufficient, because the only possible new
self-renewing proper group would be one of the excluded groups.
They are necessary, because if a compatible map contains any hidden
alternative, deleting all other hidden routes preserves minimality
and the record. This predicts ambiguity without fitting the full map.

[hidden.py](hidden.py) tested these predictions against the actual
survival of every compatible map after blocking the named route.
The groups receive equal counting weight, regardless of how many
systems fit each record. A map with several cycles contributes a case
for each cycle. Rotations of a cycle are identified.

| Roles | Map–cycle cases | Records | Records fitting multiple maps | Records with conflicting survival predictions | Visible record–route pairs | Fatal on cycle | Ambiguous from full |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 0 | 0 | 2 | 2 | 0 |
| 3 | 96 | 57 | 18 | 12 | 231 | 219 | 24 |
| 4 | 9,841 | 5,935 | 1,961 | 983 | 35,644 | 25,372 | 1,416 |

All ambiguous cases concern a route indispensable on the cycle. The
criterion and enumeration agreed in every case. The four-role class
excludes self-inputs. These are counts in the declared finite classes,
with no statistical extrapolation. [Full breakdown](data/identification.csv)

The inference question has precedents in
[identifying Boolean networks from transition pairs](https://psb.stanford.edu/psb-online/proceedings/psb99/Akutsu.pdf).
Here the attainable input states are restricted by a particular history
and by the interventions allowed.

## A count that factors only at full presence in general

Fix a menu $E$ of named routes that might be permanently lost.
For $L\subseteq E$, let $F_L$ use all surviving routes. For a state
$x$, define

$$
\mathcal R_E(x)=\{L\subseteq E:\ F_L^t(x)\ne\varnothing
  \text{ for every }t\ge0\}.
$$

The set identifies which challenges can be met. Its size is one
possible scalar. It is monotone in available roles for a fixed network,
because every $F_L$ is monotone. All phases of one ordinary cycle
have the same set by [phase independence](TIMING.md#an-activity-and-its-alternatives).

At full presence, every output must retain a route and that condition
suffices. Let $d_i$ be the number of targeted routes to $i$. If some
route to $i$ lies outside the menu, all $2^{d_i}$ choices survive for
that output. Otherwise all but the total loss do. Since the choices
concern disjoint route labels, the product rule gives

$$
|\mathcal R_E(S)|=\prod_{i\in S}\left(2^{d_i}-
\mathbf{1}_{\text{all routes to }i\text{ are targeted}}\right).
$$

No stochastic independence is needed for a combinatorial count. The
formula assumes one output per route and all subsets of the menu are
tested. At a proper start it is only an upper bound. [Direct
enumeration](data/challenges.csv) gives 1 before assembly in both
networks and 3 or 6 after assembly. Counting the fifth route as another
target would change the menu. Using the same four challenges individually
and in combination makes the comparison interpretable.

## After seeing the counts, why did one added role always suffice?

In [every ambiguous record–route pair](data/probes.csv), adding one
role at some phase and allowing free removals distinguished **some**
two compatible mechanisms. This has a general explanation within the
stated classes. It does not identify an arbitrary unknown mechanism.

**Witness argument.** Let $Q$ be the sole visible input set for role
$i$ and $P$ any permitted hidden alternative. Choose $q\in Q\setminus P$.
Let $W$ be the union of all groups $X$ omitting $q$ such that
$X\subseteq V(X)\cup\{i\}$. Monotonicity gives the same inclusion for
$W$, which also omits $q$. If $P\subseteq W$, then $W$ would be a
nonempty proper group able to renew itself after adding the alternative.
Thus some $b\in P$ lies outside $W$.

Begin with $Q$ minus $q$, an observable set. Add $b$, then the remaining
members of $P$ one at a time until the first set $H$ outside $D(O)$.
Such a step exists because $P$ is unobservable. $H$ still omits $q$,
so the sole visible route does not supply $i$ there. It respects the
input restriction. If adding $H$ as a route created a self-renewing
proper group, that group would contain $H$ and lack only $i$ under
$V$. It must omit $q$, since otherwise it contains all of $Q$. It
would then be inside $W$ despite containing $b$. Contradiction.

The immediately preceding set was observable. Thus $H$ is reachable
by adding one role to a phase and removing unwanted roles. $V$ and
$V$ augmented by $H$ disagree on that test. The intermediate steps
above construct the proof. Only the final probe is performed.
[The implementation](probes.py) checks this construction on [all
individual candidates](data/short_checks.csv).

**A fixed pair can require many additions.** Arrange $k\ge3$ pairs
in a ring. Both members of each pair require the entire preceding pair.
One complete pair circulates. Call the first pair A and B, and the last
pair Y and Z. Compare the baseline with a variant where the extra
route to A requires everyone except A and Y. This route includes B.
Any self-renewing group containing B must include Y and Z, so the extra
route cannot make a smaller group self-renewing. Both maps are minimal.
After assembly, only the variant survives removal of YZ making A.

The new route needs $2k-2$ roles and any phase supplies at most two.
A phase consisting of a complete intermediate pair supplies two of
them. Adding the missing $2k-4$ roles and keeping Y absent distinguishes
the fixed pair in one transition. Fewer additions cannot activate the
route. Another compatible variant, with only B and Z required, could
be exposed with one addition. [Exhaustive one-step checks on the two
variants at 6, 8, 10 and 12 roles](data/family.csv) illustrate this
difference. These are costs for a single probe from an ordinary phase.
Adaptive interventions across several rounds are a separate problem.
