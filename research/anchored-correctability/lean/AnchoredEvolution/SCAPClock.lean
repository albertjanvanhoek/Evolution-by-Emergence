import AnchoredEvolution.SCAP

/-!
# SCAP in time (D111)

A review starts with private readings. All active baseline links may carry
a complete record in parallel in one round. New records can be sent only in
the following round. The schedule is public and the same in all worlds.

The upper bound below holds for *any* local deterministic procedure. Pooling
faithful evidence attains it. The five SCAP conditions remain those of
Anchored.SCAP.Invariant. They alone need not make a particular deadline.
-/

namespace Anchored.SCAP.Clock
open Persistence Network UnifiedTracking Realization CumulativeReproduction

variable {I W S X A : Type}

/-- Append temporal paths, including their waiting steps. -/
theorem append_time {E : Nat → I → I → Prop} {a b c : I} {s t u : Nat}
    (h : TReach E a b s t) (k : TReach E b c t u) : TReach E a c s u := by
  induction h with
  | here le => exact treach_wait_until k _ _ (Nat.add_sub_of_le le).symm
  | wait _ ih => exact .wait (ih k)
  | hop e _ ih => exact .hop e (ih k)

/-- What can reach seat b in D rounds agrees between worlds u and v. -/
def Same (E : Nat → I → I → Prop) (read : I → W → S) (D : Nat) (b : I) (u v : W) :=
  ∀ a, TReach E a b 0 D → read a u = read a v

/-- All access to the world is through initial readings. A later update
may use its own memory and the senders actually available at this tick. -/
def Local (E : Nat → I → I → Prop) (read : I → W → S) (x : Nat → I → W → X) : Prop :=
  (∀ i u v, read i u = read i v → x 0 i u = x 0 i v) ∧
  ∀ t i u v, x t i u = x t i v → (∀ j, E t j i → x t j u = x t j v) →
    x (t+1) i u = x (t+1) i v

theorem local_limit {E : Nat → I → I → Prop} {read : I → W → S}
    {x : Nat → I → W → X} (hx : Local E read x) {u v : W} {D : Nat} {b : I}
    (h : Same E read D b u v) : x D b u = x D b v := by
  induction D generalizing b with
  | zero => exact hx.1 b u v (h b (.here (by omega)))
  | succ t ih =>
    apply hx.2
    · exact ih (fun a r => h a (treach_extend r _ (by omega)))
    · intro j e
      exact ih (fun a r => h a (append_time r (.hop e (.here (by omega)))))

def Solves (C : Content W) (x : W → X) (task : W → A) :=
  ∃ decideFrom : X → A, ∀ w, C w → decideFrom (x w) = task w

def Can (C : Content W) (E : Nat → I → I → Prop) (read : I → W → S)
    (D : Nat) (b : I) (task : W → A) :=
  ∀ u v, C u → C v → Same E read D b u v → task u = task v

theorem every_solution_needs_a_route {E : Nat → I → I → Prop} {read : I → W → S}
    {x : Nat → I → W → X} {D : Nat} {b : I} {C : Content W} {task : W → A}
    (hx : Local E read x) (h : Solves C (x D b) task) : Can C E read D b task := by
  obtain ⟨f, hf⟩ := h
  intro u v hu hv eq
  rw [← hf u hu, ← hf v hv, local_limit hx eq]

/-- Every node keeps its evidence and intersects it with the reports that
arrived on this tick. This is for reliable observations of a fixed world. -/
def tick (E : Nat → I → I → Prop) (ch : I → I → Channel W)
    (t : Nat) (x : I → Content W) : I → Content W :=
  fun i v => x i v ∧ ∀ j, E t j i → ch j i (x j) v

def pool (C : Content W) (E : Nat → I → I → Prop) (ch : I → I → Channel W)
    (read : I → W → S) (w : W) : Nat → I → Content W
  | 0 => fun i v => C v ∧ read i w = read i v
  | t+1 => tick E ch t (pool C E ch read w t)

def Exact (C : Content W) (E : Nat → I → I → Prop) (ch : I → I → Channel W) :=
  ∀ t j i, E t j i → FaithfulChannel C (ch j i)

variable {C : Content W} {E : Nat → I → I → Prop} {ch : I → I → Channel W}
  {read : I → W → S} {w v : W} {s D : Nat} {a b : I}

theorem pool_local (C : Content W) (E : Nat → I → I → Prop) (ch : I → I → Channel W)
    (read : I → W → S) : Local E read (fun t i w => pool C E ch read w t i) := by
  constructor
  · intro i u v h
    simp only [pool, h]
  · intro t i u v h hi
    funext y
    simp only [pool, tick, h]
    apply propext
    constructor
    · exact fun ⟨p,q⟩ => ⟨p, fun j e => Eq.mp (congrArg (fun z => ch j i z y) (hi j e)) (q j e)⟩
    · exact fun ⟨p,q⟩ => ⟨p, fun j e => Eq.mpr (congrArg (fun z => ch j i z y) (hi j e)) (q j e)⟩

theorem honest_survives (hc : Exact C E ch) (hw : C w)
    (read : I → W → S) (D : Nat) (b : I) : pool C E ch read w D b w := by
  induction D generalizing b with
  | zero => exact ⟨hw, rfl⟩
  | succ t ih => exact ⟨ih b, fun j e => (hc t j b e).2 _ _ hw (ih j)⟩

theorem retained {s t : Nat} (h : s ≤ t) (h' : pool C E ch read w t b v) :
    pool C E ch read w s b v := by
  induction h with
  | refl => exact h'
  | step _ ih => exact ih h'.1

theorem backtrack (hc : Exact C E ch) (hv : C v) (r : TReach E a b s D)
    (h : pool C E ch read w D b v) : pool C E ch read w s a v := by
  induction r with
  | here le => exact retained le h
  | wait _ ih => exact (ih h).1
  | @hop a j b t d e _ ih => exact (hc t a j e).1 _ _ hv ((ih h).2 a e)

/-- Exactly the worlds with equal reachable evidence survive. -/
theorem pool_iff (hc : Exact C E ch) :
    pool C E ch read w D b v ↔ C v ∧ Same E read D b w v := by
  constructor
  · intro h
    have hv : C v := (retained (Nat.zero_le _) h).1
    exact ⟨hv, fun _ r => (backtrack hc hv r h).2⟩
  · rintro ⟨hv, h⟩
    rw [local_limit (pool_local C E ch read) h]
    exact honest_survives hc hv _ _ _

/-- An extensional decision rule exists for any task constant on observation
classes. Choosing representatives here is classical, with no complexity bound. -/
theorem decoder [Nonempty A] {x : W → X} {task : W → A}
    (h : ∀ u v, C u → C v → x u = x v → task u = task v) : Solves C x task := by
  classical
  let f (z : X) := if hz : ∃ w, C w ∧ x w = z then task hz.choose else Classical.ofNonempty
  refine ⟨f, ?_⟩
  intro w hw
  have he : ∃ v, C v ∧ x v = x w := ⟨w, hw, rfl⟩
  dsimp only [f]
  rw [dif_pos he]
  exact h _ _ he.choose_spec.1 hw he.choose_spec.2

theorem pool_optimal [Nonempty A] (hc : Exact C E ch) (task : W → A) :
    Solves C (fun w => pool C E ch read w D b) task ↔ Can C E read D b task := by
  refine ⟨every_solution_needs_a_route (pool_local C E ch read), fun h => decoder ?_⟩
  intro u v hu hv he
  have hs : pool C E ch read u D b v := by rw [he]; exact honest_survives hc hv _ _ _
  exact h u v hu hv ((pool_iff hc).mp hs).2

/-- The web may have extra unverified edges. Use just its active baseline. -/
def active (E₀ : I → I → Prop) (Et : Nat → I → I → Prop) : Nat → I → I → Prop :=
  fun t i j => E₀ i j ∧ Et t i j

variable {E₀ : I → I → Prop} {Et : Nat → I → I → Prop} {record evidence : I → Nat → Content W}
  {ℓ : Ledger} {items R : Nat}

theorem active_exact (h : Invariant E₀ Et C ch record evidence ℓ items R) :
    Exact C (active E₀ Et) ch := fun _ j i e => h.faithful j i e.1

theorem active_repair (h : Invariant E₀ Et C ch record evidence ℓ items R) :
    RepairWithin (active E₀ Et) E₀ R := by
  intro t i j e
  obtain ⟨s, ht, hs, he⟩ := h.repairable t i j e
  exact ⟨s, ht, hs, e, he⟩

/-- When all relevant private readings fit the repair bound, simultaneous
pooling attains every decision they jointly determine. -/
theorem scap_by_deadline [Nonempty A] (h : Invariant E₀ Et C ch record evidence ℓ items R)
    {task : W → A} (paths : ∀ i, ∃ m, ReachIn E₀ i b m ∧ m * (R+1) ≤ D)
    (inform : ∀ u v, C u → C v → (∀ i, read i u = read i v) → task u = task v) :
    Solves C (fun w => pool C (active E₀ Et) ch read w D b) task ∧ ℓ.Affordable items := by
  refine ⟨(pool_optimal (active_exact h) task).2 ?_, h.affordable⟩
  intro u v hu hv hs
  apply inform u v hu hv
  intro i
  obtain ⟨m, hr, hm⟩ := paths i
  exact hs i (treach_extend (repair_bounds_delay (active_repair h) hr 0) _ (by omega))

end Anchored.SCAP.Clock
