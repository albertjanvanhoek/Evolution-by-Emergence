# Can a temporary overlap make a permanent substitute possible?

D90 · 16 December 2026 · Design before implementation and enumeration

[The question left by #186](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f3f4df14cedab5efd34e5c6a99ea8e46fd3ec4a1/research/evolving-cooperation/ORIGIN.md)
is what must come first for a relationship to renew itself. There,
a minimal set of roles could sometimes take turns indefinitely, even
though the full set was unreachable from a proper start. This study
asks whether the same action can be indispensable on that recurring
sequence and dispensable after a brief change of timing.

## Fix the rules and the meaning of persistence

A role means a capacity available for one round. The state X lists
which roles are currently available. F(X) lists all newly produced roles
for the next round. No automatic carryover. No creation from empty.
Ordinary resources outside the system remain available. All enabled
outputs are jointly feasible, inputs can be shared and extra roles
cannot prevent production. A route is one inclusion-minimal set of
inputs sufficient to produce a specified role. Alternative routes are
declared before blocking anything. This convention describes distinct
ways of supplying a role, without identifying a specific physical worker.

Require F(S) = S. Call S minimal when no nonempty proper subset X can
renew every one of its members in one round, i.e. X is never a subset
of F(X). Survival means never reaching empty under the stated rules.
Full presence means reaching S. Record both. The activity being tested
does not enter the definition of survival.

## Hypotheses already suggested by the earlier calculation

1. **Recurrence.** In a minimal n-role system, n consecutive nonempty
   states must together contain every role. Look for an exception and
   check sharpness on a directed ring.
2. **Temporary overlap.** Each new instance, founders included, may
   serve in its ordinary round and once more. Even when an older one
   is active, a newly supplied instance gets its own lifetime. During
   this intervention use Y(0) = X, Y(1) = X union F(X), then
   Y(t+1) = F(Y(t)) union F(Y(t−1)). The extra round applies once per
   birth. The old instance cannot keep extending its own lifetime.
   Stop the intervention when full presence is first achieved. Check
   that ordinary renewal then suffices. For every indefinitely surviving
   proper start, predict a hit by 2n−3 transitions for n at least two.
   Test whether this bound can be attained.
3. **Substitution.** Start on each nonempty proper recurring cycle.
   Suppress a single route permanently. Compare with suppressing it
   from full presence, including full presence reached after temporary
   overlap. Removing all routes for an output is the control. Predict
   that at least one route with an alternative matters to survival on a
   cycle despite being dispensable from full presence. The example
   A from B or C, B from A and C, C from A and B suggested this test.
   Its existence is anticipated. A separate four-role check asks whether
   this occurs beyond that example.
4. **Duration.** Predict phase independence of survival after a permanent
   route block on a given cycle. Compare with suppressing the same route
   for one transition and then restoring it. Keep cases where a one-round
   loss has opposite outcomes at different phases. Check both kinds of
   interruption even if no such case exists.

## Limits and comparisons

Compare temporary overlap with giving **only the founders** one extra
round, and with allowing unlimited retention during assembly. Check
whether temporary overlap can rescue a start that would otherwise die,
whether it ever fails when unlimited retention succeeds, and whether
founder-only overlap is sufficient for all surviving starts. For these
questions retain counterexamples in either direction. No need to posit
a cost function. A lifetime extension is a real intervention and could
be costly. Do not equate synchrony with efficiency.

Enumerate every monotone production map with fixed empty and full
states on two and three labelled roles. The totals and counts of minimal
and recurring systems are known from #186. Repeat on four roles with
one restriction fixed here for tractability. No route may use its own
output as an input. Enumerate all monotone rules on the other three
roles, including every mixture of joint and alternative inputs. Test
the predicted bounds also on rings of sizes 2 through 12.

Count maps, map–start pairs and cycle–route pairs separately. Count a
cycle once up to rotation. Check every phase, including phases in which
the chosen route is inactive. Compare the pattern of pulse outcomes
also among active phases only. Use exact finite-state recurrence. Retain
a reproducible list of the exceptions or witnesses. No sampling,
significance tests or biological frequencies. The design and tests
are by the same investigator. Mark any work added after results as
exploratory.
