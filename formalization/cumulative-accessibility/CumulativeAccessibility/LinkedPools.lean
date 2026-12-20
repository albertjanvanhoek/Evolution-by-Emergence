import CumulativeAccessibility.InterestCapture

/-!
# Five linked pools (D109)

Five groups of twenty. Each holds a fifth of its assets in a global fund
and four fifths locally. All tax rebates are global. We construct a family
of exact, converging solutions in a box around a five-leader equilibrium.
No global convergence claim for arbitrary initial conditions or wiring.
-/

noncomputable section
open InterestCapture InterestCapture.Example Filter Topology
namespace LinkedPools

def net (q qg x : ℝ) := rules.flow q x / 5 + 4 * rules.flow qg x / 5

/-- While no one is capped, averaging this identity over a group of mean m
leaves the second term. It has the opposite sign from the first. -/
theorem modes {x m : ℝ} (a : 1 ≤ 2*x) (b : m ≤ 2*x) :
    net 1 m x = (x-m)/50 - (m-1)/250 := by
  have h : rules.due 1 x = 1 := min_eq_right a
  have k : rules.due m x = m := min_eq_right b
  simp only [net, Rules.flow, h, k]
  simp only [rules]
  ring

abbrev Group := Fin 5
abbrev Other := Fin 19

/-- z is the local leader's displacement from 15.25. Each d measures a
different smaller account's displacement from 0.25. -/
structure Start where
  z : Group → ℝ
  d : Group → Other → ℝ
  mass : (∑ g, z g) + (∑ g, ∑ j, d g j) = 0
  hz : ∀ g, |z g| ≤ 1/100
  hd : ∀ g j, |d g j| ≤ 1/100

def fast (t : ℝ) := Real.exp ((-1/25)*t)
def slow (t : ℝ) := Real.exp ((-1/250)*t)

namespace Start
variable (p : Start)

def localSum (g : Group) := ∑ j, p.d g j
def totalSum := ∑ g, p.localSum g
def mix (g : Group) := 2/3*p.localSum g + 1/15*p.totalSum

def shift (g : Group) (t : ℝ) := p.z g * slow t + p.mix g * (slow t - fast t)
def high (g : Group) (t : ℝ) := 61/4 + p.shift g t
def low (g : Group) (j : Other) (t : ℝ) := 1/4 + p.d g j * fast t
def globalQ (t : ℝ) := 21/2 - (2/5)*p.totalSum*fast t
def localQ (g : Group) (t : ℝ) := 21/2 + p.shift g t - p.localSum g * fast t

theorem initial (g : Group) (j : Other) :
    p.high g 0 = 61/4 + p.z g ∧ p.low g j 0 = 1/4 + p.d g j := by
  simp [high, low, shift, fast, slow]

theorem local_bound (g : Group) : |p.localSum g| ≤ 19/100 := by
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  apply le_trans (Finset.sum_le_sum (s := Finset.univ) (fun j _ => p.hd g j))
  norm_num [Other]

theorem total_bound : |p.totalSum| ≤ 19/20 := by
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  apply le_trans (Finset.sum_le_sum (s := Finset.univ) (fun g _ => p.local_bound g))
  norm_num [Group]

private theorem factor_bounds {t : ℝ} (ht : 0 ≤ t) :
    0 < fast t ∧ fast t ≤ slow t ∧ slow t ≤ 1 := by
  unfold fast slow
  exact ⟨Real.exp_pos _, Real.exp_le_exp.mpr (by linarith), Real.exp_le_one_iff.mpr (by linarith)⟩

private theorem scale {x b f : ℝ} (h : |x| ≤ b) (l : 0 ≤ f) (u : f ≤ 1) :
    -b ≤ x*f ∧ x*f ≤ b := by
  apply abs_le.mp
  rw [abs_mul, abs_of_nonneg l]
  exact (mul_le_of_le_one_right (abs_nonneg x) u).trans h

theorem shift_bound {t : ℝ} (ht : 0 ≤ t) (g : Group) : |p.shift g t| ≤ 1/5 := by
  obtain ⟨a,b,c⟩ := factor_bounds ht
  have h : |p.mix g| ≤ 19/100 := by
    have e := abs_le.mp (p.local_bound g)
    have f := abs_le.mp p.total_bound
    unfold mix
    rw [abs_le]
    constructor <;> linarith
  have e := scale (p.hz g) (a.le.trans b) c
  have f := scale h (sub_nonneg.mpr b) (by linarith : slow t - fast t ≤ 1)
  unfold shift
  rw [abs_le]
  constructor <;> linarith

theorem region {t : ℝ} (ht : 0 ≤ t) (g : Group) (j : Other) :
    0 < p.low g j t ∧ 2*p.low g j t ≤ p.localQ g t ∧
    2*p.low g j t ≤ p.globalQ t ∧ p.localQ g t ≤ 2*p.high g t ∧
    p.globalQ t ≤ 2*p.high g t := by
  obtain ⟨a,b,c⟩ := factor_bounds ht
  have d := scale (p.hd g j) a.le (b.trans c)
  have e := scale (p.local_bound g) a.le (b.trans c)
  have f := scale p.total_bound a.le (b.trans c)
  have h := abs_le.mp (p.shift_bound ht g)
  unfold low localQ globalQ high
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

private theorem dues {t : ℝ} (ht : 0 ≤ t) (g : Group) :
    rules.due (p.localQ g t) (p.high g t) = p.localQ g t ∧
    rules.due (p.globalQ t) (p.high g t) = p.globalQ t ∧
    ∀ j, rules.due (p.localQ g t) (p.low g j t) = 2*p.low g j t ∧
      rules.due (p.globalQ t) (p.low g j t) = 2*p.low g j t := by
  have h := (p.region ht g 0).2.2.2
  exact ⟨min_eq_right h.1, min_eq_right h.2, fun j =>
    ⟨min_eq_left (p.region ht g j).2.1, min_eq_left (p.region ht g j).2.2.1⟩⟩

theorem small_total (g : Group) (t : ℝ) :
    ∑ j, p.low g j t = 19/4 + p.localSum g * fast t := by
  unfold low localSum
  rw [Finset.sum_add_distrib, ← Finset.sum_mul]
  norm_num [Other]

theorem conservation (t : ℝ) :
    ∑ g, (p.high g t + ∑ j, p.low g j t) = 100 := by
  have e : ∑ g, p.mix g = p.totalSum := by
    unfold mix
    rw [Finset.sum_add_distrib, ← Finset.mul_sum]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Group]
    unfold totalSum
    ring
  have h : ∑ g, p.z g = -p.totalSum := eq_neg_of_add_eq_zero_left p.mass
  simp only [p.small_total, high, shift, Finset.sum_add_distrib, ← Finset.sum_mul, h, e]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Group]
  unfold totalSum
  ring

theorem local_clears {t : ℝ} (ht : 0 ≤ t) (g : Group) :
    rules.due (p.localQ g t) (p.high g t) +
      (∑ j, rules.due (p.localQ g t) (p.low g j t)) =
      p.high g t + ∑ j, p.low g j t := by
  have h := p.dues ht g
  simp only [h.1, fun j => (h.2.2 j).1, ← Finset.mul_sum, p.small_total]
  unfold localQ high
  ring

theorem global_clears {t : ℝ} (ht : 0 ≤ t) :
    ∑ g, (rules.due (p.globalQ t) (p.high g t) +
      ∑ j, rules.due (p.globalQ t) (p.low g j t)) = 100 := by
  simp only [fun g => (p.dues ht g).2.1, fun g j => ((p.dues ht g).2.2 j).2,
    ← Finset.mul_sum, p.small_total, Finset.sum_add_distrib, ← Finset.sum_mul]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Group]
  unfold globalQ totalSum
  ring

private theorem fast_deriv (t : ℝ) : HasDerivAt fast ((-1/25)*fast t) t := by
  apply HasDerivAt.congr_deriv (((hasDerivAt_id' t).const_mul (-1/25)).exp)
  unfold fast
  ring

private theorem slow_deriv (t : ℝ) : HasDerivAt slow ((-1/250)*slow t) t := by
  apply HasDerivAt.congr_deriv (((hasDerivAt_id' t).const_mul (-1/250)).exp)
  unfold slow
  ring

theorem low_ode {t : ℝ} (ht : 0 ≤ t) (g : Group) (j : Other) :
    HasDerivAt (p.low g j) (net (p.globalQ t) (p.localQ g t) (p.low g j t)) t := by
  have h := (p.dues ht g).2.2 j
  apply HasDerivAt.congr_deriv (((fast_deriv t).const_mul (p.d g j)).const_add (1/4))
  simp only [net, Rules.flow, h.1, h.2]
  simp only [rules, low]
  ring

theorem high_ode {t : ℝ} (ht : 0 ≤ t) (g : Group) :
    HasDerivAt (p.high g) (net (p.globalQ t) (p.localQ g t) (p.high g t)) t := by
  have h := p.dues ht g
  have a := (slow_deriv t).const_mul (p.z g)
  have b := ((slow_deriv t).sub (fast_deriv t)).const_mul (p.mix g)
  apply HasDerivAt.congr_deriv ((a.fun_add b).const_add (61/4))
  simp only [net, Rules.flow, h.1, h.2.1]
  simp only [rules, high, localQ, globalQ, shift, mix]
  ring

theorem limits (g : Group) (j : Other) :
    Tendsto (p.high g) atTop (𝓝 (61/4)) ∧ Tendsto (p.low g j) atTop (𝓝 (1/4)) := by
  have a : Tendsto fast atTop (𝓝 0) := Real.tendsto_exp_atBot.comp
    (tendsto_id.const_mul_atTop_of_neg (show (-1:ℝ)/25 < 0 by norm_num))
  have b : Tendsto slow atTop (𝓝 0) := Real.tendsto_exp_atBot.comp
    (tendsto_id.const_mul_atTop_of_neg (show (-1:ℝ)/250 < 0 by norm_num))
  constructor
  · unfold high shift
    simpa only [sub_zero, mul_zero, add_zero] using
      ((b.const_mul (p.z g)).add ((b.sub a).const_mul (p.mix g))).const_add (61/4)
  · unfold low
    simpa only [mul_zero, add_zero] using (a.const_mul (p.d g j)).const_add (1/4)

end Start

def witness : Start where
  z := fun _ => -19/2000
  d := fun _ _ => 1/2000
  mass := by norm_num [Group, Other]
  hz := by intro; norm_num
  hd := by intros; norm_num

theorem five_leaders :
    witness.high 0 0 ≠ 61/4 ∧
    Tendsto (fun t => (∑ g, witness.high g t)/100) atTop (𝓝 (61/80)) := by
  refine ⟨by rw [(witness.initial 0 0).1]; norm_num [witness], ?_⟩
  have h := tendsto_finsetSum Finset.univ (fun g _ => (witness.limits g 0).1)
  convert h.div_const 100 using 2
  norm_num [Group]

end LinkedPools
