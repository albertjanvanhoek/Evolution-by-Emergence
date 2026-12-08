# Task 6: a minimal dynamic vortex on derived costs

8 December 2026. **Status: an exploratory simulation of one declared model. Deterministic, reproducible, small. Not a theorem and not a result about the world.**

The question: put the costs of [BRIDGE.md](BRIDGE.md) into the vortex loop (income, upkeep, slack, exploration) and let it run. Do the vortex model's predictions come out, and does keeping a bridge pass the repository's transfer test, including cases where it should fail?

This is the first vortex run in the repository whose step costs are derived rather than chosen: they are the costs proved in BRIDGE.md. Values, upkeep and the spending rule are still chosen.

## 1. The model

- **World.** A strip of grid sites, three rows high. Field A (4 columns) on the left, field B (4 columns) on the right, and a gap of g columns between them. The distance between the field edges is D = g + 1.
- **What has value.** Label A has value v₁ per period only inside field A, label B only inside field B. A site holding both labels has value v₂ per period, and only in the gap (a combination).
- **Costs (from BRIDGE.md).** Copying one label to a site costs its distance to the nearest holder. Combining both at a site costs the sum of its distances to the nearest holder of each.
- **The loop, each period.** Income from held sites, minus upkeep (h₁ per single label, h₂ per combination, plus h_src per combination kept as a source), gives the slack L. A share β of L goes into a fund. The fund buys steps in order of payback, cost divided by value per period. If the best-payback step costs more than the fund, the fund is saved.
- **Kept or ablated.** Kept: a combined site can serve as a source for later combinations and pays the extra upkeep h_src. Ablated: combined sites still give their value, but later steps cannot draw on them, and they pay no source upkeep.
- **Defaults.** g = 6 (D = 7), β = ½, v₁ = 0.2, v₂ = 1, h₁ = h₂ = 0.02, h_src = 0.05, 150 periods. One seed site per field.

Code: [scripts/simulate_vortex.py](scripts/simulate_vortex.py). Output: [results/vortex_dynamics.json](results/vortex_dynamics.json), including every purchase of the baseline run. It runs in under a second and is in CI, which fails if a rerun differs from the saved output.

## 2. What happens

**Two speeds, then a leap and a burst.** In the baseline, the fields fill with small steps of cost 1 or so, from period 0 to period 31. Then nothing affordable is left except combinations, and the first one costs 7. The fund saves for 3 periods, makes the leap at period 34, and then the whole gap (18 sites) fills by period 41, each later combination costing at most 2.

**The wait grows with the distance between fields.** Once the fields are full, the wait before the first combination is 2, 3, 4, 5 and 6 periods for D = 5, 7, 9, 11 and 13. The leap always costs at least D, as BRIDGE.md proves. (For D = 3 the leap is cheap enough to come before the fields are full.)

**More slack, shorter waits.** For β = ¼, ½ and 1 the wait after the fields are full is 7, 3 and 1 periods, and the gap is full at period 81, 41 and 21. This is the vortex README's prediction, holding opportunity fixed: more slack put into exploration gives no lower rate of reorganization.

**Keeping the bridge, and when it fails.**

| Source upkeep h_src | Gap full at, kept | Gap full at, ablated | Combinations by the end, kept / ablated |
|---:|---:|---:|---|
| 0 | 41 | 56 | 18 / 18 |
| 0.05 | 41 | 56 | 18 / 18 |
| 0.5 | 43 | 56 | 18 / 18 |
| 1.5 | never | 56 | 9 / 18 |

At low upkeep, keeping combined sites as sources fills the gap about 15 periods sooner: later combinations cost 2 instead of 7. When each kept source costs more to maintain than a combination earns (1.5 against v₂ = 1), keeping becomes a burden: slack falls with each new combination and the process stalls at 9 of 18.

**The transfer test of the vortex plan.** The plan in [../network-vortex-theory/simulations/README.md](../network-vortex-theory/simulations/README.md) asks for kept and ablated states compared at the same gross budget, on targets not yet visited, with upkeep counted. Here: the state right after the first combination; the 17 gap sites not yet combined as held-out targets; a gross budget of 20 over 20 periods; the kept state pays its source upkeep out of that budget.

| Source upkeep h_src | Budget left, kept | Held-out targets reached, kept | Reached, ablated |
|---:|---:|---:|---:|
| 0 | 20 | 10 | 2 |
| 0.05 | 19 | 9 | 2 |
| 0.5 | 10 | 5 | 2 |
| 1.0 | 0 | 0 | 2 |

So retention passes the transfer test when its upkeep is low, and fails it when upkeep eats the budget. Both outcomes are legitimate, as the plan requires.

## 3. What this shows, and what it does not

**Shows, in this model:** the parts proved separately (cheap steps, a forced leap, cheap reuse after a kept bridge, upkeep as a cost of keeping) work together in one loop. They produce the punctuated pattern, the waiting time that grows with distance, the slack prediction, and a transfer test with success and failure cases.

**Does not show:**
- **That the patterns emerge rather than follow.** Most of them follow almost directly from the costs and from the spending rule (best payback first, save otherwise). A different rule, for example spending on the cheapest step first, might never save for the leap. The rule is a choice.
- **Anything about real fields.** Values, upkeep, grid and geometry are chosen. The grid is tiny.
- **Endogenous retention.** Whether to keep a combination as a source is set by hand (kept or ablated), not decided by the process. The vortex asks for retention to be endogenous and slow; this run does not have that.
- **Crossing and lock-in.** Labels here never exclude each other, so CROSSING.md's hysteresis does not appear in the motion.

## 4. Next steps, all proposals

1. **Let the process decide what to keep.** Each period, keep a combined site as a source only if its expected reuse pays for its upkeep: the repetition threshold, now decided online. Check whether the decisions match the threshold in BRIDGE.md.
2. **Vary the spending rule.** Cheapest-first, payback-first and a fixed savings rate. Which rules ever make the leap, and how long do they wait?
3. **A third field between the two.** Does a stepping stone change the forced leap, and when?
4. **Bring in crossing.** Make the labels exclusive in part of the world, with ties that have value, and see whether lock-in appears as a stall the way the high-upkeep case stalls here.

## Where I'm unsure or disagree

The simulation is honest about its mechanics, but it is easy to read more into it than it holds. The punctuation is close to built in by the payback rule plus saving. What the run adds is that the pieces fit together without contradiction, that the transfer test can be run on them in the form the repository's plan asks for, and that it fails where it should. Next step 2 would test the strongest objection: that the leap only happens because the spending rule was chosen to make it happen.
