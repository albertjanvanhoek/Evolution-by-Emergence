import CumulativeAccessibility.RepairWindow

/-!
# Renewal without retaining an unwritten weight (D98)

An episode reads the active slots and replaces their entire state. The clock,
source, backbone, slot locations and update rule survive. An inactive slot
may be written again. No energy balance or physical rebuilding is assumed.
-/

namespace CumulativeAccessibility.PulseRenewal

open PulseAccess RepairWindow

variable {I : Type}

/-- Three distinct writable positions exist. -/
def Three (I : Type) : Prop := ∃ i j k : I, i ≠ j ∧ i ≠ k ∧ j ≠ k

def single (i : I) : I → Prop := fun j => j = i

def run (F : (I → Prop) → I → Prop) (S : I → Prop) : Nat → I → Prop
  | 0 => S
  | t+1 => F (run F S t)

/-- If a map cannot start from zero and no lone weight rewrites itself,
any proper state that eventually reaches full activation needs at least
three available positions. No graph, monotonicity or independence assumed. -/
theorem three_needed {F : (I → Prop) → I → Prop} {S : I → Prop} {n : Nat}
    (empty : ∀ i, ¬ F (fun _ => False) i) (alone : ∀ i, ¬ F (single i) i)
    {lost : I} (off : ¬ S lost) (full : ∀ j, run F S n j) : Three I := by
  classical
  induction n with
  | zero => exact (off (full lost)).elim
  | succ n ih =>
    by_cases earlier : ∀ j, run F S n j
    · exact ih earlier
    obtain ⟨x, missing⟩ := Classical.not_forall.mp earlier
    have nonempty : ∃ i, run F S n i := by
      apply Classical.byContradiction
      intro none
      have eq : run F S n = (fun _ => False) :=
        funext fun j => propext ⟨fun h => none ⟨j,h⟩, False.elim⟩
      have next := full x
      rw [run, eq] at next
      exact empty x next
    obtain ⟨i,hi⟩ := nonempty
    by_cases other : ∃ j, run F S n j ∧ j ≠ i
    · obtain ⟨j,hj,ne⟩ := other
      exact ⟨x,j,i,fun h => missing (h.symm ▸ hj),fun h => missing (h.symm ▸ hi),ne⟩
    · have eq : run F S n = single i := by
        funext j
        exact propext ⟨fun hj => Classical.byContradiction fun ne => other ⟨j,hj,ne⟩,
          fun h => (show j = i from h).symm ▸ hi⟩
      have next := full i
      rw [run, eq] at next
      exact (alone i next).elim

/-! ## A network attaining the bound

For each index i there is a writable Xᵢ → Yᵢ and an ordinary relay Rᵢ.
The source is joined to each X. Rᵢ joins Yᵢ and every X except Xᵢ.
All ordinary links are bidirectional. Only during preparation, an extra
directed arrow can be supplied from a Y to an X.
-/

inductive Site (I : Type) where
  | src
  | x (i : I)
  | y (i : I)
  | relay (i : I)

open Site

def arc (S : I → Prop) (extra : Option (I × I)) : Site I → Site I → Prop
  | src, x _ | x _, src => True
  | x i, relay j | relay j, x i => j ≠ i
  | relay i, y j | y j, relay i => i = j
  | x i, y j => i = j ∧ S i
  | y i, x j => extra = some (i,j)
  | _, _ => False

/-- Only the coactivation at the tail counts. No logical OR with the old bit. -/
def pulse (S : I → Prop) (extra : Option (I × I)) (j : I) : Prop :=
  ByTick (arc S extra) src (x j) 4

def renew (S : I → Prop) := pulse S none

section Routes
variable {S : I → Prop} {extra : Option (I × I)}

private theorem first {z : Site I} : Live (arc S extra) src 1 z ↔ arc S extra src z := by
  simp [Live]

private theorem at_two {z : Site I} :
    Live (arc S extra) src 2 z ↔ ∃ i, arc S extra (x i) z := by
  constructor
  · rintro ⟨a,p,h⟩
    rw [first] at p
    cases a with
    | x i => exact ⟨i,h⟩
    | _ => contradiction
  · rintro ⟨i,h⟩
    exact ⟨x i,first.mpr trivial,h⟩

private theorem next_x {j : I} : ¬ Live (arc S extra) src 2 (x j) := by
  rw [at_two]
  simp [arc]

private theorem source_three : ¬ Live (arc S extra) src 3 src := by
  rintro ⟨z,p,h⟩
  cases z with
  | x i => exact next_x p
  | _ => contradiction

private theorem relay_three {i : I} : Live (arc S extra) src 3 (relay i) ↔ S i := by
  constructor
  · rintro ⟨z,p,h⟩
    cases z with
    | x j => exact (next_x p).elim
    | y j =>
      obtain ⟨a,w⟩ := at_two.mp p
      change i = j at h
      change a = j ∧ S a at w
      exact (w.1.trans h.symm) ▸ w.2
    | _ => contradiction
  · intro act
    exact ⟨y i,at_two.mpr ⟨i,rfl,act⟩,rfl⟩

private theorem fourth {j : I} :
    pulse S extra j ↔ Live (arc S extra) src 4 (x j) := by
  constructor
  · rintro ⟨t,ht,even,arr⟩
    have h : t = 0 ∨ t = 2 ∨ t = 4 := by omega
    rcases h with rfl | rfl | rfl
    · contradiction
    · exact (next_x arr).elim
    · exact arr
  · exact fun p => ⟨4,by decide,by decide,p⟩

/-- Start empty. A temporary Yᵢ → Xⱼ gives exactly one new weight at j.
It can use an ordinary Xⱼ → Rᵢ step because the two indices differ. -/
theorem seed {i j : I} (ne : i ≠ j) :
    pulse (fun _ => False) (some (i,j)) = single j := by
  funext k
  apply propext
  rw [fourth]
  constructor
  · rintro ⟨z,p,h⟩
    cases z with
    | src => exact (source_three p).elim
    | y a =>
      change some (i,j) = some (a,k) at h
      exact (congrArg Prod.snd (Option.some.inj h)).symm
    | relay a => exact (relay_three.mp p).elim
    | x _ => contradiction
  · intro e
    change k = j at e
    subst k
    exact ⟨y i,⟨relay i,at_two.mpr ⟨j,ne⟩,rfl⟩,rfl⟩

/-- Derive the effective rule from all pulse walks up to tick four.
Each old weight makes all the *other* weights writable. -/
theorem renew_iff {j : I} : renew S j ↔ ∃ i, S i ∧ i ≠ j := by
  unfold renew
  rw [fourth]
  constructor
  · rintro ⟨z,p,h⟩
    cases z with
    | src => exact (source_three p).elim
    | relay a => exact ⟨a,relay_three.mp p,h⟩
    | _ => contradiction
  · rintro ⟨i,act,ne⟩
    exact ⟨relay i,relay_three.mpr act,ne⟩

end Routes

theorem no_start (j : I) : ¬ renew (fun _ => False) j := by simp [renew_iff]

theorem single_step (i j : I) : renew (single i) j ↔ i ≠ j := by
  simp [renew_iff, single]

theorem no_self (i : I) : ¬ renew (single i) i := by simp [single_step]

/-- With two positions the trace only changes hands. -/
theorem pair_swaps (i : Bool) : renew (single i) = single (!i) := by
  funext j
  apply propext
  rw [single_step, single]
  cases i <;> cases j <;> decide

theorem third (h : Three I) (i j : I) : ∃ k, k ≠ i ∧ k ≠ j := by
  obtain ⟨a,b,c,hab,hac,hbc⟩ := h
  by_cases ha : a ≠ i ∧ a ≠ j
  · exact ⟨a,ha⟩
  by_cases hb : b ≠ i ∧ b ≠ j
  · exact ⟨b,hb⟩
  exact ⟨c,by grind⟩

/-- Two distinct surviving weights suffice in one episode. -/
theorem from_two {i k : I} {S : I → Prop} (hi : S i) (hk : S k) (ne : i ≠ k) :
    ∀ j, renew S j := by
  intro j
  apply renew_iff.mpr
  by_cases e : k = j
  · exact ⟨i,hi,e ▸ ne⟩
  · exact ⟨k,hk,e⟩

theorem after_one_loss (h : Three I) (lost j : I) : renew (fun k => k ≠ lost) j := by
  exact renew_iff.mpr (third h lost j)

/-- Exact size threshold for eventual full renewal from a single weight. -/
theorem from_seed_iff {i j : I} (ne : i ≠ j) :
    (∃ n, ∀ a, run renew (pulse (fun _ => False) (some (i,j))) n a) ↔ Three I := by
  rw [seed ne]
  constructor
  · rintro ⟨n,hf⟩
    exact three_needed no_start no_self (show ¬single j i from ne) hf
  · intro h
    refine ⟨2, fun a => ?_⟩
    obtain ⟨k,hk,ha⟩ := third h j a
    exact renew_iff.mpr ⟨k,(single_step j k).mpr (Ne.symm hk),ha⟩

/-- At least two survivors are necessary and sufficient for one-pulse
recovery in this family. There must be a site to recover. -/
theorem one_pulse_iff {S : I → Prop} (site : I) :
    (∀ j, renew S j) ↔ ∃ i k, S i ∧ S k ∧ i ≠ k := by
  constructor
  · intro h
    obtain ⟨k,hk,_⟩ := renew_iff.mp (h site)
    obtain ⟨i,hi,ne⟩ := renew_iff.mp (h k)
    exact ⟨i,k,hi,hk,ne⟩
  · rintro ⟨i,k,hi,hk,ne⟩
    exact from_two hi hk ne

/-- The state after each round is full, even with one loss before every
pulse. Each surviving entry must still be written again. -/
def losses : List I → I → Prop
  | [] => fun _ => True
  | i :: is => renew (fun j => losses is j ∧ j ≠ i)

theorem repeat_renewal (h : Three I) (schedule : List I) : ∀ j, losses schedule j := by
  induction schedule with
  | nil => exact fun _ => trivial
  | cons i is ih =>
    intro j
    obtain ⟨k,ki,kj⟩ := third h i j
    exact renew_iff.mpr ⟨k,⟨ih k,ki⟩,kj⟩

/-- The no-self condition is a timing constraint. At tick six the path
s → Xᵢ → Yᵢ → Rᵢ → Xⱼ → s → Xᵢ can rewrite the lone surviving weight. -/
theorem six_reopens_self {i j : I} (ne : i ≠ j) :
    ByTick (arc (single i) none) src (x i) 6 := by
  have p : Live (arc (single i) none) src 3 (relay i) := relay_three.mpr rfl
  exact ⟨6,by decide,by decide,src,⟨x j,⟨relay i,p,ne⟩,trivial⟩,trivial⟩

theorem triple : Three (Fin 3) := ⟨0,1,2,by decide,by decide,by decide⟩

end CumulativeAccessibility.PulseRenewal
