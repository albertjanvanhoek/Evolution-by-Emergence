import EbEModel

/-!
Three labelled nodes of #188. A frame stores the independent entries of a
symmetric state. All transitions below call EbEModel.step. 'realise' proves
that using the three entries preserves the entire directed state, including
the other three entries and all diagonal entries. Core Lean only.
-/

namespace EbEModel.Vortex
open Three

abbrev Lights := Bool × Bool × Bool
def dark : Lights := (false, false, false)
def A : Lights := (true, false, false)
def B : Lights := (false, true, false)
def C : Lights := (false, false, true)
def AB : Lights := (true, true, false)
def AC : Lights := (true, false, true)
def BC : Lights := (false, true, true)
def ABC : Lights := (true, true, true)

def pick {α : Type} (a b c : α) : Three → α
  | x => a
  | y => b
  | z => c

def lit (l : Lights) := pick l.1 l.2.1 l.2.2
def net (g f h : Nat) : Net Three := ⟨[x,y,z], fun _ => h, g, f⟩

structure Frame where
  on : Lights
  ab : Nat
  ac : Nat
  bc : Nat
  deriving DecidableEq, Repr

def Frame.state (r : Frame) : State Three :=
  ⟨pick (pick 0 r.ab r.ac) (pick r.ab 0 r.bc) (pick r.ac r.bc 0), lit r.on⟩

def observe (s : State Three) : Frame :=
  ⟨(s.act x, s.act y, s.act z), s.w x y, s.w x z, s.w y z⟩

def next (N : Net Three) (r : Frame) (u : Three → Nat := fun _ => 0) : Frame :=
  observe (step N u r.state)

theorem realise (N : Net Three) (r : Frame) (u : Three → Nat) :
    (next N r u).state = step N u r.state := by
  have hw : (next N r u).state.w = (step N u r.state).w := by
    funext i j
    cases i <;> cases j <;> first | rfl | simp [next, observe, step, Frame.state, pick, and_comm]
  have ha : (next N r u).state.act = (step N u r.state).act := by
    funext i
    cases i <;> rfl
  exact (congrArg (fun w => State.mk w (next N r u).state.act) hw).trans
    (congrArg (State.mk (step N u r.state).w) ha)

theorem observe_state (r : Frame) : observe r.state = r := rfl

def zero : Frame := ⟨dark, 0, 0, 0⟩
def pulses (h : Nat) (last : Lights) : Nat → Three → Nat
  | 0 => pick h h 0
  | 3 => fun i => if lit last i then h else 0
  | _ => fun _ => 0

/-- Step zero is just after the second pulse. -/
def start (N : Net Three) (last : Lights) :=
  run N (pulses (N.threshold x) last) zero.state 4

def coast (N : Net Three) (s : State Three) :=
  run N (fun _ _ => 0) s

theorem coast_add (N : Net Three) (s : State Three) (i j : Nat) :
    coast N s (i + j) = coast N (coast N s i) j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    change step N _ (coast N s (i+j)) = step N _ (coast N (coast N s i) j)
    rw [ih]

/-- A list of rows is a proof certificate only after checking every transition. -/
theorem follow (N : Net Three) (s : State Three) (F : Nat → Frame) (n : Nat)
    (h0 : s = (F 0).state) (ht : ∀ i, i < n → next N (F i) = F (i+1)) :
    ∀ i, i ≤ n → coast N s i = (F i).state := by
  intro i hi
  induction i with
  | zero => exact h0
  | succ i ih =>
    change step N (fun _ => 0) (coast N s i) = _
    rw [ih (by omega), ← realise, ht i hi]

theorem state_ext {s t : State Three} (hw : ∀ i j, s.w i j = t.w i j)
    (ha : ∀ i, s.act i = t.act i) : s = t := by
  cases s
  cases t
  exact congr (congrArg State.mk (funext fun i => funext (hw i))) (funext ha)

def wheel := net 5 1 1
def drift := net 9 1 5

def orbit : Nat → Frame
  | 0 => ⟨AC,3,0,0⟩
  | 1 => ⟨B,2,5,0⟩
  | 2 => ⟨A,1,4,0⟩
  | 3 => ⟨BC,0,3,0⟩
  | 4 => ⟨A,0,2,5⟩
  | 5 => ⟨C,0,1,4⟩
  | 6 => ⟨AB,0,0,3⟩
  | 7 => ⟨C,5,0,2⟩
  | 8 => ⟨B,4,0,1⟩
  | _ => ⟨AC,3,0,0⟩

def mirror (r : Frame) : Frame :=
  ⟨(r.on.2.1, r.on.1, r.on.2.2), r.ab, r.bc, r.ac⟩

def turn (rev : Bool) (t : Nat) :=
  if rev then mirror (orbit t) else orbit t

def spin (rev : Bool) := coast wheel (start wheel (if rev then BC else AC))

theorem cycle_rows (rev : Bool) : ∀ i, i ≤ 9 → spin rev i = (turn rev i).state := by
  apply follow
  · cases rev <;> apply state_ext
    all_goals intro i; cases i <;> first | rfl | (intro j; cases j <;> rfl)
  · cases rev <;> decide

theorem cycle_period (rev : Bool) (t : Nat) : spin rev (t + 9) = spin rev t := by
  have h : spin rev 9 = spin rev 0 := by
    rw [cycle_rows rev 9 (by decide), cycle_rows rev 0 (by decide)]
    rfl
  rw [Nat.add_comm]
  unfold spin at *
  rw [coast_add, h]
  rfl

theorem cycle_phase (rev : Bool) (t : Nat) :
    spin rev t = (turn rev (t % 9)).state := by
  induction t using Nat.strongRecOn with
  | ind t ih =>
    by_cases h : t < 9
    · rw [Nat.mod_eq_of_lt h]
      exact cycle_rows rev t (by omega)
    · have hp := cycle_period rev (t-9)
      rw [show t-9+9=t by omega] at hp
      rw [hp, ih (t-9) (by omega), show (t-9)%9 = t%9 by omega]

/-- No earlier return, even just to the initial set of active nodes. -/
theorem first_return (rev : Bool) (t : Nat) (hp : 0 < t) (ht : t < 9) :
    (spin rev t).act ≠ (spin rev 0).act := by
  have check : ∀ i, i < 9 → 0 < i → (turn rev i).on ≠ (turn rev 0).on := by
    cases rev <;> decide
  rw [cycle_rows rev t (by omega), cycle_rows rev 0 (by decide)]
  intro h
  exact check t ht hp (congrArg (fun a : Three → Bool => (a x, a y, a z)) h)

/-- The weights initially agree, but a full-state observation at any later
phase still distinguishes the two pulse choices. -/
theorem distinct_histories :
    (spin false 0).w = (spin true 0).w ∧
    ∀ i j, spin false i ≠ spin true j := by
  constructor
  · rw [cycle_rows false 0 (by decide), cycle_rows true 0 (by decide)]
    rfl
  · have check : ∀ i, i < 9 → ∀ j, j < 9 → turn false i ≠ turn true j := by decide
    intro i j
    rw [cycle_phase, cycle_phase]
    exact fun h => check _ (Nat.mod_lt i (by decide)) _ (Nat.mod_lt j (by decide))
      (congrArg observe h)

theorem renewal (rev : Bool) :
    (∀ i j, i ≠ j → ∃ t, t < 9 ∧ (spin rev t).w i j = 0 ∧
      0 < (spin rev (t+1)).w i j) ∧
    (∀ i, ∃ t, t < 9 ∧ (spin rev t).act i = false) ∧
    ∀ t, (∃ i, (spin rev t).act i = true) ∧ (∃ i j, 0 < (spin rev t).w i j) := by
  refine ⟨?_, ?_, ?_⟩
  · intro i j hij
    have e : ∃ t, t < 9 ∧ (turn rev t).state.w i j = 0 ∧
        0 < (turn rev (t+1)).state.w i j := by
      cases i <;> cases j <;> first | exact False.elim (hij rfl) | (cases rev <;> decide)
    obtain ⟨t, ht, h⟩ := e
    refine ⟨t, ht, ?_⟩
    rw [cycle_rows rev t (by omega), cycle_rows rev (t+1) (by omega)]
    exact h
  · intro i
    have e : ∃ t, t < 9 ∧ (turn rev t).state.act i = false := by cases i <;> cases rev <;> decide
    obtain ⟨t, ht, h⟩ := e
    exact ⟨t, ht, by rw [cycle_rows rev t (by omega)]; exact h⟩
  · intro t
    rw [cycle_phase]
    have check : ∀ k, k < 9 → (turn rev k).on ≠ dark ∧
        0 < (turn rev k).ab + (turn rev k).ac + (turn rev k).bc := by
      cases rev <;> decide
    obtain ⟨hl, hw⟩ := check _ (Nat.mod_lt t (by decide))
    generalize turn rev (t % 9) = r at *
    constructor
    · by_cases hx : r.on.1 = true
      · exact ⟨x, hx⟩
      by_cases hy : r.on.2.1 = true
      · exact ⟨y, hy⟩
      refine ⟨z, ?_⟩
      change r.on.2.2 = true
      cases hz : r.on.2.2
      · exact False.elim (hl (by simp [dark, Prod.ext_iff, hx, hy, hz]))
      · rfl
    · by_cases ha : 0 < r.ab
      · exact ⟨x, y, ha⟩
      by_cases hb : 0 < r.ac
      · exact ⟨x, z, hb⟩
      exact ⟨y, z, show 0 < r.bc by omega⟩

/-- Oriented crossings of the positive horizontal ray in (AB-BC, AC-BC).
The lower end counts and the upper end does not. -/
def project (r : Frame) : Int × Int := ((r.ab : Int) - r.bc, (r.ac : Int) - r.bc)
def cross (p q : Int × Int) : Int :=
  let d := p.1*q.2 - p.2*q.1
  if p.2 ≤ 0 ∧ 0 < q.2 ∧ 0 < d then 1
  else if q.2 ≤ 0 ∧ 0 < p.2 ∧ d < 0 then -1 else 0
def clear (p q : Int × Int) : Bool :=
  decide (p.1*q.2 ≠ p.2*q.1 ∨ 0 < p.1*q.1 + p.2*q.2)
def crossings (f : Nat → Frame) : Int :=
  ((List.range 9).map fun i => cross (project (f i)) (project (f (i+1)))).sum

theorem opposite_turns (rev : Bool) :
    crossings (turn rev) = (if rev then -1 else 1) ∧
    ∀ i, i < 9 → clear (project (turn rev i)) (project (turn rev (i+1))) = true := by
  cases rev <;> decide

/-- Silence a node and delete all of its connections. It cannot restart
without an external pulse because the threshold is positive. -/
def remove (v : Three) (r : Frame) : Frame :=
  match v with
  | x => ⟨(false,r.on.2),0,0,r.bc⟩
  | y => ⟨(r.on.1,false,r.on.2.2),0,r.ac,0⟩
  | z => ⟨(r.on.1,r.on.2.1,false),r.ab,0,0⟩

def advance (N : Net Three) (r : Frame) : Nat → Frame
  | 0 => r
  | t+1 => next N (advance N r t)

theorem advance_coast (N : Net Three) (r : Frame) (t : Nat) :
    coast N r.state t = (advance N r t).state := by
  induction t with
  | zero => rfl
  | succ t ih =>
    change step N (fun _ => 0) (coast N r.state t) = _
    rw [ih, advance, realise]

/-- From any time on either orbit, removing any one node gives the
completely blank state within eight ticks. This state is absorbing. -/
theorem removal_ends_rotation (rev : Bool) (t : Nat) (v : Three) (k : Nat) :
    coast wheel (remove v (observe (spin rev t))).state (8+k) = zero.state := by
  have check : ∀ i, i < 9 → advance wheel (remove v (turn rev i)) 8 = zero := by
    cases v <;> cases rev <;> decide
  rw [cycle_phase, observe_state, coast_add, advance_coast, check _ (Nat.mod_lt t (by decide))]
  induction k with
  | zero => rfl
  | succ k ih =>
    change step wheel (fun _ => 0) (coast wheel zero.state k) = zero.state
    rw [ih, ← realise]
    rfl

/-! Two complete turns with structural drift, then a different response. -/

def rising : Nat → Frame
  | 0 => ⟨AC,7,0,0⟩
  | 1 => ⟨B,6,9,0⟩
  | 2 => ⟨A,5,8,0⟩
  | 3 => ⟨BC,4,7,0⟩
  | 4 => ⟨A,3,6,9⟩
  | 5 => ⟨C,2,5,8⟩
  | 6 => ⟨AB,1,4,7⟩
  | 7 => ⟨C,10,3,6⟩
  | 8 => ⟨B,9,2,5⟩
  | 9 => ⟨AC,8,1,4⟩
  | 10 => ⟨B,7,10,3⟩
  | 11 => ⟨A,6,9,2⟩
  | 12 => ⟨BC,5,8,1⟩
  | 13 => ⟨A,4,7,10⟩
  | 14 => ⟨C,3,6,9⟩
  | 15 => ⟨AB,2,5,8⟩
  | 16 => ⟨C,11,4,7⟩
  | 17 => ⟨B,10,3,6⟩
  | 18 => ⟨AC,9,2,5⟩
  | 19 => ⟨B,8,11,4⟩
  | 20 => ⟨A,7,10,3⟩
  | 21 => ⟨BC,6,9,2⟩
  | 22 => ⟨A,5,8,11⟩
  | 23 => ⟨BC,4,7,10⟩
  | 24 => ⟨ABC,3,6,19⟩
  | _ => ⟨ABC,12,15,28⟩

def rise := coast drift (start drift AC)

theorem drift_rows : ∀ i, i ≤ 25 → rise i = (rising i).state := by
  apply follow
  · apply state_ext
    · intro i j
      cases i <;> cases j <;> rfl
    · intro i
      cases i <;> rfl
  · decide

def increase (r : Frame) (d : Nat) : Frame := ⟨r.on,r.ab + d,r.ac + d,r.bc + d⟩

/-- Only over the two completed turns. No indefinite drift assumption. -/
theorem drift_return (i : Nat) (lo : 3 ≤ i) (hi : i ≤ 13) :
    rise (i+9) = (increase (observe (rise i)) 1).state := by
  have check : ∀ j, j < 14 → 3 ≤ j → rising (j+9) = increase (rising j) 1 := by decide
  rw [drift_rows _ (by omega), drift_rows _ (by omega), observe_state, check i (by omega) lo]

def recruits (s : State Three) : Prop :=
  ∀ i j, i ≠ j → (step drift (fun _ => 0) ⟨s.w,fun u => decide (u = i)⟩).act j = true

theorem recruits_iff (r : Frame) :
    recruits r.state ↔ 5 ≤ r.ab ∧ 5 ≤ r.ac ∧ 5 ≤ r.bc := by
  constructor
  · intro h
    have hab := h x y (by decide)
    have hac := h x z (by decide)
    have hbc := h y z (by decide)
    simp [active_next_iff, drift, net, drive, total, Frame.state, pick] at hab hac hbc
    exact ⟨hab,hac,hbc⟩
  · rintro ⟨a,b,c⟩ i j ne
    cases i <;> cases j <;>
      simp_all [active_next_iff, drift, net, drive, total, Frame.state, pick]

theorem all_lit_forever (g f h a b c : Nat) (hb : h ≤ b) (hc : h ≤ c) (k : Nat) :
    coast (net g f h) (Frame.state ⟨ABC,a,b,c⟩) k =
      (Frame.state ⟨ABC,a+k*g,b+k*g,c+k*g⟩) := by
  induction k with
  | zero => simp [coast, run]
  | succ k ih =>
    change step (net g f h) (fun _ => 0) (coast _ _ k) = _
    rw [ih, ← realise, Nat.succ_mul]
    apply congrArg Frame.state
    simp [next, observe, step, net, drive, total, Frame.state, lit, ABC, pick, Nat.add_assoc]
    omega

theorem drift_tail (k : Nat) :
    rise (24+k) = Frame.state ⟨ABC,3+k*9,6+k*9,19+k*9⟩ := by
  unfold rise
  rw [coast_add]
  have h := drift_rows 24 (by decide)
  unfold rise at h
  rw [h]
  exact all_lit_forever 9 1 5 3 6 19 (by decide) (by decide) k

/-- Recruitment is a counterfactual singleton test. On the observed path
all nodes stay on from 24, even though recruitment fails at 23 and 24. -/
theorem response_times (t : Nat) :
    (recruits (rise t) ↔ t = 22 ∨ 25 ≤ t) ∧ ((observe (rise t)).on = ABC ↔ 24 ≤ t) := by
  by_cases ht : t < 25
  · rw [drift_rows t (by omega), recruits_iff, observe_state]
    have check : ∀ i, i < 25 →
        ((5 ≤ (rising i).ab ∧ 5 ≤ (rising i).ac ∧ 5 ≤ (rising i).bc) ↔ i = 22 ∨ 25 ≤ i) ∧
        ((rising i).on = ABC ↔ 24 ≤ i) := by decide
    exact check t ht
  · rw [show t = 24+(t-24) by omega, drift_tail, recruits_iff, observe_state]
    dsimp
    simp only [eq_self, true_iff]
    omega

/-- First joint activation from a specified state, measured from that state. -/
def firstAll (s : State Three) (k : Nat) : Prop :=
  (observe (coast drift s k)).on = ABC ∧ ∀ i, i < k → (observe (coast drift s i)).on ≠ ABC

private theorem arrival (r : Frame) (n : Nat)
    (h : (advance drift r n).on = ABC ∧ ∀ i, i < n → (advance drift r i).on ≠ ABC) :
    firstAll r.state n := by
  simpa only [firstAll, advance_coast, observe_state] using h

/-- At time 22 the three initial states below differ only in their weights.
Subtracting one unit from AB delays joint activation by 3. Restoring all
three weights to those at 13 delays it by exactly 9. -/
theorem intervention :
    rise 22 = Frame.state ⟨A,5,8,11⟩ ∧ rise 13 = Frame.state ⟨A,4,7,10⟩ ∧
    firstAll (rise 22) 2 ∧ firstAll (Frame.state ⟨A,4,8,11⟩) 5 ∧ firstAll (rise 13) 11 := by
  rw [drift_rows 22 (by decide), drift_rows 13 (by decide)]
  exact ⟨rfl,rfl,arrival _ _ (by decide),arrival _ _ (by decide),arrival _ _ (by decide)⟩

end EbEModel.Vortex
