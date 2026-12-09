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
- **That the patterns emerge rather than follow.** Most of them follow almost directly from the costs and from keeping unspent slack. Section 4 tests other spending rules.
- **Anything about real fields.** Values, upkeep, grid and geometry are chosen. The grid is tiny.
- **Endogenous retention, in this section.** Here whether to keep a combination as a source is set by hand. Section 5 lets the process decide, with a declared rule; retention there is endogenous but not slow.
- **Crossing and lock-in.** Labels here never exclude each other, so CROSSING.md's hysteresis does not appear in the motion.

## 4. Is the leap built in? Other spending rules

The strongest objection to section 2 was that the leap only happens because the spending rule (best payback first, otherwise save) was chosen to make it happen. So the same world was run under other rules. The results are in `spending_rules` of the output.

| Rule | D = 3 | D = 7 | D = 13 |
|---|---|---|---|
| Payback first, saves (section 2) | leap at 28, gap full at 33 | leap at 34, full at 41 | leap at 37, full at 47 |
| Cheapest first, saves | leap at 32, full at 36 | leap at 34, full at 41 | leap at 37, full at 47 |
| Fields full at start, saves | leap at 1, full at 4 | leap at 3, full at 10 | leap at 6, full at 15 |
| Fields full at start, no storage | no leap | no leap | no leap |
| Fields full at start, no storage, β = 1 | leap at 0, full at 2 | no leap | no leap |
| Steps must pay back within 5 periods | leap at 28 | no leap | no leap |
| Steps must pay back within 10 periods | leap at 28 | leap at 34 | no leap |

What this shows, in this model:
- **The order of buying does not decide the leap.** Payback-first and cheapest-first make the leap at the same time for D = 7 and 13.
- **Stored slack does.** "No storage" means unspent funds expire each period. Starting from full fields, without storage a leap happens only if one period's invested slack covers its cost: with β = 1 (4.32 a period) that is the narrowest gap (cost 3), never the wider ones. With storage, every distance is bridged; the wait grows with the distance. So the leap needs slack that is kept: a retained resource, not just a good rule.
- **Short horizons block leaps.** A rule that buys only steps that pay back within P periods never makes a leap whose payback D/v₂ is longer than P. This is the same pattern as CROSSING.md, where a short horizon favours not crossing, and the core result that capture wins under a steep discount.
- **A side effect to note.** Starting from one seed site per field, without storage nothing grows at all: even the first small step costs more than one period's slack. That depends on the chosen values and is not a result about leaps.

These three conditions are close to arithmetic once the costs are known: a leap of cost K needs a fund that can reach K, and a horizon at least K/v₂. The run confirms that nothing else in the loop gets in the way.

## 5. Letting the process decide what to keep

In section 2, keeping combined sites as sources was set by hand. Here the process decides online. Each period, a kept source is released if the one-off savings it would still bring to unvisited gap sites are no more than its upkeep over 10 periods. A new combination is kept only if it passes the same test. This is the repetition threshold of BRIDGE.md applied as a rule, with a declared look-ahead of 10 periods. A released source is not taken back.

| Source upkeep h_src | Gap full at: decided | fixed kept | fixed ablated | Most sources kept at once | Kept at the end |
|---:|---:|---:|---:|---:|---:|
| 0 | 41 | 41 | 56 | 3 | 0 |
| 0.05 | 41 | 41 | 56 | 3 | 0 |
| 0.5 | 42 | 43 | 56 | 1 | 0 |
| 1.5 | 45 | never | 56 | 1 | 0 |

So, in this model:
- **Deciding online is at least as good as the better fixed choice.** At low upkeep it matches keeping everything. At high upkeep, where keeping everything stalls, it still fills the gap, sooner than ablation.
- **Retention is temporary and local.** The process never keeps more than three sources at once. Each is released once the sites near it are built, and none is kept at the end. A source that has no more reuse ahead is not worth its upkeep: the "single-use scaffolds should fail" item of the vortex simulation plan.
- **The decision rule is a heuristic.** It adds up savings per target and ignores that targets also become sources for each other, and the look-ahead of 10 periods is chosen.

## 6. Can bridges pay for bridges?

The author asked whether a bridge can be paid for by the slack that an earlier bridge generates, and so on in a chain. A bridge earns nothing itself; it makes the combinations in its gap cheap, and those earn income. So the chain is: bridge, cheap combinations, more income, more slack, savings, next bridge.

**Setup** ([scripts/simulate_cascade.py](scripts/simulate_cascade.py), output in [results/cascade.json](results/cascade.json)). Six fields in a row with five gaps between them. To isolate the chain, the fields earn nothing: only combinations in the gaps earn (v₂ = 1 per period, upkeep 0.07). A starting fund pays the first bridge only. Every later bridge must be paid from slack that earlier bridges made possible. Same spending rule as before: best payback first, otherwise save.

| Case | Bridges made | Leap costs | Waits between leaps |
|---|---:|---|---|
| Equal spacing (distance 7 each) | 5 of 5 | 7, 7, 7, 7, 7 | 18, 3, 2, 2 |
| Doubling spacing | 5 of 5 | 3, 5, 9, 17, 33 | 13, 6, 4, 5 |
| Spacing growing faster than doubling | 5 of 5 | 3, 4, 7, 19, 73 | 13, 4, 5, 7 |
| Doubling spacing, value capped at 3 per gap | 5 of 5 | 3, 5, 9, 17, 33 | 11, 5, 6, 7 |
| High upkeep (each kept site costs as much as it earns) | 1 of 5 | 7 | none |
| No slack invested (β = 0) | 1 of 5 | 7 | none |
| Doubling spacing, steps must pay back within 20 periods | 4 of 5 | 3, 5, 9, 17 | 13, 6, 4 |

**What this shows, in this model:**
- **Yes, bridges can pay for bridges.** With positive net slack and savings, every gap is bridged, and from the second bridge on nothing else pays for them.
- **Three regimes, as expected.** With equal spacing the waits shrink: the chain accelerates. With doubling spacing they level off. When distances grow faster than total income (spacing growing faster than doubling, or a fixed value per gap), the waits grow: the chain slows.
- **Slowing is not stopping.** Opened regions keep earning and stored slack keeps growing, so the fund eventually reaches any bridge cost. In this model the chain stops only when net slack is zero or negative (high upkeep), when nothing is invested (β = 0), or when the horizon is shorter than a bridge's payback (the horizon of 20 periods stops it before the bridge of cost 33). These are the same three conditions as in section 4.
- **A modelling choice that matters.** A wider gap here holds more combination sites, so a far bridge opens a bigger region. That is why doubling spacing still levels off. Capping the value per gap removes that effect, and then the chain slows.

**What it does not show.** Whether real fields have regions that keep earning, or whether spacing grows like this, is not tested. And an accelerating chain of positive feedback is also the shape of capture: the model shows how fast it can grow, not whether that growth is healthy for the wider network (the repository's distributed regulation is meant to address that).

## 7. Does a stepping stone change the leap?

BRIDGE.md proves that the first site combining fields A and B costs at least their distance, by any route, so a field C between them cannot make that cheaper in total. What it might change is the size of the largest single leap, and whether the steps on the way pay for themselves.

**Setup** ([scripts/simulate_stepping_stone.py](scripts/simulate_stepping_stone.py), output in [results/stepping_stone.json](results/stepping_stone.json)). Two worlds with the same 13 columns between A and B, the same 39 valuable sites, the same value per site and the same total field income.
- *Direct:* fields A and B, distance 14. Combinations A+B in the gap.
- *Stepping stone:* field C (4 columns) in the middle, gaps of 4 and 5. Combinations A+C and C+B in the gaps, and A+B on C.

| Setting | World | First A+B at | Largest single step | Value from combinations by period 20 / 40 |
|---|---|---:|---:|---|
| Stored slack | direct | 6 | 14 | 241 / 1021 |
| Stored slack | stepping stone | 11 | 6 | 388 / 1168 |
| No storage, β = 1, field income 6.5 | direct | never | none | 0 / 0 |
| No storage, β = 1, field income 6.5 | stepping stone | 5 | 6 | 593 / 1373 |
| Stored slack, horizon 10 | direct | never | none | 0 / 0 |
| Stored slack, horizon 10 | stepping stone | 11 | 6 | 388 / 1168 |

**What this shows, in this model:**
- **The total is not cheaper.** In the stepping-stone world the route to the first A+B passes through A+C (cost 5), C+B (6) and A+B on C (5): 16, above the distance of 14, as BRIDGE.md requires.
- **The largest leap is smaller.** 6 instead of 14. That is decisive where leaps fail: without stored slack, or with a short horizon, only the stepping-stone world ever reaches A+B.
- **The steps pay on the way.** Even with stored slack and no horizon limit, where the direct world reaches A+B sooner (period 6 against 11), the stepping-stone world earns more by period 20 and by period 40, because its intermediate combinations start earning early.

So a stepping stone does not avoid the leap; it splits it into steps that can each be afforded and that each earn. That is the small-steps-and-leaps picture again, one level up: the intermediate field turns one costly leap into a sequence of cheaper ones.

**Limits.** The stepping-stone field is placed exactly in the middle; its own combinations are given the same value as A+B; both choices favour it. Field C's existence is assumed, not explained: the model does not say where stepping stones come from.

## 8. Crossing and lock-in in motion

This joins the two halves of the work: how knowledge grows (bridges) and why it sometimes does not (crossing).

**Setup** ([scripts/simulate_lockin.py](scripts/simulate_lockin.py), output in [results/lockin.json](results/lockin.json)).
- Field A believes p, field B believes not-p, and the two exclude each other. From period t_fact on, p is shown false.
- Each period, every A site still holding p uses the accounting of CROSSING.md: a tie within A is worth 1, a tie to a site in B 0.1, a share m of ties runs through a shared way of checking claims and survives crossing, being wrong costs 4 per period of which a share e falls on others, and what rests on p grows by 0.2 per period held.
- Acquiring not-p costs the distance to the nearest site that already holds it (BRIDGE.md), so crossing can spread from site to site.
- Each site has its own horizon, from 2 to 24 periods (sites nearer B look further ahead; a declared choice).
- Bridging into the gap works as in section 2, but only crossed A sites can serve as A's side of a combination. So until some A site crosses, nothing can be bridged.

**Results:**

| Varied | Setting | A sites that cross (of 12) | Gap combinations (of 18) | Value from combinations |
|---|---|---:|---:|---:|
| Shared method m | 0, 0.5 or 0.8 | 0 | 0 | 0 |
| Shared method m | 0.95 | 12 | 18 | 2013 |
| Fact appears at (m = 0.95) | 0 / 10 / 20 / 40 / 80 | 12 / 12 / 11 / 11 / 9 | 18 each | 2013 / 1945 / 1782 / 1422 / 702 |
| Share of loss on others e (m = 0.8) | 0 | 12 | 18 | 2013 |
| Share of loss on others e (m = 0.8) | 0.5 or 0.9 | 0 | 0 | 0 |
| Others' crossing seen (m = 0.95), fact at 0 / 20 / 40 | yes | 12 / 11 / 11 | | |
| Others' crossing seen (m = 0.95), fact at 0 / 20 / 40 | no, ties frozen | 9 / 8 / 7 | | |

What this shows, in this model:
- **Lock-in blocks growth, not just belief.** With too little shared method, no A site ever crosses, even when the fact is known from the start, and the whole gap stays unbuilt. In section 6, a high-upkeep chain stalled after the first bridge. Here the process stalls before the first bridge, for a different reason: the ties that run through the wrong belief.
- **A shared way of checking claims unlocks it.** Between m = 0.8 and m = 0.95 the outcome flips from nobody crossing to everybody crossing within two periods. The evidence is the same in both cases.
- **Late facts leave holdouts.** The longer p has been held before it is shown false, the more sites never cross (0, then 1, then 3 of 12), because what rests on p has grown. That is CROSSING.md's hysteresis in motion. The value lost grows faster: mostly from the delay, partly from holdouts.
- **Pushing the cost of being wrong onto others can block everything.** With the same shared method (m = 0.8), sites cross when they carry the whole loss and none cross when half falls on others.
- **Crossing spreads.** When sites see others cross, ties gained rise, ties lost fall and acquiring the new label gets closer; 3 or 4 more sites cross than when each site's tie accounting stays frozen. This is a tipping cascade, the crossing counterpart of section 6's bridges paying for bridges.

**Limits.** Every value is chosen, and the sharp flip between m = 0.8 and 0.95 depends on them. Sites only cross towards not-p, never back. B does not respond to A, and A as a group does not punish or welcome crossers beyond the tie accounting. Horizons are fixed and tied to position by choice. No real group, issue or person is modelled.

## 9. Next steps, all proposals

1. **Make the look-ahead endogenous.** In sections 5 and 8 horizons are fixed. Let it depend on slack, and see whether a poorer process keeps fewer sources and so slows itself down.
2. **Let B and the group respond.** In section 8 only A's sites decide. Let B welcome or ignore crossers, and let A raise or lower the price of leaving, and see when the cascade still tips.
3. **A synthesis note.** Map what is now derived, what is declared and what is only simulated onto the vortex spine of the network-vortex README, so the next step is chosen from the whole picture.

## Where I'm unsure or disagree

Section 4 answers the strongest objection partly, section 6 shows the same three conditions decide whether bridges can pay for bridges, section 7 shows why stepping stones matter most where those conditions fail, and section 8 shows lock-in stopping growth before the first bridge. The leap does not depend on the order in which steps are bought; it depends on stored slack and a long enough horizon. But those conditions are close to arithmetic, so the run confirms rather than discovers them. What the simulation adds is that the pieces fit together without contradiction, that the transfer test can be run in the form the repository's plan asks for and fails where it should, and that a simple online retention rule keeps sources only while they have reuse ahead. Everything rests on chosen values, a tiny grid and declared rules.
