# Checking the capacity clock

[Read the argument and its limits](README.md) · [Inspect individual trajectories](traces.csv) · [See the complete coverage table](coverage.csv) · [Download the interactive example](explore.html)

## What is proved

The four files add 75 named theorems under `CumulativeAccessibility.CapacityClock`. These include supporting lemmas and finite examples. All are outside the EbE core.

| Lean file | Main statements | Scope |
|---|---|---|
| [CapacityClock.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/CapacityClock.lean) | `frontier_balance`, `next_speed`, `accelerates_iff`, `slows_iff`, `unsaturated`, `second_difference` | With retention, monotone offers and full use of available slots at fixed capacity, the number of new offers and the backlog determine next speed. The batch is arbitrary among feasible full batches. |
| Same file | `saturation`, `area_and_wait`, `wait_of_first`, `tool_saving`, `complementarity`, `layer_iff` | The area identity counts missing dates. The tool comparison uses the same monotone rule with every offer taken. Distances apply to the single-supplier graph with parallel propagation. |
| [CapacityGeometry.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/CapacityGeometry.lean) | `degree_match`, `same_start`, `first_gap`, `slots_bind`, `no_forecast`, `completion`, `earlier_service`, `realizable` | Matched graphs show a failure of prediction from two stocks, degrees and slots. Their unconstrained trajectories fit nine slots. The four-slot result concerns the first two rounds. |
| [CapacityTransfer.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/CapacityTransfer.lean) | `observed_bit`, `rewiring`, `transfer`, `blind_total`, `learned_total`, `pays_iff`, `price_witness` | On two types with four shifts each, the stored bit selects wiring for fresh jobs. Costs in Lean are totals over both pilot types. The note divides both sides by two. |
| Same file | `uninformative`, `signal_failure`, `same_history`, `cannot_select`, `best_of_two`, `safe_change`, `strict_margin_needed` | On a larger family a deterministic choice based on the stated history cannot always maximize early delivery. The preview has access to the assignments. Its error bounds, where used, are hypotheses. |
| [CapacityGrowth.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/CapacityGrowth.lean) | `required_slots`, `fixed_budget`, `reachable`, `width`, `triangular`, `financed`, `sustained`, `supply_feedback`, `no_reinvestment` | A general slot bound and a construction with an infinite catalogue, a growing budget and constant positive acceleration. |

`run` takes every available offer each round. The limited-slot theorem uses a separate relation `FullBatch`. When the backlog exceeds capacity, different choices can change subsequent arrivals. The formula for the next speed uses the offers opened by the **chosen** batch. The grid uses a growing budget, so it checks feasibility at every round directly.

[FunctionalRatchetVelocity.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/FunctionalRatchetVelocity.lean) measures change in the cost of a declared function. [ModuleGeneratedEvolvability.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/ModuleGeneratedEvolvability.lean) studies changes in the moves that modules enable. [PaidReuseHierarchy.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PaidReuseHierarchy.lean) charges for reuse. The question here is how many **distinct** functions first become available per common round, and what an observer can infer about a change of organization.

## Reproduce

From the repository root with Python 3.10 or newer, using only the standard library, run

```sh
python3 research/capacity-clock/check.py --check
python3 research/capacity-clock/check.py --rows 01 04 13 25 --slots 9
```

The second command prints network B before and after the reassignment. Use `01 02 15 34` for A. Service numbers 0 through 7 in the display stand for labels 10 through 17 in Lean. Lower labels are completed first when work competes for slots. Use `--write` in place of `--check` to refresh both CSV files and the SVG.

[check.py](check.py) constructs all 18 vertices, checks the matched degrees and the witnesses, and replays the cost examples. Its separate exhaustive calculation uses unions of service pairs. With nine slots the gate and all early services fit in round two. A coverage of $m$ therefore means precisely $m$ different service labels in the four rows. The cell in row $m$, column $n$ counts designs going from $m$ to $n$ under reassignment. The calculation checks symmetry under the inverse change and checks each row sum independently by inclusion–exclusion,

$$
\binom{8}{m}\sum_{j=2}^{m}(-1)^{m-j}\binom{m}{j}\binom{j}{2}^{4}.
$$

The exhaustive counts and the browser display are computations outside Lean. The Lean impossibility result needs only the two explicit witnesses. The optional service probabilities in the note are arithmetic under a uniform choice of service.

With the project's pinned Lean toolchain, from the repository root, run

```sh
cd formalization/cumulative-accessibility
lake update
lake exe cache get
lake build CumulativeAccessibility.CapacityClock CumulativeAccessibility.CapacityGeometry \
  CumulativeAccessibility.CapacityTransfer CumulativeAccessibility.CapacityGrowth
lake env leanchecker --verbose CumulativeAccessibility.CapacityClock \
  CumulativeAccessibility.CapacityGeometry CumulativeAccessibility.CapacityTransfer \
  CumulativeAccessibility.CapacityGrowth
lake build CumulativeAccessibility.AuditAll
lake env lean CumulativeAccessibility/VerificationSurface.lean
```

The final steps include the rest of the library. [AuditAll.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/AuditAll.lean) imports the modules. [VerificationSurface.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationSurface.lean) prints the axioms of every theorem above and its supporting results. The [workflow](../../.github/workflows/cumulative-accessibility-lean-check.yml) includes the four build targets, explicit source checks and the Python replay.
