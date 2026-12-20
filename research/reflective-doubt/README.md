# Can a network question its own reader?

*D103 · 19 December 2026 · [Proofs](../../formalization/cumulative-accessibility/CumulativeAccessibility/ReflectiveDoubt.lean) · [Emergence test](../../formalization/cumulative-accessibility/CumulativeAccessibility/ReflectiveDoubtBridge.lean) · [Replay](Replay.lean)*

Imagine two sources say opposite things. A network follows the left one.
Later it learns which answer was correct. What must it remember to ask
**“Was my answer wrong?”** Can that check change how it reads a new case?

Here *reflective doubt* is a proposal to test. We separate **monitoring**
a past answer from **revising** the connections that produced it. These
operations have observable consequences. Their presence cannot establish
a feeling of doubt or the need for a separate physical layer.

## 1. What conflicts?

Fix one proposition, with its referent, meaning and time held fixed. For
example, “there is exactly one god” excludes “there are none” and “there
are a hundred” under one counting convention. The latter two are different
ways for the first claim to be false. The example supplies no truth label.

A network can retain reports for and against $p$. This is compatible with
$\neg(p \land \neg p)$ in ordinary logic. Each pair of bits refers to a
single question. Pooling across questions can manufacture a conflict
(`scope_witness`).

| For | Against | Reports on file | For minus against |
|---:|---:|---|---:|
| 0 | 0 | Neither | 0 |
| 1 | 0 | Support only | 1 |
| 0 | 1 | Opposition only | −1 |
| 1 | 1 | Both | 0 |

A reader given just the difference cannot distinguish ignorance from
conflict. One extra bit saying whether both reports arrived recovers the
whole pair (`balance_loses_conflict`, `balance_with_flag`). One register
with four values could hold it too. This says nothing about how many
neurons are needed for graded uncertainty.

## 2. What must survive until the check?

Let $a(x)$ be the old yes/no answer in situation $x$ and $m(x)$ everything
accessible when the later check $y$ arrives. Require a deterministic
monitor to return the mismatch bit for **either** possible check on
each situation.

**Exact review is possible if and only if the old answer can be recovered
from the retained information** (`review_iff_recover`).

- If we can recover the answer, compare it with the check.
- Conversely, consider what the monitor would return for a negative check.
  A mismatch then means the old answer was positive. So this function of
  the record recovers the answer. No fictitious check has to be sent.

The record could be the answer itself, or sufficient structure to
reconstruct it. If checks always repeat the answer, a device retaining
nothing can pass by always declaring a match (`restricted_check_witness`).

Even the full report pair can lose something. Suppose the reader uses
the left source. “Left yes, right no” and “left no, right yes” both
produce the pair $(1,1)$. Once the sources have been forgotten, the same
later check requires opposite audit results (`anonymous_reports_lose_review`).
All four combinations of conflict and error are possible
(`conflict_and_mismatch`).

### Where is the emergence?

Use the repository's [definition](../../formalization/cumulative-accessibility/CumulativeAccessibility/EmergentCapacity.lean).
The parts are the two input channels of a comparator. Remove either or both
and allow **any** Boolean decoder on what remains. With all four input pairs
possible, two tasks pass this test of compositional emergence.

- Detect conflict from support and opposition (AND).
- Detect mismatch from the old answer and the check (XOR).

Copying the first input fails the same test. The cut matters. Downstream
of a comparator, one already computed alarm bit suffices. The two
theorems concern these operations at these interfaces. How a comparator
comes into existence remains open.

## 3. Can the reader change?

Here is a deliberately small network. Each of two named sources makes
a binary prediction. Both routes start enabled. The reader takes the left
route if available, then the right, and abstains if neither is available.
When a check arrives, each route compares its own saved prediction with
the check. A mismatch disables its connection permanently. The output
of this comparison therefore acts on the reader's structure.

On the first case, left says **yes** and right says **no**. The network
answers **yes**. Remove the check before presenting a different case,
where left says **no** and right says **yes**.

| First intervention | Route used next | Next answer |
|---|---|---|
| No check | Left | No |
| Check says no | Right | Yes |
| Check says yes | Left | No |
| Check says no, both alarms suppressed | Left | No |

The second row rules out simply copying the previous check. The fourth
isolates the effect of the alarm in this circuit. These rows do not
identify a unique mechanism from behaviour alone.

**From both routes enabled, a later answer reverses exactly when** the
left source failed the first check, the right source passed, and the two
disagree on the later case (`reversal_iff`). A change to abstention is a
different outcome. If both sources said yes and the check says no, the
network disables both despite the absence of conflict.

For **any finite history**, two retained enable bits suffice to continue
the update. Exactly one route survives if and only if some route fits
every check and the sources disagreed on at least one checked case
(`append_check`, `survives_iff`, `identified_iff`). On a fresh case the
reader then follows that route. It can still be wrong. A false check can
eliminate the good route forever (`failure_witness`).

## Boundaries and earlier work

We supply the two candidate routes, the priority, a later comparison
signal and the rule that removes a connection. Correctness requires a
reliable check. An apparent check copied from the answer can hide every
error. The network neither invents its checker nor learns the update rule.

- [The Room](../../papers/the-room-learning-constitution/TheRoom.lean) and
  [Room in One Head](../anchored-correctability/lean/AnchoredEvolution/RoomInOneHead.lean)
  concern incompatible claims. [SelfModel](../anchored-correctability/lean/AnchoredEvolution/SelfModel.lean)
  applies correctability to self-claims. Here the object of review is the
  network's own earlier answer.
- [WorldModel](../../formalization/cumulative-accessibility/CumulativeAccessibility/WorldModel.lean)
  studies the limits of irreversible narrowing. [CooperativeCorrection](../../formalization/cumulative-accessibility/CumulativeAccessibility/CooperativeCorrection.lean)
  separates exposing a clash from deciding who is wrong.
- The four information states follow the [Belnap–Dunn distinction](https://plato.stanford.edu/archives/win2024/entries/logic-manyvalued/)
  ([Belnap's chapter](https://doi.org/10.1007/978-94-010-1161-7_2), abstract).
  The monitoring/control distinction follows [Nelson and Narens, Figure 1](https://sites.socsci.uci.edu/~lnarens/1990/Nelson%26Narens_Book_Chapter_1990.pdf).
  The route update is a two-candidate instance of [Mitchell's version spaces](https://ijcai.org/proceedings/1977/0068.pdf).
  We make no priority claim.

**Open question.** When checks can fail, what evidence lets a network
reconsider its checker without losing the record of why it changed its mind?

## Reproduce

From the repository root with the package dependencies installed, run

```sh
cd formalization/cumulative-accessibility
lake build CumulativeAccessibility.ReflectiveDoubtBridge
lake env lean --run ../../research/reflective-doubt/Replay.lean
```

The main proof file also runs with Lean 4.33.0 alone. The bridge imports
the package's existing definition of compositional emergence.
