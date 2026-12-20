# What Lean checks and how to reproduce it

[Service and profit](README.md) · [Ownership and policy](OWNERSHIP.md)

These are research modules in [cumulative accessibility](../../formalization/cumulative-accessibility/README.md). They leave the core and its result count unchanged. The four modules declare 117 public theorems, including intermediate lemmas. Every public theorem is listed in [VerificationSurface.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationSurface.lean).

## What is formal

| Module | Main declarations | Scope |
|---|---|---|
| [InterestCapture](../../formalization/cumulative-accessibility/CumulativeAccessibility/InterestCapture.lean) | `Path.row`, `column`, `total`, `nonneg`, `proportional`, `before_cap`, `neutral_before_cap`, `gaps`, `ties`, `rank` | The payment matrix, conservation, solvency, proportional control and stability estimates for every path satisfying the stated rules. |
| Same module | `Path.above_threshold`, `below_threshold`, `leader_share`, `Example.path`, `nearly_equal`, `example_limit` | The high and low regimes, tied leaders and an explicit family with a 301/400 limit for one owner. General existence and uniqueness for every starting vector are open here. |
| Same module | `reset_budget`, `after_reset`, `after_full_reset`, `levy_flow`, `levy_rate`, `after_levy` | A fractional reset preserves the leader set until a full reset. A permanent levy changes the growth coefficient. No general theorem about revolutions. |
| [LinkedPools](../../formalization/cumulative-accessibility/CumulativeAccessibility/LinkedPools.lean) | `modes`, `Start.initial`, `region`, `conservation`, `local_clears`, `global_clears`, `low_ode`, `high_ode`, `limits`, `five_leaders` | Explicit solutions for all allowed perturbations of five groups of twenty at the specified rates. The nonconstant witness has total leader share tending to 61/80. |
| [InstitutionalMemory](../../formalization/cumulative-accessibility/CumulativeAccessibility/InstitutionalMemory.lean) | `before_cap`, `after_cap`, `half_reset`, `opposite_signs`, `share_insufficient`, `inward` | Reduction to two groups and the sign of a smooth correction. The political responses are assumptions. |
| Same module | `phase_ode`, `permanent_levy`, `residence`, `switched_ode`, `cycle`, `both_histories`, `veto`, `same_law_now`, `blocked_rise`, `blocked_tail`, `blocked_limit` | Both legs, first switches and exact return of the hybrid state. A blocked trigger leads along the given capped path to 31/40. Time restarts at each event. No differentiability is assumed across a policy jump. |
| [SharedProgress](../../formalization/cumulative-accessibility/CumulativeAccessibility/SharedProgress.lean) | `budget`, `flexible`, `slower_iff`, `faster_iff`, `same_speed_iff`, `trials_monotone`, `steady_trials`, `deadline_inclusion`, `payout_budget`, `payout_delay_iff` | Discrete components and a fixed additional purchase payment. Stocks can vary over time. The trichotomy and deadline comparisons use stationary flows. |
| Same module | `forecast_iff`, `two_futures`, `no_snapshot_forecast`, `zero_markup`, `first_90_percent`, `earlier_iff`, `markup_delay_iff`, `same_eventual_option` | The information criterion for any scalar target and an explicit case with a two-round planning difference. The survival law is specified as a formula. Its recurrence and consequences are checked. |
| Same module | `everyone_later`, `shielded`, `credit_cancels`, `all_lose_including_owner`, `everyone_loses_payout`, `collective_change`, `owner_break_even`, `private_gain_survives`, `strict_option`, `option_gap` | Conditional access, a balanced 100-person transfer, both signs of owner benefit and explicit service specifications. Values and quality thresholds are inputs. |
| InstitutionalMemory with SharedProgress | `common_history`, `decision_at_trigger`, `divergence` | On the specified rising trajectory the same vote can also decide which investment link operates. Every positive post-vote project horizon then separates the probabilities for $0<q<1$. |

The deterministic code for political switching checks each continuous leg, its guard and its endpoint. The interest model has a continuous clock. The service model uses project rounds. The optional contract starts at the vote and carries a separate budget. No conversion between years and rounds is needed.

## Reproduce the proofs

From the repository root, with the project's pinned Lean 4.33.0 and Mathlib dependency available, run

```sh
cd formalization/cumulative-accessibility
lake update
lake exe cache get
lake build CumulativeAccessibility.InterestCapture CumulativeAccessibility.LinkedPools \
  CumulativeAccessibility.SharedProgress CumulativeAccessibility.InstitutionalMemory
lake env leanchecker --verbose CumulativeAccessibility.InterestCapture \
  CumulativeAccessibility.LinkedPools CumulativeAccessibility.SharedProgress \
  CumulativeAccessibility.InstitutionalMemory
lake build CumulativeAccessibility.AuditAll
lake env lean CumulativeAccessibility/VerificationSurface.lean
```

The [repository workflow](../../.github/workflows/cumulative-accessibility-lean-check.yml) checks the imported files, reads the axiom reports and rejects `sorryAx`. Local checks for this contribution used the pinned compiler and matching Mathlib cache, direct compilation with warnings as errors, `leanchecker` replay from imports and a separate run of the 117 axiom queries. Some proofs use the usual `propext`, `Classical.choice` and `Quot.sound`. A kernel replay checks formal derivations under the definitions. It cannot validate economic or medical assumptions.

## Reproduce the simulations

From this directory, the first two commands use only the Python 3.10+ standard library.

```sh
python3 check.py --check
python3 check.py --route 3 --kit 1 --markup 1 --return-to-route 0 --rounds 2
```

[check.py](check.py) enumerates 1,485 feasible tuples with starting budgets from zero through eight, including zeros. In that grid, 540 are slower, 525 tie, and 420 are faster under full reinvestment. These counts describe the grid. They are not estimates of economic frequencies. It checks both the exact sign conditions and the inventory procedure at two failure probabilities. It also enumerates all 256 sequences of eight fair outcomes for the paired example and tests payout, valuation and a delayed match between components.

The policy checks compare closed forms with an independent evaluation of the two household bills and finite differences away from switches. The command compares [deadlines.csv](deadlines.csv), [ownership.csv](ownership.csv) and [ownership.svg](ownership.svg) against regenerated values. Use `python3 check.py --write` to refresh those files. In the table, `selected` is the user's choice of financing. The saved version selects no return to transport. [explore.html](explore.html) is self-contained and uses floating-point arithmetic for display.

The separate [100-household integration](interest_network.py) needs NumPy and SciPy. It uses DOP853 and checks cash flows on 120 synthetic states, positivity, conservation, the uncapped path, long-run behaviour, a tied pair, the alternative assessment's derivative and numerical tolerances. The optional CSV includes every balance.

```sh
python3 -m pip install numpy scipy
python3 interest_network.py
python3 interest_network.py --global-share 0.2 --years 600 --csv /tmp/linked-pools.csv
```

Numerical trajectories, the alternative power-law assessment, equal new saving, the interactive display and empirical tests are outside the Lean proofs. No data are fitted. No independent review or novelty claim is implied.
