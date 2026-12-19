import EbEModel.LearnedClocks
import EbEModel.SecondLoss.Data

/-!
D101. A six-triangle ring with the unchanged D100 update on each directed
edge. Only the number of neighbours changes from the Lean pair in D100.
The numerical certificate is input to kernel reduction, never an axiom.
-/

namespace EbEModel.SecondLoss
open Vortex LearnedClocks

/-- Incoming grids point from the preceding and the following site to this one. -/
structure Cell where
  prev : Lights
  frame : Frame
  left : Grid
  right : Grid
  deriving DecidableEq

structure Ring where
  clk : Nat
  a : Cell
  b : Cell
  c : Cell
  d : Cell
  e : Cell
  f : Cell
  deriving DecidableEq

/-- When muted, only the left drive to this receiver is withheld.
Both grids still learn from the unmodified old state. -/
def update (clk : Nat) (l s r : Cell) (mute : Bool := false) : Cell :=
  let n := next wheel s.frame fun i =>
    (if mute then 0 else feed s.left l.frame i) + feed s.right r.frame i
  ⟨s.frame.on, ⟨TwoClocks.rest s.frame.on n.on, n.ab, n.ac, n.bc⟩,
   learn clk l.prev l.frame.on s.prev s.frame.on s.left,
   learn clk r.prev r.frame.on s.prev s.frame.on s.right⟩

def advance (s : Ring) (muteAB : Bool) : Ring :=
  ⟨(s.clk + 1) % slow, update s.clk s.f s.a s.b, update s.clk s.a s.b s.c muteAB,
   update s.clk s.b s.c s.d, update s.clk s.c s.d s.e,
   update s.clk s.d s.e s.f, update s.clk s.e s.f s.a⟩

def step6 (s : Ring) := advance s false

/-- The two incoming grids and both outgoing grids survive. -/
def erase (v : Cell) : Cell := { v with prev := dark, frame := Vortex.zero }
def eraseA (s : Ring) : Ring := { s with a := erase s.a }
def eraseB (s : Ring) : Ring := { s with b := erase s.b }

def initial : Ring :=
  let v : Cell := ⟨(orbit 8).on, orbit 0, noLinks, noLinks⟩
  ⟨0, v, v, v, v, v, v⟩

-- The two most significant digits are previous and current light masks
-- (A = 1, B = 2, C = 4). Next are AB, AC and BC, two decimal digits each.
-- The last eighteen digits are the two row-major grids, left then right.
private def lights (n : Nat) : Lights :=
  (decide (n % 2 = 1), decide (n / 2 % 2 = 1), decide (n / 4 % 2 = 1))

private def grid (n : Nat) : Grid :=
  ⟨n / 100000000 % 10, n / 10000000 % 10, n / 1000000 % 10,
   n / 100000 % 10, n / 10000 % 10, n / 1000 % 10,
   n / 100 % 10, n / 10 % 10, n % 10⟩

private def cell (n : Nat) : Cell :=
  let k := n / 1000000000000000000
  ⟨lights (k / 10000000), ⟨lights (k / 1000000 % 10), k / 10000 % 100,
    k / 100 % 100, k % 100⟩, grid (n / 1000000000), grid n⟩

def decode : Data.Code → Ring
  | (t, a, b, c, d, e, f) => ⟨t, cell a, cell b, cell c, cell d, cell e, cell f⟩

def base (i : Nat) := decode (Data.base i)
def first (i : Nat) := decode (Data.first i)
def control (i : Nat) := decode (Data.control i)
def failure (i : Nat) := decode (Data.failure i)
def rescue (i : Nat) := decode (Data.rescue i)

/-- The generated data do not determine the interruptions. These equalities
check their exact targets and times, including the single muted transmission. -/
theorem starts :
    base 0 = initial ∧ first 0 = eraseA (base 73) ∧
    control 0 = eraseB (base 82) ∧ failure 0 = eraseB (first 9) ∧
    rescue 0 = advance (failure 0) true := by decide +kernel

theorem base_steps : ∀ i, i < 145 → step6 (base i) = base (i+1) := by decide +kernel
theorem first_steps : ∀ i, i < 80 → step6 (first i) = first (i+1) := by decide +kernel
theorem control_steps : ∀ i, i < 79 → step6 (control i) = control (i+1) := by decide +kernel
theorem failure_steps : ∀ i, i < 167 → step6 (failure i) = failure (i+1) := by decide +kernel
theorem rescue_steps : ∀ i, i < 99 → step6 (rescue i) = rescue (i+1) := by decide +kernel

theorem closes :
    base 145 = base 73 ∧ first 80 = first 8 ∧ control 79 = control 7 ∧
    failure 167 = failure 159 ∧ rescue 99 = rescue 27 := by decide +kernel

/-- Check the exact frame at each time, including the three internal weights.
Only A and B have altered phases in these traces. -/
def spinning (s : Ring) (i j k : Nat) : Bool :=
  let v := orbit (k % 9)
  s.a.frame == orbit ((k+i) % 9) && s.b.frame == orbit ((k+j) % 9) &&
  s.c.frame == v && s.d.frame == v && s.e.frame == v && s.f.frame == v

def silent (s : Ring) : Bool :=
  [s.a, s.b, s.c, s.d, s.e, s.f].all (fun v => v.frame.on == dark)

theorem spin_rows : ∀ t, t < 72 →
    spinning (base (73+t)) 0 0 (1+t) = true ∧
    spinning (first (8+t)) 2 0 t = true ∧
    spinning (control (7+t)) 0 2 (8+t) = true ∧
    spinning (rescue (27+t)) 2 2 (2+t) = true := by decide +kernel

theorem silence_rows :
    (∀ i, i < 123 → silent (failure i) = false) ∧
    (∀ i, i < 44 → silent (failure (123+i)) = true) := by decide +kernel

def wired (s : Ring) : Bool :=
  [s.a, s.b, s.c, s.d, s.e, s.f].all fun v => oneToOne v.left && oneToOne v.right

theorem learned_rows : ∀ i, i < 72 →
    wired (base (73+i)) = true ∧ wired (first (8+i)) = true := by decide +kernel

/-- Same clock, same target and same other four unaffected triangles at the probe. -/
theorem matched :
    (first 9).clk = (base 82).clk ∧ (first 9).b.frame = (base 82).b.frame ∧
    (first 9).b.prev = (base 82).b.prev ∧ (first 9).c = (base 82).c ∧
    (first 9).d = (base 82).d ∧ (first 9).e = (base 82).e ∧
    (first 9).f.frame = (base 82).f.frame := by decide +kernel

/-- Suppressing one transmission changes a single bit of activity at B. -/
theorem one_bit :
    (failure 1).b.frame.on = AB ∧
    rescue 0 = { failure 1 with b := { (failure 1).b with
      frame := { (failure 1).b.frame with on := A } } } := by decide +kernel

end EbEModel.SecondLoss
