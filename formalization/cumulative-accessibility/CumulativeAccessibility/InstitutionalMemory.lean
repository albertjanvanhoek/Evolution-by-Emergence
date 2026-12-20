import CumulativeAccessibility.InterestCapture
import CumulativeAccessibility.SharedProgress
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-!
# Changing a distribution and changing the rule (D109)

A two-class reduction of the 100-household pool. Ten equal leaders own s,
the other ninety split the rest. The switch is a hypothesis about collective
action. It carries one bit of memory. A separate parameter specifies whether
concentration can block that switch. All times are in model years.
-/

noncomputable section
open InterestCapture InterestCapture.Example Filter Topology
namespace InstitutionalMemory

def rich (s : ℝ) := 10*s
def rest (s : ℝ) := 10*(1-s)/9
def drift (s w : ℝ) := (1/50-w)*(s-1/10)
def capped (s : ℝ) := (31/40-s)/25
def assessment (s : ℝ) := 10-18*rest s

theorem two_classes (s : ℝ) : 10*rich s + 90*rest s = 100 := by
  unfold rich rest
  ring

/-- Both class equations and the clearing condition follow from the same ledger. -/
theorem before_cap {s : ℝ} (l : 1/10 ≤ s) (h : s ≤ 11/20) (w : ℝ) :
    10*rules.due 1 (rich s) + 90*rules.due 1 (rest s) = 100 ∧
    rules.flow 1 (rich s) + w*(1-rich s) = 10*drift s w ∧
    rules.flow 1 (rest s) + w*(1-rest s) = -10*drift s w/9 := by
  have a : rules.due 1 (rich s) = 1 :=
    min_eq_right (by change 1 ≤ 2*(10*s); linarith)
  have b : rules.due 1 (rest s) = 1 :=
    min_eq_right (by change 1 ≤ 2*(10*(1-s)/9); linarith)
  simp only [Rules.flow, a, b]
  simp only [rules, rich, rest, drift]
  refine ⟨?_,?_,?_⟩ <;> ring

theorem after_cap {s : ℝ} (l : 11/20 ≤ s) (h : s ≤ 1) :
    0 ≤ rest s ∧
    10*rules.due (assessment s) (rich s) + 90*rules.due (assessment s) (rest s) = 100 ∧
    rules.flow (assessment s) (rich s) = 10*capped s ∧
    rules.flow (assessment s) (rest s) = -10*capped s/9 := by
  refine ⟨by unfold rest; linarith,?_⟩
  have a : rules.due (assessment s) (rich s) = assessment s :=
    min_eq_right (by change 10-18*(10*(1-s)/9) ≤ 2*(10*s); linarith)
  have b : rules.due (assessment s) (rest s) = 2*rest s :=
    min_eq_left (by change 2*(10*(1-s)/9) ≤ 10-18*(10*(1-s)/9); linarith)
  simp only [Rules.flow, a, b]
  simp only [rules, assessment, rich, rest, capped]
  refine ⟨?_,?_,?_⟩ <;> ring

/-- A partial reset of the holdings changes the starting point. -/
theorem half_reset :
    reset (1/2) (rich (1/2)) = rich (3/10) ∧
    reset (1/2) (rest (1/2)) = rest (3/10) ∧
    drift (3/10) 0 > 0 ∧ drift (3/10) (3/100) < 0 := by
  norm_num [reset, rich, rest, drift]

/-- At or above one half the levy is activated if the coalition cannot veto
it. At or below three tenths it is lifted. In between, the previous law lasts. -/
def policy (cost s : ℝ) (previous : Bool) : Bool :=
  if s ≤ 3/10 then false else if 1/2 ≤ s then decide (s < cost) else previous

def rate (on : Bool) : ℝ := if on then 3/100 else 0
def response (cost s : ℝ) (previous : Bool) := drift s (rate (policy cost s previous))

theorem opposite_signs :
    response 1 (2/5) false = 3/500 ∧ response 1 (2/5) true = -3/1000 := by
  norm_num [response, policy, rate, drift]

theorem share_insufficient :
    ¬ ∃ forecast : ℝ → ℝ, ∀ s prev, forecast s = response 1 s prev := by
  rintro ⟨f,h⟩
  have e := (h (2/5) false).symm.trans (h (2/5) true)
  rw [opposite_signs.1, opposite_signs.2] at e
  norm_num at e

/-- A continuous pressure response, an alternative to the switch. -/
theorem inward {a b d : ℝ} (hd : 0 < d) (hb : 0 < b) (hne : d ≠ a/b) :
    (d-a/b) * ((a-b*d)*d) < 0 := by
  have e : (d-a/b)*((a-b*d)*d) = -(b*d*(d-a/b)^2) := by
    field_simp
    ring
  rw [e]
  exact neg_neg_of_pos (mul_pos (mul_pos hb hd) (sq_pos_of_ne_zero (sub_ne_zero.mpr hne)))

def phase (s w t : ℝ) := 1/10 + (s-1/10)*Real.exp ((1/50-w)*t)

theorem phase_ode (s w t : ℝ) :
    HasDerivAt (phase s w) (drift (phase s w t) w) t := by
  apply HasDerivAt.congr_deriv
    (((((hasDerivAt_id' t).const_mul (1/50-w)).exp).const_mul (s-1/10)).const_add (1/10))
  unfold drift phase
  ring

theorem permanent_levy :
    Tendsto (phase (3/10) (3/100)) atTop (𝓝 (1/10)) := by
  have e := Real.tendsto_exp_atBot.comp
    (tendsto_id.const_mul_atTop_of_neg (show (1:ℝ)/50-3/100 < 0 by norm_num))
  unfold phase
  simpa only [Function.comp_def, id_eq, mul_zero, add_zero] using (e.const_mul (3/10-1/10)).const_add (1/10)

def rise := phase (3/10) 0
def fall := phase (1/2) (3/100)
def upTime := 50*Real.log 2
def downTime := 100*Real.log 2

theorem rise_mono : StrictMono rise := by
  intro x y h
  unfold rise phase
  exact add_lt_add_right (mul_lt_mul_of_pos_left
    (Real.exp_lt_exp.mpr (by linarith)) (by norm_num)) _

theorem fall_anti : StrictAnti fall := by
  intro x y h
  unfold fall phase
  exact add_lt_add_right (mul_lt_mul_of_pos_left
    (Real.exp_lt_exp.mpr (by linarith)) (by norm_num)) _

theorem endpoints :
    rise 0 = 3/10 ∧ rise upTime = 1/2 ∧ fall 0 = 1/2 ∧ fall downTime = 3/10 := by
  unfold rise fall phase upTime downTime
  rw [show ((1:ℝ)/50-0)*(50*Real.log 2) = Real.log 2 by ring,
      show ((1:ℝ)/50-3/100)*(100*Real.log 2) = -Real.log 2 by ring,
      Real.exp_neg, Real.exp_log (by norm_num : (0:ℝ) < 2)]
  norm_num

theorem residence {t : ℝ} (ht : 0 ≤ t) :
    (t < upTime → 3/10 ≤ rise t ∧ rise t < 1/2 ∧ policy 1 (rise t) false = false) ∧
    (t < downTime → 3/10 < fall t ∧ fall t ≤ 1/2 ∧ policy 1 (fall t) true = true) := by
  obtain ⟨a,b,c,d⟩ := endpoints
  constructor
  · intro h
    have hu := (rise_mono h).trans_eq b
    exact ⟨a.symm.trans_le (rise_mono.monotone ht), hu, by unfold policy; rw [if_neg (not_le.mpr hu)]; simp⟩
  · intro h
    have hl := d.symm.trans_lt (fall_anti h)
    have hu := (fall_anti.antitone ht).trans_eq c
    exact ⟨hl,hu,by simp [policy, not_le.mpr hl, show fall t < 1 by linarith]⟩

theorem switched_ode {t : ℝ} (ht : 0 ≤ t) :
    (t < upTime → HasDerivAt rise (response 1 (rise t) false) t) ∧
    (t < downTime → HasDerivAt fall (response 1 (fall t) true) t) := by
  constructor
  · intro h
    unfold response
    rw [((residence ht).1 h).2.2]
    exact phase_ode _ _ _
  · intro h
    unfold response
    rw [((residence ht).2 h).2.2]
    exact phase_ode _ _ _

/-- Starting with the levy off at 30%, reach the trigger, turn back, and
return to exactly the initial hybrid state. Residence rules out earlier hits. -/
theorem cycle :
    0 < upTime ∧ 0 < downTime ∧ upTime + downTime = 150*Real.log 2 ∧
    (rise upTime, policy 1 (rise upTime) false) = (fall 0, true) ∧
    (fall downTime, policy 1 (fall downTime) true) = (rise 0, false) := by
  obtain ⟨a,b,c,d⟩ := endpoints
  rw [a,b,c,d]
  have h := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  refine ⟨mul_pos (by norm_num) h,mul_pos (by norm_num) h,?_,?_,?_⟩
  · unfold upTime downTime
    ring
  · norm_num [policy]
  · norm_num [policy]

/-- Both histories that give the observed 40% are actually reached, inside
the two legs of a single run. -/
theorem both_histories :
    ∃ t u, (0 < t ∧ t < upTime) ∧ (0 < u ∧ u < downTime) ∧
      rise t = 2/5 ∧ fall u = 2/5 := by
  have a : rise (50*Real.log (3/2)) = 2/5 := by
    unfold rise phase
    rw [show ((1:ℝ)/50-0)*(50*Real.log (3/2)) = Real.log (3/2) by ring,
        Real.exp_log (by norm_num : (0:ℝ) < 3/2)]
    norm_num
  have b : fall (100*Real.log (4/3)) = 2/5 := by
    unfold fall phase
    rw [show ((1:ℝ)/50-3/100)*(100*Real.log (4/3)) = -Real.log (4/3) by ring,
        Real.exp_neg, Real.exp_log (by norm_num : (0:ℝ) < 4/3)]
    norm_num
  obtain ⟨c,d,e,f⟩ := endpoints
  exact ⟨_,_,⟨rise_mono.lt_iff_lt.mp (by rw [c,a]; norm_num),
    rise_mono.lt_iff_lt.mp (by rw [a,d]; norm_num)⟩,
    ⟨fall_anti.lt_iff_gt.mp (by rw [b,e]; norm_num),
     fall_anti.lt_iff_gt.mp (by rw [f,b]; norm_num)⟩,a,b⟩

theorem veto {cost s : ℝ} (hc : cost ≤ 1/2) (hs : 1/2 ≤ s) (prev : Bool) :
    policy cost s prev = false := by
  unfold policy
  rw [if_neg (show ¬s ≤ 3/10 by linarith), if_pos hs, decide_eq_false (not_lt.mpr (hc.trans hs))]

/-- Two systems agree even on their present policy, and diverge at the trigger. -/
theorem same_law_now :
    (∀ s < 1/2, policy 1 s false = policy (1/2) s false) ∧
    response 1 (1/2) false < 0 ∧ 0 < response (1/2) (1/2) false := by
  refine ⟨fun s h => by simp only [policy, if_neg (not_le.mpr h)], ?_⟩
  norm_num [response, policy, rate, drift]

def capTime := 50*Real.log (9/4)
def tail (t : ℝ) := 31/40 - (9/40)*Real.exp ((-1/25)*t)

theorem blocked_rise :
    upTime < capTime ∧ rise capTime = 11/20 ∧ rise capTime = tail 0 ∧
    ∀ t, upTime ≤ t → t ≤ capTime →
      1/2 ≤ rise t ∧ rise t ≤ 11/20 ∧ policy (1/2) (rise t) false = false := by
  have a : rise capTime = 11/20 := by
    unfold rise capTime phase
    rw [show ((1:ℝ)/50-0)*(50*Real.log (9/4)) = Real.log (9/4) by ring,
        Real.exp_log (by norm_num : (0:ℝ) < 9/4)]
    norm_num
  have b := endpoints.2.1
  refine ⟨rise_mono.lt_iff_lt.mp (by rw [a,b]; norm_num), a, by rw [a]; norm_num [tail], ?_⟩
  intro t ht hu
  have hs := b.symm.trans_le (rise_mono.monotone ht)
  exact ⟨hs,(rise_mono.monotone hu).trans_eq a,veto le_rfl hs _⟩

theorem blocked_tail (t : ℝ) (ht : 0 ≤ t) :
    11/20 ≤ tail t ∧ tail t < 31/40 ∧ policy (1/2) (tail t) false = false ∧
    HasDerivAt tail (capped (tail t)) t := by
  have a : 11/20 ≤ tail t := by
    unfold tail
    linarith [Real.exp_le_one_iff.mpr (show (-1/25)*t ≤ 0 by linarith)]
  refine ⟨a, by unfold tail; linarith [Real.exp_pos ((-1/25)*t)],
    veto le_rfl (by linarith) _, ?_⟩
  apply HasDerivAt.congr_deriv
    (((((hasDerivAt_id' t).const_mul (-1/25)).exp).const_mul (9/40)).const_sub (31/40))
  unfold capped tail
  ring

theorem blocked_limit : Tendsto tail atTop (𝓝 (31/40)) := by
  have e := Real.tendsto_exp_atBot.comp
    (tendsto_id.const_mul_atTop_of_neg (show (-1:ℝ)/25 < 0 by norm_num))
  unfold tail
  simpa only [Function.comp_def, id_eq, mul_zero, sub_zero] using (e.const_mul (9/40)).const_sub (31/40)

/-! ## Optional connection between the two experiments

Extra hypothesis. The same vote decides whether an owner may fund access
under a separate, fixed-price service contract. At the trigger this contract
locks in the vote for the project. Its budget is separate from the levy.
Nothing in the interest equation implies this institutional link.
-/
open SharedProgress

def contract (cost s : ℝ) : Society := ⟨linked.visible, policy cost s false⟩

theorem common_history {t : ℝ} (ht : 0 ≤ t) (hu : t < upTime) :
    contract 1 (rise t) = contract (1/2) (rise t) ∧
    HasDerivAt rise (response 1 (rise t) false) t ∧
    HasDerivAt rise (response (1/2) (rise t) false) t := by
  have e := same_law_now.1 _ ((residence ht).1 hu).2.1
  have h := (switched_ode ht).1 hu
  refine ⟨by unfold contract; rw [e], h, ?_⟩
  unfold response at h ⊢
  rwa [← e]

theorem decision_at_trigger :
    contract 1 (rise upTime) = linked ∧ contract (1/2) (rise upTime) = locked := by
  rw [endpoints.2.1]
  norm_num [contract, policy, locked, linked]

theorem divergence {q : ℝ} (l : 0 < q) (u : q < 1) {n : ℕ} (hn : 0 < n) :
    (contract 1 (rise upTime)).visible = (contract (1/2) (rise upTime)).visible ∧
    available q (deployed (contract (1/2) (rise upTime))) n <
      available q (deployed (contract 1 (rise upTime))) n := by
  rw [decision_at_trigger.1, decision_at_trigger.2, earlier_iff l u _ _ hn]
  exact ⟨rfl, by decide⟩

end InstitutionalMemory
