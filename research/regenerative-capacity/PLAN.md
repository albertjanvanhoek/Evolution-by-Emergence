# Can interdependence force progress?

16 December 2026 · Open study · D88 · Before writing or running the solver

The tree example asks whether partners changing one another's conditions
must grow in complexity to stay alive. [#184](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/184)
gave its network a fresh budget each period. Here the current harvest
depends on what the other participant just did. An external energy source
remains. Nobody gets next period's usable budget unconditionally.

## What was known when writing this

The equal relative margin calculation for two fixed needs was discussed
before this study. I chose a deliberately solvable counterexample family
and worked out a candidate optimum and witness by hand. The computations
below will try to break them. This is exploratory mathematics by one
investigator. It cannot confirm what happens in an ecosystem. No biological
meaning is attached to the numbers. No claim to priority.

## Model fixed for the test

At the start of a round, A and B have integer reserves x and y, with
capacities U and V. Each spends one to replace itself and chooses a
nonnegative integer effort a or b. All costs must be covered **before**
any return. A can spend up to 12 on service. B can spend up to one.
Falling short of a replacement ends joint survival.

An effort k mobilises 3k units of an external flow for the other role.
One is lost to setup whenever k is positive. Write
$g(0)=0,\ g(k)=3k-1$ otherwise. Thus the raw next holdings are

$$
x'=x-1-a+g(b),\qquad y'=y-1-b+g(a).
$$

Fill stores up to capacity. Count excess leaving the stores as available
work, once. No sale, transfers between stores, borrowing or credit for
storage depletion. For each fixed design, maximise mean exported work
over cycles that can run forever. The main measurement is W in units
per round. Also find the shortest period of a cycle attaining W. Full
stores are available for the fixed-design comparison. A cycle starting
lower can be replayed from full with the same eventual mean by monotonicity.

## Questions and ways the calculation could disagree

1. **Necessity.** Does keeping both alive require expanding their
   organisation? A single indefinitely repeatable constant exchange is
   enough to refute that universal claim. Remove one direction with no
   rebate or alternative source. Predict no indefinitely viable state.
2. **Complexity of production.** For $q=\min(U-1,\lfloor V/2\rfloor,12)$,
   predict $W=1-1/q$ and shortest optimal period q. Try every split with
   U and V at least two and total storage 4 through 22 inclusive, plus
   $(q+1,2q)$ through q = 12. Search the whole state graph without
   assuming a batch size or schedule. Any discrepancy refutes the formula
   on that domain. Separately test a rule reading local stocks with no
   internal clock. Period, number of actions and memory must be reported
   separately.
3. **Which mechanism matters?** Repeat at the twelve minimal designs
   $(q+1,2q)$ with proportional yield $g(k)=2k$ and with the original
   yield directed to the worker itself. Keep caps, action prices and
   timing fixed. Compare optimal periods, viable states and work. These
   are mechanical controls. Target choice can change actual uptake.
4. **Equality and resilience.** Among all splits at each even total,
   compare equal capacities with the best for W and separately for
   surviving a single loss. Start full, remove an integer amount from
   either store before its decision. Find the largest amount guaranteed
   tolerable, with adaptive recovery and no second shock. Equal capacities
   need only tie to count as best. Also take the worst phase on each
   candidate minimal cycle. An equality claim must name what is equal.
5. **Can the pair pay for its own expansion?** Start in the pre-delivery
   phase $(q+1,2)$ with capacities $(q+1,2q)$ at q = 1 or 2 and zero
   savings. Run 240 rounds or to the first unpaid bill. The candidate
   cycle activates A at full charge, spending q, and B each round.
   Charge $\lambda$ per round for every cell above the four baseline
   cells. Pay after receipt, using the current excess and past savings
   only. At a cycle boundary, expanding by one level costs three for the
   cells and one to fill A's extra cell. B's two extra cells start empty.
   Compare staying put, investing at the first affordable boundary, and
   investing only if next level's sustained rate strictly improves.
   Stop adding cells at q = 12. Keep unused earnings in a separate account
   which cannot rescue an unfunded replacement. Use
   $\lambda=0,1/90,1/24,1/16,1/10,1/6$.
   Report every path and whether the last design could persist beyond the
   cutoff. Growth could be affordable, stall or make the pair insolvent.
   No one learns a policy in this study.

## Interpretation

An improvement in sustainable output under a stated objective does not
show that survival demands the improvement. Choosing to expand, inheriting
a starting advantage, reading a physical state and evolving a new rule
are four different assumptions. A full account of the tree would still
need independent measurements, competing uses for resources, substitutes,
delayed feedback and a mechanism of inheritance and selection.
