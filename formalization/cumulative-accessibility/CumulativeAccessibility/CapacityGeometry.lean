import CumulativeAccessibility.CapacityClock

/-!
# Same present, opposite acceleration (D110)

An edge offers its destination on the next round. Destinations may have
several alternative suppliers. The two graphs have the same labelled
in-degrees and out-degrees. They first differ in where those suppliers
overlap. The graph calculation precedes the choice of a learning rule.

Each instance has one seed 0, early methods 1..4, a gate 5, later methods
6..9 and eight final functions 10..17. The four pairs of functions can be
relabelled. All vertex labels, including the methods, are counted exactly once.
-/

namespace CumulativeAccessibility.CapacityClock.Geometry
open Finset

def catalogue := range 18
def services := (range 18) \ (range 10)
def seed : Finset ℕ := {0}
def early : Finset ℕ := {1,2,3,4}
def pair (j : ℕ) : Finset ℕ := {10+2*j, 11+2*j}

/-- With four local methods, the same two destinations can be offered
four times, or all eight can be covered. Late method i supplies exactly
the complement of early method i. -/
def addresses (spread : Bool) (shift : Fin 4) (i : ℕ) :=
  shift.val ^^^ (if spread then i else 0)

def fromRows (row : ℕ → Finset ℕ) (u : ℕ) : Finset ℕ :=
  if u = 0 then early
  else if u ≤ 4 then row (u-1) ∪ (if u = 1 then {5} else ∅)
  else if u = 5 then {6,7,8,9}
  else if u ≤ 9 then services \ row (u-6)
  else ∅

def wired (address : ℕ → ℕ) := fromRows (fun i => pair (address i % 4))

def graph (spread : Bool) (shift : Fin 4) := wired (addresses spread shift)

def law (spread : Bool) (shift : Fin 4) := edges (graph spread shift)
def stock (spread : Bool) (shift : Fin 4) := run (law spread shift) seed

def degrees (G : ℕ → Finset ℕ) (u : ℕ) : ℕ × ℕ :=
  ((catalogue.filter (fun v => u ∈ G v)).card, (G u).card)

def profile (G : ℕ → Finset ℕ) := (List.range 18).map (degrees G)

def counts (w : Bool) (z : Fin 4) :=
  (List.range 5).map (fun t => (stock w z t).card)

def delivered (w : Bool) (z : Fin 4) (t : ℕ) :=
  ((stock w z t) ∩ services).card

set_option maxHeartbeats 1500000 in
/-- All labels have the same degrees, including each individual service.
Changing the assignment of early work preserves the budget of edges. -/
theorem degree_match : ∀ (w : Bool) (z : Fin 4),
    profile (graph w z) = profile (graph false 0) := by
  decide +kernel

theorem same_start : ∀ (w : Bool) (z : Fin 4),
    stock w z 0 = seed ∧ stock w z 1 = range 5 ∧
    ready (law w z) seed = early ∧ FullBatch (law w z) 9 seed early := by
  unfold FullBatch
  decide +kernel

set_option maxHeartbeats 1500000 in
theorem waves : ∀ z : Fin 4,
    counts false z = [1,5,8,12,18] ∧ counts true z = [1,5,14,18,18] := by
  decide +kernel

theorem first_gap : ∀ z : Fin 4,
    (opened (law false z) seed early).card = 3 ∧
    (opened (law true z) seed early).card = 9 ∧
    acceleration (law false z) 9 seed early = -1 ∧
    acceleration (law true z) 9 seed early = 5 := by
  decide +kernel

theorem slots_bind : ∀ z : Fin 4,
    FullBatch (law true z) 4 seed early ∧
    acceleration (law true z) 4 seed early = 0 ∧
    acceleration (law false z) 4 seed early = -1 := by
  unfold FullBatch
  decide +kernel

set_option maxHeartbeats 1500000 in
/-- Every wave fits the nine-slot budget, independently of the layout. -/
theorem fits : ∀ (w : Bool) (z : Fin 4) (t : Fin 4),
    (ready (law w z) (stock w z t.val)).card ≤ 9 := by
  decide +kernel

set_option maxHeartbeats 1500000 in
theorem terminal : ∀ (w : Bool) (z : Fin 4),
    stock w z 4 = catalogue ∧ menu (law w z) catalogue = catalogue := by
  decide +kernel

theorem same_future (w : Bool) (z : Fin 4) (n : ℕ) :
    stock w z (4+n) = catalogue := by
  have h := terminal w z
  have same : run (law w z) seed (4+1) = run (law w z) seed 4 := by
    change menu (law w z) (stock w z 4) = stock w z 4
    rw [h.1,h.2]
  exact (stays_fixed same n).trans h.1

/-- A forecast seeing the full first two stocks, degrees by vertex and
the number of slots cannot recover the sign of the next acceleration. -/
abbrev Observation := Finset ℕ × Finset ℕ × List (ℕ × ℕ) × ℕ

def visible (w : Bool) (z : Fin 4) : Observation :=
  (stock w z 0, stock w z 1, profile (graph w z), 9)

theorem indistinguishable (w : Bool) (z : Fin 4) :
    visible w z = (seed, range 5, profile (graph false 0), 9) := by
  unfold visible
  rw [(same_start w z).1, (same_start w z).2.1, degree_match]

theorem no_forecast :
    ¬ ∃ f : Observation → Prop, ∀ w z, f (visible w z) ↔
      0 < acceleration (law w z) 9 seed early := by
  rintro ⟨f,h⟩
  have a := h true 0
  have b := h false 0
  rw [indistinguishable, (first_gap 0).2.2.2] at a
  rw [indistinguishable, (first_gap 0).2.2.1] at b
  have e := b.mp (a.mpr (by decide))
  exact (by decide : ¬ (0 : ℤ) < -1) e

set_option maxHeartbeats 1500000 in
/-- Timing of the eight applications alone. None was available at t=1.
Both systems first deliver something at t=2. -/
theorem output_waves : ∀ z : Fin 4,
    (List.range 5).map (delivered false z) = [0,0,2,2,8] ∧
    (List.range 5).map (delivered true z) = [0,0,8,8,8] := by
  decide +kernel

/-- Read the completion round from the simulated stocks, with 5 reserved
as a failure value if a future example misses the deadline. -/
def finish (w : Bool) (z : Fin 4) : ℕ :=
  ((List.range 5).find? fun t => delivered w z t == 8).getD 5

set_option maxHeartbeats 1500000 in
theorem completion : ∀ (w : Bool) (z : Fin 4),
    finish w z = (if w then 2 else 4) ∧ delivered w z (finish w z) = 8 ∧
    ∀ t ∈ range (finish w z), delivered w z t < 8 := by
  decide +kernel

def area (w : Bool) (z : Fin 4) := (counts w z).sum

theorem earlier_service (z : Fin 4) :
    area true z = area false z + 12 ∧
    ((List.range 5).map (delivered true z)).sum =
    ((List.range 5).map (delivered false z)).sum + 12 := by
  unfold area
  rw [(waves z).1, (waves z).2, (output_waves z).1, (output_waves z).2]
  decide

/-- All feasible slots are used in each of the measured rounds.
Even with equal budgets, the new offers may overlap. -/
theorem realizable (w : Bool) (z : Fin 4) (t : Fin 4) :
    FullBatch (law w z) 9 (stock w z t.val) (ready (law w z) (stock w z t.val)) ∧
    stock w z (t.val+1) = stock w z t.val ∪ ready (law w z) (stock w z t.val) := by
  refine ⟨⟨Subset.rfl, (min_eq_right (fits w z t)).symm⟩, ?_⟩
  let s := stock w z t.val
  change menu (law w z) s = s ∪ (menu (law w z) s \ s)
  rw [union_comm, sdiff_union_of_subset (show s ⊆ menu (law w z) s from subset_union_left)]

end CumulativeAccessibility.CapacityClock.Geometry
