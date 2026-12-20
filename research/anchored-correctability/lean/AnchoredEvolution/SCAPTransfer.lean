import AnchoredEvolution.SCAPClock
import AnchoredEvolution.CorrectionTransition

/-!
# Transmitting the ability to decide (D111)

The next cohort may use a different code, deadline, team and wiring.
Every binary decision transfers precisely when every old distinction still
reaches the decision by its deadline. This also supplies a temporal meaning
for effective routes in AnchorSafety.
-/

namespace Anchored.SCAP.Clock
open Persistence Network CorrectionTransition

variable {W I J S U A : Type}

/-- One decision seat, the readings held across the network, and the time
available to pool them. -/
structure Cohort (W I S : Type) where
  read : I → W → S
  links : Nat → I → I → Prop
  rounds : Nat
  seat : I

namespace Cohort

def indist (p : Cohort W I S) := Same p.links p.read p.rounds p.seat

def able (p : Cohort W I S) (C : Content W) (task : W → A) :=
  Can C p.links p.read p.rounds p.seat task

def refines (q : Cohort W J U) (C : Content W) (p : Cohort W I S) :=
  ∀ u v, C u → C v → q.indist u v → p.indist u v

def separatesNew (q : Cohort W J U) (C : Content W) (p : Cohort W I S) :=
  ∃ u v, C u ∧ C v ∧ p.indist u v ∧ ¬ q.indist u v

variable {C : Content W} {p : Cohort W I S} {q : Cohort W J U}

theorem passes (h : q.refines C p) {task : W → A} (old : p.able C task) :
    q.able C task := fun u v hu hv eq => old u v hu hv (h u v hu hv eq)

/-- Exhibit a task worth losing or gaining. Ask whether this source has
the same reading as it did in a chosen reference world. -/
theorem gain_iff :
    (∃ task : W → Bool, q.able C task ∧ ¬ p.able C task) ↔ q.separatesNew C p := by
  classical
  constructor
  · rintro ⟨task, yes, no⟩
    apply Classical.byContradiction
    intro h
    apply no
    intro u v hu hv e
    apply yes u v hu hv
    exact Classical.byContradiction (fun bad => h ⟨u,v,hu,hv,e,bad⟩)
  · rintro ⟨u,v,hu,hv,eq,ne⟩
    unfold indist Same at ne
    obtain ⟨i, bad⟩ := Classical.not_forall.mp ne
    obtain ⟨r, miss⟩ := Classical.not_imp.mp bad
    let task (x : W) := decide (q.read i u = q.read i x)
    refine ⟨task, ?_, ?_⟩
    · intro a b _ _ h
      simp only [task, h i r]
    · intro old
      have hh := old u v hu hv eq
      simp [task, miss] at hh

theorem transfer_iff :
    (∀ task : W → Bool, p.able C task → q.able C task) ↔ q.refines C p := by
  constructor
  · intro h u v hu hv he
    apply Classical.byContradiction
    intro miss
    obtain ⟨f, old, bad⟩ := gain_iff.mpr (show p.separatesNew C q from ⟨u,v,hu,hv,he,miss⟩)
    exact bad (h f old)
  · exact fun h _ => passes h

/-- It suffices to teach a way of recovering each old timely reading at
some timely source in the new organization. Both people and codes may change. -/
theorem teach
    (h : ∀ i, TReach p.links i p.seat 0 p.rounds →
      ∃ j, TReach q.links j q.seat 0 q.rounds ∧
        ∃ translate : U → S, ∀ w, C w → translate (q.read j w) = p.read i w) :
    q.refines C p := by
  intro u v hu hv eq i r
  obtain ⟨j, r', f, hf⟩ := h i r
  rw [← hf u hu, ← hf v hv, eq j r']

/-- No fixed interface or immutable carrier is required over generations. -/
theorem lineage {Role Code : Nat → Type} (g : (t : Nat) → Cohort W (Role t) (Code t))
    (h : ∀ n, (g (n+1)).refines C (g n)) {s t : Nat} (le : s ≤ t)
    {task : W → A} (hs : (g s).able C task) : (g t).able C task := by
  induction le with
  | refl => exact hs
  | step _ ih => exact passes (h _) ih

def state (p : Cohort W I S) (C : Content W) (K : Content W → Prop) :
    AnchorSafety.State W S I S where
  C := C
  obs := p.read p.seat
  msg := p.read
  eff := fun i => TReach p.links i p.seat 0 p.rounds
  K := K

theorem timed_correction (h : q.refines C p) (K : Content W → Prop) :
    CorrectionPreserving (p.state C K) (q.state C K) := by
  rintro a u v ⟨ha,hu,hv,hau,hav,_,he⟩
  have hp := h u v hu hv he
  exact ⟨ha,hu,hv,hau,hav,hp p.seat (.here (Nat.zero_le _)),hp⟩

/-- Unlike a witness that a particular answer was passed on, every link
to every possible sole reporter must be timely for this universal promise. -/
theorem all_reporters_iff [DecidableEq I] (E : Nat → I → I → Prop) (D : Nat) :
    (∀ a b : I, Can (fun _ => True) E (fun i (w : Bool) => if i = a then w else false)
      D b id) ↔ ∀ a b, TReach E a b 0 D := by
  constructor
  · intro all a b
    apply Classical.byContradiction
    intro cut
    have e := all a b false true trivial trivial (by
      intro i r
      have ne : i ≠ a := by rintro rfl; exact cut r
      simp [ne])
    contradiction
  · intro all a b u v _ _ he
    simpa using he a (all a b)

end Cohort
end Anchored.SCAP.Clock
