import EbEModel.FiniteActivity

/-!
When does activity escape eventual periodicity?

A finite set of nodes has binary activity and natural-valued connections.
Activity can inspect weights up to a fixed cutoff. Each weight updates from
its own value and the current activity. No particular growth law is needed.
All conditions are stated along a trajectory, starting after any preparation.
-/

namespace EbEModel.Returning
open FiniteActivity

def PeriodicTail {α : Type} (x : Nat → α) : Prop :=
  ∃ a p : Nat, 0 < p ∧ ∀ t, a ≤ t → x (t+p) = x t

def Unbounded (w : Nat → Nat) : Prop := ∀ n, ∃ t, n < w t

/-- Some fixed finite range is visited arbitrarily late. -/
def RecurrentLow (w : Nat → Nat) : Prop := ∃ c, Often (fun t => w t ≤ c)

variable {V : Type} {s : Nat → State V} {K : Nat}

/-- If two times look the same to the activation rule, the next activities
agree. In particular no hidden clock may intervene. -/
def ReadsUpTo (s : Nat → State V) (K : Nat) : Prop :=
  ∀ t u, (s t).act = (s u).act →
    (∀ i j, min ((s t).w i j) K = min ((s u).w i j) K) →
    (s (t+1)).act = (s (u+1)).act

/-- This assumption permits arbitrary interaction through activity.
One weight cannot read another directly for its own update. -/
def OwnUpdate (s : Nat → State V) : Prop :=
  ∀ i j t u, (s t).act = (s u).act → (s t).w i j = (s u).w i j →
    (s (t+1)).w i j = (s (u+1)).w i j

private theorem prefix_bound (w : Nat → Nat) (k : Nat) :
    ∃ b, ∀ t, t < k → w t ≤ b := by
  induction k with
  | zero => exact ⟨0, by intros; omega⟩
  | succ k ih =>
    obtain ⟨b,hb⟩ := ih
    refine ⟨max b (w k), ?_⟩
    intro t ht
    by_cases h : t=k
    · subst t; omega
    · have := hb t (by omega); omega

/-- Every future of an eventually periodic word is equal to a future
starting in its finite prefix plus one period. -/
private theorem short_future {α : Type} {x : Nat → α} (e : PeriodicTail x) :
    ∃ B, ∀ t, ∃ j, j < B ∧ ∀ d, x (t+d) = x (j+d) := by
  obtain ⟨a,p,hp,h⟩ := e
  refine ⟨a+p, ?_⟩
  intro t
  induction t using Nat.strongRecOn with
  | ind t ih =>
    by_cases ht : t < a+p
    · exact ⟨t, ht, fun _ => rfl⟩
    obtain ⟨j,hj,hf⟩ := ih (t-p) (by omega)
    refine ⟨j,hj,fun d => ?_⟩
    rw [← hf d]
    exact (show x (t+d) = x (t-p+d) by
      have hh := h (t-p+d) (by omega)
      rwa [show t-p+d+p = t+d by omega] at hh)

private theorem repeated_future_bounded (w : Nat → Nat) (a b : Nat) (h : a < b)
    (same : ∀ d, w (a+d) = w (b+d)) : ¬Unbounded w := by
  obtain ⟨m,hm⟩ := prefix_bound w b
  intro grow
  obtain ⟨k,hk⟩ := grow m
  suffices w k ≤ m by omega
  clear hk
  induction k using Nat.strongRecOn with
  | ind k ih =>
    by_cases hb : k < b
    · exact hm k hb
    have e := same (k-b)
    rw [show b+(k-b)=k by omega] at e
    rw [← e]
    exact ih _ (by omega)

/-- An unbounded connection which revisits a finite range rules out
eventual periodicity even if activity can read the entire weight. -/
theorem recurrent_forces_aperiodicity (own : OwnUpdate s) (i j : V)
    (grow : Unbounded (fun t => (s t).w i j))
    (low : RecurrentLow (fun t => (s t).w i j)) :
    ¬PeriodicTail (fun t => (s t).act) := by
  intro per
  obtain ⟨c,hc⟩ := low
  obtain ⟨v,hv⟩ := fixed_value _ hc (fun t => (s t).w i j) c (fun _ h => h)
  obtain ⟨B,hB⟩ := short_future per
  let f (t : Nat) := Classical.choose (hB t)
  have spec (t : Nat) : f t < B ∧ ∀ d, (s (t+d)).act = (s (f t+d)).act :=
    Classical.choose_spec (hB t)
  obtain ⟨r,hr⟩ := fixed_value _ hv f B (fun t _ => Nat.le_of_lt (spec t).1)
  obtain ⟨a,_,⟨_,ha⟩,fa⟩ := hr 0
  obtain ⟨b,ht,⟨_,hb⟩,fb⟩ := hr (a+1)
  refine repeated_future_bounded _ a b ht ?_ grow
  intro d
  induction d with
  | zero => exact ha.trans hb.symm
  | succ d ih =>
    apply own i j (a+d) (b+d) _ ih
    rw [(spec a).2 d, (spec b).2 d, fa, fb]

private theorem common_bounds {E : Type} (edges : List E) (w : E → Nat → Nat) (K : Nat)
    (h : ∀ e, ¬(Unbounded (w e) ∧ Often (fun t => w e t < K))) :
    ∃ T B, ∀ e, e ∈ edges →
      (∀ t, w e t ≤ B) ∨ (∀ t, T ≤ t → K ≤ w e t) := by
  induction edges with
  | nil => exact ⟨0,0,by simp⟩
  | cons e l ih =>
    obtain ⟨T,B,tail⟩ := ih
    by_cases big : Unbounded (w e)
    · have high : ¬Often (fun t => w e t < K) := fun low => h e ⟨big,low⟩
      simp only [Often, Classical.not_forall, not_exists, not_and, Nat.not_lt] at high
      obtain ⟨n,hn⟩ := high
      refine ⟨max T n,B,?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl|hx
      · exact Or.inr fun t ht => hn t (by omega)
      · exact (tail x hx).imp_right fun H t ht => H t (by omega)
    · simp only [Unbounded, Classical.not_forall, not_exists, Nat.not_lt] at big
      obtain ⟨m,hm⟩ := big
      refine ⟨T,max B m,?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl|hx
      · exact Or.inl fun t => Nat.le_trans (hm t) (Nat.le_max_right _ _)
      · exact (tail x hx).imp_left fun H t => Nat.le_trans (H t) (Nat.le_max_left _ _)

/-- On the eventual tail, each edge is either bounded or stays forever at
or above the cutoff. The latter values may be forgotten. -/
theorem periodic_without_returns (nodes : List V) (cover : ∀ i, i ∈ nodes)
    (read : ReadsUpTo s K) (own : OwnUpdate s)
    (no : ∀ i j, ¬(Unbounded (fun t => (s t).w i j) ∧
        Often (fun t => (s t).w i j < K))) :
    PeriodicTail (fun t => (s t).act) := by
  let edges := nodes.flatMap fun i => nodes.map fun j => (i,j)
  have mem (i j : V) : (i,j) ∈ edges :=
    List.mem_flatMap.mpr ⟨i,cover i,List.mem_map.mpr ⟨j,cover j,rfl⟩⟩
  let w (e : V × V) (t : Nat) := (s t).w e.1 e.2
  obtain ⟨T,B,split⟩ := common_bounds edges w K (fun e => no e.1 e.2)
  have often : Often (fun t => T ≤ t) := fun n => ⟨max n T, by omega, by omega⟩
  obtain ⟨P,hp,_,light⟩ := fixed_coords nodes _ often
    (fun t i => if (s t).act i then 1 else 0) 1 (by intros; split <;> omega)
  obtain ⟨Q,hq,keep,weights⟩ := fixed_coords edges _ hp (fun t e => min (w e t) B) B
    (fun _ _ => Nat.min_le_right _ _)
  obtain ⟨a,ha,qa⟩ := hq T
  obtain ⟨b,hb,qb⟩ := hq (a+1)
  have same (d : Nat) :
      (s (a+d)).act = (s (b+d)).act ∧
      ∀ e, (∀ t, w e t ≤ B) → w e (a+d) = w e (b+d) := by
    induction d with
    | zero =>
      constructor
      · funext i
        have h := light a b (keep a qa) (keep b qb) i (cover i)
        change (s a).act i = (s b).act i
        cases hx : (s a).act i <;> cases hy : (s b).act i <;> simp_all only [ite_true,
          ite_false, Bool.false_eq_true, Nat.zero_ne_one, Nat.one_ne_zero]
      · intro e small
        have eq := weights a b qa qb e (mem e.1 e.2)
        rw [Nat.min_eq_left (small a), Nat.min_eq_left (small b)] at eq
        exact eq
    | succ d ih =>
      constructor
      · apply read (a+d) (b+d) ih.1
        intro i j
        change min (w (i,j) (a+d)) K = min (w (i,j) (b+d)) K
        rcases split (i,j) (mem i j) with small|high
        · rw [ih.2 _ small]
        · rw [Nat.min_eq_right (high _ (by omega)), Nat.min_eq_right (high _ (by omega))]
      · intro e small
        exact own e.1 e.2 _ _ ih.1 (ih.2 e small)
  refine ⟨a,b-a,by omega,?_⟩
  intro t ht
  have e := (same (t-a)).1.symm
  rwa [show b+(t-a)=t+(b-a) by omega, show a+(t-a)=t by omega] at e

/-- Exact criterion under two update conditions. The same edge must
be both unbounded and recurrent below the activation cutoff. -/
theorem escape_iff (nodes : List V) (cover : ∀ i, i ∈ nodes)
    (read : ReadsUpTo s K) (own : OwnUpdate s) :
    ¬PeriodicTail (fun t => (s t).act) ↔
      ∃ i j, Unbounded (fun t => (s t).w i j) ∧ Often (fun t => (s t).w i j < K) := by
  constructor
  · intro non
    apply Classical.byContradiction
    intro no
    exact non (periodic_without_returns nodes cover read own
      (fun i j h => no ⟨i,j,h⟩))
  · rintro ⟨i,j,grow,low⟩
    apply recurrent_forces_aperiodicity own i j grow
    refine ⟨K,fun n => ?_⟩
    obtain ⟨t,ht,hl⟩ := low n
    exact ⟨t,ht,Nat.le_of_lt hl⟩

/-- Any finite bound on all link values restores periodic activity under
these hypotheses, even if the cutoff was chosen much larger. -/
theorem bounded_periodic (nodes : List V) (cover : ∀ i, i ∈ nodes)
    (read : ReadsUpTo s K) (own : OwnUpdate s)
    (B : Nat) (hw : ∀ t i j, (s t).w i j ≤ B) : PeriodicTail (fun t => (s t).act) := by
  apply periodic_without_returns nodes cover read own
  intro i j both
  obtain ⟨t,h⟩ := both.1 B
  exact Nat.not_lt_of_ge (hw t i j) h

end EbEModel.Returning
