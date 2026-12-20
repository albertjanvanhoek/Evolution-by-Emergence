import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr
import Mathlib.Analysis.Calculus.Deriv.Inv

/-!
# Interest, capture and redistribution (D109)

Lean 4.33.0 / Mathlib v4.33.0. In a project with that dependency run
    lake env lean CumulativeAccessibility/InterestCapture.lean

This file studies a finite population of households in one common pool.
Claims are in units of their initial mean. The shared bill is capped and
the sum of its assessments equals the number of households at all times.
A Path supplies initial data, clearing, and a differentiable solution of
the stated ODE on nonnegative times. We prove results for *any* such path.
Global existence for arbitrary initial data is left open. The rules are hypotheses.

Key results:
* Path.total and Path.nonneg: conservation and solvency.
* Path.before_cap: exact exponential evolution on uncapped intervals.
* Path.above_threshold: global equalization, including capped payments.
* Path.below_threshold and Path.leader_share: long-run capture including ties.
* after_reset and after_levy: one-time transfers versus a continuing wealth levy.
* Example.nearly_equal and Example.example_limit: actual 100-household solutions.
-/

noncomputable section
open Set Filter Topology
namespace InterestCapture

/-! ## Comparison on a finite time interval -/

private theorem exp_upper {f : ℝ → ℝ} {T c : ℝ} (hT : 0 ≤ T)
    (h : ∀ t ∈ Icc 0 T, ∃ d, HasDerivAt f d t ∧ d ≤ c * f t) :
    f T ≤ f 0 * Real.exp (c * T) := by
  let g (t : ℝ) := f t * Real.exp (-(c * t))
  have hg (t : ℝ) (ht : t ∈ Icc 0 T) : ∃ v, HasDerivAt g v t ∧ v ≤ 0 := by
    obtain ⟨d, hd, hle⟩ := h t ht
    have he := (((hasDerivAt_id' t).const_mul c).neg).exp
    refine ⟨_, hd.fun_mul he, ?_⟩
    simp only [mul_one, Pi.neg_apply]
    nlinarith only [mul_le_mul_of_nonneg_right hle (Real.exp_pos (-(c*t))).le]
  have ha : AntitoneOn g (Icc 0 T) := by
    apply antitoneOn_of_deriv_nonpos (convex_Icc 0 T)
    · intro t ht
      obtain ⟨_, hd, _⟩ := hg t ht
      exact hd.continuousAt.continuousWithinAt
    · intro t ht
      obtain ⟨_, hd, _⟩ := hg t (interior_subset ht)
      exact hd.differentiableAt.differentiableWithinAt
    · intro t ht
      obtain ⟨_, hd, hv⟩ := hg t (interior_subset ht)
      exact hd.deriv.trans_le hv
  have hh := ha (left_mem_Icc.mpr hT) (right_mem_Icc.mpr hT) hT
  apply (div_le_iff₀ (Real.exp_pos (c*T))).mp
  simpa [g, Real.exp_neg, div_eq_mul_inv] using hh

private theorem exp_lower {f : ℝ → ℝ} {T c : ℝ} (hT : 0 ≤ T)
    (h : ∀ t ∈ Icc 0 T, ∃ d, HasDerivAt f d t ∧ c * f t ≤ d) :
    f 0 * Real.exp (c * T) ≤ f T := by
  have aux := exp_upper (f := fun t => -f t) (c := c) hT (by
    intro t ht
    obtain ⟨d, hd, hle⟩ := h t ht
    exact ⟨-d, hd.neg, by linarith⟩)
  simpa using aux

theorem exp_solution {f : ℝ → ℝ} {T c : ℝ} (hT : 0 ≤ T)
    (h : ∀ t ∈ Icc 0 T, HasDerivAt f (c * f t) t) :
    f T = f 0 * Real.exp (c * T) :=
  le_antisymm (exp_upper hT (fun t ht => ⟨_, h t ht, le_rfl⟩))
    (exp_lower hT (fun t ht => ⟨_, h t ht, le_rfl⟩))

private theorem square_deriv {f : ℝ → ℝ} {v t : ℝ} (h : HasDerivAt f v t) :
    HasDerivAt (fun s => f s ^ 2) (2 * f t * v) t := by
  simpa only [sq, show 2 * f t * v = v * f t + f t * v by ring] using h.fun_mul h

private theorem decays {f : ℝ → ℝ} {c C : ℝ} (hc : c < 0)
    (h : ∀ t : ℝ, 0 ≤ t → (f t)^2 ≤ C * Real.exp (c * t)) :
    Tendsto f atTop (𝓝 0) := by
  have hlim : Tendsto (fun t : ℝ => C * Real.exp (c*t)) atTop (𝓝 0) := by
    simpa [Function.comp_def] using
      (Real.tendsto_exp_atBot.comp (tendsto_id.const_mul_atTop_of_neg hc)).const_mul C
  have hsq : Tendsto (fun t => (f t)^2) atTop (𝓝 0) :=
    tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hlim
      (Eventually.of_forall fun _ => sq_nonneg _) ((eventually_ge_atTop 0).mono h)
  apply (tendsto_zero_iff_abs_tendsto_zero f).mpr
  simpa [Function.comp_def, Real.sqrt_sq_eq_abs] using hsq.sqrt

/-! ## Cash flows -/

structure Rules where
  r : ℝ       -- gross coupon rate
  b : ℝ       -- share of costs split equally before caps
  tax : ℝ     -- gross interest tax returned equally
  k : ℝ       -- cap multiplier
  hr : 0 < r
  hb : 0 ≤ b
  hb1 : b ≤ 1
  ht : 0 ≤ tax
  hk : 1 < k

namespace Rules
variable (P : Rules)

def rate := P.r * (P.b - P.tax)
def K := P.r * (P.b * (P.k - 1) + P.tax)
def low := P.tax / (P.b * (P.k - 1) + P.tax)
def due (q x : ℝ) := min (P.k * x) q
def excess (q x : ℝ) := P.k * x - P.due q x
def bill (q x : ℝ) := P.r * ((1 - P.b) * x + P.b * P.due q x)
def flow (q x : ℝ) := P.r * (P.b * (x - P.due q x) + P.tax * (1 - x))

theorem ledger (q x : ℝ) : P.flow q x =
    P.r * x - P.bill q x - P.tax * (P.r * x) + P.tax * P.r := by
  unfold flow bill
  ring

theorem split (q x : ℝ) : P.flow q x =
    -P.K * x + P.r * P.tax + (P.r * P.b) * P.excess q x := by
  unfold flow K excess
  ring

theorem due_mono (q : ℝ) : Monotone (P.due q) :=
  fun _ _ h => min_le_min (mul_le_mul_of_nonneg_left h (by linarith [P.hk])) le_rfl

theorem excess_mono (q : ℝ) : Monotone (P.excess q) := by
  intro u v huv
  have h : P.k * u ≤ P.k * v := mul_le_mul_of_nonneg_left huv (by linarith [P.hk])
  unfold excess due
  rcases le_total (P.k*u) q with hu | hu
  · rw [min_eq_left hu]
    linarith [min_le_left (P.k*v) q]
  · rw [min_eq_right hu, min_eq_right (hu.trans h)]
    linarith

end Rules

variable {I : Type} [Fintype I] {P : Rules}
abbrev size (I : Type) [Fintype I] : ℝ := Fintype.card I
theorem size_pos (I : Type) [Fintype I] [Nonempty I] : 0 < size I := by
  exact_mod_cast Fintype.card_pos

/-- Only the initial balances, clearing and evolution are inputs. -/
structure Path (I : Type) [Fintype I] (P : Rules) where
  x : I → ℝ → ℝ
  q : ℝ → ℝ
  init : (∑ i, x i 0) = size I
  solvent : ∀ i, 0 ≤ x i 0
  clear : ∀ t : ℝ, 0 ≤ t → (∑ i, P.due (q t) (x i t)) = size I
  ode : ∀ i t, 0 ≤ t → HasDerivAt (x i) (P.flow (q t) (x i t)) t

namespace Path
variable (s : Path I P)
include s

theorem total (T : ℝ) (hT : 0 ≤ T) : (∑ i, s.x i T) = size I := by
  have h := exp_solution (f := fun t => (∑ i, s.x i t) - size I) (c := P.rate) hT (by
    intro t ht
    have hd := HasDerivAt.fun_sum (u := Finset.univ) (A := s.x)
      (A' := fun i => P.flow (s.q t) (s.x i t)) (fun i _ => s.ode i t ht.1)
    have he : (∑ i, P.flow (s.q t) (s.x i t)) = P.rate * ((∑ i, s.x i t) - size I) := by
      simp only [Rules.flow, Rules.rate, ← Finset.mul_sum, Finset.sum_add_distrib,
        Finset.sum_sub_distrib, s.clear t ht.1, Finset.sum_const, nsmul_eq_mul,
        Finset.card_univ, mul_one]
      unfold size
      ring
    rw [← he]
    exact hd.sub_const _)
  simpa [s.init, sub_eq_zero] using h

theorem nonneg (i : I) (T : ℝ) (hT : 0 ≤ T) : 0 ≤ s.x i T := by
  refine le_trans (mul_nonneg (s.solvent i) (Real.exp_pos (-P.K*T)).le)
    (exp_lower (f := s.x i) (c := -P.K) hT ?_)
  intro t ht
  refine ⟨_, s.ode i t ht.1, ?_⟩
  rw [P.split]
  have he : 0 ≤ P.excess (s.q t) (s.x i t) := sub_nonneg.mpr (min_le_left _ _)
  exact le_add_of_le_of_nonneg (le_add_of_nonneg_right (mul_nonneg P.hr.le P.ht))
    (mul_nonneg (mul_nonneg P.hr.le P.hb) he)

/-- Edge i → j is i's gross payment to j, including the diagonal.
Every receipt in this pool has a payer. -/
def edge (i j : I) (t : ℝ) := P.bill (s.q t) (s.x i t) * s.x j t / size I

theorem row [Nonempty I] (i : I) (t : ℝ) (ht : 0 ≤ t) :
    ∑ j, s.edge i j t = P.bill (s.q t) (s.x i t) := by
  unfold edge
  simp only [div_eq_mul_inv, ← Finset.sum_mul]
  rw [← Finset.mul_sum, s.total t ht,
      mul_assoc, mul_inv_cancel₀ (size_pos I).ne', mul_one]

theorem column [Nonempty I] (j : I) (t : ℝ) (ht : 0 ≤ t) :
    ∑ i, s.edge i j t = P.r * s.x j t := by
  have b : ∑ i, P.bill (s.q t) (s.x i t) = P.r * size I := by
    simp only [Rules.bill, ← Finset.mul_sum, Finset.sum_add_distrib, s.total t ht, s.clear t ht]
    ring
  unfold edge
  simp only [div_eq_mul_inv, ← Finset.sum_mul]
  rw [b]
  have hn := (size_pos I).ne'
  field_simp

theorem proportional (h : P.b = 0) (h' : P.tax = 0) (i : I) (t : ℝ) (ht : 0 ≤ t) :
    s.x i t = s.x i 0 := by
  have he := exp_solution (f := s.x i) (c := 0) ht (by
    intro u hu
    simpa [Rules.flow, h, h'] using s.ode i u hu.1)
  simpa using he

theorem before_cap (i : I) (T : ℝ) (hT : 0 ≤ T)
    (uncapped : ∀ t ∈ Icc 0 T, P.due (s.q t) (s.x i t) = 1) :
    s.x i T - 1 = (s.x i 0 - 1) * Real.exp (P.rate * T) := by
  apply exp_solution (f := fun t => s.x i t - 1) hT
  intro t ht
  have hd := (s.ode i t ht.1).sub_const 1
  have eq : P.flow (s.q t) (s.x i t) = P.rate * (s.x i t - 1) := by
    unfold Rules.flow Rules.rate
    rw [uncapped t ht]
    ring
  rwa [eq] at hd

theorem neutral_before_cap (h : P.b = P.tax) (i : I) (T : ℝ) (hT : 0 ≤ T)
    (uncapped : ∀ t ∈ Icc 0 T, P.due (s.q t) (s.x i t) = 1) :
    s.x i T = s.x i 0 := by
  simpa [Rules.rate, h] using s.before_cap i T hT uncapped

end Path

/-! ## Comparison between two households, including across cap changes -/

private theorem ordered_product {f : ℝ → ℝ} (h : Monotone f) (u v : ℝ) :
    0 ≤ (u-v)*(f u - f v) := by
  rcases le_total u v with huv | hvu
  · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr huv) (sub_nonpos.mpr (h huv))
  · exact mul_nonneg (sub_nonneg.mpr hvu) (sub_nonneg.mpr (h hvu))

theorem Rules.gap_bounds (P : Rules) (q u v : ℝ) :
    (-2 * P.K) * (u-v)^2 ≤ 2 * (u-v) * (P.flow q u - P.flow q v) ∧
    2 * (u-v) * (P.flow q u - P.flow q v) ≤ (2 * P.rate) * (u-v)^2 := by
  have ha := mul_nonneg P.hr.le P.hb
  constructor
  · rw [P.split, P.split]
    linarith only [mul_nonneg ha (ordered_product (P.excess_mono q) u v)]
  · have hh : P.flow q u - P.flow q v =
        P.rate * (u-v) - P.r * P.b * (P.due q u - P.due q v) := by
      unfold Rules.flow Rules.rate
      ring
    rw [hh]
    linarith only [mul_nonneg ha (ordered_product (P.due_mono q) u v)]

namespace Path
variable (s : Path I P)
include s

theorem gaps (i j : I) (T : ℝ) (hT : 0 ≤ T) :
    (s.x i 0 - s.x j 0)^2 * Real.exp ((-2 * P.K) * T) ≤ (s.x i T - s.x j T)^2 ∧
    (s.x i T - s.x j T)^2 ≤ (s.x i 0 - s.x j 0)^2 * Real.exp ((2 * P.rate) * T) := by
  constructor
  · apply exp_lower (f := fun t => (s.x i t - s.x j t)^2) hT
    intro t ht
    exact ⟨_, square_deriv ((s.ode i t ht.1).fun_sub (s.ode j t ht.1)),
      (P.gap_bounds (s.q t) (s.x i t) (s.x j t)).1⟩
  · apply exp_upper (f := fun t => (s.x i t - s.x j t)^2) hT
    intro t ht
    exact ⟨_, square_deriv ((s.ode i t ht.1).fun_sub (s.ode j t ht.1)),
      (P.gap_bounds (s.q t) (s.x i t) (s.x j t)).2⟩

theorem ties (i j : I) (he : s.x i 0 = s.x j 0) (t : ℝ) (ht : 0 ≤ t) :
    s.x i t = s.x j t := by
  have h := (s.gaps i j t ht).2
  rw [he, sub_self, zero_pow (by decide : (2 : ℕ) ≠ 0), zero_mul] at h
  nlinarith only [h]

theorem rank (i j : I) (hij : s.x i 0 < s.x j 0) (T : ℝ) (hT : 0 ≤ T) :
    s.x i T < s.x j T := by
  have hcont : ContinuousOn (fun t => s.x j t - s.x i t) (Icc 0 T) :=
    fun t ht => ((s.ode j t ht.1).fun_sub (s.ode i t ht.1)).continuousAt.continuousWithinAt
  by_contra! h
  obtain ⟨t, ht, he⟩ := intermediate_value_Icc' hT hcont
    (show (0 : ℝ) ∈ Icc (s.x j T - s.x i T) (s.x j 0 - s.x i 0) from
      ⟨sub_nonpos.mpr h, sub_nonneg.mpr hij.le⟩)
  have hlo := (s.gaps j i t ht.1).1
  change s.x j t - s.x i t = 0 at he
  rw [he, zero_pow (by decide : (2 : ℕ) ≠ 0)] at hlo
  exact (not_lt_of_ge hlo) (mul_pos (sq_pos_of_pos (sub_pos.mpr hij)) (Real.exp_pos _))

theorem at_most_total (i : I) (t : ℝ) (ht : 0 ≤ t) : s.x i t ≤ size I := by
  calc s.x i t ≤ ∑ j, s.x j t :=
        Finset.single_le_sum (f := fun j => s.x j t) (fun j _ => s.nonneg j t ht)
          (Finset.mem_univ i)
       _ = size I := s.total t ht

variable [Nonempty I]

/-- At high redistribution all balances converge to the population mean. -/
theorem above_threshold (h : P.b < P.tax) (i : I) :
    Tendsto (s.x i) atTop (𝓝 1) := by
  have hr : 2 * P.rate < 0 :=
    mul_neg_of_pos_of_neg (by norm_num) (mul_neg_of_pos_of_neg P.hr (sub_neg.mpr h))
  have hg (j : I) : Tendsto (fun t => s.x i t - s.x j t) atTop (𝓝 0) :=
    decays (C := (s.x i 0 - s.x j 0)^2) hr (fun t ht => (s.gaps i j t ht).2)
  have hs : Tendsto (fun t => ∑ j, (s.x i t - s.x j t)) atTop (𝓝 0) := by
    simpa using tendsto_finsetSum (f := fun j t => s.x i t - s.x j t)
      (a := fun _ => 0) Finset.univ (fun j _ => hg j)
  have hn := (size_pos I).ne'
  have hl := (hs.div_const (size I)).add_const 1
  simp only [zero_div, zero_add] at hl
  apply hl.congr'
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with t ht
  simp only [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, Finset.card_univ,
    s.total t ht]
  unfold size at *
  field_simp
  ring

theorem assessment_floor (t : ℝ) (ht : 0 ≤ t) : 1 ≤ s.q t := by
  have h : (∑ i, P.due (s.q t) (s.x i t)) ≤ ∑ _i : I, s.q t :=
    Finset.sum_le_sum (fun _ _ => min_le_right _ _)
  rw [s.clear t ht, Finset.sum_const, nsmul_eq_mul, Finset.card_univ] at h
  apply (mul_le_mul_iff_right₀ (size_pos I)).mp
  simpa only [mul_one] using h

/-- At least the average surplus above the capped payment is available
to the largest holder. This is derived from clearing, not assumed. -/
theorem leader_excess (m : I) (hm : ∀ i, s.x i 0 ≤ s.x m 0)
    (t : ℝ) (ht : 0 ≤ t) : P.k - 1 ≤ P.excess (s.q t) (s.x m t) := by
  have top (i : I) : s.x i t ≤ s.x m t := by
    rcases (hm i).eq_or_lt with he | hl
    · exact (s.ties i m he t ht).le
    · exact (s.rank i m hl t ht).le
  have he : (∑ i, P.excess (s.q t) (s.x i t)) = size I * (P.k - 1) := by
    unfold Rules.excess
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, s.total t ht, s.clear t ht]
    ring
  apply (mul_le_mul_iff_right₀ (size_pos I)).mp
  rw [← he]
  have h := Finset.sum_le_card_nsmul Finset.univ (fun i => P.excess (s.q t) (s.x i t))
    (P.excess (s.q t) (s.x m t)) (fun i _ => P.excess_mono _ (top i))
  simpa only [nsmul_eq_mul, Finset.card_univ] using h

end Path

/-! ## Convergence in the low-tax regime

For a nonleader u and a leader v, use the signed ratio
    (u - low) / (v - u).
Its squared value decays exponentially on both sides of the payment cap.
This also covers initial balances below the eventual low balance.
-/
namespace Rules
variable (P : Rules)

def margin := min (P.k - 1) (1 - P.k * P.low)

theorem low_spec (h : P.tax < P.b) :
    0 ≤ P.low ∧ 0 < 1 - P.k * P.low ∧ P.K * P.low = P.r * P.tax := by
  have hb : 0 < P.b := P.ht.trans_lt h
  have hk : 0 < P.k - 1 := sub_pos.mpr P.hk
  have hd := add_pos_of_pos_of_nonneg (mul_pos hb hk) P.ht
  refine ⟨div_nonneg P.ht hd.le, ?_, ?_⟩
  · rw [sub_pos, low, ← mul_div_assoc, div_lt_iff₀ hd]
    linarith only [mul_pos (sub_pos.mpr h) hk]
  · unfold low K
    field_simp

theorem margin_pos (h : P.tax < P.b) : 0 < P.margin :=
  lt_min (sub_pos.mpr P.hk) (P.low_spec h).2.1

theorem shifted (h : P.tax < P.b) (q x : ℝ) :
    P.flow q x = -P.K * (x-P.low) + (P.r*P.b)*P.excess q x := by
  rw [P.split, ← (P.low_spec h).2.2]
  ring

/-- The factor in the derivative of the signed ratio. -/
theorem ratio_factor (h : P.tax < P.b) {q u v N : ℝ} (hq : 1 ≤ q)
    (hu : 0 ≤ u) (huv : u < v) (hv : v ≤ N)
    (he : P.k-1 ≤ P.excess q v) :
    ∃ a : ℝ, (P.r*P.b) * (P.margin/N) ≤ a ∧
      (P.flow q u * (v-u) - (u-P.low) * (P.flow q v - P.flow q u)) / (v-u)^2
      = -a * ((u-P.low)/(v-u)) := by
  have hgap := sub_pos.mpr huv
  have ha := mul_nonneg P.hr.le P.hb
  have hm := P.margin_pos h
  have hn := (hu.trans_lt huv).trans_le hv
  rw [P.shifted h, P.shifted h]
  rcases le_or_gt (P.k*u) q with hc | hc
  · refine ⟨(P.r*P.b)*(P.excess q v/(v-u)), ?_, ?_⟩
    · apply mul_le_mul_of_nonneg_left _ ha
      exact div_le_div₀ (by linarith [P.hk]) ((min_le_left _ _).trans he) hgap
        (by linarith)
    · have hzero : P.excess q u = 0 := by
        unfold excess due
        rw [min_eq_left hc, sub_self]
      rw [hzero]
      field_simp
      ring
  · have hkl := (P.low_spec h).2.1
    have hk : 0 < P.k := by linarith [P.hk]
    have hy : 0 < u-P.low := by
      apply sub_pos.mpr
      apply (mul_lt_mul_iff_right₀ hk).mp
      linarith
    have hcv : q ≤ P.k*v := hc.le.trans (mul_le_mul_of_nonneg_left huv.le hk.le)
    refine ⟨(P.r*P.b)*((q-P.k*P.low)/(u-P.low)), ?_, ?_⟩
    · apply mul_le_mul_of_nonneg_left _ ha
      have hmn : P.margin ≤ q - P.k*P.low :=
        (min_le_right _ _).trans (by linarith)
      exact div_le_div₀ (hm.le.trans hmn) hmn hy (by linarith [(P.low_spec h).1])
    · unfold excess due
      rw [min_eq_right hc.le, min_eq_right hcv]
      field_simp
      ring

end Rules

namespace Path
variable [Nonempty I] (s : Path I P)
include s

/-- The lower limiting balance is derived, independent of how far
behind the initial leader the household started. -/
theorem below_threshold (h : P.tax < P.b) (m : I)
    (hm : ∀ i, s.x i 0 ≤ s.x m 0) (i : I) (hi : s.x i 0 < s.x m 0) :
    Tendsto (s.x i) atTop (𝓝 P.low) := by
  let z := fun t => (s.x i t - P.low)/(s.x m t - s.x i t)
  let c := (P.r*P.b)*(P.margin/size I)
  have hc : 0 < c := mul_pos (mul_pos P.hr (P.ht.trans_lt h))
    (div_pos (P.margin_pos h) (size_pos I))
  have hz (T : ℝ) (hT : 0 ≤ T) : (z T)^2 ≤ (z 0)^2 * Real.exp ((-2*c) * T) := by
    apply exp_upper (f := fun t => z t ^ 2) hT
    intro t ht
    have hrank := s.rank i m hi t ht.1
    obtain ⟨a, ha, heq⟩ := P.ratio_factor h (s.assessment_floor t ht.1)
      (s.nonneg i t ht.1) hrank (s.at_most_total m t ht.1) (s.leader_excess m hm t ht.1)
    have hd := ((s.ode i t ht.1).sub_const P.low).fun_div
      ((s.ode m t ht.1).fun_sub (s.ode i t ht.1)) (sub_pos.mpr hrank).ne'
    have hdz : HasDerivAt z (-a * z t) t := by
      change HasDerivAt z (_ / (s.x m t - s.x i t)^2) t at hd
      rw [heq] at hd
      exact hd
    refine ⟨_, square_deriv hdz, ?_⟩
    change c ≤ a at ha
    linarith only [mul_nonneg (sub_nonneg.mpr ha) (sq_nonneg (z t))]
  have hl : Tendsto (fun t => s.x i t - P.low) atTop (𝓝 0) := by
    apply decays (c := -2*c) (C := size I ^ 2 * z 0 ^ 2) (by linarith)
    intro t ht
    have hd := sub_pos.mpr (s.rank i m hi t ht)
    have hle : s.x m t - s.x i t ≤ size I := by
      linarith [s.nonneg i t ht, s.at_most_total m t ht]
    calc
      (s.x i t - P.low)^2 = (s.x m t - s.x i t)^2 * z t ^ 2 := by
        unfold z
        rw [← mul_pow, mul_div_cancel₀ _ hd.ne']
      _ ≤ size I ^ 2 * ((z 0)^2 * Real.exp ((-2*c) * t)) :=
        mul_le_mul (pow_le_pow_left₀ hd.le hle 2) (hz t ht) (sq_nonneg _) (sq_nonneg _)
      _ = _ := by ring
  simpa using hl.add_const P.low

/-- S is the (possibly tied) set of initial leaders. -/
theorem leader_share [DecidableEq I] (h : P.tax < P.b)
    (m : I) (hm : ∀ i, s.x i 0 ≤ s.x m 0)
    (S : Finset I) (hS : ∀ i, i ∈ S ↔ s.x i 0 = s.x m 0) :
    Tendsto (fun t => (∑ i ∈ S, s.x i t) / size I) atTop
      (𝓝 (1 - (1 - (S.card : ℝ) / size I) * P.low)) := by
  let T := Finset.univ \ S
  have htend : Tendsto (fun t => ∑ i ∈ T, s.x i t) atTop (𝓝 (∑ _i ∈ T, P.low)) := by
    apply tendsto_finsetSum (f := s.x) (a := fun _ => P.low)
    intro i hi
    have hnot := (Finset.mem_sdiff.mp hi).2
    exact s.below_threshold h m hm i (lt_of_le_of_ne (hm i) (fun he => hnot ((hS i).mpr he)))
  have ht := (htend.const_sub (size I)).div_const (size I)
  have hn := size_pos I
  have hcard : (T.card : ℝ) = size I - (S.card : ℝ) := by
    unfold T
    rw [Finset.card_sdiff_of_subset (Finset.subset_univ S),
      Nat.cast_sub (Finset.card_le_card (Finset.subset_univ S)), Finset.card_univ]
  rw [Finset.sum_const, nsmul_eq_mul, hcard] at ht
  have he : (size I - (size I - (S.card : ℝ)) * P.low) / size I =
      1 - (1 - (S.card : ℝ) / size I) * P.low := by
    field_simp
  rw [he] at ht
  apply ht.congr'
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with t ht0
  have hh : (∑ i ∈ T, s.x i t) + ∑ i ∈ S, s.x i t = size I :=
    (Finset.sum_sdiff (f := fun i => s.x i t) (Finset.subset_univ S)).trans (s.total t ht0)
  rw [show size I - ∑ i ∈ T, s.x i t = ∑ i ∈ S, s.x i t by linarith]

end Path

/-! ## A family of actual solutions

There are 100 households. One starts slightly ahead of 99 others.
The free parameter B is the date the others reach the cap. As B tends
to infinity the initial balances approach equality. This is a separate
example from the dispersed initial balances in the Python experiment.
-/
namespace Example

def rules : Rules where
  r := 1/20
  b := 3/5
  tax := 1/5
  k := 2
  hr := by norm_num
  hb := by norm_num
  hb1 := by norm_num
  ht := by norm_num
  hk := by norm_num

def early (B t : ℝ) := 1 - Real.exp ((t-B)/50)/2
def late (B t : ℝ) := 1/4 + Real.exp ((B-t)/25)/4
def small (B t : ℝ) := if t ≤ B then early B t else late B t
def large (B t : ℝ) := 100 - 99 * small B t
def charge (u : ℝ) := min (2*u) 1
def assessment (u : ℝ) := 100 - 99 * charge u
def speed (u : ℝ) := (1/20) * ((3/5)*(u-charge u) + (1/5)*(1-u))

theorem early_deriv (B t : ℝ) (ht : t ≤ B) :
    HasDerivAt (early B) (speed (early B t)) t := by
  have he : Real.exp ((t-B)/50) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have hc : charge (early B t) = 1 := min_eq_right (by unfold early; linarith)
  have hd := (((((hasDerivAt_id' t).sub_const B).div_const 50).exp).div_const 2).const_sub 1
  unfold speed
  rw [hc]
  convert hd using 1 <;> try rfl
  unfold early
  ring

theorem late_deriv (B t : ℝ) (ht : B ≤ t) :
    HasDerivAt (late B) (speed (late B t)) t := by
  have he : Real.exp ((B-t)/25) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
  have hc : charge (late B t) = 2 * late B t := min_eq_left (by unfold late; linarith)
  have hd := (((((hasDerivAt_id' t).const_sub B).div_const 25).exp).div_const 4).const_add (1/4)
  unfold speed
  rw [hc]
  convert hd using 1 <;> try rfl
  unfold late
  ring

theorem small_deriv (B t : ℝ) : HasDerivAt (small B) (speed (small B t)) t := by
  rcases lt_trichotomy t B with ht | ht | ht
  · rw [show small B t = early B t from if_pos ht.le]
    apply (early_deriv B t ht.le).congr_of_eventuallyEq
    filter_upwards [Iio_mem_nhds ht] with z hz
    exact if_pos (le_of_lt hz)
  · subst t
    have ha : small B B = early B B := if_pos le_rfl
    have hb : small B B = late B B := by rw [ha]; norm_num [early, late]
    have hl : HasDerivWithinAt (small B) (speed (small B B)) (Iic B) B := by
      rw [ha]
      exact (early_deriv B B le_rfl).hasDerivWithinAt.congr (fun z hz => if_pos hz) ha
    have hr : HasDerivWithinAt (small B) (speed (small B B)) (Ioi B) B := by
      rw [hb]
      exact (late_deriv B B le_rfl).hasDerivWithinAt.congr
        (fun z hz => if_neg (not_le_of_gt hz)) hb
    simpa only [Iic_union_Ioi, hasDerivWithinAt_univ] using hl.union hr
  · rw [show small B t = late B t from if_neg (not_le_of_gt ht)]
    apply (late_deriv B t ht.le).congr_of_eventuallyEq
    filter_upwards [Ioi_mem_nhds ht] with z hz
    exact if_neg (not_le_of_gt hz)

theorem bounds (B t : ℝ) : 0 < small B t ∧ small B t < 1 := by
  unfold small
  split
  next h =>
    have he : Real.exp ((t-B)/50) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    unfold early
    constructor <;> linarith [Real.exp_pos ((t-B)/50)]
  next h =>
    have he : Real.exp ((B-t)/25) ≤ 1 := Real.exp_le_one_iff.mpr (by linarith)
    unfold late
    constructor <;> linarith [Real.exp_pos ((B-t)/25)]

theorem charge_small (u : ℝ) :
    rules.due (assessment u) u = charge u := by
  change min (2*u) (100 - 99 * min (2*u) 1) = min (2*u) 1
  rcases le_total (2*u) 1 with h | h
  · rw [min_eq_left h, min_eq_left (by linarith)]
  · rw [min_eq_right h]
    norm_num
    exact h

theorem charge_large (u : ℝ) (hu : u ≤ 1) :
    rules.due (assessment u) (100 - 99*u) = assessment u := by
  change min (2*(100-99*u)) _ = _
  apply min_eq_right
  unfold assessment charge
  rcases le_total (2*u) 1 with h | h
  · rw [min_eq_left h]
    linarith
  · rw [min_eq_right h]
    linarith

def x (B : ℝ) (i : Fin 100) (t : ℝ) := if i = 0 then large B t else small B t

def path (B : ℝ) : Path (Fin 100) rules where
  x := x B
  q := fun t => assessment (small B t)
  init := by
    rw [Fin.sum_univ_succ]
    simp [x, large, size]
  solvent := by
    intro i
    unfold x large
    split <;> linarith [(bounds B 0).1, (bounds B 0).2]
  clear := by
    intro t _
    rw [Fin.sum_univ_succ]
    simp only [x, if_true, Fin.succ_ne_zero, if_false, large, charge_small,
      charge_large _ (bounds B t).2.le]
    simp [assessment, size]
  ode := by
    intro i t _
    by_cases h : i = 0
    · have he : rules.flow (assessment (small B t)) (large B t) =
          -(99 * speed (small B t)) := by
        unfold Rules.flow large
        rw [charge_large _ (bounds B t).2.le]
        unfold speed assessment rules
        ring
      rw [show x B i = large B by funext z; simp [x, h], he]
      exact ((small_deriv B t).const_mul 99).const_sub 100
    · have he : rules.flow (assessment (small B t)) (small B t) = speed (small B t) := by
        unfold Rules.flow
        rw [charge_small]
        rfl
      rw [show x B i = small B by funext z; simp [x, h], he]
      exact small_deriv B t

theorem nearly_equal (i : Fin 100) :
    Tendsto (fun B => (path B).x i 0) atTop (𝓝 1) := by
  have he : Tendsto (fun B : ℝ => Real.exp ((0-B)/50)) atTop (𝓝 0) := by
    have hh := Real.tendsto_exp_atBot.comp
      (tendsto_id.const_mul_atTop_of_neg (show (-1/50 : ℝ) < 0 by norm_num))
    apply hh.congr'
    exact Eventually.of_forall (fun t => by simp; ring_nf)
  have hs : Tendsto (fun B => small B 0) atTop (𝓝 1) := by
    have hh := (he.div_const 2).const_sub 1
    simp only [zero_div, sub_zero] at hh
    apply hh.congr'
    filter_upwards [eventually_ge_atTop (0 : ℝ)] with B hB
    exact (if_pos hB).symm
  by_cases hi : i = 0
  · have hh := (hs.const_mul 99).const_sub 100
    norm_num at hh
    simpa only [path, x, hi, if_true, large] using hh
  · simpa only [path, x, hi, if_false] using hs

/-- 301 / 400 = 75.25 percent, for every finite cap date B. -/
theorem example_limit (B : ℝ) :
    Tendsto (fun t => (path B).x 0 t / 100) atTop (𝓝 (301/400 : ℝ)) := by
  have hl : small B 0 < large B 0 := by unfold large; linarith [(bounds B 0).2]
  have hm : ∀ i, (path B).x i 0 ≤ (path B).x 0 0 := by
    intro i
    simp only [path, x, if_true]
    split
    · exact le_rfl
    · exact hl.le
  have hS : ∀ i, i ∈ ({0} : Finset (Fin 100)) ↔ (path B).x i 0 = (path B).x 0 0 := by
    intro i
    by_cases h : i = 0 <;> simp [path, x, h, hl.ne]
  have hh := (path B).leader_share (by norm_num [rules]) 0 hm {0} hS
  norm_num [size, Rules.low, rules] at hh
  exact hh

end Example

/-! ## Two responses to capture

A reset takes the same fraction of each balance and pays it back per capita.
A levy is an annual flow applied to principal and paid back per capita.
These are conditional comparisons. There is no model here for the political
decision, the trigger, or how the proceeds of a seizure are allocated.
-/

/-- Fraction a of all claims is transferred once and divided equally. -/
def reset (a u : ℝ) : ℝ := (1-a)*u + a

theorem reset_budget (a : ℝ) (u : I → ℝ) (hu : ∑ i, u i = size I) :
    ∑ i, reset a (u i) = size I := by
  simp only [reset, Finset.sum_add_distrib, ← Finset.mul_sum, hu, Finset.sum_const,
    Finset.card_univ, nsmul_eq_mul]
  unfold size
  ring

theorem reset_rank {a : ℝ} (ha : a < 1) : StrictMono (reset a) :=
  fun _ _ h => add_lt_add_left (mul_lt_mul_of_pos_left h (sub_pos.mpr ha)) _

/-- After an incomplete one-off redistribution the initial leading group
still approaches the same limiting share if the payment and tax rules persist. -/
theorem after_reset [Nonempty I] [DecidableEq I] (s : Path I P)
    (h : P.tax < P.b) (u : I → ℝ) {a : ℝ} (ha : a ∈ Ico (0 : ℝ) 1)
    (start : ∀ i, s.x i 0 = reset a (u i)) (m : I) (hm : ∀ i, u i ≤ u m)
    (S : Finset I) (hS : ∀ i, i ∈ S ↔ u i = u m) :
    Tendsto (fun t => (∑ i ∈ S, s.x i t) / size I) atTop
      (𝓝 (1 - (1 - (S.card : ℝ) / size I) * P.low)) := by
  apply s.leader_share h m
  · intro i
    rw [start i, start m]
    exact (reset_rank ha.2).monotone (hm i)
  · intro i
    rw [start i, start m, (reset_rank ha.2).injective.eq_iff]
    exact hS i

/-- At a 100% reset, perfect symmetry persists in this deterministic system. -/
theorem after_full_reset (s : Path I P) (u : I → ℝ)
    (start : ∀ i, s.x i 0 = reset 1 (u i)) (i : I) (t : ℝ) (ht : 0 ≤ t) :
    s.x i t = 1 := by
  let _ : Nonempty I := ⟨i⟩
  have he (j : I) : s.x j t = s.x i t := s.ties j i (by simp [start, reset]) t ht
  have hh : (∑ _j : I, s.x i t) = size I := by
    exact (Finset.sum_congr rfl (fun j _ => (he j).symm)).trans (s.total t ht)
  rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ] at hh
  apply mul_left_cancel₀ (size_pos I).ne'
  rwa [mul_one]

/-- Accounting equivalence. The effective coefficient can exceed one
because the additional levy is charged on principal. -/
def withLevy (P : Rules) (w : ℝ) (hw : 0 ≤ w) : Rules :=
  { P with tax := P.tax + w/P.r, ht := add_nonneg P.ht (div_nonneg hw P.hr.le) }

theorem levy_flow (P : Rules) {w : ℝ} (hw : 0 ≤ w) (q x : ℝ) :
    (withLevy P w hw).flow q x = P.flow q x + w * (1-x) := by
  have hr := P.hr
  simp only [Rules.flow, withLevy, Rules.due]
  field_simp
  ring

theorem levy_rate (P : Rules) {w : ℝ} (hw : 0 ≤ w) :
    (withLevy P w hw).rate = P.rate - w := by
  have hr := P.hr
  simp only [Rules.rate, withLevy]
  field_simp
  ring

/-- An annual levy strictly above r(b-tax) gives global convergence. -/
theorem after_levy [Nonempty I] (P : Rules) {w : ℝ} (hw : 0 ≤ w)
    (threshold : P.rate < w) (s : Path I (withLevy P w hw)) (i : I) :
    Tendsto (s.x i) atTop (𝓝 1) := by
  apply s.above_threshold
  change P.b < P.tax + w / P.r
  rw [← sub_lt_iff_lt_add', lt_div_iff₀ P.hr, mul_comm]
  exact threshold

theorem example_levy_threshold : Example.rules.rate = 1 / 50 := by
  norm_num [Rules.rate, Example.rules]

end InterestCapture
