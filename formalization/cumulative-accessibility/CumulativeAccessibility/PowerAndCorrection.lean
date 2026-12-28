import CumulativeAccessibility.ModelOfLargerReality

namespace CumulativeAccessibility
namespace PowerAndCorrection

/-!
# Power and correction: why fear makes blind, and what opens the channel (D124)

`Network.lean` (anchored correctability) proves that a blind channel blocks
correction, whatever the receiver does.  It takes the blindness as given.  This
file adds one cause: the price the listener puts on being corrected.

The argument in words.  Power used through fear makes people hide.  What they
hide first is that you are wrong.  So you are as uncertain as before, and now
you cannot see it.  What you needed was people who dare to correct you.  Force
cannot make that, it can only use care, honesty or a check that is already
there.  So make correction safe, and make it checkable.

Setting, in whole units.  One listener may be wrong about something.  Another
**party** (a person, a group, an AI: nothing below depends on which) can say
"you are wrong" or stay silent.
* `care`: what it is worth to the party to correct a real mistake.
* `honesty`: what it costs the party, inside, to call something wrong that is
  right.
* `gain`: what the party wins by saying "you are wrong", true or not.
The **rules** are what the listener, or both together, set.
* `punish`: the price of saying "you are wrong", true or not.  This is fear.
* `push`: the price of staying silent.
* `check`: an extra price that falls only on a false correction.  It needs
  something both sides can check; without that, true and false cannot be priced
  differently.
A party speaks when speaking is worth more than it costs.

Results.
1. **Nobody can see from the inside whether they are right.**
   `certainty_is_no_proof` restates the Room, and `no_inner_check` applies
   `ModelOfLargerReality.inside_view_cannot_settle`; neither is new here.
   `both_are_uncertain` says that it holds for both sides at once.
2. **Fear hides, and hiding blinds**, once fear is at least what speaking is
   worth and silence has no price: `more_fear_less_heard`, `fear_hides`,
   `fear_blinds`, `fear_blinds_group`.  A listener can learn from a group exactly
   when at least one person who sees the mistake is a clear voice
   (`group_can_tell_iff`).
3. **Force cannot make truth, it can only use what is there.**  Without care,
   honesty and a check, no mix of punishing speech and punishing silence gives a
   true signal (`force_alone_never`).  With any one of the three, some mix does
   (`some_force_works_iff`).
4. **An open door needs a check.**  Safe and checked opens the channel, if
   speaking is worth something (`safe_and_checked_opens`).  Safe but unchecked is
   drowned by a party that gains from false corrections
   (`unchecked_door_drowns`), and then some fear can do better than none
   (`fear_can_beat_an_unchecked_door`).  Where false corrections do not pay, no
   fear is best (`no_fear_is_best`).  With no price on silence, whatever some
   level of fear achieves, a large enough check achieves without fear
   (`check_replaces_fear`), and one check can fit everyone while one level of
   fear may not (`one_check_fits_all`, `no_fear_fits_all`).
5. **Each side can only open its own ears.**  `only_you_open_your_ears`,
   `opening_does_not_open_the_other`, `both_hear_iff`.  Between two sides for whom
   speaking is worth the same, if only one is deaf, it is the one that causes
   more fear (`the_deaf_one_uses_more_force`).
6. **The price of deafness can come late, but in a world that keeps changing it
   comes.**  `hearing_keeps_up`, `deaf_is_never_better`, `deaf_can_look_fine`,
   `deaf_falls_behind`, and the chain in one line, `fear_ends_far_from_reality`.
   This is a plain counting version of what `AdaptivePersistence` proves for a
   sealed configuration with a reserve.
7. **Hearing each other is not yet peace.**  Whether both can have what they
   need depends on how much there is, not on how well they hear each other
   (`enough_for_both_iff`, `hearing_does_not_divide`).

`power_and_correction_witness` shows that the assumptions can hold together.

Limits.  These are conditional results: they say what follows from the setting.
That fear acts as a price on speaking, and that people weigh it like this, are
assumptions about the world and need data.  The check is free here and never
fails; `ListeningCost` charges for listening, and a check that is captured is not
covered.  Part 6 assumes that what is heard is repaired at once.  Also not
covered: parties that are honestly mistaken, delay, revenge over time, and power
that protects the one who corrects.  Part 5 says who has to open which channel;
it does not say that anyone will choose to go first.  No literature check has
been done, so nothing here is claimed to be new.  Most proofs are close to
arithmetic once the setting is fixed; the substance is in the setting.
-/

/-! ## The setting -/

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

/-- The exact condition: a real mistake is worth mentioning, and a false alarm
is not worth raising. -/
theorem can_tell_iff (x : Party) (r : Rules) :
    CanTell x r ↔
      r.punish < x.care + x.gain + r.push ∧
      x.gain + r.push ≤ r.punish + x.honesty + r.check := by
  constructor
  · rintro ⟨read, h⟩
    have ht := h true
    have hf := h false
    by_cases a : r.punish < x.care + x.gain + r.push <;>
      by_cases b : r.punish + x.honesty + r.check < x.gain + r.push
    · simp [speaks, a, b] at ht hf
      rw [ht] at hf
      exact absurd hf (by decide)
    · exact ⟨a, by omega⟩
    · omega
    · simp [speaks, a, b] at ht hf
      rw [ht] at hf
      exact absurd hf (by decide)
  · rintro ⟨a, b⟩
    refine ⟨id, fun wrong => ?_⟩
    cases wrong
    · simp only [speaks, id]
      simp
      omega
    · simp [speaks, a]

/-! ## 1. Nobody can see from the inside whether they are right -/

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

/-! ## 2. Fear hides, and hiding blinds -/

/-- **More fear, less heard.**  Whatever is said under more fear is also said
under less. -/
theorem more_fear_less_heard (x : Party) {p p' s c : Nat} (h : p ≤ p')
    (wrong : Bool) (said : speaks x ⟨p', s, c⟩ wrong = true) :
    speaks x ⟨p, s, c⟩ wrong = true := by
  cases wrong <;> simp [speaks] at said ⊢ <;> omega

/-- **Fear hides.**  Once fear outweighs what speaking is worth, the party is
silent in both cases. -/
theorem fear_hides (x : Party) {p c : Nat} (h : x.care + x.gain ≤ p)
    (wrong : Bool) : speaks x ⟨p, 0, c⟩ wrong = false := by
  cases wrong <;> simp [speaks] <;> omega

/-- **Hiding blinds.**  Then nobody can read the silence. -/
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

/-- **One voice is enough, and one is needed.**  A listener can learn from a
group exactly when at least one person who sees the mistake is a clear voice. -/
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
        rw [can_tell_iff] at hno
        simp only [groupSays, hs, speaks, Bool.and_true]
        by_cases a : r.punish < (x i).care + (x i).gain + r.push <;>
          by_cases b : r.punish + (x i).honesty + r.check < (x i).gain + r.push
        · simp [a, b]
        · exact absurd ⟨a, by omega⟩ hno
        · omega
        · simp [a, b]
    have ht := h true
    have hf := h false
    rw [same, hf] at ht
    exact absurd ht (by decide)
  · rintro ⟨i, hs, read, h⟩
    exact ⟨fun said => read (said i), fun wrong => by simp [groupSays, hs, h]⟩

/-- **Fear blinds a whole group** when it outweighs what speaking is worth to
everyone who sees the mistake. -/
theorem fear_blinds_group {Person : Type} (x : Person → Party)
    (sees : Person → Bool) {p c : Nat}
    (h : ∀ i, sees i = true → (x i).care + (x i).gain ≤ p) :
    ¬ ∃ read : (Person → Bool) → Bool,
        ∀ wrong, read (groupSays x sees ⟨p, 0, c⟩ wrong) = wrong := by
  rw [group_can_tell_iff]
  rintro ⟨i, hs, hc⟩
  exact fear_blinds (x i) (h i hs) hc

/-! ## 3. Force cannot make truth -/

/-- **Force alone never gives a true signal.**  Without care, honesty or a
check, no mix of punishing speech and punishing silence lets you tell. -/
theorem force_alone_never (x : Party) (hc : x.care = 0) (hh : x.honesty = 0)
    (punish push : Nat) : ¬ CanTell x ⟨punish, push, 0⟩ := by
  rw [can_tell_iff]
  rintro ⟨a, b⟩
  simp at a b
  omega

/-- **Force can only use what is already there.**  Some mix of force works
exactly when there is some care, some honesty or some check. -/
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

/-! ## 4. An open door needs a check -/

/-- **Safe and checked opens the channel**, as long as speaking is worth
something and false alarms do not pay. -/
theorem safe_and_checked_opens (x : Party) {check : Nat}
    (worth : 0 < x.care + x.gain) (noProfit : x.gain ≤ x.honesty + check) :
    CanTell x ⟨0, 0, check⟩ :=
  (can_tell_iff _ _).mpr ⟨by simp; omega, by simp; omega⟩

/-- **An unchecked door can be drowned.**  If false alarms pay, the party says
"you are wrong" in both cases, and the listener is blind again. -/
theorem unchecked_door_drowns (x : Party) {check : Nat}
    (profit : x.honesty + check < x.gain) :
    (∀ wrong, speaks x ⟨0, 0, check⟩ wrong = true) ∧ ¬ CanTell x ⟨0, 0, check⟩ := by
  refine ⟨fun wrong => by cases wrong <;> simp [speaks] <;> omega, ?_⟩
  rw [can_tell_iff]
  rintro ⟨_, b⟩
  simp at b
  omega

/-- **Never punish the one who shows a mistake.**  Where false alarms do not
pay, no level of fear hears anything that no fear would miss. -/
theorem no_fear_is_best (x : Party) {p check : Nat}
    (noProfit : x.gain ≤ x.honesty + check) (h : CanTell x ⟨p, 0, check⟩) :
    CanTell x ⟨0, 0, check⟩ := by
  rw [can_tell_iff] at h
  obtain ⟨a, _⟩ := h
  simp at a
  exact safe_and_checked_opens x (by omega) noProfit

/-- The best case for fear: with someone who gains from false alarms and
nothing to check them by, some fear works where an open door fails. -/
theorem fear_can_beat_an_unchecked_door :
    ∃ (x : Party) (p : Nat), CanTell x ⟨p, 0, 0⟩ ∧ ¬ CanTell x ⟨0, 0, 0⟩ :=
  ⟨⟨2, 0, 1⟩, 1, (can_tell_iff _ _).mpr (by decide),
    fun h => absurd ((can_tell_iff _ _).mp h) (by decide)⟩

/-- **A check replaces fear.**  With no price on silence: if some level of fear
lets you hear a party, a large enough check lets you hear it with no fear. -/
theorem check_replaces_fear (x : Party) {p c : Nat} (h : CanTell x ⟨p, 0, c⟩) :
    ∃ check, CanTell x ⟨0, 0, check⟩ := by
  rw [can_tell_iff] at h
  obtain ⟨a, _⟩ := h
  simp at a
  exact ⟨x.gain, safe_and_checked_opens x (by omega) (by omega)⟩

/-- **One check fits everyone** whose gain from a false alarm it covers. -/
theorem one_check_fits_all {Person : Type} (x : Person → Party) (check : Nat)
    (worth : ∀ i, 0 < (x i).care + (x i).gain) (covers : ∀ i, (x i).gain ≤ check) :
    ∀ i, CanTell (x i) ⟨0, 0, check⟩ := by
  intro i
  have := covers i
  exact safe_and_checked_opens (x i) (worth i) (by omega)

/-- **No level of fear fits everyone.**  Here are two people for whom no single
level works: what stops the one from false alarms silences the other. -/
theorem no_fear_fits_all :
    ∃ x y : Party, (∃ p, CanTell x ⟨p, 0, 0⟩) ∧ (∃ p, CanTell y ⟨p, 0, 0⟩) ∧
      ¬ ∃ p, CanTell x ⟨p, 0, 0⟩ ∧ CanTell y ⟨p, 0, 0⟩ := by
  refine ⟨⟨1, 0, 0⟩, ⟨1, 0, 3⟩, ⟨0, (can_tell_iff _ _).mpr (by decide)⟩,
    ⟨3, (can_tell_iff _ _).mpr (by decide)⟩, ?_⟩
  rintro ⟨p, hx, hy⟩
  rw [can_tell_iff] at hx hy
  simp at hx hy
  omega

/-! ## 5. Who goes first -/

/-- Two sides hear each other.  `fearOfA` is what it costs to correct `a`, and
`fearOfB` what it costs to correct `b`.  The check is shared. -/
def BothHear (a b : Party) (fearOfA fearOfB check : Nat) : Prop :=
  CanTell b ⟨fearOfA, 0, check⟩ ∧ CanTell a ⟨fearOfB, 0, check⟩

/-- **Only you can open your ears.**  If people fear to correct `a`, nothing the
other side does with its own power makes correction mutual. -/
theorem only_you_open_your_ears (a b : Party) {fearOfA check : Nat}
    (afraid : b.care + b.gain ≤ fearOfA) :
    ∀ fearOfB, ¬ BothHear a b fearOfA fearOfB check :=
  fun _ h => fear_blinds b afraid h.1

/-- **Going first opens your own ears, not the other's.**  With no fear of `a`
and a check, `a` hears; whether `b` hears is still up to `b`. -/
theorem opening_does_not_open_the_other (a b : Party) {fearOfB check : Nat}
    (worth : 0 < b.care + b.gain) (noProfit : b.gain ≤ b.honesty + check)
    (afraid : a.care + a.gain ≤ fearOfB) :
    CanTell b ⟨0, 0, check⟩ ∧ ¬ CanTell a ⟨fearOfB, 0, check⟩ :=
  ⟨safe_and_checked_opens b worth noProfit, fear_blinds a afraid⟩

/-- **When both hear.**  With false alarms covered by the check, correction is
mutual exactly when both keep the fear they cause below what speaking is worth
to the other. -/
theorem both_hear_iff (a b : Party) {fearOfA fearOfB check : Nat}
    (ha : a.gain ≤ a.honesty + check) (hb : b.gain ≤ b.honesty + check) :
    BothHear a b fearOfA fearOfB check ↔
      fearOfA < b.care + b.gain ∧ fearOfB < a.care + a.gain := by
  unfold BothHear
  rw [can_tell_iff, can_tell_iff]
  simp
  omega

/-- **Between equals, the deaf one is the one who causes more fear.**  Equal means
that speaking is worth the same to both.  By `only_you_open_your_ears` the other
side cannot open that channel. -/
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

/-! ## 6. The price comes late, but it comes -/

/-- How far your picture is behind the world.  At each step the world may
change.  Whoever hears repairs what was wrong; whoever does not, carries it. -/
def behind (hears : Bool) (change : Nat → Bool) : Nat → Nat
  | 0 => 0
  | t + 1 => (if hears then 0 else behind hears change t) + (if change t then 1 else 0)

/-- **Whoever hears keeps up**: never more than one change behind. -/
theorem hearing_keeps_up (change : Nat → Bool) (t : Nat) :
    behind true change t ≤ 1 := by
  cases t with
  | zero => simp [behind]
  | succ t => cases h : change t <;> simp [behind, h]

/-- **Being deaf is never better.** -/
theorem deaf_is_never_better (change : Nat → Bool) (t : Nat) :
    behind true change t ≤ behind false change t := by
  cases t with
  | zero => simp [behind]
  | succ t => cases h : change t <;> simp [behind, h]

/-- **But it can look fine for as long as you like.**  For every length of time
there is a world in which the deaf one makes no mistake until then, and is worse
off after.  A tyrant can die in bed. -/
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

/-- **In a world that keeps changing, the deaf one falls behind without end.** -/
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

/-- **The whole chain.**  Fear that outweighs what speaking is worth, in a world
that keeps changing, takes you as far from reality as you can name.  Without
fear and with a check, you stay within one step of it. -/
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

/-! ## 7. Hearing each other is not yet peace -/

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

/-! ## The assumptions can hold together -/

/-- One party, one world: with fear 5 the listener ends up as far behind as you
like; with no fear and a check of 1, never more than one step. -/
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

end PowerAndCorrection
end CumulativeAccessibility
