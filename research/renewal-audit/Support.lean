import EbEModel

/-!
A standalone check against EbEModel.lean in #188 at b43ecbf.
The dynamics below are all applications of its step and run.
See SUPPORT.md for the interventions and the reproduction command.
-/

namespace RenewalAudit

open EbEModel
open EbEModel.Two

variable {V : Type} [DecidableEq V]

/-- Starting inactive with no incoming weights, a node never recruited from
outside stays inactive, even if the rest of the network is busy. -/
theorem unseeded (N : Net V) (s : State V) (u : Nat → V → Nat) (j : V)
    (ha : s.act j = false) (hw : ∀ i, s.w i j = 0)
    (n : Nat) (hu : ∀ t, t < n → u t j < N.threshold j) :
    (run N u s n).act j = false ∧ ∀ i, (run N u s n).w i j = 0 := by
  induction n with
  | zero => exact ⟨ha, hw⟩
  | succ n ih =>
    obtain ⟨h, w⟩ := ih (fun t ht => hu t (Nat.lt_succ_of_lt ht))
    have low := hu n (Nat.lt_succ_self n)
    rw [run]
    constructor
    · simp [step, drive, w, total_zero N.nodes, Nat.not_le.mpr low]
    · intro i
      simp [step, h, w]

/-- The two directions get the same update. In particular a blank network
cannot generate the asymmetric initial weights of the fan example. -/
theorem preserves_symmetry (N : Net V) (s : State V) (u : Nat → V → Nat)
    (h : ∀ i j, s.w i j = s.w j i) (n : Nat) (i j : V) :
    (run N u s n).w i j = (run N u s n).w j i := by
  induction n with
  | zero => exact h i j
  | succ n ih =>
    rw [run]
    by_cases e : i = j
    · subst j
      rfl
    · simp [step, e, Ne.symm e, ih, and_comm]

theorem fan_requires_a_different_start :
    ¬ ∃ (s : State Three) (u : Nat → Three → Nat) (n : Nat),
      (∀ i j, s.w i j = 0) ∧ (run fanNet u s n).w = fanStart.w := by
  rintro ⟨s,u,n,zero,he⟩
  have h := preserves_symmetry fanNet s u (by simp [zero]) n Three.x Three.z
  rw [he] at h
  exact (by decide : fanStart.w Three.x Three.z ≠ fanStart.w Three.z Three.x) h

/-- S is active and its internal inputs suffice now. No outside signals
or inputs from the rest of the network are counted in this test. -/
def Supports (N : Net V) (s : State V) (S : V → Bool) : Prop :=
  ∀ j, S j = true → s.act j = true ∧ s.w j j = 0 ∧
    N.threshold j ≤ sends N s.w S j

theorem supports_step {N : Net V} {s : State V} {S : V → Bool}
    (h : Supports N s S) (u : V → Nat) : Supports N (step N u s) S := by
  intro j hj
  obtain ⟨aj, wj, enough⟩ := h j hj
  refine ⟨?_, by simp [step], ?_⟩
  · rw [active_next_iff, drive]
    apply Nat.le_trans enough
    apply Nat.le_trans _ (Nat.le_add_left _ _)
    apply total_mono
    intro i
    cases hi : S i
    · simp
    · simp [(h i hi).1]
  · apply Nat.le_trans enough
    apply total_mono
    intro i
    by_cases hi : S i = true
    · by_cases e : i = j
      · subst i
        simp [wj]
      · simp [hi, together_strengthens N u s e (h i hi).1 aj]
    · simp [hi]

theorem supports_forever {N : Net V} {s : State V} {S : V → Bool}
    (h : Supports N s S) (u : Nat → V → Nat) (n : Nat) :
    Supports N (run N u s n) S := by
  induction n with
  | zero => exact h
  | succ n ih => exact supports_step ih (u n)

theorem internal_weight {N : Net V} {s : State V} {S : V → Bool}
    (h : Supports N s S) (u : Nat → V → Nat) {i j : V} (e : i ≠ j)
    (hi : S i = true) (hj : S j = true) (n : Nat) :
    (run N u s n).w i j = s.w i j + n * N.gain := by
  induction n with
  | zero => simp [run]
  | succ n ih =>
    have H := supports_forever h u n
    rw [run, together_strengthens N _ _ e (H i hi).1 (H j hj).1, ih,
        Nat.succ_mul, Nat.add_assoc]

/-- Permanently remove all but two distinct nodes. Keep their activities,
thresholds, mutual weights and learning parameters. Self-weights are zero. -/
def pairNet (N : Net V) (i j : V) : Net Two :=
  ⟨[p,q], fun k => if k = p then N.threshold i else N.threshold j, N.gain, N.fade⟩

def pairState (s : State V) (i j : V) : State Two :=
  ⟨fun a b => if a = b then 0 else if a = p then s.w i j else s.w j i,
   fun a => if a = p then s.act i else s.act j⟩

def Both (s : State Two) : Prop := s.act p = true ∧ s.act q = true

omit [DecidableEq V] in
/-- An exact test for both nodes staying on continuously after isolation. -/
theorem pair_criterion (N : Net V) (s : State V) (i j : V) :
    (∀ m, Both (run (pairNet N i j) never (pairState s i j) m)) ↔
      (s.act i = true ∧ s.act j = true ∧
       N.threshold i ≤ s.w j i ∧ N.threshold j ≤ s.w i j) := by
  constructor
  · intro h
    obtain ⟨hi,hj⟩ := h 0
    change s.act i = true at hi
    change s.act j = true at hj
    have H := h 1
    simp [Both, run, step, drive, total, pairNet, pairState, never, hi, hj] at H
    exact ⟨hi,hj,H⟩
  · rintro ⟨hi,hj,wi,wj⟩
    have H : Supports (pairNet N i j) (pairState s i j) (fun _ => true) := by
      intro k _
      cases k <;> simp [pairState, pairNet, sends, total, hi, hj, wi, wj]
    intro m
    have hm := supports_forever H never m
    exact ⟨(hm p rfl).1,(hm q rfl).1⟩

/-- If S supports itself, an arbitrary pair cut out after n steps remains
continuously active exactly when each mutual weight has reached its threshold. -/
theorem isolate_iff {N : Net V} {s : State V} {S : V → Bool}
    (h : Supports N s S) (u : Nat → V → Nat) {i j : V} (e : i ≠ j)
    (hi : S i = true) (hj : S j = true) (n : Nat) :
    (∀ m, Both (run (pairNet N i j) never (pairState (run N u s n) i j) m)) ↔
      N.threshold i ≤ s.w j i + n * N.gain ∧
      N.threshold j ≤ s.w i j + n * N.gain := by
  have H := supports_forever h u n
  rw [pair_criterion, internal_weight h u e hi hj, internal_weight h u (Ne.symm e) hj hi]
  simp [(H i hi).1, (H j hj).1]

/-- Positive uncapped gain makes any such pair sufficient in finite time. -/
theorem eventual_pair {N : Net V} {s : State V} {S : V → Bool}
    (h : Supports N s S) (u : Nat → V → Nat) {i j : V} (e : i ≠ j)
    (hi : S i = true) (hj : S j = true) (g : 0 < N.gain) :
    ∃ t, ∀ n ≥ t, ∀ m,
      Both (run (pairNet N i j) never (pairState (run N u s n) i j) m) := by
  refine ⟨max (N.threshold i) (N.threshold j), ?_⟩
  intro n hn
  apply (isolate_iff h u e hi hj n).2
  have H := Nat.mul_le_mul_left n g
  omega

/-! ## A new pair after the input ends -/

inductive Four | A | B | C | D
  deriving DecidableEq

open Four

def net (fade : Nat) : Net Four := ⟨[A,B,C,D], fun _ => 4, 2, fade⟩

def blank : State Four := ⟨fun _ _ => 0, fun _ => false⟩

def input : Nat → Four → Nat
  | 0, C | 0, D | 1, A | 1, C | 1, D | 2, B | 2, C | 2, D => 4
  | _, _ => 0

theorem no_more_input (t : Nat) (ht : 3 ≤ t) (i : Four) : input t i = 0 := by
  match t with
  | 0 | 1 | 2 => omega
  | _ + 3 => rfl

/-- States with C,D active. The two links from A to C,D have equal
weight, likewise for B, and each weight is shared in both directions. -/
def scene (a b : Bool) (ab ac bc cd : Nat) : State Four where
  act i := match i with | A => a | B => b | _ => true
  w i j := match i,j with
    | A,B | B,A => ab
    | A,C | A,D | C,A | D,A => ac
    | B,C | B,D | C,B | D,B => bc
    | C,D | D,C => cd
    | _,_ => 0

def frame : Nat → State Four
  | 0 => blank
  | 1 => scene false false 0 0 0 0
  | 2 => scene true  false 0 0 0 2
  | 3 => scene false true  0 2 0 4
  | 4 => scene true  false 0 1 2 6
  | 5 => scene false true  0 3 1 8
  | 6 => scene true  false 0 2 3 10
  | 7 => scene true  true  0 4 2 12
  | 8 => scene true  true  2 6 4 14
  | _ => scene true  true  4 8 6 16

private theorem state_eq {s t : State Four}
    (hw : ∀ i j, s.w i j = t.w i j) (ha : ∀ i, s.act i = t.act i) : s = t := by
  have w := funext (fun i => funext (hw i))
  have a := funext ha
  cases s
  cases t
  simp_all

/-- Each row is checked against the actual simultaneous update. -/
theorem trace (t : Nat) (ht : t ≤ 9) :
    run (net 1) input blank t = frame t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [run, ih (by omega)]
    have cases_t : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 ∨ t = 4 ∨ t = 5 ∨
        t = 6 ∨ t = 7 ∨ t = 8 := by omega
    rcases cases_t with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
      exact state_eq (by intro i j; cases i <;> cases j <;> rfl)
        (by intro i; cases i <;> rfl)

/-- C and D can jointly re-activate A at withdrawal. Neither suffices alone. -/
theorem joint_start : Emergent (net 1) (run (net 1) input blank 3).w A C D := by
  rw [trace 3 (by decide)]
  unfold Emergent
  decide

/-- At step 7, all four are on, A and B have no link and the whole group
already supplies every next activation from inside. -/
theorem meeting : Supports (net 1) (run (net 1) input blank 7) (fun _ => true) ∧
    (run (net 1) input blank 7).w A B = 0 := by
  rw [trace 7 (by decide)]
  exact ⟨by intro j _; cases j <;> decide, rfl⟩

private theorem same_pair (i j : Four) : pairNet (net 1) i j = loopNet := by
  unfold pairNet loopNet
  congr 1
  funext k
  cases k <;> rfl

/-- Starting at the first meeting, keep everyone for n more steps, then
remove C and D. The remaining pair stays active precisely for n ≥ 2. -/
theorem earliest_cut_after_meeting (n : Nat) :
    (∀ m, Both (run loopNet never
      (pairState (run (net 1) (fun _ _ => 0) (run (net 1) input blank 7) n) A B) m)) ↔
      2 ≤ n := by
  have H := isolate_iff meeting.1 (fun _ _ => 0) (i := A) (j := B)
    (by decide) rfl rfl n
  rw [trace 7 (by decide)] at H ⊢
  rw [same_pair] at H
  refine H.trans ?_
  change (4 ≤ 0 + n * 2 ∧ 4 ≤ 0 + n * 2) ↔ _
  omega

def cut (t : Nat) := pairState (run (net 1) input blank t) A B

theorem no_earlier_meeting (t : Nat) (ht : t < 7) :
    ¬ Both (cut t) ∧ (cut t).w p q = 0 := by
  unfold cut
  rw [trace t (by omega)]
  have cases_t : t = 0 ∨ t = 1 ∨ t = 2 ∨ t = 3 ∨ t = 4 ∨ t = 5 ∨ t = 6 := by omega
  rcases cases_t with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> unfold Both <;> decide

/-- Count unordered pairs that would stay continuously active on their own.
The Boolean test is equivalent to that all-time property by pair_criterion. -/
def ready (s : State Four) (ij : Four × Four) : Bool :=
  let (i,j) := ij
  s.act i && s.act j && decide (4 ≤ s.w i j) && decide (4 ≤ s.w j i)

theorem ready_iff (s : State Four) (i j : Four) :
    ready s (i,j) = true ↔ ∀ m, Both (run loopNet never (pairState s i j) m) := by
  have H := pair_criterion (net 1) s i j
  rw [← same_pair i j, H]
  simp [net, ready, and_assoc, and_left_comm, and_comm]

def autonomousPairs (t : Nat) :=
  [(A,B), (A,C), (A,D), (B,C), (B,D), (C,D)].filter (ready (run (net 1) input blank t))

theorem pairs_over_time :
    autonomousPairs 7 = [(A,C), (A,D), (C,D)] ∧
    autonomousPairs 8 = [(A,C), (A,D), (B,C), (B,D), (C,D)] ∧
    autonomousPairs 9 = [(A,B), (A,C), (A,D), (B,C), (B,D), (C,D)] := by
  unfold autonomousPairs
  rw [trace 7 (by decide), trace 8 (by decide), trace 9 (by decide)]
  decide

theorem late_cut_survives (m : Nat) : Both (run loopNet never (cut 9) m) := by
  unfold cut
  rw [← same_pair A B]
  refine (pair_criterion (net 1) _ A B).2 ?_ m
  rw [trace 9 (by decide)]
  decide

def silent (s : State Two) : Prop := ∀ i, s.act i = false

theorem stays_silent (s : State Two) (h : silent s) (n : Nat) :
    silent (run loopNet never s n) := by
  induction n with
  | zero => exact h
  | succ n ih =>
    intro i
    rw [run]
    cases he : (step loopNet (never n) (run loopNet never s n)).act i with
    | false => rfl
    | true =>
      have bad := (quiet_network_needs_input loopNet _ (never n) i ih).1 he
      change 4 ≤ 0 at bad
      omega

/-- Erase just the mutual link of the isolated pair. -/
def erase (s : State Two) : State Two := {s with w := fun _ _ => 0}

theorem early_or_erased_silent (s : State Two)
    (hs : s = cut 7 ∨ s = cut 8 ∨ s = erase (cut 9)) (m : Nat) :
    silent (run loopNet never (step loopNet (never 0) s) m) := by
  apply stays_silent
  unfold cut at hs
  rw [trace 7 (by decide), trace 8 (by decide), trace 9 (by decide)] at hs
  rcases hs with rfl|rfl|rfl <;> intro i <;> cases i <;> rfl

/-- If A to B alone is reset at the late cut, one update rebuilds it
only to 2. B misses one activation, then both are silent. -/
def eraseForward (s : State Two) : State Two :=
  {s with w := fun i j => if i = p ∧ j = q then 0 else s.w i j}

theorem one_direction_matters (m : Nat) :
    silent (run loopNet never (run loopNet never (eraseForward (cut 9)) 2) m) := by
  apply stays_silent
  unfold cut
  rw [trace 9 (by decide)]
  intro i
  cases i <;> rfl

/-- While C and D remain, both directions can be reset and all four stay on. -/
def eraseAB (s : State Four) : State Four :=
  {s with w := fun i j =>
    if (i = A ∧ j = B) ∨ (i = B ∧ j = A) then 0 else s.w i j}

theorem dispensable_with_support (m : Nat) (i : Four) :
    (run (net 1) (fun _ _ => 0) (eraseAB (run (net 1) input blank 9)) m).act i = true := by
  rw [trace 9 (by decide)]
  have H : Supports (net 1) (eraseAB (frame 9)) (fun _ => true) := by
    intro j _
    cases j <;> decide
  exact (supports_forever H _ m i rfl).1

/-! ## Matched control. Change fade from 1 to 2 only. -/

private theorem b_to_a (w : Nat) (h : 4 ≤ w) :
    step (net 2) (fun _ => 0) (scene false true 0 2 0 w) =
    scene true false 0 0 2 (w + 2) := by
  apply state_eq
  · intro i j
    cases i <;> cases j <;> rfl
  · intro i
    cases i <;> simp [step, drive, scene, net, total] <;> omega

private theorem a_to_b (w : Nat) (h : 4 ≤ w) :
    step (net 2) (fun _ => 0) (scene true false 0 0 2 w) =
    scene false true 0 2 0 (w + 2) := by
  apply state_eq
  · intro i j
    cases i <;> cases j <;> rfl
  · intro i
    cases i <;> simp [step, drive, scene, net, total] <;> omega

theorem same_at_withdrawal : run (net 2) input blank 3 = run (net 1) input blank 3 := by
  rw [trace 3 (by decide)]
  exact state_eq (by intro i j; cases i <;> cases j <;> rfl) (by intro i; cases i <;> rfl)

/-- C and D keep going and A and B alternate forever. They never meet. -/
theorem alternate (n : Nat) :
    run (net 2) input blank (3 + 2 * n) = scene false true 0 2 0 (4 + 4 * n) ∧
    run (net 2) input blank (3 + 2 * n + 1) = scene true false 0 0 2 (6 + 4 * n) := by
  have st (t : Nat) (h : 3 ≤ t) : input t = fun _ => 0 :=
    funext (no_more_input t h)
  induction n with
  | zero =>
    simp only [Nat.mul_zero, Nat.add_zero]
    have h := same_at_withdrawal.trans (trace 3 (by decide))
    refine ⟨h, ?_⟩
    rw [run, h, st 3 (by decide)]
    exact b_to_a 4 (by decide)
  | succ n ih =>
    have e : 3 + 2 * (n + 1) = 3 + 2 * n + 1 + 1 := by omega
    have H : run (net 2) input blank (3 + 2 * (n + 1)) =
        scene false true 0 2 0 (4 + 4 * (n + 1)) := by
      rw [e, run, ih.2, st _ (by omega), a_to_b _ (by omega)]
      congr 1
      omega
    refine ⟨H, ?_⟩
    rw [run, H, st _ (by omega), b_to_a _ (by omega)]
    congr 1
    omega

#print axioms unseeded
#print axioms preserves_symmetry
#print axioms fan_requires_a_different_start
#print axioms supports_step
#print axioms supports_forever
#print axioms internal_weight
#print axioms pair_criterion
#print axioms isolate_iff
#print axioms eventual_pair
#print axioms no_more_input
#print axioms trace
#print axioms joint_start
#print axioms meeting
#print axioms earliest_cut_after_meeting
#print axioms no_earlier_meeting
#print axioms ready_iff
#print axioms pairs_over_time
#print axioms late_cut_survives
#print axioms stays_silent
#print axioms early_or_erased_silent
#print axioms one_direction_matters
#print axioms dispensable_with_support
#print axioms same_at_withdrawal
#print axioms alternate

end RenewalAudit
