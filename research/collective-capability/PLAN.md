# Can shared access create further access?

16 December 2026 · Open study · Research branch against main

The author's smartphone example asks about doing more with the same effort,
and what that gain makes possible next. Count distinct outcomes available to
a person at fixed gross work, then ask what survives a specific withdrawal.
This is an exploratory construction. One investigator designs and runs it.
The task, prices, horizons and wiring rules are choices, not estimates.

## What was already seen

The idea and illustrative examples preceded this plan. The investigator
has seen the tool ranking results, including the five-check comparison,
and the two published series in [#179](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/179).
The comparisons with generated graphs and the numerical ring experiment
are specified here before running them. No claim of independent confirmation.

## 1. Two controls using the existing observations

Use the saved files from `research/package-vortex` at
`5016bda7bfd1475222f0f64ad37a9a09383f2c9e`. No fresh queries.

* **Ranking.** Keep all 18 names. Pool the 2020–25 paper–tool matches
  (domain `all`). Compare 2019 order, previous-year order, pooled and
  annual hindsight at every budget from 0 to 18 unit checks. Split boundary
  ties uniformly. Compare distinct slots with matches covered. Recover the
  previous work totals by summing the misses over budgets.
* **Growth.** At each of the 18 all-package snapshots, match exactly the
  numbers of vertices and arcs. Repeat with the 12 live snapshots as an
  aggregate sensitivity. Each sequence starts with eight roots. Spread
  each interval's additional arcs as evenly as possible across its new
  vertices in arrival order, assigning any remainder to the earliest.
  For each source sample distinct older targets uniformly, without using
  their popularity, usefulness or reach. Use 12 draws of the entire history
  (seeds 0–11). Compute exact mean directed reach for each generated graph
  and compare log-reach slopes on log size and calendar year to the
  published sampled means. Show all draws. If the observed rate lies inside
  or below their range, growth at least as fast needs no selection for
  usefulness in this example. If above, this comparator fails to match it.
  Also derive the extremes for this same list of outdegrees by wiring
  only to roots or always including the preceding non-root when possible.
  The lists are artificial. Aggregate histories do not identify actual
  outdegrees, node turnover, revisions or valid dependencies. This is a
  possibility check, not a randomisation test on the original graph.

## 2. A paired intervention on what a link permits

Sixteen towns on a bidirectional cycle. Each can send a message to any
other. A goal is a specific ordered origin and destination. Routes and
technologies are substitutable. Work costs are deterministic. Charge four
units each period to keep the ring, plus m per installed diameter. Traversal
costs four per edge. A capability census considers one requested message at
a time under the same gross budget B, never all messages together.

Install a temporary link (0,8) from outside. Both main arms may send
messages over it and must pay the same fee for it. In one arm builders may
also cross it. In the other they may use everything else. A third arm has
no temporary link and pays no fee for it. Start with no other diameters.
Repeat with a permanent diameter (4,12) common to all arms.

In each build period offer one of the remaining diameters (i,i+8), uniformly
with replacement, to all arms. The same offer goes to each. Build it if
missing and affordable. Pay all current upkeep and four per edge on a
shortest permitted route between its ends, plus two for installation. Require
that next period's upkeep fits. A new diameter works from the next period.
Installed permanent links stay and cost upkeep. No money carries over.
Build periods are used for work on the network. A census is a separate
possible use of a period. No extra message traffic is delivered for free.

After h build periods withdraw the original temporary link and its fee in
all arms. Compare the sets of affordable messages under a fresh B. Pair
the full offer history, count multiplicities exactly, and compute the
eventual absorbing distribution as a check on persistence.

* Primary B = 23, m = 1, h = 8. Also h = 0, 1, 2, 4, 16, 32 and eventual.
  Report the h = 8 comparison for B = 4 through 48 and m = 0, 1, 2, 4
  with both backgrounds. Mark unaffordable initial states explicitly.
* Record opened, lost and retained pairs on introduction. Report capability
  per origin and its change. Also integrate the budget curve up to B to
  capture savings that do not cross B.
* Let D count pairs opened on introduction. Compare the reusable arm after
  withdrawal with each control. Count paired gains P, losses Q, and gains
  U among pairs **outside both original menus**. Divide expected U and
  expected |P| minus expected |Q| separately by D. Leave ratios undefined
  when D = 0. No repeated credit for the same pair within a census.
* A positive effect needs a positive expected net difference. Additional
  possibilities beyond the original menus require positive expected U.
  Report if either ratio exceeds one and whether the effect persists.
  A nonpositive net result counts against a benefit at that setting even
  if some people gain. Show all budgets, including zero and adverse effects.

This asks about a finite network under a supplied investment rule. It
does not estimate a reproduction number for life, demonstrate how a
network learns the rule, or show who would fund the first investment.
