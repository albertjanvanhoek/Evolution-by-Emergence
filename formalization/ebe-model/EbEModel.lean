/-!
# One model of Evolution by Emergence: the ledger and accessibility

The core (`CORE.md`, `formalization/ebe-core/EbECore.lean`) collects results proved
in many separate settings. This file starts one model in which they can be read
together. Version 1 covers two parts and how they meet:

* **The ledger.** A kept repertoire takes up resources from outside (`uptake`) and
  costs something to keep (`upkeep`). Slack is uptake minus upkeep. The
  repertoire is viable while slack is not negative.
* **Accessibility.** From what is kept, other capacities can be made through
  one-step derivations, each with a cost (`edge`). A capacity is accessible
  within a budget when some route to it costs no more than the budget. What is
  *reachable now* is what is accessible within the current slack.

Keeping a new capacity changes both at once: it adds upkeep (and possibly
uptake), and it adds a starting point and possibly cheaper derivations. The two
kinds of gain that the repository distinguishes elsewhere appear here as one
pair of definitions:

* an **opening**: something not accessible within a budget becomes accessible;
* a **lower cost**: something already possible becomes cheaper to reach. This is
  the efficiency gain, the "delta" the author asked about (D89).

Results, all close to their definitions:
* `slack_after_keeping` and `self_financing_keeps_slack`: the ledger of keeping one item.
* `route_transfer` and `retention_preserves_access`: if keeping something never
  removes an old starting point or raises an old cost, nothing accessible is lost.
* `lower_cost_opens_at_some_budget`: a lower cost is an opening at some budget.
* `no_opening_at_generous_budget`: at a budget large enough for both, a lower cost
  is invisible to a count of what is accessible.
* `paid_opening_needs_saving` and `saving_over_upkeep_opens`: when keeping an item
  that adds no uptake, it makes something reachable now exactly when the route it
  saves exceeds its own upkeep.
* `turn_keeps_reach_now`: a turn of the vortex (a kept change that does not lower
  slack and widens access) keeps everything that was reachable now reachable now.
* `witness_*`: a five-capacity example in which every premise holds: a kept
  intermediate lowers a cost, a kept tool makes a new derivation, and a turn.

Not in version 1: the reproduction count R_E over capacities, input from outside,
many nodes sharing a commons, time and forgetting as a process, validation from
outside. Core Lean only; no Mathlib.
-/

namespace EbEModel

/-- Sum of a cost over a list. -/
def total {C : Type} (f : C → Nat) : List C → Nat
  | [] => 0
  | x :: xs => f x + total f xs

/-- One model: what a kept repertoire takes up, what each kept capacity costs to
keep, and the one-step derivations available from a repertoire, with their costs.
`edge R x z = some k` means: with repertoire `R` kept, capacity `z` can be made
from capacity `x` at cost `k`. The derivations may depend on what is kept (a kept
tool can make a new derivation or a cheaper one). -/
structure Model (C : Type) where
  uptake : List C → Nat
  upkeep : C → Nat
  edge : List C → C → C → Option Nat

variable {C : Type}

/-! ## The ledger -/

/-- What the repertoire costs to keep, each step. -/
def upkeepOf (M : Model C) (R : List C) : Nat := total M.upkeep R

/-- Slack: uptake minus upkeep. -/
def slack (M : Model C) (R : List C) : Int := (M.uptake R : Int) - (upkeepOf M R : Int)

/-- A repertoire is viable while its slack is not negative. -/
def Viable (M : Model C) (R : List C) : Prop := 0 ≤ slack M R

theorem viable_iff (M : Model C) (R : List C) :
    Viable M R ↔ (upkeepOf M R : Int) ≤ M.uptake R := by
  unfold Viable slack; omega

/-- Keeping one more capacity changes slack by the uptake it adds minus its upkeep. -/
theorem slack_after_keeping (M : Model C) (R : List C) (y : C) :
    slack M (y :: R) = slack M R + ((M.uptake (y :: R) : Int) - M.uptake R) - M.upkeep y := by
  unfold slack upkeepOf; simp only [total]; omega

/-- A kept capacity that adds at least its own upkeep in uptake does not lower slack. -/
theorem self_financing_keeps_slack (M : Model C) (R : List C) (y : C)
    (h : M.uptake R + M.upkeep y ≤ M.uptake (y :: R)) :
    slack M R ≤ slack M (y :: R) := by
  rw [slack_after_keeping]; omega

/-- A kept capacity that adds less uptake than its upkeep lowers slack. -/
theorem unfinanced_lowers_slack (M : Model C) (R : List C) (y : C)
    (h : M.uptake (y :: R) < M.uptake R + M.upkeep y) :
    slack M (y :: R) < slack M R := by
  rw [slack_after_keeping]; omega

/-! ## Accessibility -/

/-- A route from the kept repertoire to a capacity, with its total cost. -/
inductive Route (M : Model C) (R : List C) : C → Nat → Prop
  | kept {x : C} : x ∈ R → Route M R x 0
  | step {x z : C} {c k : Nat} : Route M R x c → M.edge R x z = some k → Route M R z (c + k)

/-- Accessible within budget `b`: some route costs at most `b`. -/
def AccessibleWithin (M : Model C) (R : List C) (b : Nat) (z : C) : Prop :=
  ∃ c, Route M R z c ∧ c ≤ b

/-- Reachable now: some route costs no more than the current slack. -/
def ReachableNow (M : Model C) (R : List C) (z : C) : Prop :=
  ∃ c, Route M R z c ∧ (c : Int) ≤ slack M R

theorem accessible_mono_budget (M : Model C) (R : List C) {b b' : Nat} (hb : b ≤ b')
    {z : C} (h : AccessibleWithin M R b z) : AccessibleWithin M R b' z := by
  obtain ⟨c, hr, hc⟩ := h
  exact ⟨c, hr, Nat.le_trans hc hb⟩

/-- `R'` dominates `R`: every kept starting point stays, and every derivation stays
available at no higher cost. -/
def Dominates (M : Model C) (R R' : List C) : Prop :=
  (∀ x, x ∈ R → x ∈ R') ∧
  (∀ x z k, M.edge R x z = some k → ∃ k', M.edge R' x z = some k' ∧ k' ≤ k)

/-- Every route under `R` has a route under a dominating `R'` that costs no more. -/
theorem route_transfer (M : Model C) {R R' : List C} (hd : Dominates M R R')
    {z : C} {c : Nat} (h : Route M R z c) : ∃ c', c' ≤ c ∧ Route M R' z c' := by
  induction h with
  | kept hx => exact ⟨0, Nat.le_refl 0, Route.kept (hd.1 _ hx)⟩
  | step _ he ih =>
    obtain ⟨c', hc', hr'⟩ := ih
    obtain ⟨k', he', hk'⟩ := hd.2 _ _ _ he
    exact ⟨c' + k', Nat.add_le_add hc' hk', Route.step hr' he'⟩

/-- Retention that dominates loses no access at any budget. -/
theorem retention_preserves_access (M : Model C) {R R' : List C} (hd : Dominates M R R')
    {b : Nat} {z : C} (h : AccessibleWithin M R b z) : AccessibleWithin M R' b z := by
  obtain ⟨c, hr, hc⟩ := h
  obtain ⟨c', hc', hr'⟩ := route_transfer M hd hr
  exact ⟨c', hr', Nat.le_trans hc' hc⟩

/-! ## Openings and lower costs -/

/-- An opening at budget `b`: not accessible within `b` under `R`, accessible under `R'`. -/
def Opening (M : Model C) (R R' : List C) (b : Nat) (z : C) : Prop :=
  ¬ AccessibleWithin M R b z ∧ AccessibleWithin M R' b z

/-- A lower cost: `z` was already possible under `R`, and `R'` has a route cheaper
than every route under `R`. -/
def LowerCost (M : Model C) (R R' : List C) (z : C) : Prop :=
  (∃ c, Route M R z c) ∧ ∃ c', Route M R' z c' ∧ ∀ c, Route M R z c → c' < c

/-- A lower cost is an opening at some budget. -/
theorem lower_cost_opens_at_some_budget (M : Model C) {R R' : List C} {z : C}
    (h : LowerCost M R R' z) : ∃ b, Opening M R R' b z := by
  obtain ⟨_, c', hr', hlt⟩ := h
  refine ⟨c', ?_, ⟨c', hr', Nat.le_refl c'⟩⟩
  intro ⟨c, hr, hc⟩
  have := hlt c hr
  omega

/-- At a budget at which `z` was already accessible, there is no opening, however
much cheaper it became: a count of what is accessible at a generous budget does
not see a lower cost. -/
theorem no_opening_at_generous_budget (M : Model C) {R R' : List C} {b : Nat} {z : C}
    (h : AccessibleWithin M R b z) : ¬ Opening M R R' b z :=
  fun ho => ho.1 h

/-! ## Paid openings: the ledger meets accessibility -/

/-- Keep `y` without extra uptake. If `z` was not reachable now before, and is
reachable now after, then the route saved exceeds `y`'s upkeep: every old route
costs more than the new one plus that upkeep. -/
theorem paid_opening_needs_saving (M : Model C) {R : List C} {y z : C}
    (hup : M.uptake (y :: R) = M.uptake R)
    (hbefore : ∀ c, Route M R z c → slack M R < (c : Int))
    {c' : Nat} (_hafter : Route M (y :: R) z c') (hc' : (c' : Int) ≤ slack M (y :: R)) :
    ∀ c, Route M R z c → (c' : Int) + M.upkeep y < c := by
  intro c hr
  have h1 := hbefore c hr
  have h2 := slack_after_keeping M R y
  rw [hup] at h2
  omega

/-- Conversely: if a new route plus `y`'s upkeep fits in the old slack, keeping `y`
(without extra uptake) makes `z` reachable now. -/
theorem saving_over_upkeep_opens (M : Model C) {R : List C} {y z : C}
    (hup : M.uptake (y :: R) = M.uptake R)
    {c' : Nat} (hafter : Route M (y :: R) z c')
    (hfit : (c' : Int) + M.upkeep y ≤ slack M R) :
    ReachableNow M (y :: R) z := by
  refine ⟨c', hafter, ?_⟩
  have h2 := slack_after_keeping M R y
  rw [hup] at h2
  omega

/-! ## A turn of the vortex -/

/-- A turn: keeping `y` keeps the repertoire viable, does not lower slack, loses no
access, and opens something at some budget. -/
def Turn (M : Model C) (R : List C) (y : C) : Prop :=
  Viable M (y :: R) ∧ slack M R ≤ slack M (y :: R) ∧ Dominates M R (y :: R) ∧
  ∃ b z, Opening M R (y :: R) b z

/-- After a turn, everything that was reachable now is still reachable now. -/
theorem turn_keeps_reach_now (M : Model C) {R : List C} {y z : C}
    (ht : Turn M R y) (h : ReachableNow M R z) : ReachableNow M (y :: R) z := by
  obtain ⟨_, hs, hd, _⟩ := ht
  obtain ⟨c, hr, hc⟩ := h
  obtain ⟨c', hc', hr'⟩ := route_transfer M hd hr
  exact ⟨c', hr', by omega⟩

/-! ## A witness: five capacities -/

inductive Cap
  | a | b | c | d | e
  deriving DecidableEq

open Cap

/-- `b` brings in 3 units of uptake; `d` is a tool that makes a direct derivation
of `e` possible. Base uptake 10. -/
def wUptake (R : List Cap) : Nat := 10 + (if b ∈ R then 3 else 0)

def wUpkeep : Cap → Nat
  | a => 2 | b => 1 | c => 1 | d => 1 | e => 1

def wEdge (R : List Cap) : Cap → Cap → Option Nat
  | a, b => some 4
  | b, c => some 2
  | a, c => some 9
  | a, e => if d ∈ R then some 1 else none
  | _, _ => none

def W : Model Cap := ⟨wUptake, wUpkeep, wEdge⟩

/-- Under `[a]`, every route to `c` costs at least 6, and `d` and `e` cannot be reached. -/
def invA : Cap → Nat → Prop
  | a, _ => True
  | b, n => 4 ≤ n
  | c, n => 6 ≤ n
  | d, _ => False
  | e, _ => False

theorem routes_from_a {z : Cap} {n : Nat} (h : Route W [a] z n) : invA z n := by
  induction h with
  | kept hx => simp_all [invA]
  | @step x y m k _ he ih =>
    cases x <;> cases y <;> simp_all [W, wEdge, invA] <;> omega

theorem witness_slack : slack W [a] = 8 ∧ slack W [b, a] = 10 := by decide

theorem r_ac : Route W [a] c 6 :=
  Route.step (Route.step (Route.kept (by decide : a ∈ [a])) (rfl : W.edge [a] a b = some 4))
    (rfl : W.edge [a] b c = some 2)

theorem r_bac : Route W [b, a] c 2 :=
  Route.step (Route.kept (by decide : b ∈ [b, a])) (rfl : W.edge [b, a] b c = some 2)

theorem r_dae : Route W [d, a] e 1 :=
  Route.step (Route.kept (by decide : a ∈ [d, a])) (by decide : W.edge [d, a] a e = some 1)

/-- Keeping the intermediate `b` lowers the cost of `c` from 6 to 2. -/
theorem witness_lower_cost : LowerCost W [a] [b, a] c := by
  refine ⟨⟨6, r_ac⟩, 2, r_bac, ?_⟩
  intro n hr
  have := routes_from_a hr
  simp [invA] at this
  omega

/-- Keeping the tool `d` opens `e` at every budget of at least 1; before, `e` was
not accessible at any budget. -/
theorem witness_tool_opens {n : Nat} (hn : 1 ≤ n) : Opening W [a] [d, a] n e :=
  ⟨fun ⟨_, hr, _⟩ => routes_from_a hr, ⟨1, r_dae, hn⟩⟩

theorem witness_dominates_b : Dominates W [a] [b, a] := by
  refine ⟨fun x hx => by simp_all, ?_⟩
  intro x z k he
  refine ⟨k, ?_, Nat.le_refl k⟩
  cases x <;> cases z <;> simp_all [W, wEdge]

/-- Keeping `b` is a turn: slack rises from 8 to 10, nothing is lost, and `c` opens
at budget 2. -/
theorem witness_turn : Turn W [a] b := by
  refine ⟨by unfold Viable; decide, by decide, witness_dominates_b, 2, c, ?_, ⟨2, r_bac, Nat.le_refl 2⟩⟩
  intro ⟨n, hr, hn⟩
  have := routes_from_a hr
  simp [invA] at this
  omega

/-- The paid opening in numbers: keeping `b` costs 1 and adds 3 uptake; `c` becomes
reachable now at cost 2, against 6 before. -/
theorem witness_reachable_now : ReachableNow W [b, a] c :=
  ⟨2, r_bac, by decide⟩

end EbEModel
