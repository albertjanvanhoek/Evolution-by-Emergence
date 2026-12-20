import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Finset.Range
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
# When the capacity clock changes speed (D110)

An external round can finish at most k distinct functions. A function, once
acquired, stays available and can help enable other functions from the next
round. The rule M may require combinations of prerequisites. Monotonicity
means that keeping more capabilities never withdraws an offer.

The stock count and the two differences use a fixed list of functions.
A tick counts an acquisition, irrespective of how many recipes produce it.
This measures something different from a change in cost of performance.
-/

namespace CumulativeAccessibility.CapacityClock

open Finset
variable {α : Type} [DecidableEq α]

abbrev Rule (α : Type) := Finset α → Finset α

/-- Available now or offered for completion in the next round. -/
def menu (M : Rule α) (s : Finset α) := s ∪ M s

def ready (M : Rule α) (s : Finset α) := menu M s \ s

/-- Offers genuinely added by the completed batch b, including joint effects. -/
def opened (M : Rule α) (s b : Finset α) := menu M (s ∪ b) \ menu M s

def speed (M : Rule α) (k : ℕ) (s : Finset α) := min k (ready M s).card

/-- All feasible slots are used. The selection among ties can matter. -/
def FullBatch (M : Rule α) (k : ℕ) (s b : Finset α) : Prop :=
  b ⊆ ready M s ∧ b.card = speed M k s

def acceleration (M : Rule α) (k : ℕ) (s b : Finset α) : ℤ :=
  (speed M k (s ∪ b) : ℤ) - speed M k s

theorem batch_exists (M : Rule α) (k : ℕ) (s : Finset α) :
    ∃ b, FullBatch M k s b :=
  exists_subset_card_eq (min_le_right k (ready M s).card)

theorem menu_mono {M : Rule α} (h : Monotone M) : Monotone (menu M) := by
  intro s t e
  exact union_subset_union e (h e)

theorem count_step {M : Rule α} {s b : Finset α} (hb : b ⊆ ready M s) :
    (s ∪ b).card = s.card + b.card := by
  exact card_union_of_disjoint (Disjoint.mono_right hb disjoint_sdiff)

theorem ready_count (M : Rule α) (s : Finset α) :
    (ready M s).card + s.card = (menu M s).card :=
  card_sdiff_add_card_eq_card subset_union_left

/-- Old uncompleted offers remain available. Distinct new offers join them. -/
theorem frontier_balance {M : Rule α} (h : Monotone M) {s b : Finset α}
    (hb : b ⊆ ready M s) :
    (ready M (s ∪ b)).card + b.card = (ready M s).card + (opened M s b).card := by
  have e : (opened M s b).card + (menu M s).card = (menu M (s ∪ b)).card :=
    card_sdiff_add_card_eq_card (menu_mono h subset_union_left)
  have f := count_step hb
  have g := ready_count M s
  have j := ready_count M (s ∪ b)
  omega

/-- The unclipped new frontier and any backlog determine next speed exactly. -/
theorem next_speed {M : Rule α} (h : Monotone M) {s b : Finset α} (k : ℕ)
    (hb : b ⊆ ready M s) :
    speed M k (s ∪ b) = min k ((ready M s).card - b.card + (opened M s b).card) := by
  have e := frontier_balance h hb
  have f := card_le_card hb
  unfold speed
  omega

/-- A sharp acceleration criterion with a fixed parallel budget. -/
theorem accelerates_iff {M : Rule α} (h : Monotone M) {s b : Finset α} {k : ℕ}
    (hb : FullBatch M k s b) :
    0 < acceleration M k s b ↔ b.card < k ∧ b.card < (opened M s b).card := by
  have e := frontier_balance h hb.1
  have f := hb.2
  unfold acceleration
  unfold speed at f ⊢
  omega

theorem slows_iff {M : Rule α} (h : Monotone M) {s b : Finset α} {k : ℕ}
    (hb : FullBatch M k s b) :
    acceleration M k s b < 0 ↔ (ready M s).card + (opened M s b).card < 2*b.card := by
  have e := frontier_balance h hb.1
  have f := hb.2
  unfold acceleration
  unfold speed at f ⊢
  omega

/-- With enough slots in both rounds the signed second difference is
newly enabled functions minus functions just completed. -/
theorem unsaturated {M : Rule α} (h : Monotone M) {s b : Finset α} {k : ℕ}
    (hb : FullBatch M k s b) (hs : (ready M s).card ≤ k)
    (ht : (ready M (s ∪ b)).card ≤ k) :
    acceleration M k s b = ((opened M s b).card : ℤ) - b.card := by
  have e := frontier_balance h hb.1
  have f := hb.2
  unfold acceleration
  unfold speed at f ⊢
  omega

/-- The sign is observable as a second difference of counts in a real
two-step schedule. Both batches must use all feasible slots. -/
theorem second_difference {M : Rule α} {s b c : Finset α} {k : ℕ}
    (hb : FullBatch M k s b) (hc : FullBatch M k (s ∪ b) c) :
    acceleration M k s b =
      ((s ∪ b ∪ c).card : ℤ) - 2*((s ∪ b).card : ℤ) + s.card := by
  have e := count_step hb.1
  have f := count_step hc.1
  unfold acceleration
  rw [← hb.2, ← hc.2]
  omega

/-- The synchronous closure takes every available move. No offer acquired
this round can be used until the next round. -/
def run (M : Rule α) (s : Finset α) : ℕ → Finset α
  | 0 => s
  | t+1 => menu M (run M s t)

theorem retained (M : Rule α) (s : Finset α) : Monotone (run M s) :=
  monotone_nat_of_le_succ (fun _ => subset_union_left)

theorem run_counts (M : Rule α) (s : Finset α) (t : ℕ) :
    (run M s (t+1)).card = (run M s t).card + (ready M (run M s t)).card := by
  rw [run, Nat.add_comm]
  exact (ready_count M _).symm

/-- Pointwise expansion of the move set cannot delay a target under
synchronous closure. A capacity limit would require a scheduling argument. -/
theorem earlier {A B : Rule α} (hB : Monotone B) (h : ∀ s, A s ⊆ B s)
    (s : Finset α) (t : ℕ) : run A s t ⊆ run B s t := by
  induction t with
  | zero => exact Subset.rfl
  | succ t ih => exact union_subset_union ih ((h _).trans (hB ih))

theorem stays_fixed {M : Rule α} {s : Finset α} {t : ℕ}
    (e : run M s (t+1) = run M s t) (n : ℕ) : run M s (t+n) = run M s t := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [← Nat.add_assoc, run, ih]
    exact e

/-- With retention, a fixed finite catalogue and a stationary rule,
synchronous discovery must stop within the number of missing functions. -/
theorem saturation {M : Rule α} {s U : Finset α}
    (bound : ∀ t, run M s t ⊆ U) {t : ℕ} (ht : U.card ≤ s.card + t) :
    run M s (t+1) = run M s t := by
  have growth (n : ℕ) : run M s (n+1) ≠ run M s n → s.card + n < (run M s (n+1)).card := by
    induction n with
    | zero =>
      intro e
      exact card_lt_card (Finset.ssubset_iff_subset_ne.mpr
        ⟨retained M s (Nat.le_succ 0), Ne.symm e⟩)
    | succ n ih =>
      intro e
      have prior : run M s (n+1) ≠ run M s n := by
        intro he
        apply e
        exact congrArg (menu M) he
      have step : (run M s (n+1)).card < (run M s (n+1+1)).card := card_lt_card (Finset.ssubset_iff_subset_ne.mpr
        ⟨retained M s (Nat.le_succ (n+1)), Ne.symm e⟩)
      have := ih prior
      omega
  by_contra e
  exact (not_lt_of_ge ((card_le_card (bound (t+1))).trans ht)) (growth t e)

/-- Each missing round up to H counts once, including round zero.
For a retained function this is its arrival round truncated at H. -/
def wait (x : ℕ → Finset α) (H : ℕ) (f : α) : ℕ :=
  ∑ t ∈ range H, if f ∈ x t then 0 else 1

theorem wait_of_first {x : ℕ → Finset α} (hx : Monotone x)
    {f : α} {t : ℕ} (hit : f ∈ x t) (first : ∀ u < t, f ∉ x u) (H : ℕ) :
    wait x H f = min t H := by
  induction H with
  | zero => simp [wait]
  | succ H ih =>
    unfold wait at ih ⊢
    rw [sum_range_succ, ih]
    by_cases h : H < t
    · rw [if_neg (first H h)]
      omega
    · rw [if_pos (hx (Nat.le_of_not_lt h) hit)]
      omega

/-- Count by rounds or by functions. A gain in area under the stock curve
equals the reduction in total waiting time on the same catalogue. -/
theorem area_and_wait (x : ℕ → Finset α) (U : Finset α) (H : ℕ)
    (bound : ∀ t, x t ⊆ U) :
    (∑ t ∈ range H, (x t).card) + (∑ f ∈ U, wait x H f) = H*U.card := by
  have line (t : ℕ) : (x t).card + (∑ f ∈ U, if f ∈ x t then 0 else 1) = U.card := by
    have e : (∑ f ∈ U, if f ∈ x t then 0 else 1) = (U \ x t).card := by
      rw [← show U.filter (fun f => f ∉ x t) = U \ x t by ext; simp]
      calc
        _ = ∑ f ∈ U, if f ∉ x t then 1 else 0 := by simp
        _ = _ := by rw [← sum_filter]; simp
    rw [e, Nat.add_comm, card_sdiff_add_card_eq_card (bound t)]
  induction H with
  | zero => simp [wait]
  | succ H ih =>
    unfold wait at ih ⊢
    rw [sum_range_succ, Nat.succ_mul]
    simp only [sum_range_succ, sum_add_distrib]
    have := line H
    omega

theorem earlier_start {M : Rule α} (h : Monotone M) {s r : Finset α}
    (hs : s ⊆ r) (t : ℕ) : run M s t ⊆ run M r t := by
  induction t with
  | zero => exact hs
  | succ t ih => exact menu_mono h ih

/-- Adding a retained tool can reduce waiting time for a different
function. Exactly the rounds in which only the augmented network can
perform it count. The two paths are compared on the same external clock. -/
theorem tool_saving {M : Rule α} (h : Monotone M) (s : Finset α) (tool f : α) (H : ℕ) :
    wait (run M (insert tool s)) H f +
      ((range H).filter (fun t => f ∈ run M (insert tool s) t ∧ f ∉ run M s t)).card =
      wait (run M s) H f := by
  let P := fun t => f ∈ run M (insert tool s) t ∧ f ∉ run M s t
  have count : ((range H).filter P).card = ∑ t ∈ range H, if P t then 1 else 0 := by
    rw [← sum_filter]
    simp
  unfold wait
  rw [count, ← sum_add_distrib]
  apply sum_congr rfl
  intro t _
  have sub := earlier_start h (subset_insert tool s) t
  by_cases a : f ∈ run M s t
  · simp [P,a,sub a]
  · by_cases b : f ∈ run M (insert tool s) t <;> simp [P,a,b]

/-- A monotone two-input rule. Once kept together, two tools unlock five
functions. Without either input all that can be acquired are the tools. -/
def joint (s : Finset ℕ) : Finset ℕ :=
  if 0 ∈ s ∧ 1 ∈ s then range 7 else {0,1}

theorem joint_mono : Monotone joint := by
  intro s r h
  by_cases a : 0 ∈ s ∧ 1 ∈ s
  · rw [joint, joint, if_pos a, if_pos ⟨h a.1,h a.2⟩]
  · rw [joint, if_neg a, joint]
    split <;> decide

/-- The same tool saves nothing alone and a round alongside the other
one. The pair also accelerates the actual two-step clock from 2 to 5. -/
theorem complementarity :
    wait (run joint ∅) 3 2 = 2 ∧ wait (run joint {0}) 3 2 = 2 ∧
    wait (run joint {1}) 3 2 = 2 ∧ wait (run joint {0,1}) 3 2 = 1 ∧
    FullBatch joint 5 ∅ {0,1} ∧ acceleration joint 5 ∅ {0,1} = 3 := by
  unfold FullBatch wait
  decide +kernel

/-- Ordinary directed edges are one instance. Several edges with the same
destination produce only one offer. -/
def edges (G : α → Finset α) (s : Finset α) := s.biUnion G

theorem edges_mono (G : α → Finset α) : Monotone (edges G) :=
  fun _ _ h => biUnion_subset_biUnion_of_subset_left G h

/-- A directed path starts at any seed. Its length is the number of edges. -/
inductive Path (G : α → Finset α) (s : Finset α) : α → ℕ → Prop
  | start {x} : x ∈ s → Path G s x 0
  | extend {x y n} : Path G s x n → y ∈ G x → Path G s y (n+1)

theorem path_available {G : α → Finset α} {s : Finset α} {x : α} {n : ℕ}
    (p : Path G s x n) : x ∈ run (edges G) s n := by
  induction p with
  | start h => exact h
  | extend _ e ih => exact mem_union_right _ (mem_biUnion.mpr ⟨_, ih, e⟩)

/-- The capacity clock on this graph counts shortest-path layers when
each move takes one round and all offered moves can run in parallel. -/
theorem available_iff {G : α → Finset α} {s : Finset α} {x : α} {t : ℕ} :
    x ∈ run (edges G) s t ↔ ∃ n ≤ t, Path G s x n := by
  constructor
  · induction t generalizing x with
    | zero => exact fun hx => ⟨0, le_rfl, .start hx⟩
    | succ t ih =>
      intro hx
      rcases mem_union.mp hx with a | b
      · obtain ⟨n,hn,p⟩ := ih a
        exact ⟨n, Nat.le_succ_of_le hn, p⟩
      · obtain ⟨y,hy,e⟩ := mem_biUnion.mp b
        obtain ⟨n,hn,p⟩ := ih hy
        exact ⟨n+1, Nat.succ_le_succ hn, .extend p e⟩
  · rintro ⟨n,hn,p⟩
    exact retained _ _ hn (path_available p)

theorem layer_iff {G : α → Finset α} {s : Finset α} {x : α} {t : ℕ} :
    x ∈ ready (edges G) (run (edges G) s t) ↔
      Path G s x (t+1) ∧ ∀ n ≤ t, ¬ Path G s x n := by
  change x ∈ run (edges G) s (t+1) \ run (edges G) s t ↔ _
  rw [mem_sdiff, available_iff, available_iff]
  constructor
  · rintro ⟨⟨n,hn,p⟩,none⟩
    have h : ¬ n ≤ t := fun e => none ⟨_,e,p⟩
    have e : n = t+1 := by omega
    subst n
    exact ⟨p,fun j hj q => none ⟨j,hj,q⟩⟩
  · rintro ⟨p,none⟩
    exact ⟨⟨_,le_rfl,p⟩,fun ⟨n,hn,q⟩ => none n hn q⟩

end CumulativeAccessibility.CapacityClock
