# When can a network question its own reader?

*D103 · 19 December 2026*

Two reports about the same proposition can disagree. A different question
is whether the rule I used to read those reports gave a wrong answer.
Consider a network that can later check its answer against an outcome.
What must survive until then?

## A test before building the network

Let `answer x` be the binary answer the network gave in situation `x`,
and `keep x` everything still accessible when the check arrives.
Require a deterministic monitor to say whether the old answer differs
from the check, for **either** possible check on each situation.

The monitor exists exactly when the old answer is recoverable from what
remains. If we can recover the answer, compare it with the check. Conversely,
ask the monitor what it would say if the check came back negative. A
mismatch in that case means the old answer was positive. This is a proof
about the monitor's function. It does not require sending a fictitious
check to the network.

The network can retain the answer, or it can retain enough to reconstruct
it. A separate physical layer is not required by this argument. If the
check already encodes the old answer, or only one check is possible in
each situation, the necessity argument need not apply.

## What would count as a change of reader?

Hold a later input fixed. Compare two copies starting with the same reader.
Give only one copy the check on its earlier answer. After the check has
gone, does the answer to the later input differ? Changing an answer on the
original trial alone would not meet this test.

This is a functional test of self-evaluation and revision. It leaves open
how a network acquires the ability to check, how it establishes trust in a
check, and what doubt feels like.
