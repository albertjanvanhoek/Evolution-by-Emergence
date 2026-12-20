import AnchoredEvolution.SCAPArchive

/-!
# Paying to pass on a correction process (D111)

The reusable method is the know-how to recreate two working directions
of correction. A cohort may inherit that know-how, buy it back, or let it
lapse. No team or physical link is immortal. The ledger pays for copied
answers, re-establishing the organization and fresh tests out of one budget.
-/

namespace Anchored.SCAP.Succession
open CumulativeReproduction Archive Clock Network

structure Stock where
  known : Nat
  method : Bool
  deriving DecidableEq, Repr

structure Terms where
  ledger : Ledger
  test : Nat
  rebuild : Nat
  delay : Nat
  rounds : Nat
  slots : Nat → Nat

structure Plan where
  keep : Nat
  teach : Bool
  tests : Nat
  deriving DecidableEq, Repr

def cash (e : Terms) (s : Stock) := e.ledger.B0 + e.ledger.eta * s.known

/-- Two directed links at unit upkeep, as in Archive.satisfies. Missing
know-how costs extra to reconstruct. A decision to skip does not pay it. -/
def renewal (e : Terms) (s : Stock) := 2 + if s.method then 0 else e.rebuild

def cost (e : Terms) (s : Stock) (p : Plan) :=
  e.ledger.mu * p.keep + (if p.teach then renewal e s else 0) + e.test * p.tests

def Fits (e : Terms) (s : Stock) (p : Plan) :=
  p.keep ≤ s.known ∧ p.tests ≤ e.slots s.known ∧ cost e s p ≤ cash e s

/-- Tests begin with the first question missing after copying. Skipping
an old answer may require testing it again. The method is passed on even
when this review finishes late, if the cohort paid to teach it. -/
def next (e : Terms) (p : Plan) : Stock :=
  ⟨width p.keep p.tests p.teach e.delay e.rounds, p.teach⟩

def Delivered (e : Terms) (p : Plan) (n : Nat) :=
  ∀ i < n, Solves anyWorld (output p.keep p.tests p.teach e.delay e.rounds)
    (fun w => w i)

/-- Existence of a funded plan that answers every question below the target
in every world. This quantifies over all plans in the stated technology. -/
def Possible (e : Terms) (s : Stock) (n : Nat) :=
  ∃ p, Fits e s p ∧ Delivered e p n

def copyOnly (s : Stock) : Plan := ⟨s.known, false, 0⟩
def transmit (s : Stock) (r : Nat) : Plan := ⟨s.known, true, r⟩

variable {e : Terms} {s : Stock} {p : Plan} {n r : Nat}

theorem delivered_iff : Delivered e p n ↔ n ≤ (next e p).known := by
  constructor
  · intro h
    apply Nat.le_of_not_gt
    intro lt
    exact (Nat.lt_irrefl _) (actual_answer_iff.mp (h _ lt))
  · intro h i hi
    exact actual_answer_iff.mpr (Nat.lt_of_lt_of_le hi h)

theorem copy_next (e : Terms) (s : Stock) :
    next e (copyOnly s) = ⟨s.known, false⟩ := by
  simp [next,copyOnly,width,ready]

theorem teaching_next (s : Stock) (r : Nat) (ht : e.delay < e.rounds) :
    next e (transmit s r) = ⟨s.known + r, true⟩ := by
  simp [next,transmit,width,ready,ht]

theorem slot_bound (h : Fits e s p) :
    (next e p).known ≤ s.known + e.slots s.known := by
  obtain ⟨hk,ht,_⟩ := h
  simp only [next,width]
  split <;> omega

/-- A proof independent of the arrangement of costs. If more questions
are answered, some new evidence actually reached the desk by the cutoff. -/
theorem growth_needs_transfer (h : Fits e s p) (hr : 0 < r)
    (gain : Delivered e p (s.known + r)) :
    p.teach = true ∧ e.delay < e.rounds ∧ r ≤ p.tests := by
  have b := h.1
  have a := delivered_iff.mp gain
  simp only [next,width] at a
  split at a
  next timely => exact ⟨timely.1,timely.2,by omega⟩
  next => omega

/-- Copying an existing fact costs no more than retesting it. -/
theorem lower_cost (price : e.ledger.mu ≤ e.test) (h : Fits e s p)
    (gain : Delivered e p (s.known + r)) :
    e.ledger.mu * s.known + e.test * r ≤ e.ledger.mu * p.keep + e.test * p.tests := by
  have b := h.1
  have a := delivered_iff.mp gain
  have t : s.known - p.keep + r ≤ p.tests := by
    simp only [next,width] at a
    split at a <;> omega
  have x := Nat.mul_le_mul_left e.test t
  rw [Nat.mul_add] at x
  have y := Nat.mul_le_mul_right (s.known - p.keep) price
  rw [Nat.mul_sub] at y
  omega

theorem copy_fits_iff : Fits e s (copyOnly s) ↔ e.ledger.Affordable s.known := by
  simp [Fits,copyOnly,cost,cash,Ledger.Affordable]

/-- Exact maintenance threshold for the catalogue alone. -/
theorem maintain_iff (price : e.ledger.mu ≤ e.test) :
    Possible e s s.known ↔ e.ledger.Affordable s.known := by
  constructor
  · rintro ⟨p,h,hp⟩
    have low := lower_cost (r := 0) price h hp
    have high := h.2.2
    unfold cost cash at high
    unfold Ledger.Affordable
    simp only [Nat.mul_zero] at low
    omega
  · intro ok
    exact ⟨copyOnly s,copy_fits_iff.mpr ok,delivered_iff.mpr (by simp only [copy_next,Nat.le_refl])⟩

theorem transmit_fits_iff : Fits e s (transmit s r) ↔
    r ≤ e.slots s.known ∧
      e.ledger.mu * s.known + renewal e s + e.test * r ≤ cash e s := by
  simp [Fits,cost,transmit]

/-- Necessary and sufficient conditions for preserving the old repertoire
and acquiring at least r new answers, for r positive. -/
theorem increase_iff (price : e.ledger.mu ≤ e.test) (hr : 0 < r) :
    Possible e s (s.known+r) ↔
      e.delay < e.rounds ∧ r ≤ e.slots s.known ∧
      e.ledger.mu * s.known + renewal e s + e.test * r ≤ cash e s := by
  constructor
  · rintro ⟨p,h,hp⟩
    obtain ⟨teach,timely,tests⟩ := growth_needs_transfer h hr hp
    have low := lower_cost price h hp
    have high := h.2.2
    simp only [cost,teach,if_true] at high
    exact ⟨timely,Nat.le_trans tests h.2.1,by omega⟩
  · rintro ⟨timely,slots,budget⟩
    refine ⟨transmit s r,transmit_fits_iff.mpr ⟨slots,budget⟩,delivered_iff.mpr ?_⟩
    simp only [teaching_next s r timely,Nat.le_refl]

/-- Both present stocks have n answers. Rebuilding the lost method is
precisely what separates their attainable futures in this price interval. -/
theorem hidden_option (price : e.ledger.mu ≤ e.test) (hr : 0 < r) :
    (Possible e ⟨n,true⟩ (n+r) ∧ ¬ Possible e ⟨n,false⟩ (n+r)) ↔
      e.delay < e.rounds ∧ r ≤ e.slots n ∧
      e.ledger.mu*n + 2 + e.test*r ≤ e.ledger.B0 + e.ledger.eta*n ∧
      e.ledger.B0 + e.ledger.eta*n < e.ledger.mu*n + 2 + e.test*r + e.rebuild := by
  have x := increase_iff (s := ⟨n,true⟩) price hr
  have y := increase_iff (s := ⟨n,false⟩) price hr
  simp only [cash,renewal,if_true,Bool.false_eq_true,if_false] at x y
  rw [x,y]
  omega

end Anchored.SCAP.Succession
