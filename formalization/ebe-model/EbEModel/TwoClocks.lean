import EbEModel.ThreeNodeVortex

/-!
# Two clocks: a dead triangle restarted by its partner (D99)

Two copies of the nine-step rotation of D93 (`Vortex.orbit`, gain 5, fade 1,
threshold 1). Each triangle changes with use by `EbEModel.step`, called through
`Vortex.next`. Two things are added, and only these:

* **Fixed links between the triangles.** Each node of one triangle sends a
  fixed strength (`strength`, 3) to one node of the other (`toTwo`, `toOne`).
  For each triangle this is outside input `u` to `EbEModel.step`. These links
  do not change with use.
* **The rest rule.** A node that is active now is not active at the next step
  (`rest`). The D93 rotation already obeys it, so a triangle alone runs as
  before.

What is proved, all by evaluation (`decide`):

* `cycle_seven`, `cycle_two`: two joint cycles of period nine, from any phase, in which triangle
  one runs the D93 orbit and triangle two runs its mirror image, at offsets 7
  and 2. In both, every node and every link of each triangle is zero at some
  phase and some node is active (`all_renew`).
* `dead_stays_dead`: with both triangles dead, nothing ever starts again.
* `one_dies_at_seven`, `two_dies_at_seven`, `two_dies_at_two`,
  `one_dies_at_two`: at every one of the nine phases of either cycle, erase one
  triangle completely (all activity, all links). Six steps later the pair is
  back on a joint cycle. The survivor runs on as if nothing happened. The
  restored triangle comes back at the offset that the wiring sets: 7 when
  triangle one was lost, 2 when triangle two was lost. So the rhythm returns,
  but not always the old timing between the two.
* `five_steps_not_enough`: five steps do not suffice at every phase.
* `revived_for_ever`: after the restoration the pair stays on its cycle.

How much this says. One coupling, chosen by a search over 3,888 (see
`research/two-clocks/`); one parameter setting; a deterministic model; the
links between the triangles are given, not learned; the rest rule is an
added rule. It shows that the hypotheses can hold, not that they are common.
Core Lean only; no Mathlib.
-/

namespace EbEModel.TwoClocks
open EbEModel Vortex Three

/-- Two triangles, each stored as a D93 frame. -/
structure Pair where
  one : Frame
  two : Frame
  deriving DecidableEq, Repr

/-- The fixed strength of each link between the triangles. -/
def strength : Nat := 3

/-- Node `A`, `B`, `C` of triangle one feeds node `C`, `B`, `A` of triangle two. -/
def toTwo : Three → Three := pick z y x

/-- Node `A`, `B`, `C` of triangle two feeds node `A`, `C`, `B` of triangle one. -/
def toOne : Three → Three := pick x z y

/-- What the other triangle sends to node `k`: `strength` from each active
sender wired to `k`. -/
def incoming (send : Three → Three) (other : Frame) (k : Three) : Nat :=
  total (fun i => if lit other.on i && decide (send i = k) then strength else 0) [x, y, z]

/-- The rest rule: a node active now is not active next. -/
def rest (now after : Lights) : Lights :=
  (after.1 && !now.1, after.2.1 && !now.2.1, after.2.2 && !now.2.2)

/-- One step of one triangle: `EbEModel.step` with the other triangle as
outside input, then the rest rule. The links change exactly as in #188. -/
def half (send : Three → Three) (self other : Frame) : Frame :=
  let r := next wheel self (incoming send other)
  ⟨rest self.on r.on, r.ab, r.ac, r.bc⟩

/-- One step of the pair. Both triangles read the old state. -/
def tick (p : Pair) : Pair :=
  ⟨half toOne p.one p.two, half toTwo p.two p.one⟩

def ticks (p : Pair) : Nat → Pair
  | 0 => p
  | n + 1 => tick (ticks p n)

theorem ticks_add (p : Pair) (i j : Nat) : ticks p (i + j) = ticks (ticks p i) j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    show tick (ticks p (i + j)) = tick (ticks (ticks p i) j)
    rw [ih]

/-- Triangle one at phase `i` of the D93 orbit, triangle two at the mirror
image of phase `i + o`. -/
def together (o i : Nat) : Pair :=
  ⟨orbit (i % 9), mirror (orbit ((i + o) % 9))⟩

/-- A triangle with every activity and every link at zero. -/
def dead : Frame := Vortex.zero

def loseOne (p : Pair) : Pair := ⟨dead, p.two⟩
def loseTwo (p : Pair) : Pair := ⟨p.one, dead⟩

/-- Steps the partner needs to restore the lost triangle. -/
def reviveBy : Nat := 6

/-! ## Two joint cycles -/

theorem steps_seven : ∀ i, i < 9 → tick (together 7 i) = together 7 (i + 1) := by
  decide

theorem steps_two : ∀ i, i < 9 → tick (together 2 i) = together 2 (i + 1) := by
  decide

theorem together_mod (o i : Nat) : together o (i % 9) = together o i := by
  unfold together
  rw [Nat.mod_mod, Nat.mod_add_mod]

theorem together_add_nine (o i : Nat) : together o (i + 9) = together o i := by
  rw [← together_mod o (i + 9), ← together_mod o i]
  have h : (i + 9) % 9 = i % 9 := by omega
  rw [h]

/-- Nine checked steps give every step. -/
theorem step_all {o : Nat} (h : ∀ i, i < 9 → tick (together o i) = together o (i + 1)) (i : Nat) :
    tick (together o i) = together o (i + 1) := by
  rw [← together_mod o i, h (i % 9) (Nat.mod_lt _ (by decide)), ← together_mod o (i % 9 + 1),
    Nat.mod_add_mod, together_mod]

theorem ticks_from {o : Nat} (h : ∀ i, i < 9 → tick (together o i) = together o (i + 1)) (k n : Nat) :
    ticks (together o k) n = together o (k + n) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    show tick (ticks (together o k) n) = _
    rw [ih, step_all h, Nat.add_assoc]

theorem cycle_of {o : Nat} (h : ∀ i, i < 9 → tick (together o i) = together o (i + 1)) (k n : Nat) :
    ticks (together o k) (n + 9) = ticks (together o k) n := by
  rw [ticks_from h, ticks_from h, ← Nat.add_assoc, together_add_nine]

/-- From any phase, the offset-7 pair repeats every nine steps. -/
theorem cycle_seven (k n : Nat) : ticks (together 7 k) (n + 9) = ticks (together 7 k) n :=
  cycle_of steps_seven k n

/-- From any phase, the offset-2 pair repeats every nine steps. -/
theorem cycle_two (k n : Nat) : ticks (together 2 k) (n + 9) = ticks (together 2 k) n :=
  cycle_of steps_two k n

/-- Over nine phases: some node is active, every node is quiet somewhere, and
every link is zero somewhere. -/
def renews (side : Pair → Frame) (o : Nat) : Bool :=
  let rs := (List.range 9).map (fun i => side (together o i))
  rs.any (fun r => r.on.1 || r.on.2.1 || r.on.2.2) &&
  rs.any (fun r => !r.on.1) && rs.any (fun r => !r.on.2.1) && rs.any (fun r => !r.on.2.2) &&
  rs.any (fun r => r.ab == 0) && rs.any (fun r => r.ac == 0) && rs.any (fun r => r.bc == 0)

theorem all_renew :
    renews Pair.one 7 = true ∧ renews Pair.two 7 = true ∧
    renews Pair.one 2 = true ∧ renews Pair.two 2 = true := by
  decide

/-! ## Total death -/

/-- Both dead: nothing starts again. -/
theorem dead_stays_dead (n : Nat) : ticks ⟨dead, dead⟩ n = ⟨dead, dead⟩ := by
  induction n with
  | zero => rfl
  | succ n ih =>
    show tick (ticks ⟨dead, dead⟩ n) = _
    rw [ih]
    decide

/-- Triangle one lost at any phase of the offset-7 cycle: six steps later,
the same cycle at the same timing. -/
theorem one_dies_at_seven :
    ∀ ph, ph < 9 → ticks (loseOne (together 7 ph)) reviveBy = together 7 (ph + reviveBy) := by
  decide

/-- Triangle two lost at any phase of the offset-7 cycle: six steps later,
the offset-2 cycle, with triangle one unchanged. -/
theorem two_dies_at_seven :
    ∀ ph, ph < 9 → ticks (loseTwo (together 7 ph)) reviveBy = together 2 (ph + reviveBy) := by
  decide

/-- Triangle two lost at any phase of the offset-2 cycle: back to the same
cycle at the same timing. -/
theorem two_dies_at_two :
    ∀ ph, ph < 9 → ticks (loseTwo (together 2 ph)) reviveBy = together 2 (ph + reviveBy) := by
  decide

/-- Triangle one lost at any phase of the offset-2 cycle: six steps later,
the offset-7 cycle. Triangle two runs on, so triangle one comes back at a
new phase. -/
theorem one_dies_at_two :
    ∀ ph, ph < 9 → ticks (loseOne (together 2 ph)) reviveBy = together 7 (ph + 1) := by
  decide

/-- Five steps are not enough for every phase. -/
theorem five_steps_not_enough :
    ¬ (∀ ph, ph < 9 → ticks (loseTwo (together 7 ph)) 5 = together 2 (ph + 5)) := by
  decide

/-- After the restoration, the pair stays on the offset-2 cycle for ever. -/
theorem revived_for_ever (ph t : Nat) (hph : ph < 9) :
    ticks (loseTwo (together 7 ph)) (reviveBy + t) = together 2 (ph + reviveBy + t) := by
  rw [ticks_add, two_dies_at_seven ph hph, ticks_from steps_two]

end EbEModel.TwoClocks
