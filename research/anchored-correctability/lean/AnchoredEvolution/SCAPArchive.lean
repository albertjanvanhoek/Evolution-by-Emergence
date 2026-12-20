import AnchoredEvolution.SCAPRun

/-!
# An archive, a laboratory and a successor (D111)

A durable fact is a binary answer about a fixed world. Seat false has k
inherited answers. Seat true can test the next g questions. The seats can
exchange evidence once their two links have been re-established. Measure
capacity at the desk by which questions it can answer in *every* world.
-/

namespace Anchored.SCAP.Archive
open Network Persistence CumulativeReproduction Clock

abbrev Bits := Nat → Bool
def anyWorld : Content Bits := fun _ => True
def wires (a b : Bool) := a ≠ b
def available (trained : Bool) (delay t : Nat) (_ _ : Bool) :=
  trained = true ∧ delay ≤ t
def links (trained : Bool) (delay : Nat) := active wires (available trained delay)
def unchanged (_ _ : Bool) : Channel Bits := id

def archive (k : Nat) (w : Bits) : Bits := fun i => if i < k then w i else false

def reading (k g : Nat) (i : Bool) (w : Bits) : Bits :=
  if i then archive g (fun j => w (k+j)) else archive k w

def school (k g : Nat) (trained : Bool) (delay D : Nat) : Cohort Bits Bool Bits :=
  ⟨reading k g, links trained delay, D, false⟩

abbrev ready (trained : Bool) (delay D : Nat) := trained = true ∧ delay < D

def width (k g : Nat) (trained : Bool) (delay D : Nat) :=
  k + if ready trained delay D then g else 0

def output (k g : Nat) (trained : Bool) (delay D : Nat) (w : Bits) :=
  pool anyWorld (links trained delay) unchanged (reading k g) w D false

variable {k g i delay D : Nat} {trained : Bool}

theorem connected : StronglyConnected wires := by
  intro i j
  by_cases e : i = j
  · subst j; exact .refl _
  · exact Reach.single e

theorem on_time (delay : Nat) : RepairWithin (available true delay) wires delay := by
  intro t i j _
  exact ⟨t+delay, by omega, by omega, rfl, by omega⟩

theorem exact_links : Exact anyWorld (links trained delay) unchanged :=
  fun _ _ _ _ => faithful_id anyWorld

/-- Two directed links cost one each. Delay is the earliest exchange time. -/
theorem satisfies (k g delay : Nat) (w : Bits) :
    Invariant wires (available true delay) anyWorld unchanged
      (fun i t => pool anyWorld (links true delay) unchanged (reading k g) w t i)
      (fun _ _ => joint anyWorld (reading k g) w) ⟨2,0,1⟩ 2 delay :=
  pool_invariant connected (fun _ _ _ => faithful_id _) (on_time delay)
    (by unfold Ledger.Affordable; decide) _ _

theorem time_order {I : Type} {E : Nat → I → I → Prop} {s t : Nat} {a b : I}
    (h : TReach E a b s t) : s ≤ t := by
  induction h with
  | here le => exact le
  | wait _ ih | hop _ _ ih => omega

theorem crossing {s : Nat} {a b : Bool} (h : TReach (links trained delay) a b s D)
    (ne : a ≠ b) : ready trained delay D := by
  induction h with
  | here _ => exact False.elim (ne rfl)
  | wait _ ih => exact ih ne
  | hop e hr _ =>
    have := time_order hr
    exact ⟨e.2.1, Nat.lt_of_le_of_lt e.2.2 this⟩

theorem arrives :
    TReach (links trained delay) true false 0 D ↔ ready trained delay D := by
  refine ⟨fun h => crossing h (by decide), ?_⟩
  rintro ⟨ht,hd⟩
  exact treach_wait_until (s := delay) (.hop ⟨by unfold wires; decide,ht,Nat.le_refl _⟩ (.here hd)) delay 0
    (by omega)

theorem known (hi : i < width k g trained delay D) :
    (school k g trained delay D).able anyWorld (fun w => w i) := by
  intro u v _ _ he
  by_cases a : i < k
  · have eq := congrFun (he false (.here (Nat.zero_le _))) i
    simpa [school, reading, archive, a] using eq
  · unfold width at hi
    split at hi
    next ht =>
      have eq := congrFun (he true (arrives.mpr ht)) (i-k)
      have e : k+(i-k) = i := by omega
      have b : i-k < g := by omega
      simpa [school, reading, archive, b, e] using eq
    next => omega

def dark : Bits := fun _ => false
def flash (i : Nat) : Bits := fun j => decide (i = j)

/-- An explicit rival world differs only at the unreported question.
The two can require different actions even with identical old archives. -/
theorem blind (hi : width k g trained delay D ≤ i) :
    (school k g trained delay D).indist dark (flash i) := by
  intro a r
  funext j
  unfold width at hi
  cases a with
  | false =>
    by_cases hj : j < k
    · have h : i ≠ j := by omega
      simp [school,reading,archive,hj,flash,dark,h]
    · simp [school,reading,archive,hj]
  | true =>
    have hr : ready trained delay D := arrives.mp r
    rw [if_pos hr] at hi
    by_cases hj : j < g
    · have h : i ≠ k+j := by omega
      simp [school,reading,archive,hj,flash,dark,h]
    · simp [school,reading,archive,hj]

theorem question_iff :
    (school k g trained delay D).able anyWorld (fun w => w i) ↔
      i < width k g trained delay D := by
  refine ⟨fun h => ?_, known⟩
  apply Nat.lt_of_not_ge
  intro le
  have e := h dark (flash i) trivial trivial (blind le)
  simp [dark,flash] at e

theorem actual_answer_iff :
    Solves anyWorld (output k g trained delay D) (fun w => w i) ↔
      i < width k g trained delay D :=
  (pool_optimal exact_links (fun w => w i)).trans question_iff

/-- The answer to a new question can itself select between keeping and
changing a protocol. The payoffs instantiate the six-service pair in D110. -/
def services (change needed : Bool) : Nat :=
  if change then (if needed then 8 else 4) else 6

theorem optimal_iff (change needed : Bool) :
    (∀ act, services act needed ≤ services change needed) ↔ change = needed := by
  cases change <;> cases needed <;> decide

theorem protocol_choice_iff :
    (∃ choose : Content Bits → Bool, ∀ w : Bits, ∀ act,
      services act (w i) ≤ services (choose (output k g trained delay D w)) (w i)) ↔
      i < width k g trained delay D := by
  rw [← actual_answer_iff]
  constructor
  · rintro ⟨f,h⟩
    exact ⟨f,fun w _ => (optimal_iff _ _).mp (h w)⟩
  · rintro ⟨f,h⟩
    exact ⟨f,fun w => (optimal_iff _ _).mpr (h w trivial)⟩

/-- One complete file for the next cohort. The decoder sees only the
delivered record. It uses no private access to the true world. -/
noncomputable def write (n : Nat) (r : Content Bits) : Bits := by
  classical
  exact fun i => decide (i < n ∧ ∃ v, r v ∧ v i = true)

theorem pass_on (w : Bits) (k g : Nat) (trained : Bool) (delay D : Nat) :
    write (width k g trained delay D) (output k g trained delay D w) =
      archive (width k g trained delay D) w := by
  funext i
  have iff : (∃ v, output k g trained delay D w v ∧ v i = true) →
      i < width k g trained delay D → w i = true := by
    rintro ⟨v,hv,ht⟩ hi
    exact (known hi w v trivial trivial ((pool_iff exact_links).mp hv).2).trans ht
  have self : output k g trained delay D w w := honest_survives exact_links trivial _ _ _
  by_cases hi : i < width k g trained delay D
  · cases e : w i with
    | true =>
      have h : ∃ v, output k g trained delay D w v ∧ v i = true := ⟨w,self,e⟩
      simp [archive,write,hi,h,e]
    | false =>
      have h : ¬∃ v, output k g trained delay D w v ∧ v i = true := by
        intro h
        have := iff h hi
        simp [e] at this
      simp [archive,write,hi,h,e]
  · simp [archive,write,hi]

theorem inherits (w : Bits) (kept : Nat) (h : kept ≤ width k g trained delay D) :
    archive kept (write (width k g trained delay D) (output k g trained delay D w)) =
      archive kept w := by
  rw [pass_on]
  funext i
  by_cases hi : i < kept
  · simp [archive,hi,Nat.lt_of_lt_of_le hi h]
  · simp [archive,hi]

end Anchored.SCAP.Archive
