import EbEModel.ThreeNodeVortex

/-!
The four regimes for AB, no input, no input, AC, then no more input.
All arithmetic is on natural numbers. The subtractions in the table
therefore include the floor at zero even when gain is below 8 * fade.
-/
namespace EbEModel.Vortex
open Three

def path (g f h : Nat) := coast (net g f h) (start (net g f h) AC)

def initial (g f : Nat) : Frame := ⟨AC,g-2*f,0,0⟩

private theorem seed (g f h : Nat) (hh : 0 < h) :
    start (net g f h) AC = (initial g f).state := by
  let N := net g f h
  have a : next N zero (pick h h 0) = ⟨AB,0,0,0⟩ := by
    simp [next, observe, step, N, net, drive, total, zero, Frame.state, lit, dark, AB, pick, Nat.ne_of_gt hh]
  have b : next N ⟨AB,0,0,0⟩ = ⟨dark,g,0,0⟩ := by
    simp [next, observe, step, N, net, drive, total, Frame.state, lit, dark, AB, pick, Nat.ne_of_gt hh]
  have c : next N ⟨dark,g,0,0⟩ = ⟨dark,g-f,0,0⟩ := by
    simp [next, observe, step, N, net, drive, total, Frame.state, lit, dark, pick, Nat.ne_of_gt hh]
  have d : next N ⟨dark,g-f,0,0⟩ (pick h 0 h) = initial g f := by
    simp [next, observe, step, N, net, drive, total, Frame.state, lit, dark, AC, pick, Nat.ne_of_gt hh, initial]
    omega
  have e : pulses h AC 3 = pick h 0 h := by funext i; cases i <;> rfl
  change run N (pulses h AC) zero.state 4 = _
  rw [run, run, run, run, run, e]
  change step N _ (step N (fun _ => 0) (step N (fun _ => 0) (step N (pick h h 0) zero.state))) = _
  rw [← realise, a, ← realise, b, ← realise, c, ← realise, d]

/-- Row zero is BC at step 3 + 9k, with r the weight of BC.
The next return has the same activity with r increased by g - 8f. -/
def lap (g f r i : Nat) : Frame :=
  let q := g+r
  let d := g-8*f
  match i with
  | 0 => ⟨BC,q-5*f,q-2*f,r⟩
  | 1 => ⟨A,q-6*f,q-3*f,q⟩
  | 2 => ⟨C,q-7*f,q-4*f,q-f⟩
  | 3 => ⟨AB,q-8*f,q-5*f,q-2*f⟩
  | 4 => ⟨C,q+d,q-6*f,q-3*f⟩
  | 5 => ⟨B,q+d-f,q-7*f,q-4*f⟩
  | 6 => ⟨AC,q+d-2*f,q-8*f,q-5*f⟩
  | 7 => ⟨B,q+d-3*f,q+d,q-6*f⟩
  | 8 => ⟨A,q+d-4*f,q+d-f,q-7*f⟩
  | _ => ⟨BC,q+d-5*f,q+d-2*f,r+d⟩

private theorem lap_step {g f h r : Nat} (hh : 0 < h) (hg : h+4*f ≤ g)
    (low : g+r < h+6*f) (floor : 8*f ≤ g ∨ r = 0)
    (i : Nat) (hi : i < 9) : next (net g f h) (lap g f r i) = lap g f r (i+1) := by
  have cases9 : i=0 ∨ i=1 ∨ i=2 ∨ i=3 ∨ i=4 ∨ i=5 ∨ i=6 ∨ i=7 ∨ i=8 := by omega
  rcases cases9 with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
    simp [lap, next, observe, step, net, drive, total, Frame.state, lit, A, B, C, AB, AC, BC, pick] <;>
    omega

/-- The first-return formula is conditional on the BC phase below.
The first two inequalities allow a handover and the third prevents
early joint activation. The last premise accounts for truncation. -/
theorem full_lap {g f h r : Nat} (hh : 0 < h) (hg : h+4*f ≤ g)
    (low : g+r < h+6*f) (floor : 8*f ≤ g ∨ r = 0) :
    ∀ i, i ≤ 9 → coast (net g f h) (lap g f r 0).state i = (lap g f r i).state :=
  follow _ _ _ _ rfl (lap_step hh hg low floor)

private def before (g f : Nat) : Nat → Frame
  | 0 => initial g f
  | 1 => ⟨B,g-3*f,g,0⟩
  | 2 => ⟨A,g-4*f,g-f,0⟩
  | _ => lap g f 0 0

private theorem entry {g f h : Nat} (hh : 0 < h) (hg : h+4*f ≤ g) :
    ∀ i, i ≤ 3 → path g f h i = (before g f i).state := by
  apply follow
  · exact seed g f h hh
  intro i hi
  have cases3 : i=0 ∨ i=1 ∨ i=2 := by omega
  rcases cases3 with rfl|rfl|rfl <;>
    simp [before, initial, lap, next, observe, step, net, drive, total, Frame.state, lit, A, B,
      AC, BC, pick] <;> omega

/-- At each completed turn recover the full state and exclude an earlier
joint activation. The index k is unrestricted if g ≤ 8f. -/
theorem at_return {g f h : Nat} (hh : 0 < h) (hg : h+4*f ≤ g) (k : Nat)
    (prev : ∀ j, j < k → g+j*(g-8*f) < h+6*f) :
    path g f h (3+9*k) = (lap g f (k*(g-8*f)) 0).state ∧
    ∀ i, i < 3+9*k → (observe (path g f h i)).on ≠ ABC := by
  induction k with
  | zero =>
    simp only [Nat.mul_zero, Nat.zero_mul, Nat.add_zero]
    refine ⟨entry hh hg 3 (by decide), ?_⟩
    intro i hi
    rw [entry hh hg i (by omega), observe_state]
    have cases3 : i=0 ∨ i=1 ∨ i=2 := by omega
    rcases cases3 with rfl|rfl|rfl <;> simp [before, initial, A, B, AC, ABC]
  | succ k ih =>
    obtain ⟨startK, earlier⟩ := ih (fun j hj => prev j (by omega))
    have lapK := full_lap hh hg (prev k (by omega))
      (by by_cases hl : 8*f ≤ g
          · exact Or.inl hl
          · right; rw [show g-8*f=0 by omega, Nat.mul_zero])
    have each (i : Nat) (hi : i ≤ 9) :
        path g f h (3+9*k+i) = (lap g f (k*(g-8*f)) i).state := by
      unfold path at *
      rw [coast_add, startK, lapK i hi]
    rw [show 3+9*(k+1)=3+9*k+9 by omega]
    constructor
    · rw [each 9 (by decide), Nat.succ_mul k (g-8*f)]
      simp only [lap, Nat.add_assoc]
    · intro i hi
      by_cases less : i < 3+9*k
      · exact earlier i less
      let j := i-(3+9*k)
      have hj : j < 9 := by unfold j; omega
      rw [show i=3+9*k+j by unfold j; omega, each j (by omega), observe_state]
      have cases9 : j=0 ∨ j=1 ∨ j=2 ∨ j=3 ∨ j=4 ∨ j=5 ∨ j=6 ∨ j=7 ∨ j=8 := by omega
      rcases cases9 with e|e|e|e|e|e|e|e|e <;> rw [e] <;> simp [lap, A, B, C, AB, AC, BC, ABC]

/-- The state repeats from step 3. Already the activity has least
period nine on this tail, since BC occurs exactly once per cycle. -/
theorem closed_regime {g f h : Nat} (hh : 0 < h) (hg : h+4*f ≤ g)
    (low : g < h+6*f) (noDrift : g ≤ 8*f) :
    (∀ i, path g f h (3+i+9) = path g f h (3+i)) ∧
    ∀ i, 0 < i → i < 9 → (observe (path g f h (3+i))).on ≠ BC := by
  have e : path g f h 3 = (lap g f 0 0).state := entry hh hg 3 (by decide)
  have he (i : Nat) (hi : i ≤ 9) : path g f h (3+i) = (lap g f 0 i).state := by
    unfold path at *
    rw [coast_add, e]
    exact full_lap hh hg (by omega) (Or.inr rfl) i hi
  constructor
  · have eq : path g f h (3+9) = path g f h 3 := by
      rw [he 9 (by decide), e]
      simp [lap, Nat.sub_eq_zero_of_le noDrift]
    intro i
    unfold path at *
    rw [show 3+i+9=3+9+i by omega, coast_add _ _ (3+9), eq, ← coast_add]
  · intro i hp hi
    rw [he i (by omega), observe_state]
    have c : i=1 ∨ i=2 ∨ i=3 ∨ i=4 ∨ i=5 ∨ i=6 ∨ i=7 ∨ i=8 := by omega
    rcases c with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> simp [lap, A, B, C, AB, AC, BC]

private def exitRows (g f r i : Nat) : Frame :=
  let q := g+r
  match i with
  | 0 => lap g f r 0
  | 1 => ⟨A,q-6*f,q-3*f,q⟩
  | 2 => ⟨BC,q-7*f,q-4*f,q-f⟩
  | _ => ⟨ABC,q-8*f,q-5*f,q-f+g⟩

def jointFrom (g f h t : Nat) : Prop :=
  ∀ i, (observe (path g f h i)).on = ABC ↔ t ≤ i

private theorem final_rows {g f h r : Nat} (hh : 0 < h) (hw : r < h)
    (hq : h+6*f ≤ g+r) :
    ∀ i, i ≤ 3 → coast (net g f h) (lap g f r 0).state i = (exitRows g f r i).state := by
    refine follow _ _ (exitRows g f r) 3 rfl ?_
    intro j hj
    have c : j=0 ∨ j=1 ∨ j=2 := by omega
    rcases c with rfl|rfl|rfl <;>
      simp [exitRows, lap, next, observe, step, net, drive, total, Frame.state, lit, A, BC, ABC,
        pick] <;> omega

private theorem after_last {g f h : Nat} (hh : 0 < h) (hg : h+4*f ≤ g) (k : Nat)
    (prev : ∀ j, j < k → g+j*(g-8*f) < h+6*f)
    (crossing : h+6*f ≤ g+k*(g-8*f)) (weak : k*(g-8*f) < h) :
    jointFrom g f h (6+9*k) := by
  let r := k*(g-8*f)
  let t := 3+9*k
  have hw : r < h := weak
  have hq : h+6*f ≤ g+r := crossing
  obtain ⟨e,earlier⟩ := at_return hh hg k prev
  have last : ∀ i, i ≤ 3 → path g f h (t+i) = (exitRows g f r i).state := by
    intro i hi
    unfold path at *
    rw [coast_add _ _ t, e]
    exact final_rows hh hw hq i hi
  intro i
  constructor
  · intro joint
    by_cases hlt : i < t
    · exact False.elim (earlier i hlt joint)
    by_cases hge : t+3 ≤ i
    · unfold t at hge; omega
    have c : i=t+0 ∨ i=t+1 ∨ i=t+2 := by omega
    rcases c with rfl|rfl|rfl <;> rw [last _ (by decide), observe_state] at joint <;>
      simp [exitRows, lap, A, BC, ABC] at joint
  · intro hi
    let j := i-(t+3)
    have he : i=t+3+j := by unfold j t; omega
    have e3 := last 3 (by decide)
    unfold path at *
    rw [he, coast_add _ _ (t+3), e3]
    change (observe (coast _ (Frame.state ⟨ABC,g+r-8*f,g+r-5*f,g+r-f+g⟩) j)).on = ABC
    rw [all_lit_forever _ _ _ _ _ _ (by omega) (by omega), observe_state]

theorem direct_regime {g f h : Nat} (hh : 0 < h) (high : h+6*f ≤ g) :
    jointFrom g f h 6 :=
  after_last hh (by omega) 0 (by intros; omega) (by simpa) (by simpa)

/-- For g > 8f in the rotating band, the number of complete turns is the
ceiling of (h + 6f - g) / (g - 8f). -/
def turns (g f h : Nat) := (h+6*f-g-1) / (g-8*f) + 1

theorem drift_regime {g f h : Nat} (hh : 0 < h) (hg : h+4*f ≤ g)
    (low : g < h+6*f) (gain : 8*f < g) :
    jointFrom g f h (6+9*turns g f h) := by
  have hd : 0 < g-8*f := by omega
  have lower := Nat.div_mul_le_self (h+6*f-g-1) (g-8*f)
  apply after_last hh hg
  · intro j hj
    unfold turns at hj
    have m := Nat.mul_le_mul_right (g-8*f) (Nat.le_of_lt_succ hj)
    omega
  · have upper := (Nat.div_lt_iff_lt_mul hd).mp (Nat.lt_succ_self ((h+6*f-g-1)/(g-8*f)))
    change h+6*f-g-1 < ((h+6*f-g-1) / (g-8*f) + 1) * (g-8*f) at upper
    unfold turns
    omega
  · unfold turns
    rw [Nat.succ_mul _ (g-8*f)]
    omega

/-- Below the first handover threshold, at most A and C can alternate
briefly. By step 6 the active set is empty. The weights may outlast it. -/
theorem silent_regime {g f h : Nat} (hh : 0 < h) (weak : g < h+4*f) :
    ∀ k, (observe (path g f h (6+k))).on = dark := by
  let R : Nat → Frame
    | 0 => initial g f
    | 1 => ⟨if h+2*f ≤ g then B else dark,g-3*f,g,0⟩
    | 2 => ⟨if h+3*f ≤ g then A else dark,g-4*f,g-f,0⟩
    | 3 => ⟨if h+3*f ≤ g then C else dark,g-5*f,g-2*f,0⟩
    | 4 => ⟨if h+3*f ≤ g then A else dark,g-6*f,g-3*f,0⟩
    | 5 => ⟨if h+3*f ≤ g then C else dark,g-7*f,g-4*f,0⟩
    | _ => ⟨dark,g-8*f,g-5*f,0⟩
  have check : ∀ i, i ≤ 6 → path g f h i = (R i).state := by
    refine follow _ _ R 6 (seed g f h hh) ?_
    intro i hi
    have cs : i=0 ∨ i=1 ∨ i=2 ∨ i=3 ∨ i=4 ∨ i=5 := by omega
    rcases cs with rfl|rfl|rfl|rfl|rfl|rfl <;>
      by_cases a : h+2*f ≤ g <;> by_cases b : h+3*f ≤ g <;> first | omega |
        (simp [R, a, b, initial, next, observe, step, net, drive, total, Frame.state, lit,
          A, B, C, AC, dark, pick] <;> omega)
  suffices q : ∀ k i, (path g f h (6+k)).act i = false by
    intro k
    simp [observe, dark, q]
  intro k
  induction k with
  | zero =>
    rw [check _ (by decide)]
    intro i
    cases i <;> rfl
  | succ k ih =>
    intro i
    change (step (net g f h) (fun _ => 0) (path g f h (6+k))).act i = false
    have a := quiet_network_needs_input (net g f h) _ (fun _ => 0) i ih
    simp [net, Nat.ne_of_gt hh] at a
    exact a

/-! Indistinguishable activity for arbitrarily many complete turns. -/

private theorem same_prefix {g f h k i : Nat} (hh : 0 < h) (hg : h+4*f ≤ g)
    (prev : ∀ j, j < k → g+j*(g-8*f) < h+6*f) (hi : i < 3+9*k) :
    (observe (path g f h i)).on =
      if i < 3 then (before 0 0 i).on else (lap 0 0 0 ((i-3)%9)).on := by
  by_cases small : i < 3
  · rw [if_pos small, entry hh hg i (by omega), observe_state]
    have c : i=0 ∨ i=1 ∨ i=2 := by omega
    rcases c with rfl|rfl|rfl <;> rfl
  rw [if_neg small]
  let j := (i-3)/9
  let r := (i-3)%9
  have hj : j < k := by unfold j; omega
  have hr : r < 9 := Nat.mod_lt _ (by decide)
  have he : i=3+9*j+r := by unfold j r; omega
  have e := (at_return hh hg j (fun n hn => prev n (by omega))).1
  have floor : 8*f ≤ g ∨ j*(g-8*f)=0 := by
    by_cases h : 8*f ≤ g
    · exact Or.inl h
    · right; rw [show g-8*f=0 by omega, Nat.mul_zero]
  have q : path g f h i = (lap g f (j*(g-8*f)) r).state := by
    unfold path at *
    rw [he, coast_add _ _ (3+9*j), e]
    exact full_lap hh hg (prev j hj) floor r (by omega)
  rw [q, observe_state]
  change (lap g f (j*(g-8*f)) r).on = (lap 0 0 0 r).on
  have cs : r=0 ∨ r=1 ∨ r=2 ∨ r=3 ∨ r=4 ∨ r=5 ∨ r=6 ∨ r=7 ∨ r=8 := by omega
  rcases cs with h|h|h|h|h|h|h|h|h <;> rw [h] <;> rfl

/-- Adding a single unit of gain can leave the entire history of
activities unchanged up to an arbitrarily late first disagreement.
The two inputs and thresholds in each comparison agree. -/
theorem long_imitation (m : Nat) (hm : 0 < m) :
    let a := fun i => (observe (path (8*m) m (4*m) i)).on
    let b := fun i => (observe (path (8*m+1) m (4*m) i)).on
    (∀ i, i < 18*m-4 → a i = b i) ∧
    a (18*m-4) = C ∧ b (18*m-4) = BC ∧
    jointFrom (8*m+1) m (4*m) (18*m-3) := by
  intro a b
  let k := 2*m-1
  let L := 3+9*k
  have hh : 0 < 4*m := by omega
  have hg : 4*m+4*m ≤ 8*m := by omega
  have hg' : 4*m+4*m ≤ 8*m+1 := by omega
  have ha : ∀ j, j < k → 8*m+j*(8*m-8*m) < 4*m+6*m := by
    intro j _
    rw [Nat.sub_self, Nat.mul_zero]; omega
  have hb : ∀ j, j < k → 8*m+1+j*(8*m+1-8*m) < 4*m+6*m := by
    intro j hj
    rw [show 8*m+1-8*m=1 by omega, Nat.mul_one]
    unfold k at hj; omega
  have ea := (at_return hh hg k ha).1
  have eb := (at_return hh hg' k hb).1
  rw [Nat.sub_self, Nat.mul_zero] at ea
  rw [show 8*m+1-8*m=1 by omega, Nat.mul_one] at eb
  have la (i : Nat) (hi : i ≤ 2) : a (L+i) = (lap (8*m) m 0 i).on := by
    unfold a L path
    unfold path at ea
    rw [coast_add _ _ (3+9*k), ea, full_lap hh hg (by omega) (Or.inr rfl) i (by omega),
      observe_state]
  have lb (i : Nat) (hi : i ≤ 2) : b (L+i) = (exitRows (8*m+1) m k i).on := by
    unfold b L path
    unfold path at eb
    rw [coast_add _ _ (3+9*k), eb, final_rows hh (show k < 4*m by unfold k; omega)
      (by unfold k; omega) i (by omega), observe_state]
  have endEq : 18*m-4 = L+2 := by unfold L k; omega
  refine ⟨?_,?_,?_,?_⟩
  · intro i hi
    by_cases small : i < L
    · exact (same_prefix hh hg ha small).trans (same_prefix hh hg' hb small).symm
    have cs : i = L+0 ∨ i = L+1 := by omega
    rcases cs with e|e <;> rw [e,la _ (by decide),lb _ (by decide)] <;> rfl
  · rw [endEq, la 2 (by decide)]; rfl
  · rw [endEq, lb 2 (by decide)]; rfl
  · have eq : 18*m-3 = 6+9*turns (8*m+1) m (4*m) := by
      unfold turns
      rw [show 8*m+1-8*m=1 by omega, Nat.div_one]
      omega
    rw [eq]
    exact drift_regime hh hg' (by omega) (by omega)

end EbEModel.Vortex
