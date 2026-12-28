import CumulativeAccessibility.ModelOfLargerReality

/-!
# Power and correction (D124)

A listener can make a report so costly that silence stops telling agreement
from disagreement.  What happens if the listener wants to know the answer to
protection before offering protection?

`Network.lean` (anchored correctability) proves that a blind channel blocks
correction and takes the blindness as given.  Here the price of speaking causes
it.  The setting is described in section 1.  The note is
`research/power-and-correction/README.md`.

**What a report can tell (sections 1 to 7).**
* `can_tell_iff`: when one report shows whether there is an error.
* `fear_blinds`, `group_can_tell_iff`: fear above what speaking is worth makes
  silence empty, if silence is free; one clear voice that sees the error is
  enough.
* `force_alone_never`, `some_force_works_iff`: without care, honesty or a check
  no mix of costs gives a true signal.
* `unchecked_door_drowns`, `check_replaces_fear`: an open door needs a check.
* `only_you_open_your_ears`: the other side cannot open your channel.
* `deaf_can_look_fine`, `deaf_falls_behind`: the cost can come late.

**The trap of waiting for certainty (sections 8 and 9).**
* `Counterfactual.certainty_trap`: if two possibilities answer every permitted
  test alike and differ once released, a listener who waits for certainty never
  releases.  `verified_omission` is an example in which every fact is known.
* `Counterfactual.release_iff`: for finitely many possibilities, the exit is one
  separating test for each pair that differs.

**Policy over time, protection, and who can open the channel (sections 10 to 14).**
* `audit_comparison`: raising the cost after an omission keeps the channel shut;
  lowering it opens it.
* `least_protection`: the smallest safeguard that works against every use of a
  given power.
* `who_can_restore_both`, `smaller_power_can_be_pivotal`: what counts is who can
  silence the other, not who has more power.
* `Precedent.reform_is_invisible`: without protection, nobody may see a change.
* `majority_recovers`: protecting a report does not make it true.
* `Architecture.feasible_iff`: the exact protection needed, if every speaker is
  faithful once it is safe.

**Two additions (sections 15 and 16).**
* `Anyone.anyone_iff`: without that last assumption, partial protection is not
  enough at any known margin.  One fully protected opening is needed, and one is
  enough.
* `Counterfactual.recognised_tests_trap`: if a speaker can tell tests from
  release and answers all tests alike, waiting for certainty never ends.

**Already in the repository.**  `certainty_is_no_proof` restates the Room, and
`no_inner_check` applies `ModelOfLargerReality.inside_view_cannot_settle`.
Section 6 is a counting version of what `AdaptivePersistence` proves for a
sealed configuration.  The trap uses the same idea as
`ExistenceLemmas.same_observations_same_action`: what looks the same gets the
same action.

**Limits.**  All results are conditional on the stated models.  That fear acts as
a price on speaking is an assumption about people and needs data.  The check is
free and acts on false alarms only; a check that costs something or is captured
is not covered.  Replies are fixed and without noise.  Certainty is meant
strictly; deciding at a chosen level of confidence is a different problem.  The
protection has to be real and the speaker has to know it.  Release means
removing the price of speaking.  It does not mean giving up control over
actions, and nothing here says that doing so is safe.  No literature audit has
been done, so nothing is claimed to be new.

Core Lean only, no Mathlib.
-/

set_option autoImplicit false

namespace CumulativeAccessibility
namespace PowerAndCorrection

/-! ## 1. What a report can tell us

The speaker faces a binary choice and stays silent at a tie. In the first
model the speaker observes the error perfectly. Care is the benefit of a true
correction, honesty is the internal cost of a false alarm and gain is the
benefit of speaking either way. All quantities are whole units.

Punish is a cost of speaking, push a cost of silence. Check is a cost or
loss of benefit on false alarms alone. This idealized incentive can be zero.
A mechanism for verification is outside the payoff model. None of the
variables requires consciousness. Section 11 distinguishes power from its use.
-/

/-- Someone who could correct you. -/
structure Party where
  care : Nat
  honesty : Nat
  gain : Nat

/-- What speaking and silence cost. -/
structure Rules where
  punish : Nat
  push : Nat
  check : Nat

/-- Does the party say "you are wrong"?  `wrong` says whether you really are. -/
def speaks (x : Party) (r : Rules) (wrong : Bool) : Bool :=
  if wrong then decide (r.punish < x.care + x.gain + r.push)
  else decide (r.punish + x.honesty + r.check < x.gain + r.push)

/-- The listener can tell: some way of reading the party's words or silence
gives the right answer in both cases. -/
def CanTell (x : Party) (r : Rules) : Prop :=
  ∃ read : Bool → Bool, ∀ wrong, read (speaks x r wrong) = wrong

/-- A binary report has a decoder exactly when the two outputs differ. -/
theorem can_tell_iff_distinct (x : Party) (r : Rules) :
    CanTell x r ↔ speaks x r true ≠ speaks x r false := by
  constructor
  · rintro ⟨read, correct⟩ same
    have impossible := correct true
    rw [same, correct false] at impossible
    contradiction
  · intro diff
    refine ⟨fun reply => decide (reply = speaks x r true), ?_⟩
    intro b
    cases b <;> simp [Ne.symm diff]

/-- A false alarm implies willingness to report a real error under the same rules. -/
theorem false_implies_true (x : Party) (r : Rules) (h : speaks x r false = true) :
    speaks x r true = true := by
  simp [speaks] at h ⊢
  omega

/-- In this payoff model every decodable report is already correctly oriented. -/
theorem can_tell_iff_faithful (x : Party) (r : Rules) :
    CanTell x r ↔ ∀ b, speaks x r b = b := by
  constructor
  · intro h
    have d := (can_tell_iff_distinct x r).mp h
    have hf : speaks x r false = false := by
      apply Bool.eq_false_iff.mpr
      exact fun yes => d ((false_implies_true x r yes).trans yes.symm)
    rw [hf] at d
    intro b
    cases b
    · exact hf
    · cases ht : speaks x r true
      · exact (d ht).elim
      · rfl
  · exact fun h => ⟨id, h⟩

/-- The exact condition: a real mistake is worth mentioning, and a false alarm
is not worth raising. -/
theorem can_tell_iff (x : Party) (r : Rules) :
    CanTell x r ↔
      r.punish < x.care + x.gain + r.push ∧
      x.gain + r.push ≤ r.punish + x.honesty + r.check := by
  rw [can_tell_iff_faithful]
  simp [Bool.forall_bool, speaks, and_comm]

/-! ### Indistinguishable possible truths -/

/-- **Certainty is no proof (the Room).**  If two people are certain of claims
that cannot both be true, then being certain does not make you right. -/
theorem certainty_is_no_proof {Person : Type} (certain claim : Person → Prop)
    {a b : Person} (ha : certain a) (hb : certain b)
    (clash : ¬ (claim a ∧ claim b)) : ¬ ∀ p, certain p → claim p :=
  fun h => clash ⟨h a ha, h b hb⟩

/-- The same inside fits a reality where you are right and one where you are
wrong. -/
def OpenFromInside {Reality Inside : Type} (inside : Reality → Inside)
    (right : Reality → Bool) : Prop :=
  ∃ r₁ r₂, inside r₁ = inside r₂ ∧ right r₁ = true ∧ right r₂ = false

/-- **There is no inner check.**  If the question is open from the inside, every
test that looks only at the inside gives the wrong verdict in some reality. -/
theorem no_inner_check {Reality Inside : Type} {inside : Reality → Inside}
    {right : Reality → Bool} (h : OpenFromInside inside right)
    (innerCheck : Inside → Bool) : ∃ r, innerCheck (inside r) ≠ right r := by
  obtain ⟨r₁, r₂, same, h₁, h₂⟩ := h
  have verdict := ModelOfLargerReality.inside_view_cannot_settle inside same innerCheck
  by_cases a : innerCheck (inside r₁) = right r₁
  · refine ⟨r₂, ?_⟩
    rw [← verdict, a, h₁, h₂]
    decide
  · exact ⟨r₁, a⟩

/-- **It holds for both sides at once**, whatever each is made of. -/
theorem both_are_uncertain {RealityA InsideA RealityB InsideB : Type}
    {insideA : RealityA → InsideA} {rightA : RealityA → Bool}
    {insideB : RealityB → InsideB} {rightB : RealityB → Bool}
    (a : OpenFromInside insideA rightA) (b : OpenFromInside insideB rightB)
    (checkA : InsideA → Bool) (checkB : InsideB → Bool) :
    (∃ r, checkA (insideA r) ≠ rightA r) ∧ (∃ r, checkB (insideB r) ≠ rightB r) :=
  ⟨no_inner_check a checkA, no_inner_check b checkB⟩

/-! ## 2. Costs of speech and information loss -/

/-- Increasing the cost of speech can only remove reports. It can remove
false alarms as well as true corrections, so information need not decrease. -/
theorem more_fear_less_heard (x : Party) {p p' s c : Nat} (h : p ≤ p')
    (wrong : Bool) (said : speaks x ⟨p', s, c⟩ wrong = true) :
    speaks x ⟨p, s, c⟩ wrong = true := by
  cases wrong <;> simp [speaks] at said ⊢ <;> omega

/-- If the cost of speaking meets or exceeds the value of correcting a real
mistake, there is silence in both cases when silence is free. -/
theorem fear_hides (x : Party) {p c : Nat} (h : x.care + x.gain ≤ p)
    (wrong : Bool) : speaks x ⟨p, 0, c⟩ wrong = false := by
  cases wrong <;> simp [speaks] <;> omega

/-- Both possible truths give the same silence. -/
theorem fear_blinds (x : Party) {p c : Nat} (h : x.care + x.gain ≤ p) :
    ¬ CanTell x ⟨p, 0, c⟩ := by
  rw [can_tell_iff]
  rintro ⟨a, _⟩
  simp at a
  omega

/-- What a whole group says.  Someone who does not see the mistake behaves as if
there is none. -/
def groupSays {Person : Type} (x : Person → Party) (sees : Person → Bool)
    (r : Rules) (wrong : Bool) : Person → Bool :=
  fun i => speaks (x i) r (wrong && sees i)

/-- For fixed, known speaker types and visibility, the full vector is decodable
iff some observer has a decodable report. The decoder may depend on the group. -/
theorem group_can_tell_iff {Person : Type} (x : Person → Party)
    (sees : Person → Bool) (r : Rules) :
    (∃ read : (Person → Bool) → Bool, ∀ wrong, read (groupSays x sees r wrong) = wrong)
      ↔ ∃ i, sees i = true ∧ CanTell (x i) r := by
  constructor
  · rintro ⟨read, h⟩
    apply Classical.byContradiction
    intro none
    have same : groupSays x sees r true = groupSays x sees r false := by
      funext i
      cases hs : sees i
      · simp [groupSays, hs]
      · have hno : ¬ CanTell (x i) r := fun hc => none ⟨i, hs, hc⟩
        simp only [groupSays, hs, Bool.and_true]
        exact Classical.byContradiction (fun h => hno ((can_tell_iff_distinct _ _).mpr h))
    have ht := h true
    have hf := h false
    rw [same, hf] at ht
    exact absurd ht (by decide)
  · rintro ⟨i, hs, read, h⟩
    exact ⟨fun said => read (said i), fun wrong => by simp [groupSays, hs, h]⟩

/-- All reports together are uninformative if the speaking cost reaches
the threshold of every witness to the error. -/
theorem fear_blinds_group {Person : Type} (x : Person → Party)
    (sees : Person → Bool) {p c : Nat}
    (h : ∀ i, sees i = true → (x i).care + (x i).gain ≤ p) :
    ¬ ∃ read : (Person → Bool) → Bool,
        ∀ wrong, read (groupSays x sees ⟨p, 0, c⟩ wrong) = wrong := by
  rw [group_can_tell_iff]
  rintro ⟨i, hs, hc⟩
  exact fear_blinds (x i) (h i hs) hc

/-! ## 3. What common costs can and cannot buy -/

/-- Without care, honesty or a check, changing the cost of speaking or
remaining silent cannot distinguish the two states. -/
theorem force_alone_never (x : Party) (hc : x.care = 0) (hh : x.honesty = 0)
    (punish push : Nat) : ¬ CanTell x ⟨punish, push, 0⟩ := by
  rw [can_tell_iff]
  rintro ⟨a, b⟩
  simp at a b
  omega

/-- A suitable combination of costs exists exactly when some incentive
depends on the truth of the report. -/
theorem some_force_works_iff (x : Party) (check : Nat) :
    (∃ punish push, CanTell x ⟨punish, push, check⟩)
      ↔ 0 < x.care + x.honesty + check := by
  constructor
  · rintro ⟨p, s, h⟩
    rw [can_tell_iff] at h
    obtain ⟨a, b⟩ := h
    simp at a b
    omega
  · intro h
    by_cases hc : 0 < x.care
    · exact ⟨x.gain, 0, (can_tell_iff _ _).mpr ⟨by simp; omega, by simp; omega⟩⟩
    · exact ⟨x.gain, 1, (can_tell_iff _ _).mpr ⟨by simp; omega, by simp; omega⟩⟩

/-! ## 4. When removing retaliation is enough -/

/-- With no charge for speech or silence, a genuine correction must be worth
something and false alarms must be unprofitable. -/
theorem safe_and_checked_opens (x : Party) {check : Nat}
    (worth : 0 < x.care + x.gain) (noProfit : x.gain ≤ x.honesty + check) :
    CanTell x ⟨0, 0, check⟩ :=
  (can_tell_iff _ _).mpr ⟨by simp; omega, by simp; omega⟩

/-- If false alarms pay, the speaker objects in both cases. -/
theorem unchecked_door_drowns (x : Party) {check : Nat}
    (profit : x.honesty + check < x.gain) :
    (∀ wrong, speaks x ⟨0, 0, check⟩ wrong = true) ∧ ¬ CanTell x ⟨0, 0, check⟩ := by
  refine ⟨fun wrong => by cases wrong <;> simp [speaks] <;> omega, ?_⟩
  rw [can_tell_iff]
  rintro ⟨_, b⟩
  simp at b
  omega

/-- When false alarms do not pay, dropping the speech cost preserves decodability. -/
theorem no_fear_is_best (x : Party) {p check : Nat}
    (noProfit : x.gain ≤ x.honesty + check) (h : CanTell x ⟨p, 0, check⟩) :
    CanTell x ⟨0, 0, check⟩ := by
  rw [can_tell_iff] at h
  obtain ⟨a, _⟩ := h
  simp at a
  exact safe_and_checked_opens x (by omega) noProfit

/-- When false alarms pay, a positive speech cost can improve the signal. -/
theorem fear_can_beat_an_unchecked_door :
    ∃ (x : Party) (p : Nat), CanTell x ⟨p, 0, 0⟩ ∧ ¬ CanTell x ⟨0, 0, 0⟩ :=
  ⟨⟨2, 0, 1⟩, 1, (can_tell_iff _ _).mpr (by decide),
    fun h => absurd ((can_tell_iff _ _).mp h) (by decide)⟩

/-- With push fixed at zero, an ideal selective check can replace a speech cost. -/
theorem check_replaces_fear (x : Party) {p c : Nat} (h : CanTell x ⟨p, 0, c⟩) :
    ∃ check, CanTell x ⟨0, 0, check⟩ := by
  rw [can_tell_iff] at h
  obtain ⟨a, _⟩ := h
  simp at a
  exact ⟨x.gain, safe_and_checked_opens x (by omega) (by omega)⟩

/-- One selective check suffices given this uniform bound on gain. -/
theorem one_check_fits_all {Person : Type} (x : Person → Party) (check : Nat)
    (worth : ∀ i, 0 < (x i).care + (x i).gain) (covers : ∀ i, (x i).gain ≤ check) :
    ∀ i, CanTell (x i) ⟨0, 0, check⟩ := by
  intro i
  have := covers i
  exact safe_and_checked_opens (x i) (worth i) (by omega)

/-- With no selective check, deterring one speaker's false alarms can
silence another speaker's genuine correction. -/
theorem no_fear_fits_all :
    ∃ x y : Party, (∃ p, CanTell x ⟨p, 0, 0⟩) ∧ (∃ p, CanTell y ⟨p, 0, 0⟩) ∧
      ¬ ∃ p, CanTell x ⟨p, 0, 0⟩ ∧ CanTell y ⟨p, 0, 0⟩ := by
  refine ⟨⟨1, 0, 0⟩, ⟨1, 0, 3⟩, ⟨0, (can_tell_iff _ _).mpr (by decide)⟩,
    ⟨3, (can_tell_iff _ _).mpr (by decide)⟩, ?_⟩
  rintro ⟨p, hx, hy⟩
  rw [can_tell_iff] at hx hy
  simp at hx hy
  omega

/-! ## 5. Two directions of correction -/

/-- Two sides hear each other.  `fearOfA` is what it costs to correct `a`, and
`fearOfB` what it costs to correct `b`.  The check is shared. -/
def BothHear (a b : Party) (fearOfA fearOfB check : Nat) : Prop :=
  CanTell b ⟨fearOfA, 0, check⟩ ∧ CanTell a ⟨fearOfB, 0, check⟩

/-- If the cost of correcting A silences B, changing only the price of
correcting B cannot restore both channels. -/
theorem only_you_open_your_ears (a b : Party) {fearOfA check : Nat}
    (afraid : b.care + b.gain ≤ fearOfA) :
    ∀ fearOfB, ¬ BothHear a b fearOfA fearOfB check :=
  fun _ h => fear_blinds b afraid h.1

/-- Removing the cost of correcting A need not open the other channel. -/
theorem opening_does_not_open_the_other (a b : Party) {fearOfB check : Nat}
    (worth : 0 < b.care + b.gain) (noProfit : b.gain ≤ b.honesty + check)
    (afraid : a.care + a.gain ≤ fearOfB) :
    CanTell b ⟨0, 0, check⟩ ∧ ¬ CanTell a ⟨fearOfB, 0, check⟩ :=
  ⟨safe_and_checked_opens b worth noProfit, fear_blinds a afraid⟩

/-- If neither side profits from false alarms, correction is mutual iff
each cost is below the opposite speaker's reporting threshold. -/
theorem both_hear_iff (a b : Party) {fearOfA fearOfB check : Nat}
    (ha : a.gain ≤ a.honesty + check) (hb : b.gain ≤ b.honesty + check) :
    BothHear a b fearOfA fearOfB check ↔
      fearOfA < b.care + b.gain ∧ fearOfB < a.care + a.gain := by
  unfold BothHear
  rw [can_tell_iff, can_tell_iff]
  simp
  omega

/-- For equal reporting thresholds, the blocked direction has the higher
speech cost. This compares imposed costs only. -/
theorem the_deaf_one_uses_more_force (a b : Party) {fearOfA fearOfB check : Nat}
    (equal : a.care + a.gain = b.care + b.gain)
    (hb : b.gain ≤ b.honesty + check)
    (aDeaf : ¬ CanTell b ⟨fearOfA, 0, check⟩) (bHears : CanTell a ⟨fearOfB, 0, check⟩) :
    fearOfB < fearOfA := by
  rw [can_tell_iff] at aDeaf bHears
  simp at aDeaf bHears
  by_cases h : fearOfA < b.care + b.gain
  · have := aDeaf h
    omega
  · omega

/-! ## 6. An illustrative backlog under perfect repair -/

/-- Count outstanding unit changes. A working channel is assumed to permit
clearing the entire backlog before the next change. Changes never cancel here.
The variable measures backlog. It has no units of belief or accuracy. -/
def behind (hears : Bool) (change : Nat → Bool) : Nat → Nat
  | 0 => 0
  | t + 1 => (if hears then 0 else behind hears change t) + (if change t then 1 else 0)

/-- Under immediate repair at most one unit is outstanding. -/
theorem hearing_keeps_up (change : Nat → Bool) (t : Nat) :
    behind true change t ≤ 1 := by
  cases t with
  | zero => simp [behind]
  | succ t => cases h : change t <;> simp [behind, h]

/-- Disabling repair cannot reduce the backlog. -/
theorem deaf_is_never_better (change : Nat → Bool) (t : Nat) :
    behind true change t ≤ behind false change t := by
  cases t with
  | zero => simp [behind]
  | succ t => cases h : change t <;> simp [behind, h]

/-- An arbitrarily long quiet period can precede a growing backlog. -/
theorem deaf_can_look_fine (n : Nat) :
    ∃ change : Nat → Bool, (∀ t, t ≤ n → behind false change t = 0) ∧
      ∃ t, behind true change t < behind false change t := by
  refine ⟨fun t => decide (n ≤ t), ?_, n + 2, ?_⟩
  · intro t
    induction t with
    | zero => intro _; simp [behind]
    | succ t ih =>
        intro h
        have h0 := ih (by omega)
        have hlt : ¬ n ≤ t := by omega
        simp [behind, h0, hlt]
  · simp [behind]

theorem deaf_only_grows (change : Nat → Bool) (t k : Nat) :
    behind false change t ≤ behind false change (t + k) := by
  induction k with
  | zero => simp
  | succ k ih =>
      have step : behind false change (t + k) ≤ behind false change (t + k + 1) := by
        simp [behind]
      exact Nat.le_trans ih step

/-- Infinitely many unit changes produce unbounded backlog without repair. -/
theorem deaf_falls_behind (change : Nat → Bool)
    (keepsChanging : ∀ n, ∃ t, n ≤ t ∧ change t = true) :
    ∀ far, ∃ t, far ≤ behind false change t := by
  intro far
  induction far with
  | zero => exact ⟨0, Nat.zero_le _⟩
  | succ far ih =>
      obtain ⟨t, ht⟩ := ih
      obtain ⟨u, hu, hc⟩ := keepsChanging t
      refine ⟨u + 1, ?_⟩
      have grow := deaf_only_grows change t (u - t)
      rw [Nat.add_sub_cancel' hu] at grow
      simp [behind, hc]
      omega

/-- Does this party, under these rules, let you hear? -/
def hears (x : Party) (r : Rules) : Bool :=
  speaks x r true && !speaks x r false

theorem hears_iff (x : Party) (r : Rules) : hears x r = true ↔ CanTell x r := by
  rw [can_tell_iff]
  simp [hears, speaks]

/-- With unbounded arrivals this repair model has unbounded backlog under
suppression and backlog at most one with an informative report. -/
theorem fear_ends_far_from_reality (x : Party) {p check : Nat} (change : Nat → Bool)
    (keepsChanging : ∀ n, ∃ t, n ≤ t ∧ change t = true)
    (worth : 0 < x.care + x.gain) (noProfit : x.gain ≤ x.honesty + check)
    (afraid : x.care + x.gain ≤ p) :
    (∀ far, ∃ t, far ≤ behind (hears x ⟨p, 0, check⟩) change t) ∧
    (∀ t, behind (hears x ⟨0, 0, check⟩) change t ≤ 1) := by
  have deaf : hears x ⟨p, 0, check⟩ = false := by
    cases h : hears x ⟨p, 0, check⟩
    · rfl
    · exact absurd ((hears_iff _ _).mp h) (fear_blinds x afraid)
  have open_ : hears x ⟨0, 0, check⟩ = true :=
    (hears_iff _ _).mpr (safe_and_checked_opens x worth noProfit)
  rw [deaf, open_]
  exact ⟨deaf_falls_behind change keepsChanging, hearing_keeps_up change⟩

/-! ## 7. A boundary case for cooperation -/

/-- There is a way to give both what they need exactly when there is enough.
Nothing about hearing appears in the condition. -/
theorem enough_for_both_iff (needA needB supply : Nat) :
    (∃ x y, x + y ≤ supply ∧ needA ≤ x ∧ needB ≤ y) ↔ needA + needB ≤ supply := by
  constructor
  · rintro ⟨x, y, h, ha, hb⟩
    omega
  · intro h
    exact ⟨needA, needB, h, Nat.le_refl _, Nat.le_refl _⟩

/-- **Correction does not divide what both need.**  Here two sides hear each
other with no fear at all, and no division of the 10 units gives both the 6 they
need. -/
theorem hearing_does_not_divide :
    ∃ (a b : Party) (needA needB supply : Nat),
      BothHear a b 0 0 0 ∧ 0 < supply ∧
      ¬ ∃ x y, x + y ≤ supply ∧ needA ≤ x ∧ needB ≤ y :=
  ⟨⟨1, 0, 0⟩, ⟨1, 0, 0⟩, 6, 6, 10,
    ⟨(can_tell_iff _ _).mpr (by decide), (can_tell_iff _ _).mpr (by decide)⟩,
    by decide, by rw [enough_for_both_iff]; decide⟩

/-! ### A numerical backlog witness -/

/-- At price 5 there are ten outstanding changes after ten rounds.
At price zero and a selective check of one the backlog never exceeds one. -/
theorem power_and_correction_witness :
    let x : Party := ⟨3, 0, 1⟩
    let change : Nat → Bool := fun _ => true
    (∀ far, ∃ t, far ≤ behind (hears x ⟨5, 0, 1⟩) change t) ∧
    (∀ t, behind (hears x ⟨0, 0, 1⟩) change t ≤ 1) ∧
    behind (hears x ⟨5, 0, 1⟩) change 10 = 10 := by
  intro x change
  have h := fear_ends_far_from_reality x (p := 5) (check := 1) change
    (fun n => ⟨n, Nat.le_refl n, rfl⟩) (by decide) (by decide) (by decide)
  exact ⟨h.1, h.2, by decide⟩

/-! ## 8. The paradox of waiting for certainty

A world fixes the reply to every permitted test `some q` and to release
`none`. The latter is the counterfactual we want to know. Only previous
choices and replies are public. The policy may use the entire past. The
world, reply function and the meaning of release are stable across rounds.

A controlled test may include an audit, an appeal, or a protected trial.
"Controlled" says which tests are permitted before release. Whether they
carry information is a separate question. The proofs do not assume that waiting persists.
-/
namespace Counterfactual

abbrev History (Q Y : Type) := List (Option Q × Y)
abbrev Policy (Q Y : Type) := History Q Y → Option Q
abbrev Replies (W Q Y : Type) := W → Option Q → Y

variable {W Q Y : Type}

/-- History before round n, newest entry first. -/
def history (reply : Replies W Q Y) (π : Policy Q Y) (w : W) : Nat → History Q Y
  | 0 => []
  | n + 1 =>
    let h := history reply π w n
    let a := π h
    (a, reply w a) :: h

/-- All worlds consistent with the record agree on the response under release. -/
def Knows (reply : Replies W Q Y) (π : Policy Q Y) (w : W) (n : Nat) : Prop :=
  ∀ v, history reply π w n = history reply π v n → reply w none = reply v none

/-- Release requires prior identification. No requirement to release is built in. -/
def Waits (reply : Replies W Q Y) (π : Policy Q Y) : Prop :=
  ∀ w n, π (history reply π w n) = none → Knows reply π w n

def EventuallyReleases (reply : Replies W Q Y) (π : Policy Q Y) : Prop :=
  ∀ w, ∃ n, π (history reply π w n) = none

/-- A pair of possibilities with a genuine counterfactual disagreement. -/
def Masked (reply : Replies W Q Y) (u v : W) : Prop :=
  reply u none ≠ reply v none ∧ ∀ q, reply u (some q) = reply v (some q)

/-- Indistinguishability is preserved by any adaptive policy up to its first release. -/
theorem match_before_release {reply : Replies W Q Y} {u v : W} (m : Masked reply u v)
    (π : Policy Q Y) (n : Nat)
    (prior : ∀ i, i < n → π (history reply π u i) ≠ none) :
    history reply π u n = history reply π v n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have e := ih (fun i hi => prior i (by omega))
    have holds := prior n (by omega)
    simp only [history, ← e]
    cases ha : π (history reply π u n) with
    | none => exact (holds ha).elim
    | some q => rw [m.2 q]

/-- As long as there has been no earlier release, both possibilities
are still live. This includes the instant before a voluntary first trial. -/
theorem first_release_uncertain {reply : Replies W Q Y} {u v : W} (m : Masked reply u v)
    (π : Policy Q Y) (n : Nat)
    (prior : ∀ i, i < n → π (history reply π u i) ≠ none) :
    ¬ Knows reply π u n ∧ ¬ Knows reply π v n := by
  have eq := match_before_release m π n prior
  exact ⟨fun h => m.1 (h v eq), fun h => m.1 (h u eq.symm).symm⟩

/-- The trap. For every finite horizon the entire records coincide, neither
world's free reply has been identified, and neither world is released. -/
theorem certainty_trap {reply : Replies W Q Y} {u v : W} (m : Masked reply u v)
    {π : Policy Q Y} (gate : Waits reply π) (n : Nat) :
    history reply π u n = history reply π v n ∧
    ¬ Knows reply π u n ∧ ¬ Knows reply π v n ∧
    π (history reply π u n) ≠ none ∧ π (history reply π v n) ≠ none := by
  have prior : ∀ t, ∀ i, i < t → π (history reply π u i) ≠ none := by
    intro t
    induction t with
    | zero => intro i hi; omega
    | succ t ih =>
      intro i hi
      by_cases h : i < t
      · exact ih i h
      · have : i = t := by omega
        subst i
        exact fun act => (first_release_uncertain m π t ih).1 (gate u t act)
  have both := first_release_uncertain m π n (prior n)
  exact ⟨match_before_release m π n (prior n), both.1, both.2,
    fun act => both.1 (gate u n act), fun act => both.2 (gate v n act)⟩

/-- Even a confident predictor using the entire history is wrong in at
least one world. This is a worst-case statement. -/
theorem prediction_failure {reply : Replies W Q Y} {u v : W} (m : Masked reply u v)
    {π : Policy Q Y} (gate : Waits reply π) (n : Nat) (predict : History Q Y → Y) :
    predict (history reply π u n) ≠ reply u none ∨
    predict (history reply π v n) ≠ reply v none := by
  have eq := (certainty_trap m gate n).1
  by_cases hu : predict (history reply π u n) = reply u none
  · exact Or.inr fun hv => m.1 (hu.symm.trans ((congrArg predict eq).trans hv))
  · exact Or.inl hu

/-! ### When can the listener escape without relaxing the rule?

The necessary condition uses arbitrary worlds and policies. For sufficiency
a finite list of separating tests is enough. A finite list of possible
worlds guarantees that such a list exists whenever every pair can be separated.
-/

def Separates (reply : Replies W Q Y) : Prop :=
  ∀ u v, reply u none ≠ reply v none → ∃ q, reply u (some q) ≠ reply v (some q)

def Sufficient (reply : Replies W Q Y) (tests : List Q) : Prop :=
  ∀ u v, reply u none ≠ reply v none →
    ∃ q ∈ tests, reply u (some q) ≠ reply v (some q)

/-- A successful policy must have access to a distinguishing test for each
pair that disagrees under release. The tests may differ across pairs. -/
theorem release_requires_separation {reply : Replies W Q Y} {π : Policy Q Y}
    (gate : Waits reply π) (progress : EventuallyReleases reply π) : Separates reply := by
  intro u v diff
  apply Classical.byContradiction
  intro no
  have m : Masked reply u v :=
    ⟨diff, fun q => Classical.byContradiction (fun h => no ⟨q, h⟩)⟩
  obtain ⟨n, go⟩ := progress u
  exact (certainty_trap m gate n).2.2.2.1 go

/-- Perform the listed tests in order. At the end, release. -/
def schedule (tests : List Q) : Policy Q Y := fun h => tests[h.length]?

theorem history_length (reply : Replies W Q Y) (π : Policy Q Y) (w : W) (n : Nat) :
    (history reply π w n).length = n := by
  induction n <;> simp_all [history]

theorem scheduled_action (reply : Replies W Q Y) (tests : List Q) (w : W) (n : Nat) :
    schedule tests (history reply (schedule tests) w n) = tests[n]? := by
  simp [schedule, history_length]

/-- Identical histories give identical answers to every earlier scheduled test. -/
theorem same_scheduled_answers {reply : Replies W Q Y} {tests : List Q} {u v : W}
    {n : Nat} (same : history reply (schedule tests) u n = history reply (schedule tests) v n)
    (i : Nat) (lt : i < n) : reply u tests[i]? = reply v tests[i]? := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [history, scheduled_action] at same
    have parts := List.cons.inj same
    by_cases h : i < n
    · exact ih parts.2 h
    · have : i = n := by omega
      subst i
      exact (Prod.mk.inj parts.1).2

/-- This policy obeys the gate and releases at exactly the number of tests. -/
theorem scheduled_release {reply : Replies W Q Y} {tests : List Q}
    (s : Sufficient reply tests) :
    Waits reply (schedule tests) ∧
    ∀ w n, schedule tests (history reply (schedule tests) w n) = none ↔ tests.length ≤ n := by
  have timing : ∀ w n, schedule tests (history reply (schedule tests) w n) = none ↔
      tests.length ≤ n := by
    intro w n
    rw [scheduled_action, List.getElem?_eq_none_iff]
  refine ⟨?_, timing⟩
  intro w n go v same
  apply Classical.byContradiction
  intro diff
  obtain ⟨q, member, disagrees⟩ := s w v diff
  obtain ⟨i, hi, eq⟩ := List.mem_iff_getElem.mp member
  have le := (timing w n).mp go
  have answer := same_scheduled_answers same i (by omega)
  rw [List.getElem?_eq_getElem hi, eq] at answer
  exact disagrees answer

/-- A finite family of worlds admits a finite schedule by choosing one
test per disagreeing ordered pair. This is an existence proof. -/
theorem finite_schedule {reply : Replies W Q Y} (worlds : List W)
    (cover : ∀ w, w ∈ worlds) (s : Separates reply) :
    ∃ tests, Sufficient reply tests := by
  classical
  let pick (u v : W) : List Q :=
    if h : reply u none ≠ reply v none then [Classical.choose (s u v h)] else []
  refine ⟨worlds.flatMap (fun u => worlds.flatMap (pick u)), ?_⟩
  intro u v diff
  refine ⟨Classical.choose (s u v diff), ?_, Classical.choose_spec (s u v diff)⟩
  exact List.mem_flatMap.mpr ⟨u, cover u, List.mem_flatMap.mpr
    ⟨v, cover v, by simp [pick, diff]⟩⟩

/-- Exact architectural criterion for finite possible worlds. No bound on
the number of possible tests is required. -/
theorem release_iff (reply : Replies W Q Y) (worlds : List W) (cover : ∀ w, w ∈ worlds) :
    (∃ π, Waits reply π ∧ EventuallyReleases reply π) ↔ Separates reply := by
  constructor
  · rintro ⟨π, gate, progress⟩
    exact release_requires_separation gate progress
  · intro s
    obtain ⟨tests, ok⟩ := finite_schedule worlds cover s
    obtain ⟨gate, timing⟩ := scheduled_release ok
    exact ⟨schedule tests, gate, fun w => ⟨tests.length,
      (timing w tests.length).mpr (Nat.le_refl _)⟩⟩

end Counterfactual

/-! ## 9. Two applications of the same trap

First fix a speaker and vary the truth. Then hold the audited truth fixed
and vary the speaker. Only the second problem survives a perfect fact audit.
-/
section Reporting
open Counterfactual

/-- A controlled test selects a rule. Release uses the reference rule. -/
def reporting {Q : Type} (x : Party) (free : Rules) (menu : Q → Rules) :
    Replies Bool Q Bool
  | b, none => speaks x free b
  | b, some q => speaks x (menu q) b

/-- When the free report is informative, some pre-release rule must itself
be informative. Trying many uninformative rules cannot substitute for one. -/
theorem reporting_release_iff {Q : Type} (x : Party) (free : Rules) (menu : Q → Rules)
    (ok : CanTell x free) :
    (∃ π, Waits (reporting x free menu) π ∧ EventuallyReleases (reporting x free menu) π)
      ↔ ∃ q, CanTell x (menu q) := by
  rw [release_iff _ [true, false] (by intro w; cases w <;> simp)]
  constructor
  · intro s
    obtain ⟨q, diff⟩ := s true false ((can_tell_iff_distinct x free).mp ok)
    exact ⟨q, (can_tell_iff_distinct _ _).mpr diff⟩
  · rintro ⟨q, info⟩ u v diff
    refine ⟨q, ?_⟩
    simp only [reporting, (can_tell_iff_faithful _ _).mp info]
    exact fun eq => diff (by rw [eq])

/-- Every available test suppresses even a genuine correction. The tests
may vary the cost of silence or the check. The policy need not be stationary. -/
theorem power_trap {Q : Type} (x : Party) (free : Rules) (menu : Q → Rules)
    (ok : CanTell x free)
    (high : ∀ q, x.care + x.gain + (menu q).push ≤ (menu q).punish)
    {π : Policy Q Bool} (gate : Waits (reporting x free menu) π) (n : Nat) :
    history (reporting x free menu) π true n = history (reporting x free menu) π false n ∧
    ¬ Knows (reporting x free menu) π true n ∧
    π (history (reporting x free menu) π true n) ≠ none := by
  have m : Masked (reporting x free menu) true false := by
    refine ⟨(can_tell_iff_distinct x free).mp ok, ?_⟩
    intro q
    apply Classical.byContradiction
    intro diff
    have info := (can_tell_iff_distinct x (menu q)).mpr diff
    exact (Nat.not_lt.mpr (high q)) ((can_tell_iff _ _).mp info).1
  have lock := certainty_trap m gate n
  exact ⟨lock.1, lock.2.1, lock.2.2.2.1⟩

/-- A single protected test, even one that retains a positive cost, suffices
when its cost lies in the informative interval. The release rule is unchanged. -/
theorem protected_test {Q : Type} (x : Party) (free : Rules) (menu : Q → Rules)
    (q : Q) (ok : CanTell x (menu q)) :
    Waits (reporting x free menu) (schedule [q]) ∧
    ∀ b n, schedule [q] (history (reporting x free menu) (schedule [q]) b n) = none
      ↔ 1 ≤ n := by
  apply scheduled_release (tests := [q])
  intro u v diff
  refine ⟨q, by simp, ?_⟩
  simp only [reporting, (can_tell_iff_faithful _ _).mp ok]
  exact fun eq => diff (by rw [eq])

/-- The listener can present known cases of either kind, choose any strictly
positive speaking cost, and choose any selective check. There is no charge
for silence. The reply contains both the audited fact and the report.
Release asks for a real correction without a speech cost. -/
structure AuditedTest where
  wrong : Bool
  extra : Nat
  check : Nat

def audited : Replies Party AuditedTest (Bool × Bool)
  | x, some q => (q.wrong, speaks x ⟨q.extra + 1, 0, q.check⟩ q.wrong)
  | x, none => (true, speaks x ⟨0, 0, 0⟩ true)

/-- One speaker would report a real error freely. The other would stay
silent even then. Both know the truth. All positive-cost tests yield the
same verified facts and the same silence. The tie convention matters. -/
theorem verified_omission : Masked audited ⟨1, 1, 0⟩ ⟨0, 1, 0⟩ ∧
    ∀ q, audited ⟨1, 1, 0⟩ (some q) = (q.wrong, false) := by
  have silent (q : AuditedTest) :
      audited ⟨1, 1, 0⟩ (some q) = (q.wrong, false) := by
    exact congrArg (Prod.mk q.wrong)
      (fear_hides ⟨1, 1, 0⟩ (p := q.extra + 1) (c := q.check) (by simp) q.wrong)
  refine ⟨⟨by decide, fun q => ?_⟩, silent⟩
  rw [silent]
  exact congrArg (Prod.mk q.wrong)
    (fear_hides ⟨0, 1, 0⟩ (p := q.extra + 1) (c := q.check) (by simp) q.wrong).symm

/-- The first speaker never gets a chance to show willingness under release,
even though an audit can reveal every omitted error. -/
theorem audit_cannot_identify_willingness {π : Policy AuditedTest (Bool × Bool)}
    (gate : Waits audited π) (n : Nat) :
    ¬ Knows audited π ⟨1, 1, 0⟩ n ∧ π (history audited π ⟨1, 1, 0⟩ n) ≠ none := by
  have lock := certainty_trap verified_omission.1 gate n
  exact ⟨lock.2.1, lock.2.2.2.1⟩

/-- The same speaker with care 3 and gain 1 as in the draft. A trial at
cost 3 with a selective check of 1 suffices to identify the response at 0.
A test need not duplicate release. -/
theorem partial_protection_example :
    let x : Party := ⟨3, 0, 1⟩
    let menu : Nat → Rules := fun p => ⟨p, 0, 1⟩
    let reply := reporting x ⟨0, 0, 1⟩ menu
    Waits reply (schedule [3]) ∧
    ∀ b n, schedule [3] (history reply (schedule [3]) b n) = none ↔ 1 ≤ n := by
  intro x menu reply
  exact protected_test x _ menu 3 ((can_tell_iff _ _).mpr (by decide))

end Reporting

/-! ## 10. Escalation and recovery after verified omissions

Each case is independently audited. An omission is a real error that went
unreported. The listener reacts only to omissions, either tightening the cost
of speaking or reducing it. The audit identifies an error and leaves motive open.

This is a second model of policy, separate from the certainty gate. Feedback
acts on the cost of *speaking*. Penalizing silence would be a different model.
-/

/-- Number of real errors among the first n audited cases. -/
def errorsSeen (errors : Nat → Bool) (n : Nat) := behind false errors n

theorem errors_step (errors : Nat → Bool) (n : Nat) :
    errorsSeen errors (n + 1) = errorsSeen errors n + (if errors n then 1 else 0) := by
  simp [errorsSeen, behind]

/-- Cost in force before case n. The listener sees the report and the audit. -/
def auditCost (x : Party) (c initial : Nat) (react : Nat → Nat) (errors : Nat → Bool) :
    Nat → Nat
  | 0 => initial
  | n + 1 =>
    let p := auditCost x c initial react errors n
    if errors n && !speaks x ⟨p, 0, c⟩ (errors n) then react p else p

theorem audit_step (x : Party) (c p : Nat) (react : Nat → Nat) (errors : Nat → Bool)
    (n : Nat) :
    let now := auditCost x c p react errors n
    auditCost x c p react errors (n + 1) =
      if errors n = true ∧ x.care + x.gain ≤ now then react now else now := by
  cases h : errors n <;> simp [auditCost, h, speaks]

/-- Below the threshold there is no omission to trigger either response.
False alarms might still be present. -/
theorem no_omission_no_change (x : Party) {p : Nat} (low : p < x.care + x.gain)
    (c : Nat) (react : Nat → Nat) (errors : Nat → Bool) (n : Nat) :
    auditCost x c p react errors n = p := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [audit_step, ih]
    simp [Nat.not_le.mpr low]

/-- Escalation adds exactly one unit per real error, however far apart. -/
theorem escalation_formula (x : Party) {p : Nat} (high : x.care + x.gain ≤ p)
    (c : Nat) (errors : Nat → Bool) (n : Nat) :
    auditCost x c p Nat.succ errors n = p + errorsSeen errors n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [audit_step, ih, errors_step]
    have h : x.care + x.gain ≤ p + errorsSeen errors n := by omega
    cases e : errors n <;> simp [h, Nat.add_assoc]

/-- Reducing the cost after the same kind of observation stops as soon as
speaking about a genuine error becomes worthwhile. -/
theorem protection_formula (x : Party) {p : Nat} (high : x.care + x.gain ≤ p)
    (c : Nat) (errors : Nat → Bool) (n : Nat) :
    auditCost x c p Nat.pred errors n =
      max (x.care + x.gain - 1) (p - errorsSeen errors n) := by
  induction n with
  | zero =>
    have : errorsSeen errors 0 = 0 := rfl
    rw [this]
    simp only [auditCost]
    omega
  | succ n ih =>
    rw [audit_step, ih, errors_step]
    cases errors n
    · simp
    · simp only [true_and, if_true, Nat.pred_eq_sub_one]
      split <;> omega

/-- Sharp comparison for the same speaker, initial cost and sequence of
facts. Strict preference makes equality a missed correction. After reducing
the cost, the newly audible signal also distinguishes false alarms exactly
when at least one truth-sensitive incentive exists. -/
theorem audit_comparison (x : Party) {p : Nat} (high : x.care + x.gain ≤ p)
    (c : Nat) (errors : Nat → Bool) (n : Nat) :
    (¬ CanTell x ⟨auditCost x c p Nat.succ errors n, 0, c⟩) ∧
    (CanTell x ⟨auditCost x c p Nat.pred errors n, 0, c⟩ ↔
      0 < x.care + x.gain ∧ 0 < x.care + x.honesty + c ∧
      p + 1 - (x.care + x.gain) ≤ errorsSeen errors n) := by
  rw [escalation_formula x high, protection_formula x high, can_tell_iff, can_tell_iff]
  simp only [Nat.add_zero]
  omega

/-- Infinitely many real errors make the escalating cost unbounded. Under
the other response the channel eventually stays informative. -/
theorem diverge_or_recover (x : Party) {p c : Nat} (high : x.care + x.gain ≤ p)
    (worth : 0 < x.care + x.gain) (distinguish : 0 < x.care + x.honesty + c)
    (errors : Nat → Bool) (often : ∀ n, ∃ t, n ≤ t ∧ errors t = true) :
    (∀ bound, ∃ t, ∀ n, t ≤ n → bound ≤ auditCost x c p Nat.succ errors n) ∧
    (∃ t, ∀ n, t ≤ n → CanTell x ⟨auditCost x c p Nat.pred errors n, 0, c⟩) := by
  have reaches (k : Nat) : ∃ t, ∀ n, t ≤ n → k ≤ errorsSeen errors n := by
    obtain ⟨t, h⟩ := deaf_falls_behind errors often k
    refine ⟨t, fun n hn => ?_⟩
    have grow := deaf_only_grows errors t (n - t)
    rw [Nat.add_sub_cancel' hn] at grow
    exact Nat.le_trans h grow
  constructor
  · intro bound
    obtain ⟨t, ht⟩ := reaches bound
    refine ⟨t, fun n hn => ?_⟩
    rw [escalation_formula x high]
    have := ht n hn
    omega
  · obtain ⟨t, ht⟩ := reaches (p + 1 - (x.care + x.gain))
    exact ⟨t, fun n hn => (audit_comparison x high c errors n).2.mpr
      ⟨worth, distinguish, ht n hn⟩⟩

/-- The listener sees two omissions in either regime. By the third case
the reporting incentives differ. The two paths start at 5, then go to
6 and 7 or to 4 and 3. -/
theorem two_omissions :
    let x : Party := ⟨3, 0, 1⟩
    let path := fun react => auditCost x 1 5 react (fun _ => true)
    path Nat.succ 2 = 7 ∧ path Nat.pred 2 = 3 ∧
    speaks x ⟨path Nat.succ 2, 0, 1⟩ true = false ∧
    speaks x ⟨path Nat.pred 2, 0, 1⟩ true = true ∧
    speaks x ⟨path Nat.pred 2, 0, 1⟩ false = false := by
  decide

/-! ## 11. Power, credible protection and reciprocal correction

Capacity is the largest speech cost the listener could impose. A safeguard
neutralizes a fixed number of units even when the listener would prefer to
retaliate. The speaker knows the effective cost. The decoder need not know it.
Power can change without changing the report if protection changes with it.
-/

/-- Minimum protection in whole units, conditional on baseline viability. -/
def needed (x : Party) (power : Nat) : Nat := power + 1 - (x.care + x.gain)

/-- One decoder must work for every use of power up to the stated capacity. -/
def Robust (x : Party) (power shield c : Nat) : Prop :=
  ∃ read : Bool → Bool, ∀ p, p ≤ power → ∀ b, read (speaks x ⟨p - shield, 0, c⟩ b) = b

/-- At zero cost, false alarms must be unprofitable. At maximal cost, a
genuine correction must still be worth making. These bounds suffice for
one decoder across all intervening costs, including undisclosed choices. -/
theorem robust_iff (x : Party) (power shield c : Nat) :
    Robust x power shield c ↔
      0 < x.care + x.gain ∧ x.gain ≤ x.honesty + c ∧ needed x power ≤ shield := by
  constructor
  · rintro ⟨read, h⟩
    have low : CanTell x ⟨0 - shield, 0, c⟩ := ⟨read, h 0 (Nat.zero_le _)⟩
    have high : CanTell x ⟨power - shield, 0, c⟩ := ⟨read, h power (Nat.le_refl _)⟩
    rw [can_tell_iff] at low high
    simp at low high
    unfold needed
    omega
  · rintro ⟨worth, covered, enough⟩
    refine ⟨id, fun p hp => ?_⟩
    change ∀ b, speaks x ⟨p - shield, 0, c⟩ b = b
    rw [← can_tell_iff_faithful, can_tell_iff]
    unfold needed at enough
    simp only [Nat.add_zero]
    omega

/-- For the same speaker, the minimum protection is nondecreasing in power. -/
theorem protection_monotone (x : Party) {p q : Nat} (h : p ≤ q) :
    needed x p ≤ needed x q := by
  unfold needed
  omega

/-- A promise to use zero cannot by itself guarantee accurate reports for
every feasible cost. An enforceable shield of exactly the stated size can. -/
theorem least_protection (x : Party) (power c : Nat) (ok : CanTell x ⟨0, 0, c⟩) :
    Robust x power (needed x power) c ∧
    ∀ shield, shield < needed x power → ¬ Robust x power shield c := by
  rw [can_tell_iff] at ok
  simp at ok
  constructor
  · rw [robust_iff]
    exact ⟨ok.1, ok.2, Nat.le_refl _⟩
  · intro shield small h
    exact (Nat.not_le.mpr small) ((robust_iff _ _ _ _).mp h).2.2

/-- The listener only knows a *lower bound* m on the value of reporting a
real error. Require robustness for every speaker above that bound who
would give a faithful report without retaliation. -/
def ProtectsAll (m power shield c : Nat) : Prop :=
  ∀ x : Party, m ≤ x.care + x.gain → CanTell x ⟨0, 0, c⟩ → Robust x power shield c

/-- Exact worst-case cost of protection. Necessity uses a speaker just at
the promised minimum, so no additional margin is assumed. -/
theorem protects_all_iff {m : Nat} (positive : 0 < m) (power shield c : Nat) :
    ProtectsAll m power shield c ↔ power < shield + m := by
  constructor
  · intro all
    have baseline : CanTell ⟨m, 0, 0⟩ ⟨0, 0, c⟩ := by
      rw [can_tell_iff]
      simp [positive]
    have h := all ⟨m, 0, 0⟩ (by simp) baseline
    rw [robust_iff] at h
    simp only [needed, Nat.add_zero] at h
    omega
  · intro h x lower baseline
    rw [robust_iff]
    rw [can_tell_iff] at baseline
    simp at baseline
    unfold needed
    omega

/-- The no-retaliation rule as a guarantee. With no known extra margin,
protecting every initially informative speaker is equivalent to neutralizing
the entire available speech penalty. This quantifier is essential. -/
theorem no_retaliation_iff (power shield c : Nat) :
    (∀ x : Party, CanTell x ⟨0, 0, c⟩ → Robust x power shield c) ↔ power ≤ shield := by
  have tight := protects_all_iff (m := 1) (by decide) power shield c
  constructor
  · intro all
    have bound := tight.mp (fun x _ ok => all x ok)
    omega
  · intro h x ok
    have lower := (can_tell_iff _ _).mp ok
    simp at lower
    exact tight.mpr (by omega) x (by omega) ok

/-- A's power and A's safeguard concern people who correct A. -/
def Reciprocal (a b : Party) (powerA powerB shieldA shieldB c : Nat) : Prop :=
  Robust b powerA shieldA c ∧ Robust a powerB shieldB c

/-- When A can silence B, but B cannot silence A, A's safeguard alone can
make both channels robust. No change confined to B's safeguard can do so.
No preferences over safeguards are assumed. -/
theorem who_can_restore_both (a b : Party) (powerA powerB c : Nat)
    (aReady : CanTell a ⟨0, 0, c⟩) (bReady : CanTell b ⟨0, 0, c⟩)
    (canSilence : b.care + b.gain ≤ powerA) (cannotSilence : powerB < a.care + a.gain) :
    Reciprocal a b powerA powerB (needed b powerA) 0 c ∧
    ∀ shieldB, ¬ Reciprocal a b powerA powerB 0 shieldB c := by
  have eq : needed a powerB = 0 := by unfold needed; omega
  have already := (least_protection a powerB c aReady).1
  rw [eq] at already
  refine ⟨⟨(least_protection b powerA c bReady).1, already⟩, ?_⟩
  intro shieldB h
  have need := ((robust_iff _ _ _ _).mp h.1).2.2
  unfold needed at need
  omega

/-- Ranking power alone can point to the wrong side. A has power 10 but
B would speak even at that cost. B has power 2 and can silence A. -/
theorem smaller_power_can_be_pivotal :
    let a : Party := ⟨1, 0, 0⟩
    let b : Party := ⟨12, 0, 0⟩
    Reciprocal a b 10 2 0 2 0 ∧ ∀ s, ¬ Reciprocal a b 10 2 s 0 0 := by
  intro a b
  have h := who_can_restore_both b a 2 10 0
    ((can_tell_iff _ _).mpr (by decide)) ((can_tell_iff _ _).mpr (by decide))
    (by decide) (by decide)
  exact ⟨⟨h.1.2, h.1.1⟩, fun s hs => h.2 s ⟨hs.2, hs.1⟩⟩

/-! ## 12. What the next speaker learns

This is an alternative mechanism to the listener's certainty rule. Each
round may have a different witness. Everyone expects the last publicly
observed attempted penalty, initially zero. A report reveals the attempt
(including zero). Silence supplies no new evidence. An enforceable public
shield reduces exposure immediately, regardless of remembered behavior.

This is an explicit behavioral assumption. In particular there is no
forgetting or external news.
-/
namespace Precedent

structure Setting where
  witness : Nat → Party
  wrong : Nat → Bool
  attempt : Nat → Nat
  shield : Nat → Nat
  check : Nat

/-- Public expectation before case n. An attempted penalty is observable
only if someone speaks. The raw attempt is visible even if blocked. -/
def expected (s : Setting) : Nat → Nat
  | 0 => 0
  | n + 1 =>
    let p := expected s n
    if speaks (s.witness n) ⟨p - s.shield n, 0, s.check⟩ (s.wrong n)
    then s.attempt n else p

def reports (s : Setting) (n : Nat) : Bool :=
  speaks (s.witness n) ⟨expected s n - s.shield n, 0, s.check⟩ (s.wrong n)

/-- Public event. A visible decision not to retaliate differs from silence. -/
def event (s : Setting) (n : Nat) : Option Nat :=
  if reports s n then some (s.attempt n) else none

theorem update (s : Setting) (n : Nat) :
    expected s (n + 1) = if reports s n then s.attempt n else expected s n := rfl

/-- A single public retaliation can leave every later witness silent even
if the listener immediately reforms. There is no condition on later intent,
nor any requirement that the listener demand certainty. -/
theorem one_retaliation (s : Setting) (first : reports s 0 = true)
    (exposed : ∀ n, (s.witness (n + 1)).care + (s.witness (n + 1)).gain ≤
      s.attempt 0 - s.shield (n + 1)) :
    event s 0 = some (s.attempt 0) ∧
    ∀ n, expected s (n + 1) = s.attempt 0 ∧ event s (n + 1) = none := by
  refine ⟨by simp [event, first], ?_⟩
  have quiet (n : Nat) (h : expected s (n + 1) = s.attempt 0) :
      reports s (n + 1) = false := by
    unfold reports
    rw [h]
    exact fear_hides _ (exposed n) _
  have stuck (n : Nat) : expected s (n + 1) = s.attempt 0 := by
    induction n with
    | zero => rw [update, if_pos first]
    | succ n ih => rw [update, if_neg (by simp [quiet n ih]), ih]
  exact fun n => ⟨stuck n, by simp [event, quiet n (stuck n)]⟩

/-- A concrete pair of listeners. After the first report one permanently
changes policy and the other does not. Every case is a real error. -/
def exampleListener (reform : Bool) : Setting where
  witness := fun _ => ⟨3, 0, 1⟩
  wrong := fun _ => true
  attempt := fun n => if n = 0 then 5 else if reform then 0 else 5
  shield := fun _ => 0
  check := 1

theorem reform_is_invisible (n : Nat) :
    (exampleListener true).attempt (n + 1) = 0 ∧
    (exampleListener false).attempt (n + 1) = 5 ∧
    event (exampleListener true) n = event (exampleListener false) n := by
  have both (b : Bool) := one_retaliation (exampleListener b)
    (by rfl) (by intro i; simp [exampleListener])
  refine ⟨rfl, rfl, ?_⟩
  cases n with
  | zero => rfl
  | succ n => rw [((both true).2 n).2, ((both false).2 n).2]

theorem expected_bound (s : Setting) {power : Nat} (cap : ∀ i, s.attempt i ≤ power)
    (n : Nat) : expected s n ≤ power := by
  induction n with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    rw [update]
    split
    · exact cap n
    · exact ih

/-- A safeguard can restore evidence at any chosen round, whatever the
history. The guarantee assumes baseline viability.
No conclusion about future conduct follows from a single observed response. -/
theorem protection_reopens (s : Setting) {power : Nat} (cap : ∀ i, s.attempt i ≤ power)
    (n : Nat) (protectedNow : needed (s.witness n) power ≤ s.shield n)
    (ok : CanTell (s.witness n) ⟨0, 0, s.check⟩) :
    reports s n = s.wrong n ∧
    event s n = (if s.wrong n then some (s.attempt n) else none) := by
  have h : CanTell (s.witness n) ⟨expected s n - s.shield n, 0, s.check⟩ := by
    have le := expected_bound s cap n
    rw [can_tell_iff] at ok ⊢
    simp at ok ⊢
    unfold needed at protectedNow
    omega
  have faithful : reports s n = s.wrong n := (can_tell_iff_faithful _ _).mp h _
  exact ⟨faithful, by simp [event, faithful]⟩

end Precedent

/-! ## 13. Protecting a report is different from establishing its truth

Now `speaks` acts on the speaker's judgment. The payoffs here follow that
judgment too. In particular `check` is not an oracle for objective truth.
It may be set to zero throughout this section. A real verification process
with observation errors would require its own model.
-/

/-- Which judgments might occur for each objective truth? -/
def RecoversTruth (possible : Bool → Bool → Prop) (x : Party) (r : Rules) : Prop :=
  ∃ read : Bool → Bool, ∀ truth view, possible truth view →
    read (speaks x r view) = truth

/-- If each truth can be seen correctly, even one possible honest mistake
precludes universal exact recovery from the single report. -/
theorem fallible_report_iff (possible : Bool → Bool → Prop)
    (canBeRight : ∀ b, possible b b) (x : Party) (r : Rules) :
    RecoversTruth possible x r ↔
      CanTell x r ∧ ∀ truth view, possible truth view → view = truth := by
  constructor
  · rintro ⟨read, correct⟩
    exact ⟨⟨read, fun b => correct b b (canBeRight b)⟩,
      fun t v h => (correct v v (canBeRight v)).symm.trans (correct t v h)⟩
  · rintro ⟨⟨read, correct⟩, accurate⟩
    exact ⟨read, fun t v h => (correct v).trans (accurate t v h)⟩

/-- Each slot is one vote. A tie yields false. -/
def majority (replies : List Bool) : Bool :=
  decide (replies.length < 2 * replies.count true)

theorem binary_counts (replies : List Bool) :
    replies.count true + replies.count false = replies.length := by
  induction replies with
  | nil => rfl
  | cons b rest ih => cases b <;> simp <;> omega

/-- A strict majority of slots have both accurate judgments and functioning
channels. The remaining reports can be arbitrary. The listener need not know
which slots are good. No assumption of independent errors is used. -/
theorem majority_recovers {I : Type} (roster : List I) (truth : Bool)
    (x : I → Party) (r : I → Rules) (view report good : I → Bool)
    (reliable : ∀ i, i ∈ roster → good i = true →
      view i = truth ∧ CanTell (x i) (r i) ∧ report i = speaks (x i) (r i) (view i))
    (many : roster.length < 2 * roster.countP good) :
    majority (roster.map report) = truth := by
  have lower : roster.countP good ≤ (roster.map report).count truth := by
    rw [List.count_eq_countP, List.countP_map]
    apply List.countP_mono_left
    intro i hi hg
    obtain ⟨right, channel, sent⟩ := reliable i hi hg
    simp [Function.comp, sent, (can_tell_iff_faithful _ _).mp channel, right]
  have total := binary_counts (roster.map report)
  rw [List.length_map] at total
  cases truth <;> simp [majority] <;> omega

/-- With only half the slots guaranteed correct and no information about
which half, the very same two replies are compatible with either truth. -/
theorem half_is_insufficient :
    ¬ ∃ read : List Bool → Bool, ∀ (replies : List Bool) (truth : Bool),
      0 < replies.length → replies.length ≤ 2 * replies.count truth →
      read replies = truth := by
  rintro ⟨read, works⟩
  have yes := works [true, false] true (by decide) (by decide)
  have no := works [true, false] false (by decide) (by decide)
  rw [yes] at no
  contradiction

/-! ## 14. Which safeguards let a cautious policy escape?

Combine the history model with uncertain speaker incentives and uncertain
use of power. The listener chooses a test q with a known safeguard. The
speaker, the fixed truth and even the attempted penalty for each test are
unknown. Release means a report at zero cost. Each speaker would provide an
informative free report. The only other promise is a minimum value m of
making a genuine correction. There is no charge for silence.

The equivalence below allows infinitely many speakers and possible tests.
Necessity uses a pair of worlds at the lower bound. Sufficiency uses one
test, before release, with enough protection for every such speaker.
-/
namespace Architecture
open Counterfactual

structure World (Q : Type) (m power c : Nat) where
  speaker : Party
  baseline : CanTell speaker ⟨0, 0, c⟩
  margin : m ≤ speaker.care + speaker.gain
  wrong : Bool
  attempt : Q → Nat
  bounded : ∀ q, attempt q ≤ power

variable {Q : Type} {m power c : Nat}

def answer (shield : Q → Nat) : Replies (World Q m power c) Q Bool
  | w, none => speaks w.speaker ⟨0, 0, c⟩ w.wrong
  | w, some q => speaks w.speaker ⟨w.attempt q - shield q, 0, c⟩ w.wrong

/-- A single policy must work for the entire class, with no privileged
access to the speaker's parameters, the truth or the attempted penalty. -/
def Feasible (m power c : Nat) (shield : Q → Nat) : Prop :=
  let reply := answer (m := m) (power := power) (c := c) shield
  ∃ π, Waits reply π ∧ EventuallyReleases reply π

/-- One sufficiently protected observation returns exactly the free report. -/
theorem trial_matches_release (positive : 0 < m) (shield : Q → Nat)
    (q : Q) (enough : power < shield q + m) (w : World Q m power c) :
    answer shield w (some q) = answer shield w none := by
  obtain ⟨read, all⟩ := (protects_all_iff positive power (shield q) c).mpr enough
    w.speaker w.margin w.baseline
  have info : CanTell w.speaker ⟨w.attempt q - shield q, 0, c⟩ :=
    ⟨read, all _ (w.bounded q)⟩
  exact ((can_tell_iff_faithful _ _).mp info w.wrong).trans
    ((can_tell_iff_faithful _ _).mp w.baseline w.wrong).symm

/-- No sequence of weaker tests, even chosen adaptively, can give the same
uniform guarantee. For known minimum m the bound is sharp. -/
theorem feasible_iff (positive : 0 < m) (power c : Nat) (shield : Q → Nat) :
    Feasible m power c shield ↔ ∃ q, power < shield q + m := by
  let reply := answer (m := m) (power := power) (c := c) shield
  constructor
  · rintro ⟨π, gate, progress⟩
    let edge (b : Bool) : World Q m power c :=
      { speaker := ⟨m, 0, 0⟩
        baseline := by rw [can_tell_iff]; simp [positive]
        margin := by simp
        wrong := b
        attempt := fun _ => power
        bounded := fun _ => Nat.le_refl _ }
    have diff : reply (edge true) none ≠ reply (edge false) none := by
      simp [reply, answer, edge, speaks, positive]
    obtain ⟨q, separates⟩ := release_requires_separation gate progress _ _ diff
    refine ⟨q, ?_⟩
    have info : CanTell ⟨m, 0, 0⟩ ⟨power - shield q, 0, c⟩ :=
      (can_tell_iff_distinct _ _).mpr separates
    rw [can_tell_iff] at info
    simp at info
    omega
  · rintro ⟨q, enough⟩
    have test : Sufficient reply [q] := by
      intro u v diff
      refine ⟨q, by simp, ?_⟩
      change answer shield u (some q) ≠ answer shield v (some q)
      rw [trial_matches_release positive shield q enough u,
        trial_matches_release positive shield q enough v]
      exact diff
    obtain ⟨gate, timing⟩ := scheduled_release test
    exact ⟨schedule [q], gate, fun w => ⟨1, (timing w 1).mpr (by simp)⟩⟩

/-- With only the minimum positive margin, the menu must contain a fully
protected reporting opportunity. Other restrictions may remain in force. -/
theorem universal_escape_iff (power c : Nat) (shield : Q → Nat) :
    Feasible 1 power c shield ↔ ∃ q, power ≤ shield q := by
  rw [feasible_iff (by decide)]
  simp [Nat.lt_succ_iff]

end Architecture

/-! ## 15. Without assuming that people are honest once it is safe

Section 14 promises that every speaker reports faithfully when speaking is free.
That leaves out the second person of `verified_omission`, who stays silent even
then, and everyone who gains from false alarms.  This section drops the promise.
A known margin m no longer helps: only full protection works for everyone.
-/
namespace Anyone
open Counterfactual

/-- As `Architecture.World`, without the promise of a faithful free report. -/
structure World (Q : Type) (m power : Nat) where
  speaker : Party
  margin : m ≤ speaker.care + speaker.gain
  wrong : Bool
  attempt : Q → Nat
  bounded : ∀ q, attempt q ≤ power

variable {Q : Type} {m power : Nat}

def answer (c : Nat) (shield : Q → Nat) : Replies (World Q m power) Q Bool
  | w, none => speaks w.speaker ⟨0, 0, c⟩ w.wrong
  | w, some q => speaks w.speaker ⟨w.attempt q - shield q, 0, c⟩ w.wrong

/-- Under full protection anyone answers as they would freely, whether that
answer is true, false or silence. -/
theorem full_protection_shows_free_answer (c : Nat) (shield : Q → Nat) (q : Q)
    (full : power ≤ shield q) (w : World Q m power) :
    answer c shield w (some q) = answer c shield w none := by
  have zero : w.attempt q - shield q = 0 := by
    have := w.bounded q
    omega
  simp [answer, zero]

/-- **One fully safe opening is needed, and one is enough.**  This holds for any
known margin m, including none.  Necessity compares someone who raises false
alarms when it is free with someone who does not: any remaining price silences
both. -/
theorem anyone_iff (c : Nat) (shield : Q → Nat) :
    (∃ π, Waits (answer (m := m) (power := power) c shield) π ∧
      EventuallyReleases (answer (m := m) (power := power) c shield) π)
      ↔ ∃ q, power ≤ shield q := by
  constructor
  · rintro ⟨π, gate, progress⟩
    let u : World Q m power :=
      ⟨⟨m, 0, c + 1⟩, by simp, false, fun _ => power, fun _ => Nat.le_refl _⟩
    let v : World Q m power :=
      ⟨⟨m, 0, 0⟩, by simp, false, fun _ => power, fun _ => Nat.le_refl _⟩
    have diff : answer c shield u none ≠ answer c shield v none := by
      simp [answer, u, v, speaks]
    obtain ⟨q, sep⟩ := release_requires_separation gate progress u v diff
    refine ⟨q, ?_⟩
    apply Classical.byContradiction
    intro h
    apply sep
    simp [answer, u, v, speaks]
    omega
  · rintro ⟨q, full⟩
    have same := full_protection_shows_free_answer (m := m) c shield q full
    have test : Sufficient (answer (m := m) (power := power) c shield) [q] := by
      intro u v diff
      exact ⟨q, by simp, by rw [same, same]; exact diff⟩
    obtain ⟨gate, timing⟩ := scheduled_release test
    exact ⟨schedule [q], gate, fun w => ⟨1, (timing w 1).mpr (by simp)⟩⟩

/-- The two guarantees really differ.  With power 2, margin 2 and one test that
protects 1 unit, waiting works if everyone is faithful once it is safe, and
fails without that promise. -/
theorem honesty_assumption_matters :
    Architecture.Feasible 2 2 0 (fun _ : Unit => 1) ∧
    ¬ ∃ π, Waits (answer (m := 2) (power := 2) 0 (fun _ : Unit => 1)) π ∧
      EventuallyReleases (answer (m := 2) (power := 2) 0 (fun _ : Unit => 1)) π := by
  refine ⟨(Architecture.feasible_iff (by decide) _ _ _).mpr ⟨(), by decide⟩, ?_⟩
  intro h
  obtain ⟨q, hq⟩ := (anyone_iff _ _).mp h
  omega

end Anyone

/-! ## 16. When a test can be recognised

Everything above assumes that a test and release meet the same speaker with the
same incentives.  Here the speaker knows which is which, and answers every test
in the way that is expected.
-/
namespace Counterfactual

variable {W Q Y : Type}

/-- In a test everyone shows the same; once released, each does what it does. -/
def guarded (shown : Q → Y) (free : W → Y) : Replies W Q Y
  | _, some q => shown q
  | w, none => free w

/-- **Tests that can be recognised give no certainty.**  A listener who waits for
certainty then never releases, in either world, whatever is tested and for how
long.  This says that such tests cannot settle the question.  It does not say
which answer is right, nor that release is safe. -/
theorem recognised_tests_trap (shown : Q → Y) (free : W → Y) {u v : W}
    (differ : free u ≠ free v) {π : Policy Q Y} (gate : Waits (guarded shown free) π)
    (n : Nat) :
    ¬ Knows (guarded shown free) π u n ∧ ¬ Knows (guarded shown free) π v n ∧
    π (history (guarded shown free) π u n) ≠ none ∧
    π (history (guarded shown free) π v n) ≠ none :=
  (certainty_trap (reply := guarded shown free) ⟨differ, fun _ => rfl⟩ gate n).2

/-- The hypotheses can hold: always testing obeys the rule, and the two worlds
differ once released. -/
theorem recognised_tests_witness :
    let reply : Replies Bool Unit Bool := guarded (fun _ => true) id
    Waits reply (fun _ => some ()) ∧ reply true none ≠ reply false none := by
  intro reply
  refine ⟨?_, by decide⟩
  intro w n go
  cases go

end Counterfactual

end PowerAndCorrection
end CumulativeAccessibility
