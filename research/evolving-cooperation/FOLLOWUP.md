# Follow-up after the 48-round comparison

16 December 2026 · Exploratory · Written before the follow-up calculations

## What prompted this

The planned primary result was a failure of access. The only reachable
rules at A were 1111, 1211 and 0211. The unique optimum was 0202.
B kept its ancestral rule. Exact ties changed nothing. The planned reset
to full stores classifies 0211 as constant and 0202 as alternating.

Looking at the tables suggests two possible oversights. At low reserves
0211 can alternate between spending zero and two. Replenishing the pair
may erase the effect of past losses. And the last two entries of 0202
are copies of the first two. These observations informed this follow-up.
No support for duplication in general can be inferred from that example
alone.

## 1. Hold the rule fixed. Change the state while removing the shocks.

For each of those four pairs, start full under the primary weather.
After 0, 1, 2, 4, 8, 16, 24, 48 or 96 rounds, propagate all remaining
probability exactly. Fork each survivor. Stop losses in both branches.
Leave reserves as they are in one branch and refill both stores in the
other. Follow to failure or recurrence. Report the probability of a
longer action cycle among survivors and among all starts, the probability
of delayed failure, and the long-run mean surplus with failures scored
zero. Include the two deterministic histories where exactly the first
two shocks land on A or exactly the first two land on B.

Then compare another 48 risky rounds, with the original weather law in
both arms, from actual and refilled states at round 48. A difference in
behaviour alone does not establish a survival advantage. Use all 40 positive states per
rule to check the no-shock basins.

## 2. How hard is the barrier?

Starting at 0211 and ancestral B, try every single-entry path in the
original rule space, including paths changing B. Find the largest possible
minimum score along a path to the primary optimum. Separately minimise
the largest single decrease in score on such a path. Show both direct
orders of editing 0211 into 0202 as well as an optimal path for each
criterion. A lower intermediate score need not make a larger change
evolutionarily impossible. The main rule simply forbids that decrease.

## 3. Can copying help at the same proposal budget?

The pattern in the primary optimum suggested a block size of two.
Compare strict selection from the same ancestor for 64 proposals in
four regimes. Proposal probabilities are exogenous, as in the main test.

* Ordinary single edits throughout.
* With probability 3/4 use the ordinary edit. Otherwise choose a mutable
  role uniformly and then an ordered pair of disjoint consecutive
  two-entry blocks within that role uniformly. Copy the first block into
  the second. Reject an illegal assignment or a move that would change
  fewer than two entries. There is no redraw.
* Same, but reverse the copied block. This controls for using existing
  values while changing their order.
* Same draws, but overwrite both target entries independently with
  uniformly chosen legal values different from their current assignments.
  This stronger control always proposes two real changes. It may
  accidentally propose a copy. Copying is given no selection bonus.

Use the whole primary space, and separately freeze B to its ancestral
table at q = 4, 5, 6, 7. The three larger capacities have not yet been
evaluated. They test transfer **only among A rules** with B fixed.
The weather, evaluation horizon and proposal count stay fixed.
For the A-only comparison all proposals go to A in every regime.
A proposal is one evaluation regardless of how many entries change.

Compare expected 48-round survival, mass at the optimum, chance of a
longer routine after the original full reset, and highest reachable
score. The primary comparison of interest is copying versus fresh
two-entry changes. Call the advantage consistent only if copying
strictly improves expected survival over fresh changes at all three
larger sizes. Retain all comparisons. Greater access and greater
expected performance are separate claims.
