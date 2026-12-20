namespace CumulativeAccessibility
namespace RetentionHysteresis

/-!
# Building costs more than keeping: a two-threshold retention band

A reusable module lowers the cost per use from `c` to `r`. Having it costs `m`
per period, and building it costs `K` once. Over a period with `n` uses:

* without the module the work costs `n * c`;
* building and using it costs `K + m + n * r`;
* keeping and using an existing module costs `m + n * r`.

The decision rule looks one period ahead: an absent module is built only if
building and using it is strictly cheaper than working without it; an existing
module is kept as long as keeping and using it is no dearer. Ties keep the
current state.

Results:

* `build_implies_keep`: whenever building pays, keeping pays.
* `band_history_dependent`: in the band where keeping pays but building does
  not, the next state equals the current state, so the same workload supports
  both states.
* `no_band_without_building_cost`: with `K = 0` the two states can differ only
  at an exact tie.
* `hysteresis_witness`: with `c = 5, r = 1, m = 8, K = 12`, the workload 4 lies
  in the band; a temporary peak of 6 leaves the module in place after the
  workload returns to 4, while a constant workload of 4 never builds it; a
  workload of 1 removes it.

Scope. These results are close to arithmetic once the rule is fixed. The
history dependence comes from two choices: building has a positive one-off cost
`K`, and the rule looks only one period ahead. With a long known horizon the
band shrinks. Hysteresis from switching costs is known in economics; what this
module adds is only a checked statement of the band in the repository's
vocabulary of retained modules. It says nothing about whether a retained module
opens later capabilities; that needs its own witness (see
`research/loop-hysteresis/`, D57).
-/

/-- Costs of one reusable module, in one resource unit, per period. -/
structure Costs where
  c : Nat
  r : Nat
  m : Nat
  K : Nat

/-- Work without the module for `n` uses. -/
def inline (p : Costs) (n : Nat) : Nat := n * p.c

/-- Build the module and use it `n` times. -/
def build (p : Costs) (n : Nat) : Nat := p.K + p.m + n * p.r

/-- Keep an existing module and use it `n` times. -/
def keep (p : Costs) (n : Nat) : Nat := p.m + n * p.r

/-- One-period decision. `present` says whether the module exists now; the
result says whether it exists after this period. -/
def next (p : Costs) (present : Bool) (n : Nat) : Bool :=
  if present then decide (keep p n ≤ inline p n)
  else decide (build p n < inline p n)

/-- Run the rule over a sequence of workloads. -/
def run (p : Costs) : Bool → List Nat → Bool
  | s, [] => s
  | s, n :: ns => run p (next p s n) ns

/-- Whenever building pays, keeping pays. -/
theorem build_implies_keep (p : Costs) (n : Nat)
    (h : build p n < inline p n) : keep p n ≤ inline p n := by
  unfold build keep at *
  omega

/-- In the band where keeping pays and building does not, the rule leaves
the current state unchanged: an existing module stays, an absent one is not
built. -/
theorem band_history_dependent (p : Costs) (n : Nat)
    (hkeep : keep p n ≤ inline p n) (hbuild : ¬ build p n < inline p n) :
    next p true n = true ∧ next p false n = false := by
  simp [next, hkeep, hbuild]

/-- Outside the band there is no history dependence: if building pays, both
states lead to the module being present. -/
theorem above_band_both_present (p : Costs) (n : Nat)
    (h : build p n < inline p n) :
    next p true n = true ∧ next p false n = true := by
  have hk := build_implies_keep p n h
  simp [next, hk, h]

/-- If keeping does not pay, both states lead to the module being absent. -/
theorem below_band_both_absent (p : Costs) (n : Nat)
    (h : ¬ keep p n ≤ inline p n) :
    next p true n = false ∧ next p false n = false := by
  have hb : ¬ build p n < inline p n := by
    intro hb
    exact h (build_implies_keep p n hb)
  simp [next, h, hb]

/-- Without a building cost, the two states can only differ at an exact tie
between keeping and working without the module. -/
theorem no_band_without_building_cost (p : Costs) (n : Nat) (hK : p.K = 0)
    (hdiff : next p true n ≠ next p false n) : keep p n = inline p n := by
  unfold next at hdiff
  simp only [ite_true] at hdiff
  unfold build keep at *
  by_cases h1 : p.m + n * p.r ≤ inline p n <;>
    by_cases h2 : p.K + p.m + n * p.r < inline p n <;>
    simp_all <;> omega

/-- The example from the note in `research/loop-hysteresis/`. -/
def noteExample : Costs := { c := 5, r := 1, m := 8, K := 12 }

/-- Witness: the band is not empty, a temporary peak leaves a lasting module,
a constant workload in the band never builds one, and a low workload removes
it. -/
theorem hysteresis_witness :
    keep noteExample 4 ≤ inline noteExample 4 ∧
    ¬ build noteExample 4 < inline noteExample 4 ∧
    run noteExample false [4, 6, 4, 4] = true ∧
    run noteExample false [4, 4, 4, 4] = false ∧
    run noteExample false [4, 6, 4, 1] = false := by
  decide

end RetentionHysteresis
end CumulativeAccessibility
