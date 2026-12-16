# One model of Evolution by Emergence

*D89 · 16 December 2026 · version 1: the ledger and accessibility · core Lean, no Mathlib · not yet reviewed*

## Why

The core ([CORE.md](../../CORE.md), [EbECore.lean](../ebe-core/EbECore.lean)) lists about eighty results, proved in many separate settings: different types, different notions of cost, different files. Each result is checked, but there is no single object they are all about. Since D62, fifteen pull requests have stayed open, and none of them touches a Lean file. Most built a new quantity in a simulation or on data (R per package, a feedback ratio, a coupled R, reach, collective capability) without naming which formal object of the core it estimates. The author: "We circle around the same things on this repository." and "Work toward one model - one formalization for EbE".

This folder starts that one model. Each later version adds a part to the same structure, rather than a new setting.

## The model

A model has three ingredients ([EbEModel.lean](EbEModel.lean)):

| Ingredient | Meaning |
|---|---|
| `uptake R` | what a kept repertoire `R` takes up from outside each step |
| `upkeep x` | what one kept capacity `x` costs to keep each step |
| `edge R x z = some k` | with `R` kept, capacity `z` can be made from capacity `x` at cost `k` |

Everything else is defined from these:

- **Slack** = uptake − upkeep. The repertoire is **viable** while slack is not negative. This is the ledger of step 1 in CORE.md.
- A **route** starts at a kept capacity and follows derivations; its cost is the sum. A capacity is **accessible within budget b** when some route costs at most b. It is **reachable now** when some route costs at most the current slack. This is where the ledger and accessibility meet.
- Keeping a capacity changes both halves at once. It adds upkeep and perhaps uptake, it adds a starting point, and, because `edge` may depend on what is kept, it can make new or cheaper derivations. A kept tool changes what can be tried, which is the "second-order click" of step 5.
- An **opening** at budget b: not accessible within b before, accessible after. A **lower cost**: already possible before, now cheaper than every old route. This is the efficiency the author described with the smartphone: finding someone was possible before, it became cheaper.
- A **turn of the vortex**: a kept capacity that keeps the repertoire viable, does not lower slack, loses no access, and opens something at some budget.

## What is proved

All results are close to their definitions. They fix the shape of the accounting; the substance lies in how a real system is mapped onto `uptake`, `upkeep` and `edge`.

| Result | In words | Limits |
|---|---|---|
| `viable_iff`, `slack_after_keeping` | slack changes by the uptake an item adds minus its upkeep | one step, whole numbers |
| `self_financing_keeps_slack`, `unfinanced_lowers_slack` | an item that brings in at least its upkeep does not lower slack; one that brings in less does | no time, no loss |
| `route_transfer`, `retention_preserves_access` | if keeping something removes no starting point and raises no cost, nothing accessible is lost at any budget | the "no cost raised" premise is assumed, not derived |
| `lower_cost_opens_at_some_budget` | a lower cost is an opening at some budget | — |
| `no_opening_at_generous_budget` | at a budget at which something was already accessible, a lower cost is invisible to a count of what is accessible | — |
| `paid_opening_needs_saving` | keeping an item that adds no uptake makes something reachable now only if the route it saves exceeds its own upkeep | items that also add uptake are covered by `saving_over_upkeep_opens` only through the slack |
| `saving_over_upkeep_opens` | conversely, if the new route plus the item's upkeep fits in the old slack, the target becomes reachable now | — |
| `turn_keeps_reach_now` | after a turn, everything reachable now stays reachable now | — |
| `witness_*` | five capacities: keeping an intermediate lowers a cost from 6 to 2 and raises slack from 8 to 10 (a turn); keeping a tool opens a capacity that was not accessible at any budget | one small example |

`Audit.lean` prints the axioms of every result; none depends on `sorryAx`.

## The existing core results this model restates

These rows of [CORE.md](../../CORE.md) have a counterpart here, in one setting. The counterparts are restatements, not proofs that the originals follow. Several originals are more general (real-valued costs, finite horizons, weighted kernels).

| CORE.md step | Original | Here |
|---|---|---|
| 1 | `internallyViableAt_iff_internalSlack_nonneg` | `viable_iff` |
| 1 | `self_financing_never_binds` (count level) | `self_financing_keeps_slack` (one item) |
| 5 | `kernelDominance_preserves_accessibility` | `retention_preserves_access` |
| 5 | `route_saving_exceeds_marginal_upkeep_opens_paid_window` | `saving_over_upkeep_opens` |
| 5 | `positivePaidOpening_requires_kernel_advantage`, `no_paidOpening_without_kernel_change` | `paid_opening_needs_saving` |
| 5 | `retained_intermediate_creates_second_round_access` | `witness_lower_cost` |
| 5 | `new_parent_set_implies_secondOrderClick` | `witness_tool_opens` |
| 5 | `dynamicVortexTurn_opens_budget_and_futureSearch` | `Turn`, `turn_keeps_reach_now` |
| — | `strictlyLessViscousOn_opens_budget_window` (`QuantitativeAccessibility`) | `lower_cost_opens_at_some_budget` |

## What this says about the empirical work

`no_opening_at_generous_budget` explains part of the circling. A study that counts what can be reached without a budget cannot see a lower cost, and a count of births cannot see it either. The conda-forge reach study (#179, D86) counted packages reachable at any cost. So it could see openings, but not the efficiency the author was asking about. #183's search-order replay measured a lower cost at a fixed set of targets. #184's "goals reachable within a fixed budget after upkeep" is the closest to this model's *reachable now*.

| Study | Model object it estimates |
|---|---|
| #179 D74, births per package | none in version 1: a count of carriers, not of capacities |
| #179 D79, upkeep aimed at dependents | upkeep, as paid for what others derive from |
| #179 D86, what a package can use | accessibility at an unlimited budget, with every derivation costing one |
| #183, search-order saving | a lower cost at fixed targets |
| #184, goals reachable within a budget after upkeep | reachable now |

## Not in version 1

In the order I propose to add them, each to the same structure:

1. **R over capacities.** In the core, R_E counts the distinct capacities that use a newly kept capacity as a parent and are themselves kept (`EmergenceReproduction.lean`). Here that is a count of the new derivations a kept capacity starts that end in kept capacities.
2. **Input from outside, and averages.** Real systems have many dead ends: the median number of successors is zero, and new material arrives from outside. The core's condition, R_E ≥ 1 for every event, does not describe them.
3. **Time and loss.** Forgetting as a process, and validation from outside.
4. **Many nodes and a commons.** Transfers that cancel, the window, capture.

Whether `EbECore.lean` should later be built on this model is the author's decision.

## Check it

```sh
cd formalization/ebe-model
lake build
lake env lean Audit.lean    # prints axioms; no result may depend on sorryAx
```
