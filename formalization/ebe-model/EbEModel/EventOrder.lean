import EbEModel.Handover

/-!
Two uncoupled copies in parallel, with gains 1 and 2, both with fade 1
and window 2. A local event is the start of a new pair after the one-tick
overlap. The origin is marked in both copies for convenience. Remove every
tick with no event, and count a simultaneous event only once. Even after
this deletion the word of event labels is not eventually periodic.
-/
namespace EbEModel.Order
open Handover Handover.Phase Returning Vortex

/-- All times below start at entry. The second system has its own short
preparation, padded at the beginning to match the first nine ticks. -/
def makeSecond : List Lights → State Three → State Three
  | [], s => s
  | u::us, s => makeSecond us (tick 2 2 u s)

def second := makeSecond [dark,dark,dark,dark,AC,BC,C,dark,dark] zero.state

theorem second_from_blank : second = (entry ab 2 2 5).state := by
  unfold second
  simp only [makeSecond,frame_step]
  apply congrArg Frame.state
  decide

def role : Nat → Phase
  | 0 => ab
  | n+1 => rotate (role n)

/-- Index of event n in the first network in uncompressed time. -/
def firstTime : Nat → Nat
  | 0 => 0
  | n+1 => firstTime n + (4+n)

def strength : Nat → Nat
  | 0 => 5
  | n+1 => 2 * (strength n + 1)

def secondTime : Nat → Nat
  | 0 => 0
  | n+1 => secondTime n + strength n

private theorem large (n : Nat) : 5 ≤ strength n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih => rw [strength]; omega

theorem first_entries (n : Nat) :
    history (firstTime n) = (entry (role n) 1 2 (4+n)).state := by
  unfold history
  induction n with
  | zero => exact from_blank
  | succ n ih =>
    rw [firstTime, evolve_add, ih, unit_step _ _ (by omega)]
    rfl

theorem second_entries (n : Nat) :
    evolve 2 2 second (secondTime n) = (entry (role n) 2 2 (strength n)).state := by
  induction n with
  | zero => exact second_from_blank
  | succ n ih =>
    have h := large n
    have r : Ready 2 2 (strength n) := ⟨by decide,by decide,by omega⟩
    have pass := handover (role n) r
    rw [show lengthOfStay 2 (strength n) = strength n by unfold lengthOfStay; omega,
        show nextStrength 2 2 (strength n) = strength (n+1) by
          unfold nextStrength; rw [strength]; omega] at pass
    rw [secondTime,evolve_add,ih,pass]
    rfl

/-- Up to the next start the sole overlap is the last tick. -/
theorem one_overlap (p : Phase) (g m : Nat) (r : Ready g 2 m) (t : Nat) (ht : t < m) :
    (observe (evolve g 2 (entry p g 2 m).state t)).on = ABC ↔ t+1=m := by
  have hm := r.long
  by_cases endTick : t+1 = m
  · have tg := r.positive
    rw [show t = m-2+1 by omega, overlap _ r, observe_state]
    exact iff_of_true rfl (by omega)
  · rw [held _ r t (by omega), observe_state]
    cases p <;> simp [waiting, pair, AB, AC, BC, ABC, endTick]

theorem first_clock (n : Nat) : 2*firstTime n = n*(n+7) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [firstTime, Nat.succ_mul n (n+1+7), show n+1+7=n+7+1 by omega, Nat.mul_succ n (n+7)]
    omega

theorem second_clock (n : Nat) : strength n = secondTime n + 2*n + 5 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [secondTime,strength]; omega

private theorem first_lt {m n : Nat} (h : m < n) : firstTime m < firstTime n := by
  induction h with
  | refl => rw [firstTime]; omega
  | step h ih => rw [firstTime]; omega

private theorem second_lt {m n : Nat} (h : m < n) : secondTime m < secondTime n := by
  induction h with
  | refl => rw [secondTime]; have := large m; omega
  | @step n h ih => rw [secondTime]; have := large n; omega

private theorem between (t : Nat) : ∃ n, firstTime n ≤ t ∧ t < firstTime (n+1) := by
  induction t with
  | zero => exact ⟨0, by decide⟩
  | succ t ih =>
    obtain ⟨n,hl,hr⟩ := ih
    by_cases h : t+1 < firstTime (n+1)
    · exact ⟨n,by omega,h⟩
    · exact ⟨n+1,by omega,by rw [firstTime]; omega⟩

private theorem stretch (n d : Nat) (h : 4*d ≤ n) :
    firstTime (n+d) ≤ 2 * firstTime n := by
  have bound := Nat.mul_le_mul
    (show 4*(n+d) ≤ 5*n by omega) (show 4*(n+d+7) ≤ 5*(n+7) by omega)
  rw [Nat.mul_mul_mul_comm 4 _ 4, Nat.mul_mul_mul_comm 5 _ 5] at bound
  have := first_clock n
  have := first_clock (n+d)
  omega

/-- Arbitrarily late, arbitrarily many events of the first triangle fit
strictly between consecutive events of the second. -/
theorem many_between (d N : Nat) :
    ∃ j n, N ≤ j ∧ secondTime j < firstTime (n+1) ∧ firstTime (n+d) < secondTime (j+1) := by
  let j := N + firstTime (4*d)
  have late : j ≤ secondTime j := by
    have aux (k : Nat) : k ≤ secondTime k := by
      induction k with
      | zero => exact Nat.le_refl _
      | succ k ih => rw [secondTime]; have := large k; omega
    exact aux j
  obtain ⟨n,hl,hr⟩ := between (secondTime j)
  have hn : 4*d ≤ n := by
    apply Nat.le_of_not_gt
    intro early
    have e : firstTime (n+1) ≤ firstTime (4*d) := by
      by_cases eq : n+1=4*d
      · exact Nat.le_of_eq (congrArg firstTime eq)
      · exact Nat.le_of_lt (first_lt (by omega))
    unfold j at *; omega
  refine ⟨j,n,Nat.le_add_right _ _,hr,?_⟩
  have le := stretch n d hn
  have clock := second_clock j
  rw [secondTime]
  omega

/-- Bridge from the two schedules to the actual observations. For any
positive tick, detect a pair change by checking whether all three nodes
were active one tick earlier. The event observer needs no weight access. -/
private theorem observed {g : Nat} {s : State Three} {clock mass : Nat → Nat}
    (init : clock 0 = 0) (stepTime : ∀ i, clock (i+1) = clock i + mass i)
    (ready : ∀ i, Ready g 2 (mass i))
    (arrive : ∀ i, evolve g 2 s (clock i) = (entry (role i) g 2 (mass i)).state)
    (t : Nat) :
    (∃ i, clock i = t+1) ↔ (observe (evolve g 2 s t)).on = ABC := by
  have pos (i : Nat) : 0 < mass i := by
    have := (ready i).long
    omega
  have point (i d : Nat) (lt : d < mass i) :
      (observe (evolve g 2 s (clock i+d))).on = ABC ↔ d+1 = mass i := by
    rw [evolve_add,arrive]
    exact one_overlap _ _ _ (ready i) _ lt
  constructor
  · rintro ⟨i,e⟩
    cases i with
    | zero => rw [init] at e; omega
    | succ i =>
      rw [stepTime] at e
      have := pos i
      rw [show t = clock i+(mass i-1) by omega]
      exact (point i _ (by omega)).mpr (by omega)
  · intro all
    have inside (u : Nat) : ∃ n, clock n ≤ u ∧ u < clock (n+1) := by
      induction u with
      | zero => exact ⟨0,by rw [init]; omega,by rw [stepTime,init]; have := pos 0; omega⟩
      | succ u ih =>
        obtain ⟨n,l,r⟩ := ih
        by_cases lt : u+1 < clock (n+1)
        · exact ⟨n,by omega,lt⟩
        · exact ⟨n+1,by omega,by rw [stepTime]; have := pos (n+1); omega⟩
    obtain ⟨n,l,r⟩ := inside t
    rw [stepTime] at r
    have m := point n (t-clock n) (by omega)
    rw [show clock n + (t-clock n) = t by omega] at m
    have := m.mp all
    exact ⟨n+1,by rw [stepTime]; omega⟩

theorem first_observed (t : Nat) :
    (∃ i, firstTime i = t+1) ↔ (observe (history t)).on = ABC :=
  observed (mass := fun i => 4+i) rfl (fun _ => rfl)
    (fun i => ⟨by decide,by decide,by omega⟩) first_entries t

theorem second_observed (t : Nat) :
    (∃ j, secondTime j = t+1) ↔ (observe (evolve 2 2 second t)).on = ABC :=
  observed (mass := strength) rfl (fun _ => rfl)
    (fun i => ⟨by decide,by decide,large i⟩) second_entries t

def event (t : Nat) := (∃ i, firstTime i = t) ∨ (∃ j, secondTime j = t)

/-- Index among event times, starting at zero. Simultaneous events get
one index. The rank is used only by the observer, never by either update. -/
noncomputable def rank : Nat → Nat
  | 0 => 0
  | t+1 => by
    classical
    exact rank t + if event t then 1 else 0

def secondMark (k : Nat) := ∃ j, rank (secondTime j) = k

private theorem rank_le {i j : Nat} (h : i ≤ j) : rank i ≤ rank j := by
  induction h with
  | refl => exact Nat.le_refl _
  | @step n _ ih =>
    rw [rank]
    exact Nat.le_trans ih (Nat.le_add_right _ _)

private theorem before {i j : Nat} (h : i < j) (e : event i) : rank i < rank j := by
  have he : rank (i+1) = rank i+1 := by rw [rank, if_pos e]
  have lt := rank_le (show i+1 ≤ j from h)
  omega

private theorem first_rank {i j : Nat} (h : i < j) :
    rank (firstTime i) < rank (firstTime j) :=
  before (first_lt h) (Or.inl ⟨i,rfl⟩)

private theorem second_rank {i j : Nat} (h : i < j) :
    rank (secondTime i) < rank (secondTime j) :=
  before (second_lt h) (Or.inr ⟨i,rfl⟩)

private theorem long_gap (d N : Nat) :
    ∃ j, N ≤ rank (secondTime j) ∧
      rank (secondTime j) + d < rank (secondTime (j+1)) := by
  obtain ⟨j,n,hj,left,right⟩ := many_between (d+1) N
  have grow (k : Nat) : k ≤ rank (secondTime k) := by
    induction k with
    | zero => omega
    | succ k ih =>
      have := second_rank (show k < k+1 by omega)
      omega
  have sep (k : Nat) :
      rank (firstTime (n+1)) + k ≤ rank (firstTime (n+1+k)) := by
    induction k with
    | zero => exact Nat.le_refl _
    | succ k ih =>
      have := first_rank (show n+1+k < n+1+(k+1) by omega)
      omega
  have a := before left (Or.inr ⟨j,rfl⟩)
  have b := before right (Or.inl ⟨n+(d+1),rfl⟩)
  rw [show n+(d+1) = n+1+d by omega] at b
  have := sep d
  exact ⟨j,Nat.le_trans hj (grow j),by omega⟩

/-- After erasing all waiting intervals, even the single bit "the second
network handed over at this event" has no eventual period. -/
theorem event_order_aperiodic : ¬ PeriodicTail secondMark := by
  rintro ⟨N,p,hp,h⟩
  obtain ⟨j,hj,gap⟩ := long_gap p N
  have here : secondMark (rank (secondTime j)) := ⟨j,rfl⟩
  have again : secondMark (rank (secondTime j)+p) := (h _ hj).symm ▸ here
  obtain ⟨k,hk⟩ := again
  by_cases early : k < j
  · have := second_rank early
    omega
  by_cases equal : k = j
  · rw [equal] at hk; omega
  by_cases next : k = j+1
  · rw [next] at hk; omega
  have := second_rank (show j+1 < k by omega)
  omega

end EbEModel.Order
