# Work log · When a network builds its successor

13 December 2026. A research branch from main at 7911ad0. The question and tests are exploratory. Each checkpoint records the status at that time.

## 1 · Question before calculation

The author asked for a search for a conceptual advance towards the vortex, with the work documented as it proceeds. The open problem here is how the same retained structure might generate the means for a later change **and** change the work required to make that change. Can both effects be necessary even after allowing alternative routes?

Starting points:

- [DynamicVortex.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean) explicitly leaves the connection between extra slack and widened search to an application.
- [The existing bridge](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167) prices access for independent binary labels. A change of measurement can make its one-target bound exact. This says nothing by itself about income.
- [The pilot](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/169), [the growing dictionary](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170) and [the retention study](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/171) motivate testing against competent alternatives. A fixed rule can keep updating. A first success can use up capital.

Candidate mechanism: use one transport network for ordinary service and for delivering the inputs needed to change the network. Compute both costs from its actual state. Look for failure as well as success. No search has run at this checkpoint.

## Where I'm unsure or disagree

The one-target result also follows from elementary cuts. A useful application should survive losing its tensor terminology. Even an exact finite example of a network changing itself would leave the necessity of indefinite innovation and any claims about nature open.

## 2 · Choice of test

Pinned the [finite test](PLAN.md) before writing or running the enumerator. The key thought is to take the work of changing a network seriously as a load on that network. In the incremental protocol, the candidate cost is a difference of log determinants. This predicts path independence of total construction work and makes a check on double counting possible. The service account remains separate.

Read the contexts of [#160](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/160), [#172](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/172) and [#173](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/173). Here selection means choosing a physical modification under a budget. Neither learning a method nor hysteresis is assumed or tested. The demand here stays fixed while the capability being tested is broader.

## 3 · Implementation before results

The enumerator generates all valid three-date schedules including waits. The comparison unit is a labelled starting tree. We also group the duplicates up to permutation preserving the service pair as a set. Exact reserve comparisons reduce to the sign of a rational plus the logarithm of a positive rational. Bounds from the series for twice the inverse hyperbolic tangent certify each strict comparison. The script stops if it cannot decide. A separate grounded voltage solve checks the graph formulas. No outcome was used to set the plan.

## 4 · First run of the committed program

Ran `python3 census.py --write` from [09d8872](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/09d8872c8189f0e412546b7d5944a3077b85465d). No execution errors. The [primary row](summary.csv) gives a joint interval for all 125 starts, but **zero out of 125 meet the stricter two-decision criterion**. At duration 2, two labelled starts (one symmetry class) pass both. At duration 4, eighteen (two classes) do. These were prelisted sensitivities, with no change to the primary verdict. The empty upkeep case gives 83, so giving away maintenance can substantially change what we see.

This revealed a limit of the planned controls. A perturbation to purchase two can leave it affordable but cause a shortfall at purchase three. Losing by the deadline establishes an effect somewhere along the route. It need not show that the immediately following purchase was blocked. Also, the graph at zero openings is a donor of valuable initial capital. A strict interval alone does not mean all investment is internally funded.

## 5 · Post-search derivation, explicitly selected

The passing positive-upkeep case at service duration 2 is the star with its hub at one end of the service pair. That suggested reducing the problem to parallel paths. It also exposed a weakness: the starting money in the date test can contribute to all three purchases. I now ask for a different, stronger witness with just enough opening funds for one link and a genuine subsequent cash-flow constraint.

Exploratory choices after the census:

- Earn on a continuous service clock. The price of serving one fixed pair drops once, permanently. The final goal is indefinite solvency while delivering that service. No required links or terminal diameter. Permit waits, any missing link, cash carryover and free demolition without salvage. The post-change contract must be met even if no more modifications occur.
- Compare each of the two funding and two construction effects separately. For a demanding comparison waive **all** added upkeep for each disabled system. Count the best achievable time in any order. The clock counts units of delivered service. Construction is paid in work but takes no service time.
- The step costs on that star should be a = 1/2 + ln 3, b = 1/2 + ln(8/3), c = 1/2 + ln(5/2). Initial exploration by calculator gave a time of 7.53049 at upkeep 0.01 versus 7.60198 with one construction effect removed and that contributor's upkeep refunded. Waiving *all* upkeep in this control allows 7.40415, so the stronger comparison fails there. The proposed analytic interval is b/(1/3−h) + c/(1/2−2h) ≤ T < 5b. Use h = 1/400 and T = 7.37 inside this interval, with the post-cut price 0.45. Both the settings and the prices were chosen for an existence proof. They are not independent predictions.
- Check every alternative through three purchases and bound the cost of a fourth. Test whether any discontinuous cost law or extra opening funds remove the conclusion. Verify the proposed inequalities with rational enclosures.

This is a new post-search question. It does not revise the planned zero. The changes from the planned test and all choices above must travel with the example.

## 6 · Existence proof check

The continuous calculation passed the rational interval checks in [persistence.py](persistence.py). The [table](survival.csv) reports times along a viable three-purchase route if the initial price persisted. The proof separately excludes a fourth purchase by the cut, including after any free dismantling. The model pays for delivered service, has no interest or borrowing, and never gives away construction work. The smallest control time exceeds the full time by about 0.067 service units. At the selected cut, an extra 0.01 of initial capital preserves the separation and 0.02 defeats it. A second construction protocol also admits a window with its own first-link price and deadline.

This is conditional necessity of **finite** successive improvements. After the third link the best response can be to stop. The argument needs neither a learned controller nor increasing information content. It concerns a protocol that permits only whole upgrades at decision points.

## 7 · An escape route and a different theorem

Allowing partial links defeats the whole-link result at the same deadline. At the stand-alone schedule of prices, buy two full spokes and half of a third. The resulting resistance is 3/7. Charging upkeep even on a half-link still permits the price of 0.45. This is a material limitation. We should not infer that the threshold of 7.37 is structural.

Post hoc extension: keep the same initial star, payment cut, grant and overhead. Introduce fine increments, including every cross-link. Compare the full network with a construction rule that gives each link credit for its own partial progress and ignores the other upgrades when pricing it. Give the latter arm free upkeep. Under a symmetric allocation let u = x/(1+x), where x is spoke conductance. Preliminary floating-point quadrature gave about 4.093 service units for the continuous full route and 4.304 for the symmetric comparison. I varied upkeep and cut price to inspect sensitivity. This motivated a new example at 4.20. Those estimates alone say nothing about asymmetric competitors. The target now is a lower bound for **all** such competitors and a finite constructive upper bound. No claim that all four previous local interventions carry over.

## 8 · A sharper question

For fractional links, the prospective bound is an entire curve. At a given total outlay, a symmetric choice of the three spokes should maximize the service margin once the first grant is spent. The proof must also bound arbitrary cross-links, fewer active links with lower upkeep and any discarded work. If it holds, the minimum number of successive record margins becomes a one-dimensional optimization with a continuous choice of spending thresholds.

A floating-point search (an unconstrained trial left the domain of the logs, then bounded minimization succeeded) suggests seven earning stages need about 4.204 and eight about 4.190. These numbers motivated the candidate eight-stage witness and the choice to check seven rigorously. They will not be used as evidence. The 4.20 deadline was already chosen before this optimization. I will relax the problem in favour of seven-stage competitors by rounding their rates up and permitting earlier switches, then check a finite route with exact interval bounds. A failure to separate the two counts remains possible.

## 9 · Fractional checks and a candidate generalization

[The check](fractional.py) found the following bounds using rationals and enclosures for logarithms. A policy with eight earning stages needs less than 4.194627. Even the relaxation of seven stages needs more than 4.202326. The [symmetric schedule](schedule.csv) is an upper bound. The lower bound requires a separate argument about arbitrary designs and rates, not just the arithmetic in [stages.csv](stages.csv). With construction priced one link at a time and even free upkeep and unrestricted staging, a [different bound](feedback.csv) exceeds 4.27466. At full structural benefit, a uniform cap on the reinvestment fraction of 89.3% is insufficient even with free upkeep.

The candidate generalization is that the minimum time on a nested frontier equals a best upper sum of the reciprocal of the achievable margin. This would give an interval of deadlines requiring any specified finite number of record increases without increasing the number of vertices. It would also expose what the model gives away: the ability to make arbitrarily fine changes at no fixed time penalty. This deduction follows the example and was not a registered prediction.

## 10 · Proof after calculation

Wrote [the timing result](THEOREM.md) and [the fractional reduction](FRACTIONAL.md). The critical steps are the lower bound for arbitrary cross-links, the separate comparison with cheaper upkeep on one or two active upgrades, and a relaxation of continuous switching points in the direction favourable to the competitor. A one-dimensional frontier would be insufficient without an affordable path traversing it. A fixed rule remains enough to implement the example. There is no claim of novelty or independent certification.

## 11 · Second numerical route

The first remote workflow ran successfully. Because the deadline lies close to the seven-stage bound, I wrote a different discretization, logarithm evaluation and minimum calculation. It bounds the seven-stage time below by 4.202135791 at 16,384 cells. The coarser 8,192-cell run gave 4.2002953, still above 4.20. The check is useful against a numerical mistake, but both implementations share the analytic model and author.

## 12 · Earlier tensor calculation and references

Restored the original destination calculation and its 3,375 small comparisons in reproducible form. Added a limitation for two destinations and a map of [primary sources](SOURCES.md). The geometry paper, the physical model and the historical examples support different statements. The strongest calculation here does not depend on a tensor preprint.

## 13 · A separate test of paid transfer

The working theory (§§8–11 and 19) asks whether retaining the improvement opens access to an unvisited organization under matched gross budgets after upkeep. A better earning rate alone leaves this question open. A stronger question suggested by the equal-spoke solution is whether structure carried forward can help a task that has **zero immediate benefit for the job paying the bills**.

Use any unused link between two of the interior leaves, for example 12. Compare the cost of making a fixed conductance there, then removing all added spokes for free. This gives both arms the same end graph. The original branch can dismantle what it just built instead of keeping it. Charge one unit of upkeep before the probe and one on the target, with gross budget 1/4 for each arm. These are separate counterfactual trials, never extra income in the operating calculation. Equal voltages suggest no operating gain from 12. The anticipated construction resistance on 12 is twice one minus twice the current spoke parameter u. Check the first upkeep jump as well as later changes, and allow arbitrary detours.

This is an additional question after seeing the example. Also check when a symmetric state is necessary under a restriction on record stages. At a deadline with slack the time bound alone need not force that state.

## 14 · Can all surviving policies be forced to gain access?

Exploratory bisection gives maximum lateral conductances near 0.107 at the base, 0.124 at the first earning state and 0.153 at the last state of the displayed schedule. Merely seeing that path change its options would leave open whether the change is necessary. A promising way to exclude the escape is to remember every conductance ever bought, including additions later removed. Buying this combined graph monotonically can only cost less. A large lateral link should waste too much of the tight time allowance even when it has been dismantled by the end.

A quick calculation on a 2,048-cell grid suggested that the fastest time exceeds 4.09 and that capping net earnings at the equal-spoke margin for q = 0.9 takes over 4.31. I inspected other caps too. I will check a slightly more generous cap that ignores upkeep at q = 0.9. The selected test is a lateral link of conductance 0.11, with the original spokes removed, on the matched budget from entry 13. Look for an argument that no survivor could have tried this much lateral conductance before the cut and yet every survivor could now afford the target in a separate trial. Probe sizes, budgets and margins are selected for an existence result. Also examine the limit of tighter deadlines, where the best configuration at each level of spending might constrain all survivors.

## 15 · Transfer numbers

[The check](transfer.py) puts the least time above 4.0924. A net margin capped at 9/19 would require over 4.2751. Thus every survivor must use a higher rate before the cut. In the proof below this combines with an upper bound on the total lateral conductance ever installed, less than 0.09 when counting the peak on each link. A target of 0.11 on any one lateral link costs over 0.256 at the base and under 0.247 at that higher rate, with fees. The fixed budget of 0.25 separates them. These are separate trials. The timeline does not receive a windfall.

The first version of the script summed long rational series directly, producing very large denominators. The saved version floors each positive time term to trillionths before summing. The 1,024-cell lower sums verify the weaker bounds needed in the proof. [The table](transfer.csv) also checks the maximum affordable conductance at every stage of the example. Independent weighted minors verify zero benefit for the paying job along that symmetric route. That zero benefit need not hold on an asymmetric route.

## 16 · From one alternative to repeated access

The [fixed-budget proof](TRANSFER.md) uses the graph of all conductance maxima and two time bounds. The [repeated comparison](REPEATED.md) adds an argument about near-optimal routes. A unique best design at a given outlay means there is a positive time cost to staying away from it. The upper semicontinuity of the net margin and the positive fee on a lateral link are important. Finitely many such requirements can hold together when the deadline approaches the fastest possible transition. The result assumes arbitrarily fine increments and proves no specific number of necessary transfers at 4.20 beyond the comparison with the base.

Stopped the initial slow arithmetic run from entry 15 after the bounded-denominator version completed. The latter passed the remote replay. Neither that workflow nor the numerical cross-check verifies the mathematical reduction or replaces an outside reader.

## 17 · Final replay and scope

Ran all six commands listed in the [overview](README.md) together from the research directory. All passed, including regeneration checks for the eight tables. Both timing calculations place seven stages outside the deadline. The arithmetic for the transfer test passed on all ten configurations from the base to the endpoint. Checked the diagram and relative links. The original plan, evidence and failed primary result remain in place. The overview separates the specific deadline, the near-limit proof, and the claims that still require an independent reader. The root dialogue records the author's request and leaves his reading of the result open.

## 18 · Review of the interpretation

The author forwarded a review of [the original version](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/174/commits/51f494ea946500453ac9a54e5c0f05dd6a92c3f0). The reviewer explicitly disclaimed independence. The central objections are that resistance is already in the construction rule, the paid link is frozen, upkeep changed substantially, and the deadline selects the stage count. The first line gave these qualifications too little weight.

I reproduced the three symmetric outlays in the review, counting an active addition to 04 as one extra fee. A simpler asymmetric route suggests a stronger objection. Add one unit on 04 and only one third on 34. This permits 12 to keep its original resistance. Check the actual cash flow, optional removal, the trial budget and a route using only the paid link at a still higher cap. Separate a fixed-target comparison from the largest affordable size when varying upkeep.

A new question suggested by the review is how much of any effect can survive dropping the commissioning law entirely. Price an ordinary second unit flow on the retained network, with no dismantling or construction in the trial. Look for an explicit bound with 04 adjustable and an escape when sufficient direct capacity is available. This is a different test, proposed after review. It cannot change the census or validate the earlier interpretation.

## 19 · Results of the review checks

[The new script](review.py) reproduces the reviewer's symmetric construction table. With an allowance of one on 04, one earning stage suffices and the 12 resistance can remain 2. A determinant bound shows that the original grant alone is insufficient even when construction is optimized under this cap. At 1.25 extra on 04 the grant suffices. No deadline, grant, service price, target or budget was retuned. A further, deliberately wasteful route with a tiny fifth addition shows how a fixed charge before removal can defeat all three selected construction tests at cap one. Removing it before the fee would reverse that example.

The roughly 0.026 figure is the point where two fixed construction costs cross. The budget fails earlier. The displayed route loses long-run solvency at a much lower fee. The original upkeep of 0.1 would preclude all lasting configurations in the fixed-04 model at the new price.

For the separate operational question, the capacity of the direct link determines how much flow must use other paths. With at most one extra unit on 04, any network meeting the service price can carry at least two of the other three unit loads individually for less than 1.95 each, including upkeep. An algebraic bound gives this without a financing rule. A weighted-cofactor check covered 382 qualifying cases on a 648-case grid. No inference about untried construction, compounding or innovation follows from that operational comparison.

## 20 · Scope and prior result

The operational bound suggests a sharper classification. Count how many of the three leaf pairs must have strictly lower resistance in a solvent configuration as the cap on 04 increases. The minimum falls from three to two at 133/178 and from two to zero at 221/179. These are counts of gross resistance changes. The separate net bound at cap one includes upkeep. [The review response](REVIEW.md) gives the proof and endpoint examples.

A targeted check located [Tasaki (2009), Theorem 1.2](SOURCES.md). Applied to the negative reciprocal margin it gives the leading constant in the optimal partition error. The inverse dependence on the number of stages is already covered by this stronger result. No complete priority audit was attempted.

## 21 · Revision after review

Reframed the overview, timing figure, proof introductions and PR description around the restrictions and counterexamples. Numbered the dialogue entry D68 and added a short note under “Since this release”. The reviewer's view is distinguished from the author's own view. No comment has been submitted on the reviewer's behalf.

Reran the original six commands and the new review script locally. All seven passed. The research workflow also ran all seven checks successfully on the preceding proof commit. It tests this study only. No repository-wide Lean or independent proof verification is implied.

## 22 · The author's objection about the robot

The author forwarded a second criticism while the checks were running. It is more basic than the cost law. The original model optimizes a lasting service network. The robot in [The Arithmetic of Staying Alive](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/Individual_essays/The%20artihmetic%20of%20staying%20alive.tex) has to produce a whole next working system each cycle. Its ability to harvest next time depends on this cycle's success. The planner, the unchanged base, free persistence and accounting failure in this PR miss that causal test. Raising a fee does not supply it.

Read the essay's last section as well. The essay explicitly sets aside spatial delivery, assumes a working seed and distinguishes its accounting example from a population with reproducing variants. The new question is whether a larger total surplus can coincide with a loss of access because delivery to the point of rebuilding is limited. I will separate a worked accounting check from a brief for an independent implementation. No result from this service-network study establishes self-production.

## 23 · Separate accounting check and independent brief

The [brief for a new model](../self-rebuilding-network/BRIEF.md) makes every old component expire and asks for a causal handoff to a working successor. It treats one replacement, two independent descendants, strict widening of affordable tasks, and specialization as distinct outcomes. One unchanged successful copy in stationary conditions already supplies a counterexample to compulsory repeated improvement whenever that copy can repeat its own production.

The [worked accounting example](../self-rebuilding-network/README.md) keeps the essay's harvest and total costs but chooses how they are split between collector and workshop. A helper raises total slack from 4 to 5 but can cut extra work deliverable at the workshop from 2 to 0. At a different harvest, the higher-slack design can pay for fewer complete copies. The general cut condition follows from ordinary max-flow/min-cut. An independent experiment still needs an actual production rule and local decisions. The new check verifies only the accounting in 351 two-site integer cases. It does not run the proposed experiment.
