import CumulativeAccessibility.ExistenceLemmas

namespace CumulativeAccessibility
namespace LearningNecessity

/-!
# Which changes make learning necessary for a process to continue?

Issue #230 and `research/learning-necessity/README.md`.

**The process.**  A process holds a stock, starting at `R`, and continues while
the stock is nonnegative.  In every episode one of two needs has to be served.
Serving the right one adds `f`; serving the wrong one removes `δ`; covering
both changes the stock by `g`.  All upkeep is already inside these numbers.

**The two histories.**  The need is `true` for ever or `false` for ever, and
nothing says which before the first action.

**The feedback.**  An unmet need is reported in the next episode.  A need that
was met is silent (`silent`).

**The rules compared.**  A `Controller` has a private state.
* `Blind`: ignores every report.  It may follow any schedule, with a clock.
* `Forgetful`: acts on the present report, and may also use a clock, but what
  it carries forward never depends on what was reported.
* no restriction: may retain what was reported.

**Results,** for `0 ≤ R` and `0 < δ`, for continuing for ever on both histories.
* `blind_viable_iff`: some blind rule does exactly when
  `0 ≤ g ∨ (δ ≤ f ∧ δ ≤ R)`.
* `noState_viable_iff`: feedback with no state at all, not even a clock, has
  the same condition.  Here feedback by itself adds nothing.
* `forgetful_viable_iff`: with a clock, `0 ≤ g ∨ (δ ≤ 3 * f ∧ δ ≤ R)`.
* `viable_iff`: with no restriction, `0 ≤ g ∨ (0 ≤ f ∧ δ ≤ R)`.  One retained
  bit is enough (`learner`).
* `learning_window_iff`: retention that costs `m` per episode is affordable,
  and no forgetful rule continues, exactly when
  `g < 0 ∧ m ≤ f ∧ 3 * f < δ ∧ δ + m ≤ R`.

**Weakening a premise.**
* `known_need_needs_no_feedback`: with one history, a constant rule is enough.
* `audible_noState_viable`: if a met need is reported too, feedback with no
  state is enough.
* `open_world_defeats_all`: if the need may change in every episode, every
  rule fails on some history when covering both does not pay.

**A finite run proves little.**  `deadline_needs_no_learning`: any rule at all
reaches a deadline `T` when `T * δ ≤ R`, `0 ≤ f + δ` and `0 ≤ g + δ`.

**What this does not say.**  Learning here means retaining what feedback
reported.  The learner's own rule is fixed in advance, so nothing here shows
that a system must revise its rules.  The numbers `1` and `3` belong to this
example with two needs.  Not covered: random choice, noisy or delayed reports,
a cap on the stock, more than two needs, and needs that change now and then.
-/

open ExistenceLemmas (buffer late_response_cannot_save)

/-- Serve one of the two needs, or cover both. -/
inductive Act
  | serve (need : Bool)
  | both
deriving DecidableEq

/-- The change of the stock in one episode. -/
def gain (f δ g : Int) (need : Bool) : Act → Int
  | .serve n => if n = need then f else -δ
  | .both => g

/-- Only an unmet need is reported. -/
def silent (need : Bool) : Act → Option Bool
  | .serve n => if n = need then none else some need
  | .both => none

/-- The need is reported whether or not it was met. -/
def audible (need : Bool) (_ : Act) : Option Bool := some need

/-- A rule with private state `S`.  It sees the report on the last episode. -/
structure Controller (S : Type) where
  start : S
  act : S → Option Bool → Act
  next : S → Option Bool → S

/-- A fixed rule: reports change neither its action nor its state. -/
def Blind {S : Type} (c : Controller S) : Prop :=
  ∀ s o o', c.act s o = c.act s o' ∧ c.next s o = c.next s o'

/-- Reports may change the action, but never what is carried forward. -/
def Forgetful {S : Type} (c : Controller S) : Prop :=
  ∀ s o o', c.next s o = c.next s o'

theorem Blind.forgetful {S : Type} {c : Controller S} (h : Blind c) : Forgetful c :=
  fun s o o' => (h s o o').2

/-- State and latest report at the start of episode `t`. -/
def config {S : Type} (rep : Bool → Act → Option Bool) (c : Controller S)
    (h : Nat → Bool) : Nat → S × Option Bool
  | 0 => (c.start, none)
  | t + 1 =>
    let p := config rep c h t
    (c.next p.1 p.2, rep (h t) (c.act p.1 p.2))

/-- The action in episode `t`. -/
def action {S : Type} (rep : Bool → Act → Option Bool) (c : Controller S)
    (h : Nat → Bool) (t : Nat) : Act :=
  c.act (config rep c h t).1 (config rep c h t).2

/-- The stock at the start of episode `t`. -/
def stock {S : Type} (f δ g R : Int) (rep : Bool → Act → Option Bool)
    (c : Controller S) (h : Nat → Bool) : Nat → Int :=
  buffer R (fun t => gain f δ g (h t) (action rep c h t))

/-- The process continues for ever on both histories. -/
def Viable {S : Type} (f δ g R : Int) (rep : Bool → Act → Option Bool)
    (c : Controller S) : Prop :=
  ∀ (need : Bool) (t : Nat), 0 ≤ stock f δ g R rep c (fun _ => need) t

theorem stock_succ {S : Type} (f δ g R : Int) (rep : Bool → Act → Option Bool)
    (c : Controller S) (h : Nat → Bool) (t : Nat) :
    stock f δ g R rep c h (t + 1) =
      stock f δ g R rep c h t + gain f δ g (h t) (action rep c h t) := rfl

/-! ## Conditions every rule needs -/

/-- If no action gains anything, every rule fails. -/
theorem no_gain_fails {S : Type} {f δ g R : Int} {rep : Bool → Act → Option Bool}
    (c : Controller S) (hf : f < 0) (hδ : 0 < δ) (hg : g < 0) :
    ¬ Viable f δ g R rep c := by
  intro hv
  have h0 := hv true 0
  have hlate := late_response_cannot_save R 1
    (fun t => gain f δ g true (action rep c (fun _ => true) t)) (R.toNat + 1)
    (fun t _ => by
      show gain f δ g true (action rep c (fun _ => true) t) ≤ -1
      cases action rep c (fun _ => true) t with
      | both => simp only [gain]; omega
      | serve n => simp only [gain]; split <;> omega)
    (by
      have : 0 ≤ R := h0
      omega)
  exact Int.not_le.mpr hlate (hv true (R.toNat + 1))

/-- When covering both does not pay, one mistake has to be affordable.  Until
the first choice between the needs the two histories look the same. -/
theorem first_mistake_must_be_affordable {S : Type} {f δ g R : Int}
    (c : Controller S) (hg : g < 0) (hv : Viable f δ g R silent c) : δ ≤ R := by
  refine Classical.byContradiction fun hlt => ?_
  have key : ∀ t : Nat,
      config silent c (fun _ => true) t = config silent c (fun _ => false) t ∧
      stock f δ g R silent c (fun _ => true) t ≤ R - t ∧
      stock f δ g R silent c (fun _ => false) t ≤ R - t := by
    intro t
    induction t with
    | zero => exact ⟨rfl, by simp [stock, buffer], by simp [stock, buffer]⟩
    | succ t ih =>
      obtain ⟨hc, h1, h2⟩ := ih
      have e1 := stock_succ f δ g R silent c (fun _ => true) t
      have e2 := stock_succ f δ g R silent c (fun _ => false) t
      have v1 := hv true (t + 1)
      have v2 := hv false (t + 1)
      have ha : action silent c (fun _ => true) t = action silent c (fun _ => false) t := by
        unfold action; rw [hc]
      rw [ha] at e1
      have hb : action silent c (fun _ => false) t = .both := by
        cases hx : action silent c (fun _ => false) t with
        | both => rfl
        | serve n =>
          rw [hx] at e1 e2
          cases n <;> simp [gain] at e1 e2 <;> omega
      rw [hb] at e1 e2
      simp only [gain] at e1 e2
      refine ⟨?_, by omega, by omega⟩
      have hb' : c.act (config silent c (fun _ => false) t).1
          (config silent c (fun _ => false) t).2 = .both := hb
      simp only [config, hc, hb', silent]
  have h0 : 0 ≤ R := hv true 0
  have h1 := (key (R.toNat + 1)).2.1
  have h2 := hv true (R.toNat + 1)
  omega

/-! ## What each class of rule cannot do -/

/-- A blind rule does the same on both histories, so what one gains the other
loses.  With `f < δ` the two stocks together fall every episode. -/
theorem blind_fails_by {S : Type} {f δ g R : Int} (c : Controller S) (hb : Blind c)
    (hg : g < 0) (hfδ : f < δ) (t : Nat) :
    stock f δ g R silent c (fun _ => true) t +
      stock f δ g R silent c (fun _ => false) t ≤ 2 * R - t := by
  have key : ∀ t : Nat,
      (config silent c (fun _ => true) t).1 = (config silent c (fun _ => false) t).1 ∧
      stock f δ g R silent c (fun _ => true) t +
        stock f δ g R silent c (fun _ => false) t ≤ 2 * R - t := by
    intro t
    induction t with
    | zero => exact ⟨rfl, by simp only [stock, buffer]; omega⟩
    | succ t ih =>
      obtain ⟨hs, h1⟩ := ih
      have e1 := stock_succ f δ g R silent c (fun _ => true) t
      have e2 := stock_succ f δ g R silent c (fun _ => false) t
      have ha : action silent c (fun _ => true) t = action silent c (fun _ => false) t := by
        unfold action; rw [hs]; exact (hb _ _ _).1
      rw [ha] at e1
      refine ⟨by simp only [config]; rw [hs]; exact (hb _ _ _).2, ?_⟩
      cases hx : action silent c (fun _ => false) t with
      | both => rw [hx] at e1 e2; simp only [gain] at e1 e2; omega
      | serve n => rw [hx] at e1 e2; cases n <;> simp [gain] at e1 e2 <;> omega
  exact (key t).2

/-- A rule that acts on the present report but carries nothing of it forward
can use a mistake once.  With `3 * f < δ` the two stocks together have fallen
below zero after `4 * R` episodes. -/
theorem forgetful_fails_by {S : Type} {f δ g R : Int} (c : Controller S)
    (hc : Forgetful c) (hf : 0 ≤ f) (hg : g < 0) (h3 : 3 * f < δ) (t : Nat) :
    2 * (stock f δ g R silent c (fun _ => true) t +
      stock f δ g R silent c (fun _ => false) t) ≤ 4 * R - t := by
  -- The potential adds `4 * f + 1` while the two histories can be told apart.
  have key : ∀ t : Nat,
      (config silent c (fun _ => true) t).1 = (config silent c (fun _ => false) t).1 ∧
      2 * (stock f δ g R silent c (fun _ => true) t +
        stock f δ g R silent c (fun _ => false) t) +
        (if (config silent c (fun _ => true) t).2 = (config silent c (fun _ => false) t).2
          then 0 else 4 * f + 1) ≤ 4 * R - t := by
    intro t
    induction t with
    | zero => exact ⟨rfl, by simp only [stock, buffer, config]; simp; omega⟩
    | succ t ih =>
      obtain ⟨hs, h1⟩ := ih
      have e1 := stock_succ f δ g R silent c (fun _ => true) t
      have e2 := stock_succ f δ g R silent c (fun _ => false) t
      refine ⟨by simp only [config]; rw [hs]; exact hc _ _ _, ?_⟩
      have r1 : (config silent c (fun _ => true) (t + 1)).2 =
          silent true (action silent c (fun _ => true) t) := rfl
      have r2 : (config silent c (fun _ => false) (t + 1)).2 =
          silent false (action silent c (fun _ => false) t) := rfl
      rw [r1, r2]
      by_cases ho : (config silent c (fun _ => true) t).2 =
          (config silent c (fun _ => false) t).2
      · have ha : action silent c (fun _ => true) t = action silent c (fun _ => false) t := by
          unfold action; rw [hs, ho]
        rw [if_pos ho] at h1
        rw [ha] at e1 ⊢
        cases hx : action silent c (fun _ => false) t with
        | both => rw [hx] at e1 e2; simp [gain, silent] at e1 e2 ⊢; omega
        | serve n => rw [hx] at e1 e2; cases n <;> simp [gain, silent] at e1 e2 ⊢ <;> omega
      · rw [if_neg ho] at h1
        cases hx : action silent c (fun _ => true) t with
        | both =>
          cases hy : action silent c (fun _ => false) t with
          | both => rw [hx] at e1; rw [hy] at e2; simp [gain, silent] at e1 e2 ⊢; omega
          | serve n =>
            rw [hx] at e1; rw [hy] at e2
            cases n <;> simp [gain, silent] at e1 e2 ⊢ <;> omega
        | serve k =>
          cases hy : action silent c (fun _ => false) t with
          | both =>
            rw [hx] at e1; rw [hy] at e2
            cases k <;> simp [gain, silent] at e1 e2 ⊢ <;> omega
          | serve n =>
            rw [hx] at e1; rw [hy] at e2
            cases k <;> cases n <;> simp [gain, silent] at e1 e2 ⊢ <;> omega
  have := (key t).2
  split at this <;> omega

/-- With no state at all, the rule relapses each time its correction works. -/
theorem noState_fails {S : Type} [Subsingleton S] {f δ g R : Int} (c : Controller S)
    (hf : 0 ≤ f) (hg : g < 0) (hfδ : f < δ) : ¬ Viable f δ g R silent c := by
  intro hv
  have hst : ∀ need t, action silent c (fun _ => need) t =
      c.act c.start (config silent c (fun _ => need) t).2 := by
    intro need t; unfold action; rw [Subsingleton.elim (config silent c (fun _ => need) t).1 c.start]
  -- On `need`, silence is answered by something that does not serve `need`.
  have key : ∀ need : Bool, c.act c.start none ≠ .serve need → ∀ t : Nat,
      2 * stock f δ g R silent c (fun _ => need) t +
        (if (config silent c (fun _ => need) t).2 = none then 0 else 2 * f + 1)
        ≤ 2 * R - t := by
    intro need hq t
    induction t with
    | zero => simp only [stock, buffer, config]; simp
    | succ t ih =>
      have e := stock_succ f δ g R silent c (fun _ => need) t
      have r : (config silent c (fun _ => need) (t + 1)).2 =
          silent need (action silent c (fun _ => need) t) := rfl
      rw [r]
      by_cases ho : (config silent c (fun _ => need) t).2 = none
      · rw [if_pos ho] at ih
        have ha := hst need t
        rw [ho] at ha
        rw [ha] at e ⊢
        cases hx : c.act c.start none with
        | both => rw [hx] at e; simp [gain, silent] at e ⊢; omega
        | serve n =>
          have hn : n ≠ need := fun h => hq (by rw [hx, h])
          rw [hx] at e; simp [gain, silent, hn] at e ⊢; omega
      · rw [if_neg ho] at ih
        cases hx : action silent c (fun _ => need) t with
        | both => rw [hx] at e; simp [gain, silent] at e ⊢; omega
        | serve n =>
          rw [hx] at e
          by_cases hn : n = need
          · simp [gain, silent, hn] at e ⊢; omega
          · simp [gain, silent, hn] at e ⊢; omega
  have hex : ∃ need, c.act c.start none ≠ .serve need := by
    cases c.act c.start none with
    | both => exact ⟨true, by simp⟩
    | serve n => exact ⟨!n, by cases n <;> simp⟩
  obtain ⟨need, hq⟩ := hex
  have h0 : 0 ≤ R := hv need 0
  have h1 := key need hq (2 * R.toNat + 1)
  have h2 := hv need (2 * R.toNat + 1)
  split at h1 <;> omega

/-! ## Rules that work -/

/-- Always cover both. -/
def coverBoth : Controller Unit := ⟨(), fun _ _ => .both, fun _ _ => ()⟩

/-- Always serve the same need. -/
def always (n : Bool) : Controller Unit := ⟨(), fun _ _ => .serve n, fun _ _ => ()⟩

/-- Serve the needs in turn, whatever is reported. -/
def alternate : Controller Bool := ⟨true, fun s _ => .serve s, fun s _ => !s⟩

/-- Serve what was reported; when nothing was reported, serve `true`. -/
def reactive : Controller Unit := ⟨(), fun _ o => .serve (o.getD true), fun _ _ => ()⟩

/-- A clock with four positions.  Test one need, use the report, test the other
need, use the report. -/
def clocked : Controller (Bool × Bool) :=
  ⟨(true, true),
   fun s o => .serve (if s.2 then s.1 else o.getD s.1),
   fun s _ => if s.2 then (s.1, false) else (!s.1, true)⟩

/-- Keep serving the same need until told otherwise: one retained bit. -/
def learner : Controller Bool :=
  ⟨true, fun s o => .serve (o.getD s), fun s o => o.getD s⟩

theorem coverBoth_viable {f δ g R : Int} (hR : 0 ≤ R) (hg : 0 ≤ g) :
    Viable f δ g R silent coverBoth := by
  intro need t
  induction t with
  | zero => exact hR
  | succ t ih =>
    rw [stock_succ]
    have : action silent coverBoth (fun _ => need) t = .both := rfl
    rw [this]; simp only [gain]; omega

theorem alternate_viable {f δ g R : Int} (hδ : 0 < δ) (hfδ : δ ≤ f) (hδR : δ ≤ R) :
    Viable f δ g R silent alternate := by
  intro need t
  have key : ∀ t : Nat,
      ((config silent alternate (fun _ => need) t).1 = true ∧
        R ≤ stock f δ g R silent alternate (fun _ => need) t) ∨
      ((config silent alternate (fun _ => need) t).1 = false ∧
        R + (if need then f else -δ) ≤ stock f δ g R silent alternate (fun _ => need) t) := by
    intro t
    induction t with
    | zero => exact .inl ⟨rfl, Int.le_refl R⟩
    | succ t ih =>
      have e := stock_succ f δ g R silent alternate (fun _ => need) t
      have a : action silent alternate (fun _ => need) t =
        .serve (config silent alternate (fun _ => need) t).1 := rfl
      have s : (config silent alternate (fun _ => need) (t + 1)).1 =
        !(config silent alternate (fun _ => need) t).1 := rfl
      rw [a] at e
      rw [s]
      rcases ih with ⟨hs, h⟩ | ⟨hs, h⟩ <;> rw [hs] at e ⊢ <;>
        cases need <;> simp [gain] at e h ⊢ <;> omega
  rcases key t with ⟨_, h⟩ | ⟨_, h⟩ <;> cases need <;> (try simp at h) <;> omega

theorem clocked_viable {f δ g R : Int} (hδ : 0 < δ) (h3 : δ ≤ 3 * f) (hδR : δ ≤ R) :
    Viable f δ g R silent clocked := by
  intro need t
  have key : ∀ t : Nat,
      (config silent clocked (fun _ => need) t = ((true, true), none) ∧
        R ≤ stock f δ g R silent clocked (fun _ => need) t) ∨
      (config silent clocked (fun _ => need) t =
          ((true, false), if need then none else some false) ∧
        R + (if need then f else -δ) ≤ stock f δ g R silent clocked (fun _ => need) t) ∨
      (config silent clocked (fun _ => need) t = ((false, true), none) ∧
        R + (if need then 2 * f else f - δ) ≤ stock f δ g R silent clocked (fun _ => need) t) ∨
      (config silent clocked (fun _ => need) t =
          ((false, false), if need then some true else none) ∧
        R + 2 * f - δ ≤ stock f δ g R silent clocked (fun _ => need) t) := by
    intro t
    induction t with
    | zero => exact .inl ⟨rfl, Int.le_refl R⟩
    | succ t ih =>
      have e := stock_succ f δ g R silent clocked (fun _ => need) t
      have a : action silent clocked (fun _ => need) t =
        clocked.act (config silent clocked (fun _ => need) t).1
          (config silent clocked (fun _ => need) t).2 := rfl
      have s : config silent clocked (fun _ => need) (t + 1) =
        (clocked.next (config silent clocked (fun _ => need) t).1
          (config silent clocked (fun _ => need) t).2,
         silent need (action silent clocked (fun _ => need) t)) := rfl
      rcases ih with ⟨hs, h⟩ | ⟨hs, h⟩ | ⟨hs, h⟩ | ⟨hs, h⟩ <;>
        rw [s, a] <;> rw [a] at e <;> rw [hs] at e ⊢ <;>
        cases need <;> simp [gain, clocked, silent] at e h ⊢ <;> omega
  rcases key t with ⟨_, h⟩ | ⟨_, h⟩ | ⟨_, h⟩ | ⟨_, h⟩ <;> cases need <;> (try simp at h) <;> omega

theorem learner_viable {f δ g R : Int} (hδ : 0 < δ) (hf : 0 ≤ f) (hδR : δ ≤ R) :
    Viable f δ g R silent learner := by
  intro need t
  have key : ∀ t : Nat,
      (config silent learner (fun _ => need) t = (true, none) ∧
        R ≤ stock f δ g R silent learner (fun _ => need) t) ∨
      ((config silent learner (fun _ => need) t).2.getD
          (config silent learner (fun _ => need) t).1 = need ∧
        R - δ ≤ stock f δ g R silent learner (fun _ => need) t) := by
    intro t
    induction t with
    | zero => exact .inl ⟨rfl, Int.le_refl R⟩
    | succ t ih =>
      have e := stock_succ f δ g R silent learner (fun _ => need) t
      have a : action silent learner (fun _ => need) t =
        .serve ((config silent learner (fun _ => need) t).2.getD
          (config silent learner (fun _ => need) t).1) := rfl
      have s : config silent learner (fun _ => need) (t + 1) =
        ((config silent learner (fun _ => need) t).2.getD
          (config silent learner (fun _ => need) t).1,
         silent need (action silent learner (fun _ => need) t)) := rfl
      rw [s, a]; rw [a] at e
      rcases ih with ⟨hs, h⟩ | ⟨hs, h⟩ <;> rw [hs] at e ⊢ <;>
        cases need <;> simp [gain, silent] at e h ⊢ <;> omega
  rcases key t with ⟨_, h⟩ | ⟨_, h⟩ <;> omega

/-! ## The exact conditions -/

/-- **The best fixed rule.** -/
theorem blind_viable_iff {f δ g R : Int} (hR : 0 ≤ R) (hδ : 0 < δ) :
    (∃ (S : Type) (c : Controller S), Blind c ∧ Viable f δ g R silent c) ↔
      0 ≤ g ∨ (δ ≤ f ∧ δ ≤ R) := by
  constructor
  · rintro ⟨S, c, hb, hv⟩
    by_cases hg : 0 ≤ g
    · exact .inl hg
    refine .inr ⟨?_, first_mistake_must_be_affordable c (by omega) hv⟩
    refine Classical.byContradiction fun hlt => ?_
    have h := blind_fails_by (R := R) c hb (g := g) (by omega) (by omega : f < δ) (2 * R.toNat + 1)
    have h1 := hv true (2 * R.toNat + 1)
    have h2 := hv false (2 * R.toNat + 1)
    omega
  · rintro (hg | ⟨h1, h2⟩)
    · exact ⟨Unit, coverBoth, fun _ _ _ => ⟨rfl, rfl⟩, coverBoth_viable hR hg⟩
    · exact ⟨Bool, alternate, fun _ _ _ => ⟨rfl, rfl⟩, alternate_viable hδ h1 h2⟩

theorem reactive_viable {f δ g R : Int} (hδ : 0 < δ) (hfδ : δ ≤ f) (hδR : δ ≤ R) :
    Viable f δ g R silent reactive := by
  intro need t
  have key : ∀ t : Nat,
      ((config silent reactive (fun _ => need) t).2 = none ∧
        R ≤ stock f δ g R silent reactive (fun _ => need) t) ∨
      ((config silent reactive (fun _ => need) t).2 = some need ∧
        R - δ ≤ stock f δ g R silent reactive (fun _ => need) t) := by
    intro t
    induction t with
    | zero => exact .inl ⟨rfl, Int.le_refl R⟩
    | succ t ih =>
      have e := stock_succ f δ g R silent reactive (fun _ => need) t
      have a : action silent reactive (fun _ => need) t =
        .serve ((config silent reactive (fun _ => need) t).2.getD true) := rfl
      have s : (config silent reactive (fun _ => need) (t + 1)).2 =
        silent need (action silent reactive (fun _ => need) t) := rfl
      rw [s, a]; rw [a] at e
      rcases ih with ⟨hs, h⟩ | ⟨hs, h⟩ <;> rw [hs] at e ⊢ <;>
        cases need <;> simp [gain, silent] at e h ⊢ <;> omega
  rcases key t with ⟨_, h⟩ | ⟨_, h⟩ <;> omega

/-- **Feedback with no state.**  The same condition as for a fixed rule. -/
theorem noState_viable_iff {f δ g R : Int} (hR : 0 ≤ R) (hδ : 0 < δ) :
    (∃ c : Controller Unit, Viable f δ g R silent c) ↔ 0 ≤ g ∨ (δ ≤ f ∧ δ ≤ R) := by
  constructor
  · rintro ⟨c, hv⟩
    by_cases hg : 0 ≤ g
    · exact .inl hg
    refine .inr ⟨?_, first_mistake_must_be_affordable c (by omega) hv⟩
    refine Classical.byContradiction fun hlt => ?_
    by_cases hf : 0 ≤ f
    · exact noState_fails c hf (by omega) (by omega) hv
    · exact no_gain_fails c (by omega) hδ (by omega) hv
  · rintro (hg | ⟨h1, h2⟩)
    · exact ⟨coverBoth, coverBoth_viable hR hg⟩
    · exact ⟨reactive, reactive_viable hδ h1 h2⟩

/-- **Feedback and a clock, with nothing retained of what was reported.** -/
theorem forgetful_viable_iff {f δ g R : Int} (hR : 0 ≤ R) (hδ : 0 < δ) :
    (∃ (S : Type) (c : Controller S), Forgetful c ∧ Viable f δ g R silent c) ↔
      0 ≤ g ∨ (δ ≤ 3 * f ∧ δ ≤ R) := by
  constructor
  · rintro ⟨S, c, hc, hv⟩
    by_cases hg : 0 ≤ g
    · exact .inl hg
    refine .inr ⟨?_, first_mistake_must_be_affordable c (by omega) hv⟩
    refine Classical.byContradiction fun hlt => ?_
    by_cases hf : 0 ≤ f
    · have h := forgetful_fails_by (R := R) c hc hf (g := g) (by omega)
        (by omega : 3 * f < δ) (4 * R.toNat + 1)
      have h1 := hv true (4 * R.toNat + 1)
      have h2 := hv false (4 * R.toNat + 1)
      omega
    · exact no_gain_fails c (by omega) hδ (by omega) hv
  · rintro (hg | ⟨h1, h2⟩)
    · exact ⟨Unit, coverBoth, fun _ _ _ => rfl, coverBoth_viable hR hg⟩
    · exact ⟨Bool × Bool, clocked, fun _ _ _ => rfl, clocked_viable hδ h1 h2⟩

/-- **Any rule.**  One mistake must be affordable, and being right must not
lose. -/
theorem viable_iff {f δ g R : Int} (hR : 0 ≤ R) (hδ : 0 < δ) :
    (∃ (S : Type) (c : Controller S), Viable f δ g R silent c) ↔
      0 ≤ g ∨ (0 ≤ f ∧ δ ≤ R) := by
  constructor
  · rintro ⟨S, c, hv⟩
    by_cases hg : 0 ≤ g
    · exact .inl hg
    refine .inr ⟨?_, first_mistake_must_be_affordable c (by omega) hv⟩
    exact Classical.byContradiction fun hf =>
      no_gain_fails c (by omega) hδ (by omega) hv
  · rintro (hg | ⟨h1, h2⟩)
    · exact ⟨Unit, coverBoth, coverBoth_viable hR hg⟩
    · exact ⟨Bool, learner, learner_viable hδ h1 h2⟩

/-- **When retention is both necessary and affordable.**  A rule that pays `m`
per episode for its memory continues, while no forgetful rule does even
without that cost, exactly in this window. -/
theorem learning_window_iff {f δ g R m : Int} (hR : 0 ≤ R) (hδ : 0 < δ) (hm : 0 ≤ m) :
    ((∃ (S : Type) (c : Controller S), Viable (f - m) (δ + m) (g - m) R silent c) ∧
      ¬ ∃ (S : Type) (c : Controller S), Forgetful c ∧ Viable f δ g R silent c) ↔
      g < 0 ∧ m ≤ f ∧ 3 * f < δ ∧ δ + m ≤ R := by
  rw [viable_iff hR (by omega), forgetful_viable_iff hR hδ]
  omega

/-! ## Weakening one premise at a time -/

/-- **One history.**  If the need is known in advance, no feedback is needed. -/
theorem known_need_needs_no_feedback {f δ g R : Int} (hR : 0 ≤ R) (hf : 0 ≤ f)
    (need : Bool) (t : Nat) :
    0 ≤ stock f δ g R silent (always need) (fun _ => need) t := by
  induction t with
  | zero => exact hR
  | succ t ih =>
    rw [stock_succ]
    have : action silent (always need) (fun _ => need) t = .serve need := rfl
    rw [this]; simp only [gain, if_true]; omega

/-- **Success is reported too.**  Then the present report is enough, and
nothing has to be retained. -/
theorem audible_noState_viable {f δ g R : Int} (hδ : 0 < δ) (hf : 0 ≤ f) (hδR : δ ≤ R) :
    Viable f δ g R audible reactive := by
  intro need t
  have key : ∀ t : Nat, R - δ ≤ stock f δ g R audible reactive (fun _ => need) (t + 1) := by
    intro t
    induction t with
    | zero =>
      have e := stock_succ f δ g R audible reactive (fun _ => need) 0
      have a : action audible reactive (fun _ => need) 0 = .serve true := rfl
      have s : stock f δ g R audible reactive (fun _ => need) 0 = R := rfl
      rw [a, s] at e
      cases need <;> simp [gain] at e ⊢ <;> omega
    | succ t ih =>
      have e := stock_succ f δ g R audible reactive (fun _ => need) (t + 1)
      have a : action audible reactive (fun _ => need) (t + 1) = .serve need := rfl
      rw [a] at e
      simp only [gain, if_true] at e
      omega
  cases t with
  | zero => show 0 ≤ R; omega
  | succ t => have := key t; omega

/-- The need that a given action leaves unmet. -/
def foe : Act → Bool
  | .serve n => !n
  | .both => true

/-- State and report when the world always answers with the unmet need. -/
def adversary {S : Type} (rep : Bool → Act → Option Bool) (c : Controller S) :
    Nat → S × Option Bool
  | 0 => (c.start, none)
  | t + 1 =>
    let p := adversary rep c t
    let a := c.act p.1 p.2
    (c.next p.1 p.2, rep (foe a) a)

/-- **Any history.**  If the need may change in every episode and covering both
does not pay, every rule fails on some history, whatever it retains and
whatever is reported. -/
theorem open_world_defeats_all {S : Type} {f δ g R : Int}
    {rep : Bool → Act → Option Bool} (c : Controller S) (hδ : 0 < δ) (hg : g < 0) :
    ∃ (h : Nat → Bool) (t : Nat), stock f δ g R rep c h t < 0 := by
  let h : Nat → Bool := fun t => foe (c.act (adversary rep c t).1 (adversary rep c t).2)
  have hc : ∀ t, config rep c h t = adversary rep c t := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => simp only [config, adversary, ih, h]
  refine ⟨h, R.toNat + 1, ?_⟩
  refine late_response_cannot_save R 1 _ (R.toNat + 1) (fun t _ => ?_) (by omega)
  have hh : h t = foe (action rep c h t) := by unfold action; rw [hc]
  show gain f δ g (h t) (action rep c h t) ≤ -1
  rw [hh]
  cases action rep c h t with
  | both => simp only [gain]; omega
  | serve n => cases n <;> simp [gain, foe] <;> omega

/-! ## Deadlines -/

/-- **Reaching a deadline proves nothing about learning.**  If the reserve
covers a mistake in every episode, any rule reaches `T` on any history. -/
theorem deadline_needs_no_learning {S : Type} {f δ g R : Int}
    {rep : Bool → Act → Option Bool} (c : Controller S) (h : Nat → Bool)
    (hf : 0 ≤ f + δ) (hg : 0 ≤ g + δ) (T : Nat) (hT : (T : Int) * δ ≤ R) :
    0 ≤ stock f δ g R rep c h T := by
  have key : ∀ t : Nat, R - (t : Int) * δ ≤ stock f δ g R rep c h t := by
    intro t
    induction t with
    | zero => simp [stock, buffer]
    | succ t ih =>
      rw [stock_succ]
      have e : ((t + 1 : Nat) : Int) * δ = (t : Int) * δ + δ := by
        rw [Int.natCast_add, Int.add_mul]; simp
      rw [e]
      generalize (t : Int) * δ = a at ih ⊢
      cases action rep c h t with
      | both => simp only [gain]; omega
      | serve n => simp only [gain]; split <;> omega
  have := key T
  omega

/-! ## Every case is inhabited -/

/-- With `R = 6`, `g = -1` and `f = 1`: a loss of 1 leaves a fixed rule
enough, a loss of 3 needs feedback and a clock, a loss of 4 needs retention,
which still works at a cost of 1 per episode, and a loss of 7 defeats all. -/
theorem learning_necessity_witness :
    (∃ (S : Type) (c : Controller S), Blind c ∧ Viable 1 1 (-1) 6 silent c) ∧
    ((¬ ∃ (S : Type) (c : Controller S), Blind c ∧ Viable 1 3 (-1) 6 silent c) ∧
      ∃ (S : Type) (c : Controller S), Forgetful c ∧ Viable 1 3 (-1) 6 silent c) ∧
    ((∃ (S : Type) (c : Controller S), Viable (1 - 1) (4 + 1) (-1 - 1) 6 silent c) ∧
      ¬ ∃ (S : Type) (c : Controller S), Forgetful c ∧ Viable 1 4 (-1) 6 silent c) ∧
    (¬ ∃ (S : Type) (c : Controller S), Viable 1 7 (-1) 6 silent c) := by
  refine ⟨(blind_viable_iff (by omega) (by omega)).2 (by omega),
    ⟨fun h => ?_, (forgetful_viable_iff (by omega) (by omega)).2 (by omega)⟩,
    (learning_window_iff (by omega) (by omega) (by omega)).2 (by omega), fun h => ?_⟩
  · have := (blind_viable_iff (by omega) (by omega)).1 h; omega
  · have := (viable_iff (by omega) (by omega)).1 h; omega

end LearningNecessity
end CumulativeAccessibility
