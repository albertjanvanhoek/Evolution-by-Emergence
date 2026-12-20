import AnchoredEvolution.SCAPLineage

/-!
# Matched handovers and their futures (D111)

The prices below are deliberately small integers. They exhibit opportunity
cost, a missed deadline, permanent loss under a budget constraint, its
reversal when the constraint changes, and a separate accelerating path.
-/

namespace Anchored.SCAP.Succession
open Archive Clock Network CumulativeReproduction

def ordinary : Terms := ⟨⟨4,1,1⟩,2,5,0,1,fun _ => 1⟩
def trained : Stock := ⟨2,true⟩
def lost : Stock := ⟨2,false⟩
def teachOnly : Plan := ⟨2,true,0⟩
def testOnly : Plan := ⟨2,false,1⟩

/-- Both spend four, both retain exactly two answers. A lab result
that never reaches the desk is not a third answer at the desk. -/
theorem matched :
    Fits ordinary trained teachOnly ∧ Fits ordinary trained testOnly ∧
    cost ordinary trained teachOnly = 4 ∧ cost ordinary trained testOnly = 4 ∧
    next ordinary teachOnly = trained ∧ next ordinary testOnly = lost ∧
    cash ordinary trained = 6 ∧ cash ordinary lost = 6 := by
  unfold Fits
  decide +kernel

/-- Even the full delivered record agrees, before choosing whether to
keep financing the method. -/
theorem same_record (w : Bits) : output 2 0 true 0 1 w = output 2 1 false 0 1 w := by
  funext v
  apply propext
  unfold output
  rw [pool_iff exact_links,pool_iff exact_links]
  have base : ∀ a, reading 2 0 a w = reading 2 0 a v →
      a = false → reading 2 1 a w = reading 2 1 a v := by
    intro a h e
    subst a; exact h
  constructor
  · rintro ⟨c,h⟩
    refine ⟨c,?_⟩
    intro a r
    cases a with
    | false => exact base _ (h false (.here (by decide))) rfl
    | true => have := arrives.mp r; simp [ready] at this
  · rintro ⟨c,h⟩
    refine ⟨c,?_⟩
    intro a _
    cases a with
    | false => exact h false (.here (by decide))
    | true => funext j; simp [reading,archive]

theorem same_file (w : Bits) :
    write 2 (output 2 0 true 0 1 w) = archive 2 w ∧
    write 2 (output 2 1 false 0 1 w) = archive 2 w :=
  ⟨pass_on w 2 0 true 0 1,pass_on w 2 1 false 0 1⟩

theorem next_opportunity :
    Possible ordinary trained 3 ∧ ¬ Possible ordinary lost 3 :=
  (hidden_option (e := ordinary) (n := 2) (r := 1) (by decide) (by decide)).mpr
    (by decide +kernel)

theorem trained_grows :
    History ordinary (steady 2) (oneMore 2) ∧ Rising (steady 2) :=
  ⟨steady_history (by decide) (fun _ => Nat.le_refl 1) (by decide) (by decide),
   fun t => by simp [steady]⟩

/-- Rebuilding costs seven even if nothing is copied. There is no loan,
outside input or banking of unspent funds in the example. -/
theorem lost_ceiling {x : Nat → Stock} {plan : Nat → Plan}
    (init : x 0 = lost) (h : History ordinary x plan) (t : Nat) :
    (x t).known ≤ 2 ∧ (x t).method = false := by
  induction t with
  | zero => rw [init]; decide
  | succ t ih =>
    obtain ⟨⟨hk,_,price⟩,hs⟩ := h t
    have off : (plan t).teach = false := by
      cases ht : (plan t).teach with
      | false => rfl
      | true =>
        simp [cost,ordinary,ht,renewal,ih.2,cash] at price
        omega
    rw [hs]
    simp [next,off,width,ready]
    omega

theorem copy_forever :
    History ordinary (fun _ => lost) (fun _ => copyOnly lost) := by
  intro t
  exact ⟨copy_fits_iff.mpr (by change 2 ≤ 6; decide),rfl⟩

def grant (extra : Nat) : Terms := {ordinary with ledger := ⟨4+extra,1,1⟩}

def restores (extra goal : Nat) :=
  ∃ p, Fits (grant extra) lost p ∧ p.teach = true ∧ Delivered (grant extra) p goal

/-- The cheapest way back depends on how much knowledge must survive.
For any target up to the old size, copying exactly that much is optimal. -/
theorem restore_iff {n : Nat} (h : n ≤ 2) (extra : Nat) :
    restores extra n ↔ n+1 ≤ extra := by
  constructor
  · rintro ⟨p,hp,ht,hd⟩
    have low := delivered_iff.mp hd
    have high := hp.2.2
    simp [next,grant,ordinary,width,ready,ht] at low
    simp [cost,renewal,ht,cash,grant,ordinary,lost] at high
    omega
  · intro price
    refine ⟨⟨n,true,0⟩,?_,rfl,delivered_iff.mpr ?_⟩
    · simp [Fits,cost,renewal,cash,grant,ordinary,lost]
      omega
    · simp [next,width,ready,grant,ordinary]

theorem restore_and_grow_iff (extra : Nat) : restores extra 3 ↔ 5 ≤ extra := by
  constructor
  · rintro ⟨p,hp,_,hd⟩
    have req := (increase_iff (e := grant extra) (s := lost) (r := 1)
      (by change 1 ≤ 2; decide) (by decide)).mp ⟨p,hp,hd⟩
    simp [grant,ordinary,cash,lost,renewal] at req
    omega
  · intro price
    refine ⟨transmit lost 1,transmit_fits_iff.mpr ?_,rfl,delivered_iff.mpr ?_⟩
    · simp [grant,ordinary,cash,lost,renewal]
      omega
    · change 3 ≤ 3
      decide

/-- Even one extra unit can restart growth after a complete loss of the
old file. Three preserve both answers. Five also add one right away. -/
theorem restarts :
    Fits (grant 1) lost ⟨0,true,0⟩ ∧ next (grant 1) ⟨0,true,0⟩ = steady 0 0 ∧
    History ordinary (steady 0) (oneMore 0) ∧
    Fits (grant 3) lost teachOnly ∧ next (grant 3) teachOnly = steady 2 0 ∧
    History ordinary (steady 2) (oneMore 2) ∧
    Fits (grant 5) lost (transmit lost 1) ∧ next (grant 5) (transmit lost 1) = steady 3 0 ∧
    History ordinary (steady 3) (oneMore 3) := by
  have stay (n : Nat) : History ordinary (steady n) (oneMore n) := by
    apply steady_history (by decide) (fun _ => Nat.le_refl 1) (by decide)
    simp [ordinary]
    omega
  exact ⟨by unfold Fits; decide,rfl,stay 0,by unfold Fits; decide,rfl,stay 2,
    transmit_fits_iff.mpr (by decide),rfl,stay 3⟩

/-- Both schedules satisfy the original invariant. One misses this
decision, then succeeds if the desk waits one more exchange round. -/
theorem deadline :
    Solves anyWorld (output 2 1 true 0 1) (fun w => w 2) ∧
    ¬ Solves anyWorld (output 2 1 true 1 1) (fun w => w 2) ∧
    Solves anyWorld (output 2 1 true 1 2) (fun w => w 2) := by
  rw [actual_answer_iff,actual_answer_iff,actual_answer_iff]
  decide

/-- A new test can also audit a suspect inherited answer. Keeping just the
trusted first k entries and retesting entry k corrects either value there.
The damaged file itself need not have the true value at k. -/
theorem retest {k : Nat} (file w : Bits) (trusted : archive k file = archive k w) :
    write (k+1) (gather ordinary ⟨k,true,1⟩ file w 1 false) = archive (k+1) w := by
  have eq : fromFile ⟨k,true,1⟩ file w = fun i => reading k 1 i w := by
    funext i
    cases i
    · exact trusted
    · rfl
  have h : gather ordinary ⟨k,true,1⟩ file w 1 =
      pool anyWorld (links true 0) unchanged (reading k 1) w 1 := by
    simp only [gather,pool,eq,ordinary]
  rw [h]
  exact pass_on w k 1 true 0 1

/-- A direct witness to correction of a false inherited answer, on budget. -/
theorem repair_example :
    Fits ordinary trained ⟨1,true,1⟩ ∧ dark 1 ≠ flash 1 1 ∧
    write 2 (gather ordinary ⟨1,true,1⟩ dark (flash 1) 1 false) = archive 2 (flash 1) := by
  refine ⟨by unfold Fits; decide,by decide,retest (k := 1) _ _ ?_⟩
  funext i
  by_cases hi : i < 1
  · have : i = 0 := by omega
    simp [this,archive,dark,flash]
  · simp [archive,hi]

/-- Every retained fact returns three units, keeping it costs one. The two
remaining units fund a new test, with growing parallel places supplied. -/
def expanding : Terms := ⟨⟨4,3,1⟩,2,5,0,1,fun n => n+1⟩
def size : Nat → Nat
  | 0 => 2
  | t+1 => size t + (size t + 1)
def cohort (t : Nat) : Stock := ⟨size t,true⟩
def invest (t : Nat) := transmit (cohort t) (size t + 1)

theorem expanding_history : History expanding cohort invest := by
  intro t
  constructor
  · apply transmit_fits_iff.mpr
    simp [cohort,expanding,renewal,cash]
    omega
  · rw [invest,teaching_next _ _ (by decide : expanding.delay < expanding.rounds)]
    rfl

def pace (t : Nat) := (cohort (t+1)).known - (cohort t).known

theorem accelerates (t : Nat) : pace t = size t + 1 ∧ pace (t+1) = 2 * pace t := by
  simp only [pace,cohort,size]
  omega

theorem growth_trace : [size 0,size 1,size 2,size 3,size 4] = [2,5,11,23,47] := by
  decide +kernel

end Anchored.SCAP.Succession
