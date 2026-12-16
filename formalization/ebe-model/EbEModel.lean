/-!
# One model of Evolution by Emergence: a network that changes with use

The core (`CORE.md`) starts from one model of learning: a network whose capacity
lies in the configuration of its connections, changed by use. This file states
that model once, in core Lean, so that the other results can later be read as
facts about it. The author's two corrections to a first version set its form:
"the model is a network model with evolution and hysteresis - there is no
ledger" and "there is no ledger in reality outside us" (D89). So nothing here is
a budget. Costs, upkeep and slack are not ingredients; where they appear, they
are derived from what the connections do.

## The model

* **Nodes**, and **connections** between them with a whole-number strength.
* **Activity.** A node is active at the next step when what reaches it, from
  active nodes along its connections plus any input from outside, reaches its
  threshold.
* **Change with use.** A connection between two nodes that are active together
  strengthens by `gain`; any other connection fades by `fade`, down to zero.
  A connection of strength zero is absent, so two nodes active together form a
  new connection. Self-connections stay zero.

## What follows (all close to the definitions)

* **Variation, selection, retention, from use alone.** Nodes active together
  form a connection (`together_forms_connection`); an unused connection fades
  (`unused_fades`) and is gone after a known number of steps
  (`unused_for_long_vanishes`, `run_unused_fades`).
* **What looks like a ledger is derived.** A connection (of positive strength) used once
  and then left for `k` steps keeps its strength exactly when what one use adds covers what
  fades in between (`periodic_use_keeps_strength`); used too rarely, it fades
  (`rare_use_fades`).
* **Stronger paths reach more, with less.** Stronger connections and more
  active nodes never lower what reaches a node (`drive_mono`), so they activate
  at least as much (`stronger_activates_at_least_as_much`), and the input from
  outside needed to activate a node never rises (`stronger_needs_less_input`).
  This is the efficiency gain the author described: something that was already
  possible needs less.
* **Hysteresis: forming needs more than staying.** From a quiet network a node
  becomes active only if outside input alone reaches its threshold
  (`quiet_network_needs_input`); a node held by strong enough connections from
  active nodes stays active with no input at all (`held_node_stays_active`).
* **Emergence.** A node can be activated by two others together and by neither
  alone (`Emergent`).

## Witnesses, computed

* `loop_*`: two nodes driven from outside for three steps form a connection
  strong enough to keep each other active; after the input stops they stay
  active. The same two nodes that never got the input stay quiet. Same present
  input, different states: the state depends on history.
* `fan_*`: a node fed by two others is emergent at the start. Used together, its
  connections strengthen until one parent alone activates it: the input needed
  falls from 2 to 0, and a route that did not exist opens.
* `fading_gone`: a connection of strength 3 that is never used is gone after
  three steps.

Not in this version: a count of successors (an R over capacities), input that
arrives as new nodes, loss of nodes, validation from outside, many networks
sharing a commons. Core Lean only; no Mathlib.
-/

namespace EbEModel

/-- Sum over a list. -/
def total {V : Type} (f : V → Nat) : List V → Nat
  | [] => 0
  | x :: xs => f x + total f xs

theorem total_mono {V : Type} {f g : V → Nat} (h : ∀ x, f x ≤ g x) :
    ∀ l : List V, total f l ≤ total g l
  | [] => Nat.le_refl 0
  | x :: xs => Nat.add_le_add (h x) (total_mono h xs)

/-- A network: its nodes, each node's threshold, and how fast connections
strengthen with use and fade without it. -/
structure Net (V : Type) where
  nodes : List V
  threshold : V → Nat
  gain : Nat
  fade : Nat

/-- A state: the strength of each connection, and which nodes are active. -/
structure State (V : Type) where
  w : V → V → Nat
  act : V → Bool

variable {V : Type} [DecidableEq V]

/-- What reaches node `j`: input from outside plus the connections from active nodes. -/
def drive (N : Net V) (s : State V) (u : V → Nat) (j : V) : Nat :=
  u j + total (fun i => if s.act i then s.w i j else 0) N.nodes

/-- One step: activity from what reaches each node; connections change with use. -/
def step (N : Net V) (u : V → Nat) (s : State V) : State V where
  act j := decide (N.threshold j ≤ drive N s u j)
  w i j := if i = j then 0 else if s.act i && s.act j then s.w i j + N.gain else s.w i j - N.fade

/-- A history: the state after `n` steps, with outside input `u t` at step `t`. -/
def run (N : Net V) (u : Nat → V → Nat) (s : State V) : Nat → State V
  | 0 => s
  | n + 1 => step N (u n) (run N u s n)

/-! ## Activity -/

theorem active_next_iff (N : Net V) (u : V → Nat) (s : State V) (j : V) :
    (step N u s).act j = true ↔ N.threshold j ≤ drive N s u j := by
  simp [step]

/-! ## Change with use: variation, selection, retention -/

/-- Two different nodes active together strengthen their connection by `gain`. -/
theorem together_strengthens (N : Net V) (u : V → Nat) (s : State V) {i j : V}
    (hij : i ≠ j) (hi : s.act i = true) (hj : s.act j = true) :
    (step N u s).w i j = s.w i j + N.gain := by
  simp [step, hij, hi, hj]

/-- So two nodes active together form a connection, even where there was none. -/
theorem together_forms_connection (N : Net V) (u : V → Nat) (s : State V) {i j : V}
    (hg : 0 < N.gain) (hij : i ≠ j) (hi : s.act i = true) (hj : s.act j = true) :
    0 < (step N u s).w i j := by
  rw [together_strengthens N u s hij hi hj]; omega

/-- A connection whose ends are not active together fades by `fade`. -/
theorem unused_fades (N : Net V) (u : V → Nat) (s : State V) {i j : V}
    (hij : i ≠ j) (hnot : (s.act i && s.act j) = false) :
    (step N u s).w i j = s.w i j - N.fade := by
  cases hi : s.act i <;> cases hj : s.act j <;> simp_all [step]

/-- Fading `n` times in a row. -/
def fadeTimes (f w : Nat) : Nat → Nat
  | 0 => w
  | n + 1 => fadeTimes f w n - f

theorem fadeTimes_eq (f w : Nat) : ∀ n, fadeTimes f w n = w - n * f
  | 0 => by simp [fadeTimes]
  | n + 1 => by
    rw [fadeTimes, fadeTimes_eq f w n, Nat.sub_sub, Nat.succ_mul]

/-- An unused connection is gone once enough fading has accumulated. -/
theorem unused_for_long_vanishes {f w n : Nat} (h : w ≤ n * f) : fadeTimes f w n = 0 := by
  rw [fadeTimes_eq]; omega

/-- In a history in which the ends of a connection are never active together,
the connection fades step by step. -/
theorem run_unused_fades (N : Net V) (u : Nat → V → Nat) (s : State V) {i j : V}
    (hij : i ≠ j) :
    ∀ n, (∀ t, t < n → ((run N u s t).act i && (run N u s t).act j) = false) →
      (run N u s n).w i j = fadeTimes N.fade (s.w i j) n
  | 0, _ => rfl
  | n + 1, h => by
    show (step N (u n) (run N u s n)).w i j = fadeTimes N.fade (s.w i j) n - N.fade
    rw [unused_fades N (u n) _ hij (h n (Nat.lt_succ_self n)),
      run_unused_fades N u s hij n (fun t ht => h t (Nat.lt_succ_of_lt ht))]

/-- What looks like a ledger, derived: one use followed by `k` steps without use.
The connection keeps its strength exactly when one use adds at least what fades
in between. -/
theorem periodic_use_keeps_strength {f g w k : Nat} (hw : 0 < w) :
    w ≤ fadeTimes f (w + g) k ↔ k * f ≤ g := by
  rw [fadeTimes_eq]
  generalize k * f = m
  omega

/-- Used too rarely, it loses strength at every round of use and pause. -/
theorem rare_use_fades {f g w k : Nat} (h : g < k * f) (hw : 0 < w) :
    fadeTimes f (w + g) k < w := by
  rw [fadeTimes_eq]
  generalize k * f = m at *
  omega

/-! ## Stronger paths reach more, with less -/

omit [DecidableEq V] in
/-- Stronger connections into `j` and more active nodes never lower what reaches `j`. -/
theorem drive_mono (N : Net V) {s s' : State V} (u : V → Nat) (j : V)
    (hw : ∀ i, s.w i j ≤ s'.w i j) (ha : ∀ i, s.act i = true → s'.act i = true) :
    drive N s u j ≤ drive N s' u j := by
  unfold drive
  apply Nat.add_le_add_left
  apply total_mono
  intro i
  cases h : s.act i
  · simp
  · simp [ha i h, hw i]

theorem stronger_activates_at_least_as_much (N : Net V) {s s' : State V} (u : V → Nat) (j : V)
    (hw : ∀ i, s.w i j ≤ s'.w i j) (ha : ∀ i, s.act i = true → s'.act i = true)
    (h : (step N u s).act j = true) : (step N u s').act j = true := by
  rw [active_next_iff] at *
  exact Nat.le_trans h (drive_mono N u j hw ha)

/-- The input from outside needed to activate `j` at the next step. -/
def inputNeeded (N : Net V) (s : State V) (j : V) : Nat :=
  N.threshold j - drive N s (fun _ => 0) j

omit [DecidableEq V] in
theorem drive_split (N : Net V) (s : State V) (u : V → Nat) (j : V) :
    drive N s u j = u j + drive N s (fun _ => 0) j := by
  simp [drive]

theorem active_iff_input_covers (N : Net V) (s : State V) (u : V → Nat) (j : V) :
    (step N u s).act j = true ↔ inputNeeded N s j ≤ u j := by
  rw [active_next_iff, drive_split, inputNeeded]
  omega

omit [DecidableEq V] in
/-- The efficiency gain: with stronger connections, less input is needed. -/
theorem stronger_needs_less_input (N : Net V) {s s' : State V} (j : V)
    (hw : ∀ i, s.w i j ≤ s'.w i j) (ha : ∀ i, s.act i = true → s'.act i = true) :
    inputNeeded N s' j ≤ inputNeeded N s j := by
  have := drive_mono N (fun _ => 0) j hw ha
  unfold inputNeeded
  omega

/-! ## Hysteresis: forming needs more than staying -/

omit [DecidableEq V] in
theorem total_zero {f : V → Nat} : ∀ l : List V, (∀ x, f x = 0) → total f l = 0
  | [] => fun _ => rfl
  | x :: xs => fun h => by simp [total, h x, total_zero xs h]

/-- From a quiet network, a node becomes active only if input from outside alone
reaches its threshold. -/
theorem quiet_network_needs_input (N : Net V) (s : State V) (u : V → Nat) (j : V)
    (hquiet : ∀ i, s.act i = false) :
    (step N u s).act j = true ↔ N.threshold j ≤ u j := by
  rw [active_next_iff, drive, total_zero N.nodes (fun i => by simp [hquiet i])]
  simp

/-- A node held by strong enough connections from active nodes stays active
with no input at all. -/
theorem held_node_stays_active (N : Net V) (s : State V) (j : V)
    (hheld : N.threshold j ≤ total (fun i => if s.act i then s.w i j else 0) N.nodes) :
    (step N (fun _ => 0) s).act j = true := by
  rw [active_next_iff, drive]
  omega

/-! ## Emergence -/

/-- What a set of active nodes sends to `z` along the connections `w`. -/
def sends (N : Net V) (w : V → V → Nat) (A : V → Bool) (z : V) : Nat :=
  total (fun i => if A i then w i z else 0) N.nodes

/-- `z` is emergent from `x` and `y`: neither alone reaches its threshold, both
together do. -/
def Emergent (N : Net V) (w : V → V → Nat) (z x y : V) : Prop :=
  sends N w (fun i => decide (i = x)) z < N.threshold z ∧
  sends N w (fun i => decide (i = y)) z < N.threshold z ∧
  N.threshold z ≤ sends N w (fun i => decide (i = x ∨ i = y)) z

/-! ## Witness 1: a loop that remembers (hysteresis from use) -/

inductive Two | p | q
  deriving DecidableEq

open Two

def loopNet : Net Two := ⟨[p, q], fun _ => 4, 2, 1⟩

def quiet2 : State Two := ⟨fun _ _ => 0, fun _ => false⟩

/-- Input of 4 on both nodes for the first three steps, then nothing. -/
def pulse : Nat → Two → Nat := fun t _ => if t < 3 then 4 else 0

def never : Nat → Two → Nat := fun _ _ => 0

/-- The pulse forms a connection of strength 4 in each direction. -/
theorem loop_formed : (run loopNet pulse quiet2 3).w p q = 4 ∧ (run loopNet pulse quiet2 3).w q p = 4 := by
  decide

/-- Three steps after the input stopped, both nodes are still active. -/
theorem loop_remembers : (run loopNet pulse quiet2 6).act p = true ∧ (run loopNet pulse quiet2 6).act q = true := by
  decide

/-- The same network without the pulse is quiet, under the same present input. -/
theorem loop_without_history_quiet : (run loopNet never quiet2 6).act p = false := by
  decide

theorem loop_same_input_now : pulse 5 = never 5 := by
  funext x; simp [pulse, never]

/-! ## Witness 2: emergence, then less input needed -/

inductive Three | x | y | z
  deriving DecidableEq

open Three

def fanNet : Net Three := ⟨[x, y, z], fun n => match n with | z => 5 | _ => 1, 1, 0⟩

def fanStart : State Three :=
  ⟨fun i j => match i, j with | x, z => 3 | y, z => 3 | _, _ => 0,
   fun n => match n with | z => false | _ => true⟩

/-- Input that keeps `x` and `y` active. -/
def feedParents : Nat → Three → Nat := fun _ n => match n with | z => 0 | _ => 1

/-- At the start, `z` is emergent: `x` alone sends 3, `y` alone sends 3, together 6,
against a threshold of 5. -/
theorem fan_emergent : Emergent fanNet fanStart.w z x y := by
  unfold Emergent; decide

/-- Used together, the connection from `x` to `z` grows from 3 to 5. -/
theorem fan_strengthened : (run fanNet feedParents fanStart 3).w x z = 5 := by
  decide

/-- So `x` alone now reaches `z`'s threshold: a route that did not exist opens. -/
theorem fan_one_parent_suffices :
    fanNet.threshold z ≤ sends fanNet (run fanNet feedParents fanStart 3).w (fun i => decide (i = x)) z := by
  decide

/-- With only `x` active, the input needed to activate `z` fell from 2 to 0. -/
theorem fan_less_input :
    inputNeeded fanNet ⟨fanStart.w, fun n => decide (n = x)⟩ z = 2 ∧
    inputNeeded fanNet ⟨(run fanNet feedParents fanStart 3).w, fun n => decide (n = x)⟩ z = 0 := by
  decide

/-! ## Witness 3: what is not used fades -/

def fadeNet : Net Two := ⟨[p, q], fun _ => 4, 2, 1⟩

def unusedStart : State Two := ⟨fun i j => if i = j then 0 else 3, fun _ => false⟩

theorem fading_gone : (run fadeNet never unusedStart 3).w p q = 0 := by
  decide

end EbEModel
