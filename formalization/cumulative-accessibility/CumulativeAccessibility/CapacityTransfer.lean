import CumulativeAccessibility.CapacityGeometry

/-!
# Can a network use feedback to change its own clock? (D110)

After the pilot, retain only the result of a threshold test. The next
project starts from the seed again, with possibly relabelled destinations.
The stored bit selects an available local change of wiring. Neither the
controller nor its actuation rule is discovered here.

A matched pair of initial layouts lets us compare the learned rule with
every action schedule chosen without the pilot result. Both arms run the
same pilot. Costs and changes of environment are charged explicitly.
-/

namespace CumulativeAccessibility.CapacityClock.Transfer
open Geometry

/-- Each paired early/late team has a two-bit address. On command the
team toggles its own index bits. This actuator only needs local data. -/
def command (act : Bool) (address : ℕ → ℕ) (i : ℕ) : ℕ :=
  if act then address i ^^^ i else address i

def installed (w act : Bool) (z : Fin 4) := wired (command act (addresses w z))

theorem rewiring (w act : Bool) (z : Fin 4) :
    installed w act z = graph (w ^^ act) z := by
  unfold installed graph
  apply congrArg wired
  funext i
  cases w <;> cases act <;>
    simp [command, addresses, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]

/-- The sensor sees only the number of final services available at round
two. Neither a layout label nor an optimal action is supplied to it. -/
def remember (n : ℕ) : Bool := decide (n < 8)

def memory (pilot : Bool) (z : Fin 4) : Bool := remember (delivered pilot z 2)

theorem observed_bit : ∀ (w : Bool) (z : Fin 4), memory w z = !w := by
  decide +kernel

/-- The next episode is recomputed from its new edges and seed. -/
def duration (w act : Bool) (z : Fin 4) : ℕ :=
  ((List.range 5).find? fun t =>
    ((run (edges (installed w act z)) seed t ∩ services).card == 8)).getD 5

theorem duration_eq (w act : Bool) (z : Fin 4) :
    duration w act z = if w ^^ act then 2 else 4 := by
  unfold duration
  rw [rewiring]
  exact (completion (w ^^ act) z).1

theorem changes_clock (z z' : Fin 4) :
    acceleration (edges (installed false false z')) 9 seed early = -1 ∧
    acceleration (edges (installed false (memory false z) z')) 9 seed early = 5 ∧
    profile (installed false false z') = profile (installed false (memory false z) z') := by
  rw [observed_bit, rewiring, rewiring, degree_match _ z', degree_match _ z']
  exact ⟨(first_gap z').2.2.1, (first_gap z').2.2.2, rfl⟩

/-- The memory transfers across every relabelling in this family. If the
structural regularity reverses, the same remembered choice is always slow. -/
theorem transfer (w flipped : Bool) (z z' : Fin 4) :
    duration (w ^^ flipped) (memory w z) z' = if flipped then 4 else 2 := by
  rw [duration_eq, observed_bit]
  cases w <;> cases flipped <;> rfl

/-- No one action, even chosen to suit the job label, wins in both
layouts. The result holds with either layout as the pilot. -/
theorem blind_pair (act flipped : Bool) (z : Fin 4) :
    duration (false ^^ flipped) act z + duration (true ^^ flipped) act z = 6 := by
  rw [duration_eq, duration_eq]
  cases act <;> cases flipped <;> rfl

/-- For the paired comparison the jobs have the same shift, reversal
flag and precommitted comparison action across the two histories. -/
structure Job where
  shift : Fin 4
  flipped : Bool
  fixedAction : Bool

def reversals : List Job → ℕ
  | [] => 0
  | j :: js => (if j.flipped then 1 else 0) + reversals js

def blind (w : Bool) : List Job → ℕ
  | [] => 0
  | j :: js => duration (w ^^ j.flipped) j.fixedAction j.shift + blind w js

def learned (w : Bool) (z : Fin 4) : List Job → ℕ
  | [] => 0
  | j :: js => duration (w ^^ j.flipped) (memory w z) j.shift + learned w z js

theorem blind_total (jobs : List Job) :
    blind false jobs + blind true jobs = 6*jobs.length := by
  induction jobs with
  | nil => rfl
  | cons j js ih =>
    rw [blind, blind, List.length_cons]
    have := blind_pair j.fixedAction j.flipped j.shift
    omega

theorem learned_total (jobs : List Job) (w : Bool) (z : Fin 4) :
    learned w z jobs = 2*jobs.length + 2*reversals jobs := by
  induction jobs with
  | nil => rfl
  | cons j js ih =>
    rw [learned, transfer, ih, reversals, List.length_cons]
    cases j.flipped <;> simp <;> omega

/-- Work in integer cost units, so a charge may be a fraction of a round.
The setup charge can include any extra cost of obtaining the pilot. -/
structure Price where
  perRound : ℕ
  setup : ℕ
  upkeep : ℕ

def extra (p : Price) (jobs : List Job) := p.setup + p.upkeep * jobs.length

def paid (p : Price) (jobs : List Job) (z : Fin 4) :=
  p.perRound * (learned false z jobs + learned true z jobs) + 2 * extra p jobs

def reference (p : Price) (jobs : List Job) :=
  p.perRound * (blind false jobs + blind true jobs)

/-- Twice the signed saving per world, expressed without truncated
subtraction. The result holds for every finite job list, including empty. -/
theorem paired_balance (p : Price) (jobs : List Job) (z : Fin 4) :
    paid p jobs z + 2 * (p.perRound * jobs.length) =
      reference p jobs + 2 * (extra p jobs + 2 * (p.perRound * reversals jobs)) := by
  unfold paid reference
  rw [blind_total, learned_total, learned_total]
  simp only [Nat.mul_add, Nat.mul_left_comm p.perRound 2, Nat.mul_left_comm p.perRound 6]
  omega

/-- A strict gain requires savings larger than both retention costs and
the penalty from jobs for which the pilot sends the wrong signal. -/
theorem pays_iff (p : Price) (jobs : List Job) (z : Fin 4) :
    paid p jobs z < reference p jobs ↔
      extra p jobs + 2 * (p.perRound * reversals jobs) < p.perRound * jobs.length := by
  have := paired_balance p jobs z
  omega

theorem costs_more_iff (p : Price) (jobs : List Job) (z : Fin 4) :
    reference p jobs < paid p jobs z ↔
      p.perRound * jobs.length < extra p jobs + 2 * (p.perRound * reversals jobs) := by
  have := paired_balance p jobs z
  omega

theorem lost_regularities (p : Price) (jobs : List Job) (z : Fin 4)
    (h : jobs.length ≤ 2 * reversals jobs) : reference p jobs ≤ paid p jobs z := by
  have a := Nat.mul_le_mul_left p.perRound h
  rw [Nat.mul_left_comm] at a
  exact Nat.le_of_not_gt (fun b => by have := (pays_iff p jobs z).mp b; omega)

def price : Price := ⟨10,12,2⟩
def samples (a b : Bool) : List Job :=
  [⟨1,a,false⟩, ⟨2,b,true⟩, ⟨3,false,true⟩, ⟨1,false,false⟩]

/-- Four later projects, with the pilot on label zero. Across the two
histories the same controller can win, tie, or lose, including on setup. -/
theorem price_witness :
    reference price (samples false false) = 240 ∧
    paid price (samples false false) 0 = 200 ∧
    paid price (samples true false) 0 = 240 ∧
    paid price (samples true true) 0 = 280 ∧
    reference price [⟨1,false,false⟩] = 60 ∧
    paid price [⟨1,false,false⟩] 0 = 68 := by
  simp only [paid, reference, blind_total, learned_total]
  decide

/-! ## Two limits of the feedback rule and a richer observation -/

/-- Enlarge the family. Each team may supply any two of the eight
services. In the two witnesses both entries are distinct and in range.
Indices are relative to the first service label, 10. -/
abbrev Assignment := ℕ → ℕ × ℕ

def route (a : Assignment) := fromRows (fun i => {10 + (a i).1 % 8, 10 + (a i).2 % 8})

def redirect (act : Bool) (a : Assignment) (i : ℕ) : ℕ × ℕ :=
  if act then ((a i).1 ^^^ (2*i), (a i).2 ^^^ (2*i)) else a i

def paired (a : ℕ → ℕ) : Assignment := fun i => (2 * a i, 2 * a i + 1)

theorem contains_original (a : ℕ → ℕ) : route (paired a) = wired a := by
  apply congrArg fromRows
  funext i
  simp only [paired, pair, show (2*a i) % 8 = 2*(a i % 4) by omega,
    show 10 + (2*a i+1) % 8 = 11 + 2*(a i % 4) by omega]

/-- On the original family the two actuator descriptions give the same
destination indices at every team used by the graph. -/
theorem same_actuator : ∀ (w act : Bool) (z i : Fin 4),
    redirect act (paired (addresses w z)) i.val =
      paired (command act (addresses w z)) i.val := by
  decide +kernel

/-- When future wiring is equally likely to be either member of a
matched pair, an action chosen without knowing which member arrived
has the same aggregate score as inaction, for every scoring rule. -/
theorem uninformative (a : Assignment) (act : Bool) (score : Assignment → ℕ) :
    score (redirect act a) + score (redirect act (redirect true a)) =
    score a + score (redirect true a) := by
  have inv : redirect true (redirect true a) = a := by
    funext i
    simp [redirect, Nat.xor_assoc, Nat.xor_self]
  cases act
  · rfl
  · rw [inv, Nat.add_comm]

/-- Number of final services available in round two under a candidate
assignment. The only model of the alternative is the same transition rule. -/
def forecast (a : Assignment) (act : Bool) : ℕ :=
  (run (edges (route (redirect act a))) seed 2 ∩ services).card

def firstLayout : Assignment
  | 0 => (0,1)
  | 1 => (0,2)
  | 2 => (1,5)
  | _ => (3,4)

def secondLayout : Assignment
  | 0 => (0,1)
  | 1 => (0,4)
  | 2 => (1,3)
  | _ => (2,5)

/-- Two pilots send exactly the same signal, even the same set of
completed services. The same action helps one and hurts the other. -/
theorem signal_failure :
    run (edges (route firstLayout)) seed 2 = run (edges (route secondLayout)) seed 2 ∧
    forecast firstLayout false = 6 ∧ forecast secondLayout false = 6 ∧
    remember (forecast firstLayout false) = true ∧
    forecast firstLayout true = 4 ∧ forecast secondLayout true = 8 := by
  decide +kernel

set_option maxHeartbeats 1500000 in
theorem matched_outside :
    profile (route firstLayout) = profile (route secondLayout) ∧
    profile (route (redirect true firstLayout)) = profile (route firstLayout) ∧
    profile (route (redirect true secondLayout)) = profile (route secondLayout) ∧
    ∀ t : Fin 5, run (edges (route firstLayout)) seed t.val =
      run (edges (route secondLayout)) seed t.val := by
  decide +kernel

/-- The extra observation is the assignment itself. Simulate both
choices before acting and break ties in favour of keeping the old one.
This policy has more information than the one-bit controller. -/
def preview (a : Assignment) := decide (forecast a false < forecast a true)

theorem best_of_two (a : Assignment) :
    forecast a (preview a) = max (forecast a false) (forecast a true) := by
  unfold preview
  by_cases h : forecast a false < forecast a true
  · rw [decide_eq_true h, max_eq_right h.le]
  · rw [decide_eq_false h, max_eq_left (Nat.le_of_not_gt h)]

/-- Even observing every unperturbed stock at every date, and every
labelled in- and out-degree, leaves these two assignments indistinguishable. -/
def observation (a : Assignment) :=
  (run (edges (route a)) seed, profile (route a))

theorem same_history : observation firstLayout = observation secondLayout := by
  have stop₁ : run (edges (route firstLayout)) seed (4+1) =
      run (edges (route firstLayout)) seed 4 := by decide +kernel
  have stop₂ : run (edges (route secondLayout)) seed (4+1) =
      run (edges (route secondLayout)) seed 4 := by decide +kernel
  refine Prod.ext ?_ matched_outside.1
  change run (edges (route firstLayout)) seed = run (edges (route secondLayout)) seed
  funext t
  by_cases h : t < 5
  · exact matched_outside.2.2.2 ⟨t,h⟩
  have et : t = 4+(t-4) := by omega
  rw [et, stays_fixed stop₁, stays_fixed stop₂]
  exact matched_outside.2.2.2 4

/-- No function of that passive record can always select the better
intervention, even if it is only required to work on this pair. -/
theorem cannot_select :
    ¬ ∃ choose : ((ℕ → Finset ℕ) × List (ℕ × ℕ)) → Bool,
      ∀ a : Assignment, a = firstLayout ∨ a = secondLayout →
      forecast a (choose (observation a)) =
        max (forecast a false) (forecast a true) := by
  rintro ⟨choose,h⟩
  have miss : ∀ act : Bool, ¬(forecast firstLayout act = 6 ∧ forecast secondLayout act = 8) := by
    decide +kernel
  obtain ⟨_,f,g,_,u,v⟩ := signal_failure
  have x := h firstLayout (Or.inl rfl)
  rw [same_history] at x
  apply miss (choose (observation secondLayout))
  exact ⟨x.trans (congrArg₂ max f u),
    (h secondLayout (Or.inr rfl)).trans (congrArg₂ max g v)⟩

/-- A sufficient condition for trusting a simulation with errors. Units
are early services, including the opportunity cost of simulating. Only the
two adverse error bounds are required. The bounds themselves are inputs. -/
theorem safe_change {keep change predictedKeep predictedChange cost error : ℕ}
    (a : keep ≤ predictedKeep + error) (b : predictedChange ≤ change + error)
    (margin : predictedKeep + cost + 2*error < predictedChange) :
    keep + cost < change := by omega

theorem strict_margin_needed :
    ∃ (keep change predictedKeep predictedChange cost error : ℕ),
      0 < error ∧ 0 < cost ∧ keep ≤ predictedKeep + error ∧
      predictedChange ≤ change + error ∧
      predictedKeep + cost + 2*error = predictedChange ∧ keep + cost = change :=
  ⟨4,6,3,7,2,1,by decide⟩

end CumulativeAccessibility.CapacityClock.Transfer
