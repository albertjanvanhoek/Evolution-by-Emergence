# Can a longer exchange routine evolve under selection for survival alone?

D89 · 16 December 2026 · Posted before implementation and outcome calculation

## The missing step

In [#185](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/185)
the partners could keep each other alive with one constant exchange.
A longer routine produced more surplus and could become necessary to
maintain what had already been built. The investigator supplied the
routine and investment rule. This study asks which behaviours can spread
from the constant exchange when the only test is joint survival.

This is an exact artificial selection model. The two partners act on
local information. They are inherited together as a pair. This assumes
aligned survival interests and does not explain the origin of cooperation
among unrelated individuals. There is no within-lifetime learning.

## Design

1. Use the mutual exchange and both replacement payments from [the pinned
   ledger](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/4f38065eecded06b8780303362a49491d64d5370/research/regenerative-capacity/renewal.py).
   Start each evaluation full. Use fixed storage capacities
   $(U,V)=(q+1,2q)$ with q = 4 primary, 2 and 3 smaller checks.
   No transfer, account, compulsory surplus, expansion, or price for
   controller entries. Discard overflow.
2. Before each decision independently draw one of three events. No loss
   has probability 6/8. A loss of one unit at A or B has probability 1/8
   each. Both partners observe only their own remaining store. They pay
   for replacement and service before receiving. Failure means either
   has zero after the loss or after the ensuing update. No restart.
3. A heritable pair of tables returns one feasible integer effort for
   each own stock. A's choice at x is 0 through x−1, B's at y is zero or
   one, with zero forced at one. Both may change. The ancestor works one
   unit whenever able on both sides. No clock, partner readings or
   additional memory. Enumerate all $U!\,2^{V-1}$ pairs, 15,360 at q = 4.
4. Score by the exact probability of surviving 48 complete rounds.
   Both action tables stay fixed within each evaluation. The model
   compares true probabilities, with no sampling error or selection cost.
   Use integer counts of weather histories and the same law for every
   pair. Evaluate 24 and 96 rounds as sensitivities. At q = 4 also test
   total loss risks 1/16 and 1/2 split equally over the partners.
   At q = 4 and 48 rounds compare with proportional yield (two per
   effort), with self-directed yield, and with no loss. The first two
   use the primary risk. Keep the table space and initial reserves fixed.
5. For comparison, give a planner the two post-loss stocks and time
   remaining, without future draws. Compute its survival probability
   by backward induction. Treat it as a bound. Also score the old
   maximum-output rule from #185. Optimising the mean surplus is a
   different objective.

## Inheritance and counterfactuals

An edit changes one entry of one partner to another legal value. All
such single edits have equal proposal probability. A rejected proposal
leaves the resident unchanged. Evaluate three processes from the ancestor.

- Strict selection accepts exactly the edits that increase survival.
- Selection with ties accepts increases and exact ties.
- Random change accepts every proposal, including harmful ones.

For each, compute the exact distribution after 0, 1, 2, 4, 8, 16, 32
and **64** proposals at the primary setting. Compare expected survival
and the chance of occupying an optimum. Also search all strictly
increasing and all nondecreasing paths, irrespective of length. Report
a shortest path to the best accessible score in each graph. Do not equate
an available path with the probability that a walk takes it.

## Tests that can fail

- **Timing.** Return each inherited pair to full stores, switch off
  losses and run until failure or recurrence. Record failure separately.
  For survivors, measure the least period of the joint action word
  after transients and mean exported work on the cycle. A uniform
  need for longer timing at the primary optimum requires every
  best-scoring table pair to survive this return test with period
  greater than one. A constant best performer or a failure counts
  against that statement. A rise during selection requires more
  probability on periods above one after 64 tie-allowing proposals
  than under random change and than in the ancestor.
- **Joint change.** Optimise A with ancestral B and B with ancestral A.
  A strict gain beyond both restricted optima is needed to say both
  partners must change for the best survival. Report ties as such.
- **Access.** Ties are necessary to reach the best score by single
  nondecreasing changes only if the graph with ties reaches it and
  the strict graph does not. A practical advantage at 64 proposals
  separately requires greater expected survival than strict selection.
  If neither graph reaches the optimum, report the gap.
- **Limits.** Report all sensitivities, even if they reverse the result.
  For q = 4, evaluate every primary winner, without reselection, at
  the other loss probabilities and horizons. This is a model check,
  not independent data. Report how many outcomes tie. No significance
  tests over arbitrary model settings.

The prior calculation in #185 established a feasible long-cycle rule
without losses. It gives no answer to the comparisons above. One
investigator formulated and runs this study. Further analyses after
outcomes are seen will be labelled exploratory.
