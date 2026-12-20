# Checking SCAP across generations

[Read the argument](SCAP_TRANSMISSION.md) · [See the saved histories](sim/results/succession.csv)

The main development uses core Lean 4.33.0 only. From the repository root, run

```sh
python3 research/anchored-correctability/sim/succession.py --check
python3 research/anchored-correctability/sim/succession.py --grant 3 --years 6
cd research/anchored-correctability/lean
lake build
lake env lean -DwarningAsError=true AnchoredEvolution/SCAPTransmissionAudit.lean
lake env leanchecker --verbose AnchoredEvolution.SCAPClock AnchoredEvolution.SCAPTransfer \
  AnchoredEvolution.SCAPRun AnchoredEvolution.SCAPArchive AnchoredEvolution.SCAPStrategy \
  AnchoredEvolution.SCAPLineage AnchoredEvolution.SCAPExamples AnchoredEvolution.SCAPTeaching
```

The [audit](lean/AnchoredEvolution/SCAPTransmissionAudit.lean) lists all 82 named declarations proved in the eight new modules, including lemmas and examples. The two SCAP workflows check the audit count and reject `sorryAx`. The EbE core count is unchanged.

## From the clock to the next generation

| Module | Key statements | What to check |
|---|---|---|
| [SCAPClock](lean/AnchoredEvolution/SCAPClock.lean) | `local_limit`, `pool_iff`, `pool_optimal`, `scap_by_deadline` | Necessity under local updating and sufficiency with faithful parallel pooling. A fixed link schedule carries no side information. |
| [SCAPTransfer](lean/AnchoredEvolution/SCAPTransfer.lean) | `gain_iff`, `transfer_iff`, `teach`, `lineage`, `timed_correction`, `all_reporters_iff` | An old and a new network can use different types. Timely access from every possible sole reporter is necessary for the universal promise. |
| [SCAPRun](lean/AnchoredEvolution/SCAPRun.lean) | `review_run`, `review_within`, `pool_invariant`, `finite_scap` | One `Operational.Process.Run` for a single collective review, including the challenge and filing the result. |
| [SCAPArchive](lean/AnchoredEvolution/SCAPArchive.lean) | `satisfies`, `arrives`, `actual_answer_iff`, `protocol_choice_iff`, `pass_on` | Outcomes follow from the received record. The lab tests fresh coordinates. The desk has no independent access to them. |
| [SCAPStrategy](lean/AnchoredEvolution/SCAPStrategy.lean) | `delivered_iff`, `maintain_iff`, `increase_iff`, `hidden_option` | Minimum costs over every allowed plan, including discarding and repeating work. |
| [SCAPLineage](lean/AnchoredEvolution/SCAPLineage.lean) | `actual_review`, `faithful_lineage`, `rising_requires_teaching`, `sustained_iff` | An actual outgoing file feeds the next review. The unbounded-growth constraint uses the CRM affordability ceiling. |
| [SCAPExamples](lean/AnchoredEvolution/SCAPExamples.lean) | `matched`, `same_record`, `lost_ceiling`, `restore_iff`, `restore_and_grow_iff`, `restarts`, `deadline`, `repair_example`, `accelerates` | Check exactly which prices and time assumptions make a temporary loss reversible or lasting. |
| [SCAPTeaching](lean/AnchoredEvolution/SCAPTeaching.lean) | `recreate_iff`, `answers_alone`, `two_attempts`, `reproduce`, `paid_relay` | Why a single chance to get an unknown report can require a transferable instruction. The sequence of answers matches the paid history. |

The schedule and signals are deterministic. In one review, each reading is a reliable observation of a fixed world. A set of candidate worlds represents a record. Openness to evidence is weaker than fully exploiting it. The decision existence theorem uses classical choice and the general file decoder is noncomputable. The two-route handover gives an explicit constructive procedure in its stated setting.

The operational clock charges a unit per reserved global step. The succession ledger separately prices copying, recreating links, recovering the method and testing. It assumes that one scheduled batch fits each exchange and charges the two units of edge upkeep once. There is no queue of competing reviews. These units do not convert into a real hospital budget without further modelling.

The [Python check](sim/succession.py) uses the standard library. It enumerates feasible plans for 4,320 price and timing cases, comparing the minimum prices with the exact formula. It follows 2,048 five-answer relay histories, exhausts the blind one-attempt decoders, and checks the repair and growth examples. Use `--write` to recreate the CSV. These finite checks complement the general proofs. Each saved trajectory gives priority to restoring the method, then to the largest usable file and finally to lower cost. No preference ranking over all possible time horizons is assumed.

## Optional check against the actual geometry in #207

The main proof stands on its own. This extra check uses the two graph definitions from [#207 at d448dca](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d448dcabbcf46d3a06a5429bfcdf741b5992792f/formalization/cumulative-accessibility/CumulativeAccessibility/CapacityTransfer.lean). It was compiled separately with both projects available. It is outside the 82-result audit so the branches can be reviewed and merged independently.

Save the following block as `/tmp/D110.lean`. The lab is assumed able to test which layout holds. The proof checks that the two payoffs used here are the graph-derived values and that the correct action is attainable in both layouts exactly with a timely reading.

```lean
import CumulativeAccessibility.CapacityTransfer
import AnchoredEvolution.SCAPTeaching

open CumulativeAccessibility.CapacityClock.Transfer
open Anchored.SCAP.Archive

def layout (b : Bool) := if b then secondLayout else firstLayout

theorem real_scores (action b : Bool) :
    forecast (layout b) action = services action b := by
  cases b <;> cases action <;> decide +kernel

theorem timely_reorganization (k g delay D : Nat) (trained : Bool) :
    (∃ choose : (Bits → Prop) → Bool, ∀ w : Bits, ∀ act,
      forecast (layout (w k)) act ≤ forecast (layout (w k)) (choose (output k g trained delay D w))) ↔
      0 < g ∧ ready trained delay D := by
  simp only [real_scores]
  rw [protocol_choice_iff]
  unfold width
  by_cases h : ready trained delay D
  · rw [if_pos h, and_iff_left h]; omega
  · rw [if_neg h]
    exact ⟨fun bad => False.elim (Nat.lt_irrefl k bad),fun bad => False.elim (h bad.2)⟩
#print axioms timely_reorganization
```

From this repository root, with `CLOCK_ROOT` set to the absolute path of a checkout containing #207 and the anchored project already built as above, run

```sh
SCAP_LIB="$PWD/research/anchored-correctability/lean/.lake/build/lib/lean"
cd "$CLOCK_ROOT/formalization/cumulative-accessibility"
lake update
lake exe cache get
lake build CumulativeAccessibility.CapacityTransfer
lake env env LEAN_PATH="$SCAP_LIB:$(lake env printenv LEAN_PATH)" lean /tmp/D110.lean
```
