# Can removing things reveal all the ways a network could recover?

D90 · Exploratory, after the [primary counts](data/maps.csv) and before
running the comparison of indistinguishable systems · 16 December 2026

A route with a backup could be indispensable on an alternating cycle.
It follows that the list of effective backups can change without altering
the rules. This prompted a second question. Can even a perfect record
of responses to losses uncover all the backups available after assembly?

## Proposed discriminator

Use only the proper nonempty cycles of the minimal maps in [the plan](PLAN.md).
Fix a labelled cycle O, with rotations identified. Compare systems under
every one-step removal of available roles at every phase, including no
removal. Group two cases together exactly when they have the same cycle
and the same next state for every such test. A case is one map and cycle.

I expect agreement to extend to arbitrarily long sequences of deletions.
Any smaller state at a phase produces a subset of the next ordinary
state by monotonicity. Hence it can never use a combination of inputs
that was never present together on that cycle. In the irredundant route
representation, all routes enabled somewhere on the cycle should also
be identifiable. This says nothing about identifying which actual
provider did the work.

A candidate pair is the planned three-role example together with the
same system given an extra way for B to return when B and C coincide.
Neither AB nor AC contains BC. After assembly remove the shared route
AC to B and compare persistence. This witness was designed by hand.
Also look for a pair in the four-role class without self-inputs.

## Enumeration

Within each group, for each route enabled somewhere on the cycle, ask
if the group contains both a map that survives and a map that fails
after the route is permanently removed **from full presence**. Count
groups with any such ambiguity, and group–route pairs with ambiguity.
Report the denominator restricted to routes indispensable on the cycle
as well. Avoid weighting a group by how many compatible maps it has.

Independently predict ambiguity from only the deletion record,
monotonicity, the input restriction and minimality. Retain the visible
routes alone, then try adding one previously unobservable minimal
alternative. If some allowed addition preserves minimality, predict
ambiguity for a sole visible route to that role. A visible second
route rules out ambiguity. Compare with the enumerated compatible maps.
Count the minimum additional roles required in a one-step probe of a
candidate alternative when removals are free, allowing any initial
phase. This is a witness cost, not the cost of testing all alternatives.

## A possible measure of change

Hold the list of possible losses fixed across histories. For the
hand-built pair count all permanent combinations of failures of the
**four shared visible routes**, including the empty combination. For
each, test indefinite nonextinction from AB and from ABC. If extending
B for one round from AB suffices to reach ABC, withdraw support before
testing. At full presence predict a product of the counts of deletions
that leave each output at least one way to return. Check by trajectory
enumeration. This is a count of possibilities under a chosen menu.
No distribution of real shocks or price of extra lifetimes is assumed.

Keep the whole second analysis exploratory. This is a check on a logical
boundary of a small model. It does not test the actual origin of an
organism, nor does it establish a unique measure of progress.
