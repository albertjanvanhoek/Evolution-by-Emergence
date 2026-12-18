import EbEModel.ReturningStrength
import EbEModel.ThreeNodeVortex

/-!
A change to the binary activity response only. We keep the original three
nodes and the original update of every link. A forced pulse switches on the
selected nodes. After preparation all pulses are zero. No step counter or
phase variable is available to the network.
-/
namespace EbEModel.Handover
open Three Vortex Returning FiniteActivity

/-- One positive sender is required. A quiet receiver also requires its
signal to be no larger than b. This is a stipulated local gate. -/
def accepts (b : Nat) (on : Bool) (p q : Nat) : Bool :=
  decide (((0 < p ∧ q = 0) ∨ (p = 0 ∧ 0 < q)) ∧ (on = true ∨ p+q ≤ b))

def input (s : State Three) (i j : Three) := if s.act i then s.w i j else 0

def response (b : Nat) (s : State Three) (j : Three) : Bool :=
  let v := input s
  match j with
  | x => accepts b (s.act x) (v y x) (v z x)
  | y => accepts b (s.act y) (v x y) (v z y)
  | z => accepts b (s.act z) (v x z) (v y z)

def tick (g b : Nat) (u : Lights) (s : State Three) : State Three :=
  {step (net g 1 1) (fun _ => 0) s with act := fun j => lit u j || response b s j}

def evolve (g b : Nat) (s : State Three) : Nat → State Three
  | 0 => s
  | n+1 => tick g b dark (evolve g b s n)

theorem evolve_add (g b : Nat) (s : State Three) (i j : Nat) :
    evolve g b s (i+j) = evolve g b (evolve g b s i) j := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Nat.add_succ, evolve, evolve, ih]

theorem own_update (g b : Nat) (s : State Three) :
    OwnUpdate (evolve g b s) := by
  intro i j t u hact hw
  simp only [evolve, tick, step, hact, hw]

private theorem clip_accepts (b : Nat) (on : Bool) (p q : Nat) :
    accepts b on p q = accepts b on (min p (b+1)) (min q (b+1)) := by
  rw [Bool.eq_iff_iff]
  cases on <;> simp [accepts] <;> omega

theorem finite_read (g b : Nat) (s : State Three) :
    ReadsUpTo (evolve g b s) (b+1) := by
  intro t u he hw
  have inp (i j : Three) :
      min (input (evolve g b s t) i j) (b+1) = min (input (evolve g b s u) i j) (b+1) := by
    unfold input
    rw [he]
    split
    · exact hw _ _
    · rfl
  funext j
  cases j <;> simp only [evolve, tick, response, he] <;>
    rw [clip_accepts, clip_accepts b _ (input (evolve g b s u) _ _), inp, inp]

def frameStep (g b : Nat) (u : Lights) (r : Frame) :=
  observe (tick g b u r.state)

theorem frame_step (g b : Nat) (u : Lights) (r : Frame) :
    tick g b u r.state = (frameStep g b u r).state := by
  apply state_ext
  · intro i j
    exact (congrArg (fun s : State Three => s.w i j)
      (realise (net g 1 1) r (fun _ => 0))).symm
  · intro i; cases i <;> rfl

/-- Phase is a label for stating the proof, absent from tick. -/
inductive Phase | ab | bc | ca
open Phase
def rotate : Phase → Phase | ab => bc | bc => ca | ca => ab

def pair (p : Phase) (new old rem : Nat) : Frame :=
  match p with
  | ab => ⟨AB,new,old,rem⟩
  | bc => ⟨BC,old,rem,new⟩
  | ca => ⟨AC,rem,new,old⟩

def waiting (p : Phase) (g b m t : Nat) : Frame :=
  pair p (g+t*g) (m-t) (g+b-1-t)
def entry (p : Phase) (g b m : Nat) := waiting p g b m 0

def joint (p : Phase) (g b m : Nat) : Frame :=
  {pair p (g+(m-b)*g+g) (b-1) 0 with on := ABC}

def lengthOfStay (b m : Nat) := m-b+2
def nextStrength (g b m : Nat) := (m-b+3)*g

structure Ready (g b m : Nat) : Prop where
  positive : 0 < g
  window : 2 ≤ b
  long : g+2*b-1 ≤ m

variable {g b m : Nat}

private theorem hold_step (p : Phase) (r : Ready g b m) (t : Nat) (ht : t < m-b) :
    frameStep g b dark (waiting p g b m t) = waiting p g b m (t+1) := by
  obtain ⟨hg,hb,hm⟩ := r
  cases p <;> simp [frameStep, tick, observe, step, net, response, input, accepts, waiting,
    pair, lit, dark, AB, BC, AC, Frame.state, pick, Nat.succ_mul] <;> omega

private theorem join_step (p : Phase) (r : Ready g b m) :
    frameStep g b dark (waiting p g b m (m-b)) = joint p g b m := by
  obtain ⟨hg,hb,hm⟩ := r
  cases p <;> simp [frameStep, tick, observe, step, net, response, input, accepts, waiting,
    pair, joint, lit, dark, AB, BC, AC, ABC, Frame.state, pick] <;> omega

private theorem pass_step (p : Phase) (r : Ready g b m) :
    frameStep g b dark (joint p g b m) = entry (rotate p) g b (nextStrength g b m) := by
  obtain ⟨hg,hb,hm⟩ := r
  unfold nextStrength
  rw [Nat.add_mul, Nat.succ_mul 2 g, Nat.succ_mul 1 g]
  cases p <;> simp [frameStep, tick, observe, step, net, response, input, accepts, entry, waiting,
    pair, rotate, joint, lit, dark, AB, BC, AC, ABC, Frame.state, pick] <;> omega

theorem held (p : Phase) (r : Ready g b m) (t : Nat) (ht : t ≤ m-b) :
    evolve g b (entry p g b m).state t = (waiting p g b m t).state := by
  induction t with
  | zero => rfl
  | succ t ih => rw [evolve, ih (by omega), frame_step, hold_step p r t ht]

theorem overlap (p : Phase) (r : Ready g b m) :
    evolve g b (entry p g b m).state (m-b+1) = (joint p g b m).state := by
  rw [evolve, held p r _ (Nat.le_refl _), frame_step, join_step p r]

/-- At the relay the old weight has fallen to b-1 and the joining pair's
edge is missing. A single tick of triple activity rebuilds that edge. -/
theorem handover (p : Phase) (r : Ready g b m) :
    evolve g b (entry p g b m).state (lengthOfStay b m) =
      (entry (rotate p) g b (nextStrength g b m)).state := by
  unfold lengthOfStay
  rw [evolve, overlap p r, frame_step, pass_step p r]

/-- Unit gain and fade. A window of 2 extends the next stage by one,
3 preserves it, and larger windows shorten it while the premise holds. -/
theorem unit_balance (r : Ready 1 b m) : nextStrength 1 b m + b = m+3 := by
  obtain ⟨_,_,hm⟩ := r
  simp only [nextStrength,Nat.mul_one]
  omega

/-- With gain at least two the next handover is always well inside the
same domain. No fine tuning of the window is needed here. -/
theorem faster_gain (r : Ready g b m) (hg : 2 ≤ g) :
    m < nextStrength g b m ∧ Ready g b (nextStrength g b m) := by
  obtain ⟨pos,hw,hm⟩ := r
  have large := Nat.mul_le_mul_left (m-b+3) hg
  unfold nextStrength
  exact ⟨by omega, ⟨pos,hw,by omega⟩⟩

/-! A concrete autonomous history. -/

def prepare : List Lights → State Three → State Three
  | [], s => s
  | u::us, s => prepare us (tick 1 2 u s)

def prepared := prepare [BC, BC, A, A, dark, AC, dark, dark, dark] zero.state

theorem from_blank : prepared = (entry ab 1 2 4).state := by
  unfold prepared
  simp only [prepare, frame_step]
  apply congrArg Frame.state
  decide

def history := evolve 1 2 prepared

private theorem unit_ready (m : Nat) (hm : 4 ≤ m) : Ready 1 2 m :=
  ⟨by decide,by decide,by omega⟩

theorem unit_step (p : Phase) (m : Nat) (hm : 4 ≤ m) :
    evolve 1 2 (entry p 1 2 m).state m = (entry (rotate p) 1 2 (m+1)).state := by
  have e := handover p (unit_ready m hm)
  rw [show lengthOfStay 2 m = m by unfold lengthOfStay; omega,
      show nextStrength 1 2 m = m+1 by simp only [nextStrength,Nat.mul_one]; omega] at e
  exact e

theorem full_turn (p : Phase) (m : Nat) (hm : 4 ≤ m) :
    evolve 1 2 (entry p 1 2 m).state (3*m+3) = (entry p 1 2 (m+3)).state := by
  rw [show 3*m+3 = m+(m+1)+(m+2) by omega, evolve_add _ _ _ (m+(m+1)),
    evolve_add _ _ _ m (m+1), unit_step p m hm, unit_step _ (m+1) (by omega),
    unit_step _ (m+2) (by omega)]
  cases p <;> rfl

/-- Elapsed time of k complete turns, starting with old weight m. -/
def elapsed (m : Nat) : Nat → Nat
  | 0 => 0
  | k+1 => elapsed m k + (3*(m+3*k)+3)

theorem return_time (p : Phase) (m : Nat) (hm : 4 ≤ m) (k : Nat) :
    evolve 1 2 (entry p 1 2 m).state (elapsed m k) =
      (entry p 1 2 (m+3*k)).state := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [elapsed, evolve_add, ih, full_turn _ _ (by omega),
      show m+3*k+3=m+3*(k+1) by omega]

/-- With g=1, b=2 a single extra unit at entry delays the kth completed
turn by exactly 3k. This concerns the cumulative delay in these returns. -/
theorem delay (m k : Nat) : elapsed (m+1) k = elapsed m k + 3*k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [elapsed,elapsed,ih]; omega

private theorem late (k : Nat) : k ≤ elapsed 4 k := by
  induction k with
  | zero => exact Nat.le_refl _
  | succ k ih => rw [elapsed]; omega

private theorem visits (p : Phase) (n : Nat) :
    ∃ t m, n ≤ t ∧ n+4 ≤ m ∧ history t = (entry p 1 2 m).state := by
  let t := elapsed 4 n
  let m := 4+3*n
  have ht : n ≤ t := late n
  have hm : n+4 ≤ m := by unfold m; omega
  have first : history t = (entry ab 1 2 m).state := by
    unfold history
    rw [from_blank]
    exact return_time ab 4 (by decide) n
  have middle : history (t+m) = (entry bc 1 2 (m+1)).state := by
    unfold history at *
    rw [evolve_add,first,unit_step ab m (by omega)]
    rfl
  cases p with
  | ab => exact ⟨t,m,ht,hm,first⟩
  | bc => exact ⟨t+m,m+1,by omega,by omega,middle⟩
  | ca =>
    refine ⟨t+m+(m+1),m+2,by omega,by omega,?_⟩
    unfold history at *
    rw [evolve_add,middle,unit_step bc (m+1) (by omega)]
    rfl

/-- Every off-diagonal connection both reaches arbitrarily high values
and vanishes arbitrarily late. The two quantifiers apply to the same edge. -/
theorem each_link (i j : Three) (ne : i ≠ j) :
    Unbounded (fun t => (history t).w i j) ∧ Often (fun t => (history t).w i j = 0) := by
  have phases : ∃ p, (∀ m, (entry p 1 2 m).state.w i j = m) ∧
      (∀ m, (joint (rotate p) 1 2 m).state.w i j = 0) := by
    cases i <;> cases j <;> first
      | exact False.elim (ne rfl)
      | exact ⟨ab,fun _ => rfl,fun _ => rfl⟩
      | exact ⟨bc,fun _ => rfl,fun _ => rfl⟩
      | exact ⟨ca,fun _ => rfl,fun _ => rfl⟩
  obtain ⟨p,high,gone⟩ := phases
  constructor
  · intro n
    obtain ⟨t,m,_,hm,h⟩ := visits p n
    refine ⟨t,?_⟩
    change n < (history t).w i j
    rw [h,high]
    omega
  · intro n
    obtain ⟨t,m,ht,hm,h⟩ := visits (rotate p) n
    refine ⟨t+(m-2+1),by omega,?_⟩
    change (history (t+(m-2+1))).w i j = 0
    unfold history at *
    rw [evolve_add, h, overlap _ (unit_ready m (by omega)), gone]

/-- Binary activity itself has no eventual period, even though no gate
distinguishes 3 from 300 and no clock or further pulse is supplied. -/
theorem no_period : ¬ PeriodicTail (fun t => (history t).act) := by
  apply (escape_iff [x,y,z] (by intro i; cases i <;> decide)
    (finite_read 1 2 prepared) (own_update 1 2 prepared)).mpr
  obtain ⟨high,low⟩ := each_link x y (by decide)
  refine ⟨x,y,high,fun n => ?_⟩
  obtain ⟨t,ht,hw⟩ := low n
  exact ⟨t,ht,by change (history t).w x y < 3; omega⟩

end EbEModel.Handover
