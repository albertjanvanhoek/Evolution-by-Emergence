import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# When the same spending buys a different future (D109)

A fixed purchase generates a markup transfer. Buyers can fund access, owners
can fund equipment, and a financing link may let owners fund access too.
One deployable trial requires one of each complementary input. Unused inputs
can wait. Completion needs one success. The probability law, complementary
technology, reinvestment rules and service improvements are explicit premises.
No result estimates the effects of real hospital prices or patient outcomes.
-/

noncomputable section
namespace SharedProgress

/-- Two directed investment flows, measured in units of one component. -/
structure Flow where
  route : ℕ
  kit : ℕ
  deriving DecidableEq, Repr

def speed (f : Flow) : ℕ := min f.route f.kit

/-- m is an incremental payment above cost. The owner routes r back to access.
Theorems using the economic interpretation require r ≤ m ≤ f.route. -/
def invest (f : Flow) (m r : ℕ) : Flow :=
  ⟨f.route - m + r, f.kit + (m - r)⟩

theorem budget (f : Flow) {m r : ℕ} (hm : m ≤ f.route) (hr : r ≤ m) :
    (invest f m r).route + (invest f m r).kit = f.route + f.kit := by
  unfold invest
  simp only
  omega

theorem flexible (f : Flow) {m : ℕ} (hm : m ≤ f.route) : invest f m m = f := by
  simp [invest, Nat.sub_add_cancel hm]

/-- An exact trichotomy. With a net transfer to equipment, speed falls
precisely when that transfer exceeds the initial spare route capacity. -/
theorem slower_iff (f : Flow) {m r : ℕ} (hm : m ≤ f.route) (hr : r ≤ m) :
    speed (invest f m r) < speed f ↔ f.route - f.kit < m - r := by
  simp only [speed, invest]
  omega

theorem faster_iff (f : Flow) {m r : ℕ} (hm : m ≤ f.route) (hr : r ≤ m) :
    speed f < speed (invest f m r) ↔ 0 < m-r ∧ m-r < f.route-f.kit := by
  simp only [speed, invest]
  omega

theorem same_speed_iff (f : Flow) {m r : ℕ} (hm : m ≤ f.route) (hr : r ≤ m) :
    speed (invest f m r) = speed f ↔ m = r ∨ m-r = f.route-f.kit := by
  simp only [speed, invest]
  omega

/-- A dynamic network. Each period a pair of components may be added.
Both counts are cumulative deliveries, never the number of unspent parts. -/
def stock (fund : ℕ → Flow) : ℕ → Flow
  | 0 => ⟨0, 0⟩
  | n+1 => ⟨(stock fund n).route + (fund n).route, (stock fund n).kit + (fund n).kit⟩

def trials (fund : ℕ → Flow) (t : ℕ) := speed (stock fund t)

theorem trials_monotone (fund : ℕ → Flow) : Monotone (trials fund) := by
  apply monotone_nat_of_le_succ
  intro t
  simp only [trials, speed, stock]
  omega

theorem steady_trials (f : Flow) (t : ℕ) :
    trials (fun _ => f) t = t * speed f := by
  have hs : stock (fun _ => f) t = ⟨t*f.route,t*f.kit⟩ := by
    induction t with
    | zero => simp [stock]
    | succ t ih => simp only [stock, ih, Nat.succ_mul]
  unfold trials
  rw [hs]
  simp only [speed]
  rcases le_total f.route f.kit with h | h
  · rw [min_eq_left h, min_eq_left (Nat.mul_le_mul_left _ h)]
  · rw [min_eq_right h, min_eq_right (Nat.mul_le_mul_left _ h)]

/-- When all projects face the same sequence of trial outcomes, reaching
the first success (index k) under the slower schedule suffices under the faster. -/
theorem deadline_inclusion {f g : Flow} (h : speed f ≤ speed g) {k t : ℕ}
    (hit : k ≤ trials (fun _ => f) t) : k ≤ trials (fun _ => g) t := by
  rw [steady_trials] at hit ⊢
  exact hit.trans (Nat.mul_le_mul_left _ h)

/-- Constant conditional failure probability q after any history of failures.
No independence between the two policy worlds is required. -/
def available (q : ℝ) (f : Flow) (t : ℕ) := 1 - q ^ trials (fun _ => f) t

theorem probability_bounds {q : ℝ} (l : 0 ≤ q) (u : q ≤ 1) (f : Flow) (t : ℕ) :
    0 ≤ available q f t ∧ available q f t ≤ 1 :=
  ⟨sub_nonneg.mpr (pow_le_one₀ l u), sub_le_self _ (pow_nonneg l _)⟩

theorem survival_recurrence (q : ℝ) (f : Flow) (t : ℕ) :
    1 - available q f (t+1) = (1 - available q f t) * q ^ speed f := by
  simp only [available, steady_trials, Nat.succ_mul, pow_add, sub_sub_cancel]

theorem earlier_iff {q : ℝ} (l : 0 < q) (u : q < 1) (f g : Flow) {t : ℕ} (ht : 0 < t) :
    available q f t < available q g t ↔ speed f < speed g := by
  simp only [available, steady_trials, sub_lt_sub_iff_left,
    pow_lt_pow_iff_right_of_lt_one₀ l u]
  exact Nat.mul_lt_mul_left ht

theorem markup_delay_iff {q : ℝ} (l : 0 < q) (u : q < 1) (f : Flow) {t m r : ℕ}
    (ht : 0 < t) (hm : m ≤ f.route) (hr : r ≤ m) :
    available q (invest f m r) t < available q f t ↔ f.route-f.kit < m-r :=
  (earlier_iff l u _ _ ht).trans (slower_iff f hm hr)

open Filter Topology in
theorem same_eventual_option {q : ℝ} (l : 0 ≤ q) (u : q < 1) {f : Flow}
    (h : 0 < speed f) : Tendsto (available q f) atTop (𝓝 1) := by
  have e := tendsto_pow_atTop_nhds_zero_of_lt_one (pow_nonneg l (speed f))
    (pow_lt_one₀ l u h.ne')
  have a : available q f = fun t : ℕ => 1 - (q ^ speed f) ^ t := by
    funext t
    rw [available, steady_trials, Nat.mul_comm, pow_mul]
  rw [a]
  simpa only [sub_zero] using e.const_sub 1

/-- Baseline and upgraded chances are conditional on rollout status.
They can differ between individuals, including people with private substitutes. -/
def access (before after p : ℝ) := (1-p)*before + p*after

theorem access_gap (before after p q : ℝ) :
    access before after p - access before after q = (p-q)*(after-before) := by
  unfold access
  ring

theorem everyone_later {Person : Type} (before after : Person → ℝ)
    (benefit : ∀ i, before i < after i) {q : ℝ} (l : 0 < q) (u : q < 1)
    (f : Flow) {t m r : ℕ} (ht : 0 < t) (hm : m ≤ f.route) (hr : r ≤ m)
    (loss : f.route - f.kit < m-r) (i : Person) :
    access (before i) (after i) (available q (invest f m r) t) <
    access (before i) (after i) (available q f t) := by
  apply sub_pos.mp
  rw [access_gap]
  exact mul_pos (sub_pos.mpr ((markup_delay_iff l u f ht hm hr).mpr loss))
    (sub_pos.mpr (benefit i))

theorem shielded (p q v : ℝ) : access v v p = access v v q := by
  unfold access
  ring

/-- If the benchmark is already certain, extra attempts need not help. -/
theorem certain_tie : available 0 ⟨2,2⟩ 2 = available 0 ⟨1,3⟩ 2 := by
  norm_num [available, steady_trials, speed]

/-- A decision to rely on availability at a chosen confidence level. -/
def ready (q : ℝ) (f : Flow) (t : ℕ) (target : ℝ) := target ≤ available q f t

/-- Which observations suffice? A scalar prediction can be read from an
observation exactly when every pair that looks alike has the same prediction. -/
theorem forecast_iff {State Obs : Type} (observe : State → Obs) (future : State → ℝ) :
    (∃ f : Obs → ℝ, ∀ s, f (observe s) = future s) ↔
      ∀ a b, observe a = observe b → future a = future b := by
  constructor
  · rintro ⟨f,h⟩ a b e
    rw [← h a, ← h b, e]
  · intro h
    classical
    refine ⟨fun o => if e : ∃ s, observe s = o then future e.choose else 0, ?_⟩
    intro s
    have e : ∃ a, observe a = observe s := ⟨s,rfl⟩
    simp only [dif_pos e]
    exact h _ _ e.choose_spec

/-- A visible snapshot excludes the institution that can route reinvestment.
Even cost, markup and both initial funding envelopes agree. -/
structure Public where
  cost : ℕ
  markup : ℕ
  funds : Flow
  deriving DecidableEq

structure Society where
  visible : Public
  link : Bool

def deployed (s : Society) :=
  invest s.visible.funds s.visible.markup (if s.link then s.visible.markup else 0)

def linked : Society := ⟨⟨5,1,⟨2,2⟩⟩,true⟩
def locked : Society := ⟨linked.visible,false⟩

theorem two_futures :
    linked.visible = locked.visible ∧
    linked.visible.cost + linked.visible.markup = 6 ∧
    deployed linked = ⟨2,2⟩ ∧ deployed locked = ⟨1,3⟩ ∧
    available (1/2) (deployed linked) 2 = 15/16 ∧
    available (1/2) (deployed locked) 2 = 3/4 := by
  refine ⟨rfl, rfl, rfl, rfl, ?_, ?_⟩ <;>
    norm_num [available, steady_trials, deployed, linked, locked, invest, speed]

theorem no_snapshot_forecast :
    ¬ ∃ forecast : Public → ℝ, ∀ s : Society,
      forecast s.visible = available (1/2) (deployed s) 2 := by
  rintro ⟨forecast,h⟩
  obtain ⟨he,_,_,_,ha,hb⟩ := two_futures
  have hl := h linked
  rw [he,ha] at hl
  have hr := h locked
  rw [hb] at hr
  linarith

/-- A higher price and a different institution are separate interventions.
With zero markup both institutions buy the same components. -/
theorem zero_markup (f : Flow) (c : ℕ) (b : Bool) :
    deployed ⟨⟨c,0,f⟩,b⟩ = f := by
  cases b <;> simp [deployed, invest]

theorem first_90_percent :
    ready (1/2) (deployed linked) 2 (9/10) ∧
    (∀ n < 2, ¬ ready (1/2) (deployed linked) n (9/10)) ∧
    ready (1/2) (deployed locked) 4 (9/10) ∧
    (∀ n < 4, ¬ ready (1/2) (deployed locked) n (9/10)) := by
  have small : ∀ n : ℕ, n < 4 → n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 := by intros; omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · norm_num [ready, available, steady_trials, deployed, linked, invest, speed]
  · intro n hn
    rcases (show n = 0 ∨ n = 1 by omega) with rfl | rfl <;>
      norm_num [ready, available, steady_trials, deployed, linked, invest, speed]
  · norm_num [ready, available, steady_trials, deployed, locked, linked, invest, speed]
  · intro n hn
    rcases small n hn with rfl | rfl | rfl | rfl <;>
      norm_num [ready, available, steady_trials, deployed, locked, linked, invest, speed]

theorem transfers_can_help :
    speed ⟨3,1⟩ = 1 ∧ speed (invest ⟨3,1⟩ 1 0) = 2 ∧
    speed (invest ⟨3,1⟩ 2 0) = 1 ∧ speed (invest ⟨3,1⟩ 3 0) = 0 := by
  decide

/-- Owners can also keep the payment in cash outside the project. -/
def payout (f : Flow) (m : ℕ) : Flow := ⟨f.route - m, f.kit⟩

theorem payout_budget (f : Flow) {m : ℕ} (hm : m ≤ f.route) :
    (payout f m).route + (payout f m).kit + m = f.route + f.kit := by
  simp only [payout]
  omega

theorem payout_delay_iff {q : ℝ} (l : 0 < q) (u : q < 1) (f : Flow) {t m : ℕ}
    (ht : 0 < t) (hm : m ≤ f.route) :
    available q (payout f m) t < available q f t ↔ f.route-f.kit < m := by
  rw [earlier_iff l u _ _ ht]
  simp only [speed, payout]
  omega

theorem payout_witness (q : ℝ) (t : ℕ) :
    available q (payout ⟨2,2⟩ 1) t = available q (deployed locked) t := by
  simp only [available, steady_trials]
  rfl

/-- A deliberately stronger test in utility units. Credit all private
gains to the owner, including residual claims on reinvested funds.
The monetary value of the deadline is an extra preference assumption. -/
def change (direct value earlier later : ℝ) := direct - value * (earlier-later)

theorem worse_iff (direct value earlier later : ℝ) :
    change direct value earlier later < 0 ↔ direct < value * (earlier-later) :=
  sub_neg

def credit (i : Fin 100) : ℝ := if i = 0 then 2 else -2/99

theorem credit_cancels : ∑ i, credit i = 0 := by
  rw [Fin.sum_univ_succ]
  norm_num [credit]

theorem all_lose_including_owner (i : Fin 100) :
    change (credit i) 16 (available (1/2) ⟨2,2⟩ 2)
      (available (1/2) (invest ⟨2,2⟩ 1 0) 2) < 0 := by
  by_cases h : i = 0 <;>
    norm_num [change, credit, h, available, steady_trials, invest, speed]

theorem everyone_loses_payout (i : Fin 100) :
    change (credit i) 16 (available (1/2) ⟨2,2⟩ 2)
      (available (1/2) (payout ⟨2,2⟩ 1) 2) < 0 := by
  rw [payout_witness]
  exact all_lose_including_owner i

theorem collective_change (v : Fin 100 → ℝ) (p q : ℝ) :
    (∑ i, change (credit i) (v i) p q) = -(∑ i, v i) * (p-q) := by
  simp only [change, Finset.sum_sub_distrib, ← Finset.sum_mul, credit_cancels]
  ring

theorem owner_break_even (v : ℝ) :
    change (credit 0) v (available (1/2) ⟨2,2⟩ 2)
      (available (1/2) (invest ⟨2,2⟩ 1 0) 2) < 0 ↔ 32/3 < v := by
  norm_num [change, credit, available, steady_trials, invest, speed]
  constructor <;> intro h <;> linarith

theorem private_gain_survives :
    0 < change (credit 0) 8 (available (1/2) ⟨2,2⟩ 2)
      (available (1/2) (payout ⟨2,2⟩ 1) 2) := by
  norm_num [change, credit, available, steady_trials, payout, speed]

/-- One operational definition of the option. Safety checks are features,
not an asserted health outcome. Each field is a hypothetical specification. -/
structure Service where
  minutes : ℕ
  price : ℕ
  equippedBays : ℕ
  options : ℕ
  safeguards : ℕ

def qualifies (x : Service) : Prop :=
  x.minutes ≤ 20 ∧ x.price ≤ 3 ∧ 4 ≤ x.equippedBays ∧ 3 ≤ x.options ∧ 2 ≤ x.safeguards

def oldService : Service := ⟨40,5,1,1,1⟩
def upgrade : Service := ⟨20,3,4,3,2⟩

theorem strict_option :
    ¬ qualifies oldService ∧ qualifies upgrade ∧
    upgrade.minutes < oldService.minutes ∧ upgrade.price < oldService.price ∧
    oldService.equippedBays < upgrade.equippedBays ∧ oldService.options < upgrade.options ∧
    oldService.safeguards < upgrade.safeguards := by
  unfold qualifies oldService upgrade
  decide

open Classical in
def optionChance (p : ℝ) :=
  access (if qualifies oldService then 1 else 0) (if qualifies upgrade then 1 else 0) p

theorem option_chance (p : ℝ) : optionChance p = p := by
  simp [optionChance, strict_option.1, strict_option.2.1, access]

theorem option_gap :
    optionChance (available (1/2) ⟨2,2⟩ 2) -
      optionChance (available (1/2) (payout ⟨2,2⟩ 1) 2) = 3/16 := by
  norm_num [option_chance, available, steady_trials, speed, payout]

end SharedProgress
