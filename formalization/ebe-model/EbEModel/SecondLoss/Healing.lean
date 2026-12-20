import EbEModel.SecondLoss

/-!
D101 review. A measured phase difference and one designed correction.

The six-ring, the two phase-matched trajectories and their step function
come from SecondLoss. The extra rule is run synchronously. A site can ask
both of its neighbours for one Boolean report, so its effective radius is
two triangles. No communication delay or cost is charged. The rule holds
internal weights and may replay an activity pattern. It is an added law.
-/

namespace EbEModel.SecondLoss.Healing
open Vortex LearnedClocks Three

def peak (v : Cell) : Nat := max v.frame.ab (max v.frame.ac v.frame.bc)

/-- At each target compare its neighbours, without erasing any site. -/
def unequal (p : Ring) : List Bool :=
  [peak p.f != peak p.b, peak p.a != peak p.c, peak p.b != peak p.d,
   peak p.c != peak p.e, peak p.d != peak p.f, peak p.e != peak p.a]

/-- On the two particular cycles the peak comparison singles out the two
neighbours of A. The connection to D100's cut experiment is numerical. -/
theorem marker_rows : ∀ i, i < 72 →
    unequal (base (73+i)) = [false,false,false,false,false,false] ∧
    unequal (first (8+i)) = [false,true,false,false,false,true] := by decide +kernel

theorem persistent_marker (t : Nat) :
    unequal (walk learned t) = [false,false,false,false,false,false] ∧
    unequal (walk recovered t) = [false,true,false,false,false,true] := by
  rw [preparation.1, preparation.2,
      loop_rows (m:=73) (p:=72) (by decide) base_steps closes.1,
      loop_rows (m:=8) (p:=72) (by decide) first_steps closes.2.1]
  exact marker_rows _ (Nat.mod_lt _ (by decide))

def litCount (a : Lights) : Nat := ([x,y,z].filter (lit a)).length

def projected (g : Grid) (s : Frame) : Nat :=
  ([x,y,z].filter (fun i => decide (0 < feed g s i))).length

/-- Count receiver nodes reached by the neighbour's previous and current
activity through the *current* mature links. -/
def counts (g : Grid) (v : Cell) : Nat × Nat :=
  (projected g { v.frame with on := v.prev }, projected g v.frame)

def report (l s r : Cell) : Bool :=
  let a := counts s.left l
  let b := counts s.right r
  (a == (1,1) && b == (2,1)) || (a == (2,1) && b == (1,1))

def ready (v : Cell) : Bool :=
  let w := [v.frame.ab, v.frame.ac, v.frame.bc]
  w.contains 0 && w.contains 2 && w.contains 5

/-- Apply a correction to the ordinary D100 result. Only the local frame
can change. The two incoming grids and history still update normally. -/
def adjust (ll l s r rr normal : Cell) : Cell :=
  if ready s then
    if litCount s.prev == 2 && litCount s.frame.on == 1 &&
        counts s.left l == (1,1) && counts s.right r == (1,1) &&
        report ll l s && report s r rr then
      { normal with frame := { s.frame with on := dark } }
    else if litCount s.prev == 1 && litCount s.frame.on == 0 then
      { normal with frame := { s.frame with on := s.prev } }
    else normal
  else normal

def tick (s : Ring) : Ring :=
  let u := step6 s
  ⟨u.clk, adjust s.e s.f s.a s.b s.c u.a, adjust s.f s.a s.b s.c s.d u.b,
   adjust s.a s.b s.c s.d s.e u.c, adjust s.b s.c s.d s.e s.f u.d,
   adjust s.c s.d s.e s.f s.a u.e, adjust s.d s.e s.f s.a s.b u.f⟩

def advanceN (s : Ring) : Nat → Ring
  | 0 => s
  | t+1 => tick (advanceN s t)

/-- The added rule leaves every transition of the original learned cycle alone. -/
theorem quiet_on_cycle : ∀ i, i < 72 →
    tick (base (73+i)) = step6 (base (73+i)) := by decide +kernel

-- Packed using research/second-loss/scar.py --rows. See Trace.lean.
def repairCode : Nat → Data.Code
  | 0 => (2, 16000300004500040004500040, 52020500004501050004501040, 52020500004501040004501040, 52020500004501040004501040, 52020500004501040004501040, 52020500004501040004501050)
  | 1 => (3, 61000205015400051015400051, 21010400014400050014400050, 21010400014400050014400050, 21010400014400050014400050, 21010400014400050014400050, 21010400014400050014400050)
  | 2 => (4, 10000205004500051004500051, 16000300004500150004500050, 16000300004500050004500050, 16000300004500050004500050, 16000300004500050004500050, 16000300004500050004500150)
  | 3 => (5, 01000205004400051004400051, 61000205015500150015400050, 61000205015400050015400050, 61000205015400050015400050, 61000205015400050015400050, 61000205015400050015500150)
  | 4 => (6, 14000104004500151004500151, 14000104004500150004500150, 14000104004500150004500150, 14000104004500150004500150, 14000104004500150004500150, 14000104004500150004500150)
  | 5 => (7, 43000003005500051005500051, 43000003005500050005500050, 43000003005500050005500050, 43000003005500050005500050, 43000003005500050005500050, 43000003005500050005500050)
  | 6 => (0, 34050002004500151004500151, 34050002004500150004500150, 34050002004500150004500150, 34050002004500150004500150, 34050002004500150004500150, 34050002004500150004500150)
  | _ => (1, 42040001005401040005401040, 42040001005401040005401040, 42040001005401040005401040, 42040001005401040005401040, 42040001005401040005401040, 42040001005401040005401040)

def repair (i : Nat) := decode (repairCode i)

theorem repair_steps : ∀ i, i < 7 → tick (repair i) = repair (i+1) := by decide +kernel

theorem repair_bounds : repair 0 = first 9 ∧ repair 7 = base 89 := by decide +kernel

/-- All 72-step delays from the original witness lead to the same probe.
Enable the correction instead of erasing B. Seven updates recover the
complete undamaged state at the same time, including every learned weight. -/
theorem exact_rejoin (delay : Nat) :
    advanceN (repairedAt delay) 7 = walk (intactAt delay) 7 := by
  have h (i : Nat) (hi : i ≤ 7) : advanceN (repair 0) i = repair i := by
    induction i with
    | zero => rfl
    | succ i ih =>
      change tick (advanceN (repair 0) i) = repair (i+1)
      rw [ih (by omega), repair_steps _ (by omega)]
  have e : walk (base 82) 7 = base 89 := by
    conv => lhs; arg 1; rw [← follow base_steps 82 (by decide)]
    rw [← walk_add, follow base_steps _ (by decide)]
  rw [(probes delay).2, (probes delay).1, ← repair_bounds.1, h 7 (by decide), repair_bounds.2, e]

/-- Keep the added rule enabled. The two histories now agree for ever. -/
theorem sustained_rejoin (delay t : Nat) :
    advanceN (repairedAt delay) (7+t) = walk (intactAt delay) (7+t) := by
  induction t with
  | zero => exact exact_rejoin delay
  | succ t ih =>
    change tick (advanceN (repairedAt delay) (7+t)) = step6 (walk (intactAt delay) (7+t))
    rw [ih]
    unfold intactAt
    rw [← walk_add, preparation.1, loop_rows (m:=73) (p:=72) (by decide) base_steps closes.1]
    exact quiet_on_cycle _ (Nat.mod_lt _ (by decide))

/-- Once the complete states agree, the same later erasure gives the
same trajectory under the original dynamics, at any target. -/
theorem matched_future (intervention : Ring → Ring) (delay t k : Nat) :
    walk (intervention (advanceN (repairedAt delay) (7+t))) k =
    walk (intervention (walk (intactAt delay) (7+t))) k := by
  rw [sustained_rejoin]

end EbEModel.SecondLoss.Healing
