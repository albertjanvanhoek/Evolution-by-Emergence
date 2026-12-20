import AnchoredEvolution.SCAPTransfer

/-!
# A synchronous correction process on one clock (D111)

The opening challenge and the final revision each take a step. Each intervening
step is one simultaneous exchange on all active baseline edges. It also counts
when every link is down. The cost of this batch is charged as one unit. This
models a reserved round for one review, with no bound on its message size.
-/

namespace Anchored.SCAP.Clock
open Persistence Network Operational Realization CumulativeReproduction UnifiedTracking
open LearningConstitution

variable {I W S A : Type}

inductive Phase (I W : Type)
  | ready (data : I → Content W)
  | review (time : Nat) (data : I → Content W)
  | filed (time : Nat) (answer : Content W)

inductive Move (E : Nat → I → I → Prop) (ch : I → I → Channel W) (b : I) :
    Phase I W → Verb I I Unit → Phase I W → Prop
  | start (x) : Move E ch b (.ready x) (.challenge b b) (.review 0 x)
  | exchange (t x) : Move E ch b (.review t x) (.presentEvidence b ())
      (.review (t+1) (tick E ch t x))
  | commit (t x) : Move E ch b (.review t x) (.revise b) (.filed t (x b))

/-- The seat b calls a review and files its own local result. It cannot
read out another seat's private state in the final step. -/
def process (E : Nat → I → I → Prop) (ch : I → I → Channel W) (b : I) :
    Process I (Phase I W) I Unit I where
  step := Move E ch b
  cost := fun _ _ _ => 1
  affected := fun _ _ => True
  sharedClaim := fun _ i => i = b
  excluded := fun _ _ => False
  groundsForReview := fun _ _ => True
  sameStanding := fun _ _ _ => True
  restricts := fun _ i j => i = j
  claimOf := id

variable {C : Content W} {E : Nat → I → I → Prop} {ch : I → I → Channel W}
  {read : I → W → S} {b : I} {w : W} {D : Nat}

theorem waves (C : Content W) (E : Nat → I → I → Prop) (ch : I → I → Channel W)
    (read : I → W → S) (w : W) (b : I) (s n : Nat) :
    (process E ch b).Run (.review s (pool C E ch read w s))
      (.review (s+n) (pool C E ch read w (s+n))) n n := by
  induction n generalizing s with
  | zero => exact .nil _
  | succ n ih =>
    rw [show s + (n+1) = s+1+n by omega]
    simpa only [Nat.add_comm 1 n] using
      (show (process E ch b).Run _ _ (n+1) (1+n) from
        Process.Run.cons (Move.exchange s (pool C E ch read w s)) (ih (s+1)))

theorem review_run (C : Content W) (E : Nat → I → I → Prop) (ch : I → I → Channel W)
    (read : I → W → S) (w : W) (b : I) (D : Nat) :
    (process E ch b).Run (.ready (pool C E ch read w 0))
      (.filed D (pool C E ch read w D b)) (D+2) (D+2) := by
  have go : ∀ s n, (process E ch b).Run (.review s (pool C E ch read w s))
      (.filed (s+n) (pool C E ch read w (s+n) b)) (n+1) (n+1) := by
    intro s n
    induction n generalizing s with
    | zero => exact .cons (Move.commit _ _) (.nil _)
    | succ n ih =>
      rw [show s + (n+1) = s+1+n by omega]
      simpa only [Nat.add_comm 1 (n+1)] using
        (show (process E ch b).Run _ _ (n+1+1) (1+(n+1)) from
          Process.Run.cons (Move.exchange s (pool C E ch read w s)) (ih (s+1)))
  have h := go 0 D
  rw [Nat.zero_add] at h
  simpa only [Nat.add_comm 1 (D+1)] using
    (show (process E ch b).Run _ _ (D+2) (1+(D+1)) from
      Process.Run.cons (Move.start _) h)

theorem review_within (C : Content W) (E : Nat → I → I → Prop) (ch : I → I → Channel W)
    (read : I → W → S) (w : W) (b : I) (D : Nat) :
    (process E ch b).CorrectionWithin (.ready (pool C E ch read w 0)) b b (D+2) (D+2) := by
  have h := waves C E ch read w b 0 D
  rw [Nat.zero_add] at h
  exact ⟨_,_,_,D,D,Move.start _,h,Move.commit _ _,Nat.le_refl _,by
    change 1 + D + 1 ≤ D + 2
    omega⟩

/-- All evidence jointly available to the group, for the fixed review. -/
def joint (C : Content W) (read : I → W → S) (w : W) : Content W :=
  fun v => C v ∧ ∀ a, read a w = read a v

/-- Build the five-part invariant with actual records of the update law.
No exclusion of a world compatible with the joint readings is allowed. -/
theorem pool_invariant {E₀ : I → I → Prop} {Et : Nat → I → I → Prop}
    {ℓ : Ledger} {items R : Nat} (conn : StronglyConnected E₀)
    (exactCh : ∀ i j, E₀ i j → FaithfulChannel C (ch i j))
    (repair : RepairWithin Et E₀ R) (budget : ℓ.Affordable items)
    (read : I → W → S) (w : W) :
    Invariant E₀ Et C ch (fun i t => pool C (active E₀ Et) ch read w t i)
      (fun _ _ => joint C read w) ℓ items R := by
  refine ⟨conn,exactCh,?_,repair,budget⟩
  intro i t v h
  exact (pool_iff (C := C) (E := active E₀ Et) (ch := ch)
    (fun _ j k e => exactCh j k e.1)).mpr ⟨h.1,fun j _ => h.2 j⟩

theorem finite_bound {E₀ : I → I → Prop} (conn : StronglyConnected E₀)
    (b : I) (R : Nat) (xs : List I) :
    ∃ D, ∀ i ∈ xs, ∃ m, ReachIn E₀ i b m ∧ m * (R+1) ≤ D := by
  induction xs with
  | nil => exact ⟨0, by simp⟩
  | cons i xs ih =>
    obtain ⟨D,hd⟩ := ih
    obtain ⟨m,hm⟩ := reach_counted (conn i b)
    refine ⟨D + m * (R+1),?_⟩
    intro j hj
    rcases List.mem_cons.mp hj with he | hj
    · subst j
      exact ⟨m,hm,by omega⟩
    · obtain ⟨n,hn,le⟩ := hd _ hj
      exact ⟨n,hn,by omega⟩

/-- One finite horizon works for every jointly determined task of this
seat. The process executes the pooling, a decision rule then reads its output.
SCAP pays baseline upkeep. Execution time and cost are separately visible. -/
theorem finite_scap {E₀ : I → I → Prop} {Et : Nat → I → I → Prop}
    {record evidence : I → Nat → Content W} {ℓ : Ledger} {items R : Nat}
    (h : Invariant E₀ Et C ch record evidence ℓ items R)
    (xs : List I) (all : ∀ i, i ∈ xs) (read : I → W → S) (b : I) :
    ∃ D, ℓ.Affordable items ∧
      (∀ w, (process (active E₀ Et) ch b).Run
        (.ready (pool C (active E₀ Et) ch read w 0))
        (.filed D (pool C (active E₀ Et) ch read w D b)) (D+2) (D+2)) ∧
      ∀ task : W → Bool,
        (∀ u v, C u → C v → (∀ i, read i u = read i v) → task u = task v) →
        Solves C (fun w => pool C (active E₀ Et) ch read w D b) task := by
  obtain ⟨D,paths⟩ := finite_bound h.connected b R xs
  exact ⟨D,h.affordable,fun w => review_run _ _ _ _ w _ _,
    fun _ hi => (scap_by_deadline h (fun i => paths i (all i)) hi).1⟩

end Anchored.SCAP.Clock
