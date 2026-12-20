import CumulativeAccessibility.CapacityClock

/-!
# Can a capacity clock keep accelerating? (D110)

An infinite grid supplies a target for every pair of nonnegative indices.
An edge increments one index by one. The parallel frontier is determined by
the graph. Its financing is a separate assumption.

One permanent external work slot plus one net slot supplied by each retained
function is sufficient here. The example says nothing about whether an actual
economy can keep supplying such work or distinct targets forever.
-/

namespace CumulativeAccessibility.CapacityClock.Growth

open Finset

/-- For integer counts, H consecutive strict increases require at least H
additional slots at the end, even on an infinite catalogue. -/
theorem required_slots (v : ℕ → ℕ) (H k : ℕ)
    (rising : ∀ t < H, v t < v (t+1)) (bound : v H ≤ k) : v 0 + H ≤ k := by
  have lower (n : ℕ) (h : n ≤ H) : v 0 + n ≤ v n := by
    induction n with
    | zero => exact le_rfl
    | succ n ih =>
      have a := rising n h
      have b := ih (by omega)
      omega
  exact (lower H le_rfl).trans bound

theorem fixed_budget (v : ℕ → ℕ) (k : ℕ) (bound : ∀ t, v t ≤ k) :
    ∃ t ≤ k - v 0, v (t+1) ≤ v t := by
  by_contra h
  have e := required_slots v (k-v 0+1) k (fun t ht =>
    Nat.lt_of_not_ge (fun q => h ⟨t,by omega,q⟩)) (bound _)
  omega

abbrev Cell := ℕ × ℕ

def children (x : Cell) : Finset Cell := {(x.1+1,x.2),(x.1,x.2+1)}
def grid := edges children
def stock := run grid {(0,0)}

theorem reachable (t i j : ℕ) : (i,j) ∈ stock t ↔ i+j ≤ t := by
  induction t generalizing i j with
  | zero => simp [stock, run]
  | succ t ih =>
    change (i,j) ∈ stock t ∪ edges children (stock t) ↔ _
    rw [mem_union, edges, mem_biUnion]
    constructor
    · rintro (e | ⟨⟨a,b⟩,p,q⟩)
      · exact Nat.le_succ_of_le ((ih i j).mp e)
      · have := (ih a b).mp p
        simp [children] at q
        omega
    · intro h
      by_cases e : i+j ≤ t
      · exact Or.inl ((ih i j).mpr e)
      right
      cases i with
      | zero =>
        cases j with
        | zero => omega
        | succ j => exact ⟨(0,j), (ih _ _).mpr (by omega), by simp [children]⟩
      | succ i => exact ⟨(i,j), (ih _ _).mpr (by omega), by simp [children]⟩

/-- In a wave many different paths to one function count only once. -/
theorem diagonal (t : ℕ) :
    ready grid (stock t) = (range (t+2)).image (fun i => (i,t+1-i)) := by
  change stock (t+1) \ stock t = _
  ext ⟨i,j⟩
  rw [mem_sdiff, reachable, reachable, mem_image]
  constructor
  · rintro ⟨a,b⟩
    exact ⟨i,mem_range.mpr (by omega),Prod.ext rfl (by simp; omega)⟩
  · rintro ⟨n,h,e⟩
    have := mem_range.mp h
    simp only [Prod.mk.injEq] at e
    omega

theorem width (t : ℕ) : (ready grid (stock t)).card = t+2 := by
  rw [diagonal, card_image_of_injective, card_range]
  intro i j h
  exact congrArg Prod.fst h

theorem gained (t : ℕ) : (stock (t+1)).card = (stock t).card + (t+2) := by
  exact (run_counts grid {(0,0)} t).trans (congrArg ((stock t).card + ·) (width t))

theorem triangular (t : ℕ) : 2 * (stock t).card = (t+1)*(t+2) := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [gained, Nat.mul_add, ih, ← Nat.add_mul, Nat.mul_comm (t+1+2)]

/-- Each retained capacity contributes one slot after its maintenance.
The constant one is declared bootstrap support. -/
def slots (s : Finset Cell) := s.card + 1
def pace (t : ℕ) := speed grid (slots (stock t)) (stock t)

theorem sufficient (t : ℕ) : t+2 ≤ slots (stock t) := by
  unfold slots
  induction t with
  | zero => decide
  | succ t ih => rw [gained]; omega

/-- Every synchronous grid step is a feasible full batch under the
state-dependent supply. No exogenous time trend enters the slot rule. -/
theorem financed (t : ℕ) :
    FullBatch grid (slots (stock t)) (stock t) (ready grid (stock t)) ∧
    stock (t+1) = stock t ∪ ready grid (stock t) := by
  refine ⟨⟨Subset.rfl, (min_eq_right (by rw [width]; exact sufficient t)).symm⟩, ?_⟩
  change menu grid (stock t) = stock t ∪ (menu grid (stock t) \ stock t)
  rw [union_comm, sdiff_union_of_subset (show stock t ⊆ menu grid (stock t) from subset_union_left)]

theorem pace_eq (t : ℕ) : pace t = t+2 := by
  unfold pace speed
  rw [width, min_eq_right (sufficient t)]

theorem sustained (t : ℕ) : pace (t+1) = pace t + 1 := by
  rw [pace_eq, pace_eq]

/-- With one net slot per retained function, the augmented supply itself
grows by exactly the current pace. -/
theorem supply_feedback (t : ℕ) :
    slots (stock (t+1)) = slots (stock t) + pace t := by
  unfold slots
  rw [gained, pace_eq]
  omega

/-- The same initial geometry with the same two initial slots, but no
subsequent contribution from new functions, hits the cap immediately. -/
theorem no_reinvestment :
    FullBatch grid 2 (stock 0) (ready grid (stock 0)) ∧
    speed grid 2 (stock 0) = 2 ∧ speed grid 2 (stock 1) = 2 ∧ pace 1 = 3 := by
  unfold FullBatch
  decide +kernel

end CumulativeAccessibility.CapacityClock.Growth
