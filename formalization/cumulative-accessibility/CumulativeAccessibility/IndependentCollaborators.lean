import CumulativeAccessibility.CollectiveCapacity

/-!
# Independent collaborators (D126)

When does it pay to help someone else stay able to observe and report on their
own?  This is the third part after `PowerAndCorrection` (D124) and
`CollectiveCapacity` (D125).  The note is
`research/power-and-correction/README.md`.

**What it proves.**
* `Evidence.recovery_iff`: an answer can be recovered with up to r missing and f
  false reports exactly when more than r + 2f separately controlled reports
  differ between any two worlds with different answers.
* `Evidence.merge_exact`, `Evidence.split_preserves`: putting two sources under
  one controller can only lower that count.
* `Routes.one_closure_iff`, `Routes.common_gate`: independent sources do not help
  if one gate can close all their routes.
* `Specialists.retained_iff`, `Specialists.attainable`: what survives the worst
  single withdrawal equals what the best-informed member can still learn.
* `Specialists.square_optimum`, `Specialists.cheaper_means_at_least_as_many`:
  cheaper independence favours at least as many members.
* `Incentives.stable_iff`, `Incentives.constrained_optimum`: with a fixed gain from
  misuse, more and smaller members can make misuse pay, unless others help
  respond.
* `Training.cofinance_iff`, `Training.no_start`: when two can pay a third together,
  and why nobody can start it alone.

**Two additions (section 8), which join this part to the first two.**
* `Fear.survives_fear_iff`: how many frightened witnesses an answer survives when
  nobody knows who is frightened.  Fear only turns an alarm into silence, so it
  costs at least as much as a missing report and at most as much as a false one.
  For a plain alarm it costs no more than a missing report
  (`Fear.alarm_survives_iff`).  Where silence is also an answer it can cost more
  (`Fear.three_do_not_survive_one`, `Fear.five_survive_one`).
* `Incentives.response_window`: if the response to misuse can also be set off by a
  correction, it must be strong enough to deter and weak enough not to silence.
  Both are possible exactly when correcting is worth enough.

**Known before.**  The conditions for missing, false and frightened reports are
known from the theory of error-correcting codes.  D > r + 2f is the classical one
for errors and erasures (M. Blaum, arXiv:1908.09903, problem 1.1.3, states that it
is sufficient).  The one in `survives_fear_iff` is the one for errors that go one
way only (arXiv:1310.7536, theorem 1.2).  What is different here is that only
worlds with different answers have to be told apart, and that fear is why reports
go missing.  Other parts may have precedents too.  No literature audit has been
done, so nothing is claimed to be new.

**Limits.**  Conditional results.  Independence means separate control, not
independent errors: witnesses who share a blind spot can all be wrong together.
The listener knows which reports are missing.  In the specialist model all facts
are distinct, fresh and equally valuable.  Verified misuse, a binding response
and a fixed gain from misuse are assumed.  How misuse is verified, and why
anyone would keep to the response, is not derived.

Core Lean only, no Mathlib.
-/

set_option autoImplicit false

namespace CumulativeAccessibility.IndependentCollaborators

/-! ## 1. What can still be learned?

Each entry in the roster is a separately controlled bundle of observations.
The listener knows which entries are unavailable. Elsewhere up to f controllers
can send arbitrary values. Lost and faulty lists may overlap. The listener
need not identify the faulty ones or reconstruct irrelevant details.
-/
namespace Evidence

variable {W B Y Z : Type} [DecidableEq B] [DecidableEq Y]

def dissent (roster : List B) (read : W → B → Y) (u v : W) : List B :=
  roster.filter fun i => decide (read u i ≠ read v i)

def distance (roster : List B) (read : W → B → Y) (u v : W) :=
  (dissent roster read u v).length

def Fits (roster : List B) (read : W → B → Y) (f : Nat) (lost : List B)
    (received : B → Y) (u : W) : Prop :=
  ∃ faults : List B, faults.length ≤ f ∧
    ∀ i ∈ roster, i ∉ lost → i ∉ faults → received i = read u i

def Recover (roster : List B) (read : W → B → Y) (goal : W → Z) (r f : Nat) : Prop :=
  ∃ decoder : List B → (B → Y) → Z, ∀ lost : List B, lost.length ≤ r →
    ∀ received u, Fits roster read f lost received u → decoder lost received = goal u

def Enough (roster : List B) (read : W → B → Y) (goal : W → Z) (k : Nat) : Prop :=
  ∀ u v, goal u ≠ goal v → k < distance roster read u v

omit [DecidableEq B] in
theorem mem_dissent (bs : List B) (read : W → B → Y) (u v : W) (i : B) :
    i ∈ dissent bs read u v ↔ i ∈ bs ∧ read u i ≠ read v i := by
  simp [dissent]

theorem overlap_bound {bs : List B} (unique : bs.Nodup) {read : W → B → Y}
    {r f : Nat} {lost : List B} (bound : lost.length ≤ r)
    {msg : B → Y} {u v : W} (a : Fits bs read f lost msg u)
    (b : Fits bs read f lost msg v) :
    distance bs read u v ≤ r + 2*f := by
  obtain ⟨p, hp, left⟩ := a
  obtain ⟨q, hq, right⟩ := b
  have sub : dissent bs read u v ⊆ lost ++ p ++ q := by
    intro i hi
    obtain ⟨mem, diff⟩ := (mem_dissent _ _ _ _ _).mp hi
    simp only [List.mem_append]
    by_cases h : i ∈ lost
    · exact .inl (.inl h)
    by_cases x : i ∈ p
    · exact .inl (.inr x)
    by_cases y : i ∈ q
    · exact .inr y
    exact False.elim (diff ((left i mem h x).symm.trans (right i mem h y)))
  have nd : (dissent bs read u v).Nodup := unique.sublist List.filter_sublist
  have le := nd.length_le_of_subset sub
  simp only [List.length_append] at le
  unfold distance
  omega

/-- Split the disagreeing controllers into known losses and two possible
fault sets. Construct a single received message compatible with both worlds. -/
theorem ambiguity {bs : List B} {read : W → B → Y} {r f : Nat} {u v : W}
    (small : distance bs read u v ≤ r + 2*f) :
    ∃ lost : List B, lost.length ≤ r ∧ ∃ msg : B → Y,
      Fits bs read f lost msg u ∧ Fits bs read f lost msg v := by
  let d := dissent bs read u v
  let lost := d.take r
  let p := (d.drop r).take f
  let q := (d.drop r).drop f
  have union : lost ++ (p ++ q) = d := by
    simp only [lost, p, q, List.take_append_drop]
  change d.length ≤ r + 2*f at small
  refine ⟨lost, by simp [lost]; omega, fun i => if i ∈ p then read v i else read u i,
    ⟨p, by simp [p]; omega, ?_⟩, ⟨q, ?_, ?_⟩⟩
  · intro i _ _ out
    simp [out]
  · simp only [q, List.length_drop]
    omega
  · intro i hi alive clean
    by_cases bad : i ∈ p
    · simp [bad]
    simp only [if_neg bad]
    apply Classical.byContradiction
    intro diff
    have mem : i ∈ d := (mem_dissent _ _ _ _ _).mpr ⟨hi, diff⟩
    rw [← union] at mem
    simp [alive, bad, clean] at mem

/-- No voting or knowledge of the faulty identities is assumed. The decoder
chooses any world compatible with the transcript. Only its target must agree. -/
theorem recovery_iff [Nonempty Z] {bs : List B} (unique : bs.Nodup)
    (read : W → B → Y) (goal : W → Z) (r f : Nat) :
    Recover bs read goal r f ↔ Enough bs read goal (r + 2*f) := by
  constructor
  · rintro ⟨decode, ok⟩ u v diff
    apply Nat.lt_of_not_ge
    intro small
    obtain ⟨lost, cap, msg, a, b⟩ := ambiguity small
    exact diff ((ok lost cap msg u a).symm.trans (ok lost cap msg v b))
  · intro sep
    classical
    refine ⟨fun lost msg => if h : ∃ w, Fits bs read f lost msg w then
        goal (Classical.choose h) else Classical.choice inferInstance, ?_⟩
    intro lost cap msg u hu
    have h : ∃ w, Fits bs read f lost msg w := ⟨u, hu⟩
    simp only [dif_pos h]
    apply Classical.byContradiction
    intro diff
    exact Nat.not_lt_of_ge (overlap_bound unique cap (Classical.choose_spec h) hu)
      (sep _ _ diff)

omit [DecidableEq B] in
/-- A new autonomous perspective raises the guaranteed separation by one
precisely when it distinguishes every pair still at the old boundary. -/
theorem new_member (bs : List B) (read : W → B → Y) (goal : W → Z) (i : B) (k : Nat) :
    Enough (i :: bs) read goal (k+1) ↔
      Enough bs read goal k ∧
      ∀ u v, goal u ≠ goal v → distance bs read u v = k+1 → read u i ≠ read v i := by
  have step (u v : W) : distance (i :: bs) read u v =
      distance bs read u v + (if read u i = read v i then 0 else 1) := by
    by_cases eq : read u i = read v i <;> simp [distance, dissent, eq]
  constructor
  · intro h
    constructor
    · intro u v diff
      have m := h u v diff
      rw [step] at m
      split at m <;> omega
    · intro u v diff tight same
      have m := h u v diff
      rw [step, if_pos same] at m
      omega
  · rintro ⟨h, gaps⟩ u v diff
    have m := h u v diff
    rw [step]
    by_cases eq : read u i = read v i
    · rw [if_pos eq]
      have ne : distance bs read u v ≠ k+1 := fun e => gaps u v diff e eq
      omega
    · rw [if_neg eq]
      omega


/-! ## 2. Holding the raw observations fixed

Controllers i and j can be merged by attaching both reports to i. This
changes who can remove or alter them, while preserving all raw information.
The other controllers send the same report twice for a common output type.
-/
def bundle (read : W → B → Y) (i j : B) (u : W) (b : B) : Y × Y :=
  (read u b, read u (if b = i then j else b))

omit [DecidableEq B] in
theorem distance_step (read : W → B → Y) (u v : W) (bs : List B) (i : B) :
    distance (i :: bs) read u v = distance bs read u v +
    (if read u i = read v i then 0 else 1) := by
  by_cases eq : read u i = read v i <;> simp [distance, dissent, eq]

theorem merge_exact {bs : List B} {i j : B} (fresh : i ∉ bs)
    (read : W → B → Y) (u v : W) :
    distance (i :: j :: bs) read u v = distance (i :: bs) (bundle read i j) u v +
      (if read u i ≠ read v i ∧ read u j ≠ read v j then 1 else 0) := by
  have rest : distance bs (bundle read i j) u v = distance bs read u v := by
    unfold distance dissent
    apply congrArg List.length
    apply List.filter_congr
    intro x hx
    have ne : x ≠ i := fun e => fresh (e ▸ hx)
    simp [bundle, ne]
  rw [distance_step, distance_step, distance_step, rest]
  by_cases a : read u i = read v i <;> by_cases b : read u j = read v j <;>
    simp [bundle, a, b]

/-- Every solution tolerant of a given fault budget before a split remains
solvable afterwards. Both rosters must count each controller only once. -/
theorem split_preserves [Nonempty Z] {bs : List B} {i j : B}
    (nd : (i :: j :: bs).Nodup) {read : W → B → Y} {goal : W → Z} {r f : Nat}
    (old : Recover (i :: bs) (bundle read i j) goal r f) :
    Recover (i :: j :: bs) read goal r f := by
  have fresh : i ∉ bs := fun h => (List.nodup_cons.mp nd).1 (List.mem_cons_of_mem _ h)
  have short : (i :: bs).Nodup :=
    List.nodup_cons.mpr ⟨fresh, (List.nodup_cons.mp (List.nodup_cons.mp nd).2).2⟩
  have sep := (recovery_iff short _ _ _ _).mp old
  apply (recovery_iff nd _ _ _ _).mpr
  intro u v diff
  rw [merge_exact fresh]
  exact Nat.lt_of_lt_of_le (sep u v diff) (Nat.le_add_right _ _)

/-- The sponsor receives a premium for a guarantee
over the whole task set and the stated fault budget. -/
noncomputable def returnToSponsor (ok : Prop) (award cost : Nat) : Int := by
  classical
  exact (if ok then (award : Int) else 0) - cost

omit [DecidableEq B] [DecidableEq Y] in
theorem investment_iff (old revised : Prop) (award cost : Nat) :
    returnToSponsor old award 0 < returnToSponsor revised award cost ↔
      ¬old ∧ revised ∧ cost < award := by
  classical
  by_cases a : old <;> by_cases b : revised <;>
    simp [returnToSponsor, a, b] <;> omega

end Evidence

namespace Pair
open Evidence CollectiveCapacity

/-- Two local readings from Part II. The target now is the full pair.
The third observer checks the discrepancy independently at the devices.
Recomputing xor from the two submitted messages would not implement this. -/
def view (p : Reports) : Nat → Bool
  | 0 => p.1
  | 1 => p.2
  | 2 => parity p
  | 3 => p.1
  | _ => p.2

theorem two_only (r f : Nat) :
    Recover [0,1] view id r f ↔ r + 2*f < 1 := by
  rw [recovery_iff (by decide : [0,1].Nodup)]
  constructor
  · intro h
    exact h (false,false) (false,true) (by decide)
  · intro h
    have sep : Enough [0,1] view id 0 := by
      rintro ⟨a,b⟩ ⟨c,d⟩
      cases a <;> cases b <;> cases c <;> cases d <;> decide
    rwa [show r + 2*f = 0 by omega]

theorem three (r f : Nat) :
    Recover [0,1,2] view id r f ↔ r + 2*f < 2 := by
  rw [recovery_iff (by decide : [0,1,2].Nodup)]
  constructor
  · intro h
    exact h (false,false) (false,true) (by decide)
  · intro h
    have sep : Enough [0,1,2] view id 1 := by
      rintro ⟨a,b⟩ ⟨c,d⟩
      cases a <;> cases b <;> cases c <;> cases d <;> decide
    exact fun u v diff => Nat.lt_of_le_of_lt (by omega) (sep u v diff)

theorem one_more_copy_fails : ¬Recover [0,1,2,3] view id 0 1 := by
  rw [recovery_iff (by decide : [0,1,2,3].Nodup)]
  intro h
  have bad := h (false,false) (false,true) (by decide)
  exact (by decide : ¬(0+2*1 < distance [0,1,2,3] view (false,false) (false,true))) bad

theorem five (r f : Nat) :
    Recover [0,1,2,3,4] view id r f ↔ r + 2*f < 3 := by
  rw [recovery_iff (by decide : [0,1,2,3,4].Nodup)]
  constructor
  · intro h
    exact h (false,false) (false,true) (by decide)
  · intro h
    have sep : Enough [0,1,2,3,4] view id 2 := by
      rintro ⟨a,b⟩ ⟨c,d⟩
      cases a <;> cases b <;> cases c <;> cases d <;> decide
    exact fun u v diff => Nat.lt_of_le_of_lt (by omega) (sep u v diff)

theorem three_under_two :
    Recover [0,1] (bundle view 0 2) id 0 0 ∧
    ¬Recover [0,1] (bundle view 0 2) id 1 0 := by
  rw [recovery_iff (by decide : [0,1].Nodup), recovery_iff (by decide : [0,1].Nodup)]
  constructor
  · rintro ⟨a,b⟩ ⟨c,d⟩
    cases a <;> cases b <;> cases c <;> cases d <;> decide
  · intro h
    have bad := h (false,false) (true,false) (by decide)
    exact (by decide : ¬(1+2*0 < distance [0,1] (bundle view 0 2)
      (false,false) (true,false))) bad

theorem fund_independence (award cost : Nat) :
    returnToSponsor (Recover [0,1] (bundle view 0 2) id 1 0) award 0 <
      returnToSponsor (Recover [0,1,2] view id 1 0) award cost ↔ cost < award := by
  rw [investment_iff]
  simp [three_under_two.2, three]

end Pair


/-! ## 3. Allocation of a fixed stock of observations

In this specialization every independent specialist has a nonempty bundle
of different facts. All facts have unit value. The task is now partial
recovery. Every new round brings fresh facts. Everyone can read all reports
directly. A member always knows its own bundle. After one withdrawal, score
the facts still available to the remaining listeners.

A list is a partition by ownership. Two members holding equal amounts still
control different facts. peak is the greatest amount any one can withdraw.
-/
namespace Specialists

def Plan (m : Nat) (s : List Nat) : Prop :=
  s.sum = m ∧ ∀ x ∈ s, 0 < x

def peak : List Nat → Nat
  | [] => 0
  | x :: xs => max x (peak xs)

def retained (s : List Nat) := s.sum - peak s

theorem peak_le (s : List Nat) (q : Nat) :
    peak s ≤ q ↔ ∀ x ∈ s, x ≤ q := by
  induction s with
  | nil => simp [peak]
  | cons a t ih =>
    rw [peak, Nat.max_le, ih]
    simp

theorem peak_mem {s : List Nat} (ne : s ≠ []) : peak s ∈ s := by
  induction s with
  | nil => contradiction
  | cons a t ih =>
    by_cases h : peak t ≤ a
    · simp [peak, Nat.max_eq_left h]
    · have nt : t ≠ [] := by
        intro e
        simp [e, peak] at h
      rw [peak, Nat.max_eq_right (by omega)]
      exact List.mem_cons_of_mem _ (ih nt)

theorem peak_bound (s : List Nat) : peak s ≤ s.sum := by
  induction s with
  | nil => simp [peak]
  | cons x t ih => rw [peak, List.sum_cons]; omega

/-- Two readings of the same quantity. After any one loss, at least t
facts remain. Also every member can learn at least t facts from others. -/
theorem retained_iff {s : List Nat} (ne : s ≠ []) (t : Nat) :
    t ≤ retained s ↔ ∀ x ∈ s, t ≤ s.sum - x := by
  constructor
  · intro h x mem
    have le := (peak_le s (peak s)).mp (Nat.le_refl _) x mem
    unfold retained at h
    omega
  · exact fun h => h _ (peak_mem ne)

/-- For each specialist, the participation payoff of Part II can take the
benefit of access to all other specialists as its gain. -/
def WillJoin (s : List Nat) (p : Nat) :=
  ∀ x ∈ s, CollectiveCapacity.Participation.value (s.sum - x) p false true <
    CollectiveCapacity.Participation.value (s.sum - x) p true true

theorem participation_iff {s : List Nat} (ne : s ≠ []) (p : Nat) :
    WillJoin s p ↔ p < retained s := by
  rw [Nat.lt_iff_add_one_le, retained_iff ne]
  unfold WillJoin
  apply forall_congr'
  intro x
  apply forall_congr'
  intro _
  simp [CollectiveCapacity.Participation.value] <;> omega

theorem sum_cap {s : List Nat} {q : Nat} (bound : ∀ x ∈ s, x ≤ q) :
    s.sum ≤ s.length * q := by
  induction s with
  | nil => simp
  | cons x t ih =>
    have a := bound x (by simp)
    have b := ih (fun y hy => bound y (List.mem_cons_of_mem _ hy))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem capacity_bound (s : List Nat) : s.sum ≤ s.length * peak s :=
  sum_cap ((peak_le s _).mp (Nat.le_refl _))

theorem count_bound {m : Nat} {s : List Nat} (h : Plan m s) : s.length ≤ m := by
  obtain ⟨eq, pos⟩ := h
  rw [← eq]
  clear eq
  induction s with
  | nil => simp
  | cons a t ih =>
    have ha := pos a (by simp)
    have ht := ih (fun x hx => pos x (List.mem_cons_of_mem _ hx))
    rw [List.sum_cons, List.length_cons]
    omega

theorem count_positive {m : Nat} {s : List Nat} (h : Plan m s) (hm : 0 < m) :
    0 < s.length := by
  cases s with
  | nil => have := h.1; simp at this; omega
  | cons => simp

/-- ceil(m/n) for n positive. -/
def ceiling (m n : Nat) := m / n + if m % n = 0 then 0 else 1

theorem ceiling_iff (m n q : Nat) (hn : 0 < n) :
    ceiling m n ≤ q ↔ m ≤ n*q := by
  have div := Nat.div_add_mod m n
  have rem := Nat.mod_lt m hn
  unfold ceiling
  constructor
  · intro le
    split at le
    · rw [Nat.add_zero] at le
      have := Nat.mul_le_mul_left n le
      omega
    · have a := Nat.mul_le_mul_left n le
      rw [Nat.mul_succ] at a
      omega
  · intro le
    by_cases hz : m % n = 0
    · rw [if_pos hz, Nat.add_zero]
      exact Nat.le_of_mul_le_mul_left (by omega) hn
    · rw [if_neg hz]
      apply (Nat.mul_lt_mul_left hn).mp
      omega

theorem least_peak {s : List Nat} (hn : 0 < s.length) :
    ceiling s.sum s.length ≤ peak s :=
  (ceiling_iff _ _ _ hn).mpr (capacity_bound _)

def spread (m n : Nat) : List Nat :=
  List.replicate (m % n) (m / n + 1) ++ List.replicate (n - m % n) (m / n)

theorem repeated_total (n a : Nat) : (List.replicate n a).sum = n*a := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.replicate_succ, List.sum_cons, ih, Nat.succ_mul, Nat.add_comm]

theorem spread_length (m n : Nat) (hn : 0 < n) : (spread m n).length = n := by
  have := Nat.mod_lt m hn
  simp only [spread, List.length_append, List.length_replicate]
  omega

theorem spread_total (m n : Nat) (hn : 0 < n) : (spread m n).sum = m := by
  have rem := Nat.mod_lt m hn
  rw [spread, List.sum_append, repeated_total, repeated_total, Nat.mul_succ,
    ← Nat.add_right_comm, ← Nat.add_mul, Nat.add_sub_of_le (Nat.le_of_lt rem)]
  exact Nat.div_add_mod m n

theorem spread_valid (m n : Nat) (hn : 0 < n) (hi : n ≤ m) : Plan m (spread m n) := by
  refine ⟨spread_total m n hn, ?_⟩
  have base : 1 ≤ m/n := (Nat.le_div_iff_mul_le hn).mpr (by simpa)
  intro x hx
  simp only [spread, List.mem_append, List.mem_replicate] at hx
  omega

theorem spread_peak (m n : Nat) (hn : 0 < n) :
    peak (spread m n) = ceiling m n := by
  have lo := least_peak (s := spread m n) (by rwa [spread_length m n hn])
  rw [spread_total _ _ hn, spread_length _ _ hn] at lo
  apply Nat.le_antisymm _ lo
  apply (peak_le _ _).mpr
  intro x hx
  simp only [spread, List.mem_append, List.mem_replicate] at hx
  unfold ceiling
  split <;> omega

/-- Existence with exactly n active specialists. The price and the
individual participation threshold are separate quantities. -/
theorem attainable (m n t : Nat) (hn : 0 < n) (hi : n ≤ m) :
    (∃ s, Plan m s ∧ s.length = n ∧ t ≤ retained s) ↔ t + ceiling m n ≤ m := by
  constructor
  · rintro ⟨s, plan, size, ok⟩
    have low := least_peak (s := s) (by omega)
    have bound := peak_bound s
    rw [plan.1, size] at low
    unfold retained at ok
    rw [plan.1] at ok bound
    omega
  · intro h
    refine ⟨spread m n, spread_valid m n hn hi, spread_length m n hn, ?_⟩
    rw [retained, spread_peak _ _ hn, spread_total _ _ hn]
    omega


/-! ## 4. Paying for autonomy

The design objective maximizes retained evidence less overhead. For fixed
m this minimizes peak plus overhead, avoiding truncated negative scores.
A plan is chosen among nonempty units. There is no outside option of
abandoning all observation. The common per-unit price c is separate from
any extra, fixed schedule of communication or integration costs.
-/
def loss (extra : List Nat → Nat) (c : Nat) (s : List Nat) :=
  peak s + extra s + c*s.length

def Best (extra : List Nat → Nat) (m c : Nat) (s : List Nat) : Prop :=
  Plan m s ∧ ∀ t, Plan m t → loss extra c s ≤ loss extra c t

def noExtra (_ : List Nat) := 0

def frontier (m c n : Nat) := ceiling m n + c*n

theorem frontier_lower {m : Nat} {s : List Nat} (h : Plan m s) (hm : 0 < m)
    (c : Nat) : frontier m c s.length ≤ loss noExtra c s := by
  have min := least_peak (count_positive h hm)
  rw [h.1] at min
  simp only [frontier, loss, noExtra, Nat.add_zero]
  omega

theorem frontier_reached (m c n : Nat) (hn : 0 < n) :
    loss noExtra c (spread m n) = frontier m c n := by
  simp [loss, noExtra, spread_peak _ _ hn, spread_length _ _ hn, frontier]

theorem best_iff {m c n : Nat} (hn : 0 < n) (hi : n ≤ m) :
    Best noExtra m c (spread m n) ↔
      ∀ k, 0 < k → k ≤ m → frontier m c n ≤ frontier m c k := by
  constructor
  · intro h k hk he
    have le := h.2 _ (spread_valid m k hk he)
    rwa [frontier_reached _ _ _ hn, frontier_reached _ _ _ hk] at le
  · intro h
    refine ⟨spread_valid _ _ hn hi, ?_⟩
    intro t ht
    have hm : 0 < m := by omega
    rw [frontier_reached _ _ _ hn]
    exact Nat.le_trans (h t.length (count_positive ht hm) (count_bound ht))
      (frontier_lower ht hm c)

/-- This comparison allows *any* shared schedule of additional costs.
Both designs must be optimal at their respective prices. Ties are allowed. -/
theorem cheaper_means_at_least_as_many {m low high : Nat} {extra : List Nat → Nat}
    {s t : List Nat} (drop : low < high)
    (new : Best extra m low s) (old : Best extra m high t) :
    t.length ≤ s.length := by
  have a := new.2 t old.1
  have b := old.2 s new.1
  unfold loss at a b
  apply Nat.le_of_mul_le_mul_left (c := high - low) _ (by omega)
  rw [Nat.sub_mul, Nat.sub_mul]
  have x := Nat.mul_le_mul_right t.length (Nat.le_of_lt drop)
  have y := Nat.mul_le_mul_right s.length (Nat.le_of_lt drop)
  omega

/-- At fixed m, a lower price cannot increase the optimal worst loss
of access when the only cost is per member. -/
theorem peak_at_lower_price {m low high : Nat} {s t : List Nat} (drop : low < high)
    (new : Best noExtra m low s) (old : Best noExtra m high t) : peak s ≤ peak t := by
  have sizes := cheaper_means_at_least_as_many drop new old
  have h := Nat.mul_le_mul_left low sizes
  have a := new.2 t old.1
  simp only [loss, noExtra] at a
  omega

theorem strict_squares (n k : Nat) (ne : n ≠ k) : n*k + n*k < n*n + k*k := by
  have lemma_aux (x y : Nat) (h : x < y) : x*y + x*y < x*x + y*y := by
    obtain ⟨d, eq⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt h)
    have hd : 0 < d := by omega
    have sq := Nat.mul_pos hd hd
    rw [eq]
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm d x]
    omega
  by_cases lt : n < k
  · exact lemma_aux n k lt
  · rw [Nat.mul_comm n k, Nat.add_comm (n*n)]
    exact lemma_aux k n (by omega)

/-- Exact square-root rule on the integer grid m = c*n*n. The inequality is
strict against every other count, including uneven partitions. -/
theorem square_strict {c n k : Nat} (hc : 0 < c) (hk : 0 < k) (ne : n ≠ k) :
    c*n + c*n < frontier (c*n*n) c k := by
  have a := Nat.mul_lt_mul_of_pos_left (strict_squares n k ne) hc
  have b := (ceiling_iff (c*n*n) k (ceiling (c*n*n) k) hk).mp (Nat.le_refl _)
  apply Nat.lt_of_mul_lt_mul_left (a := k)
  unfold frontier
  rw [Nat.mul_add, Nat.mul_add]
  rw [Nat.mul_add, Nat.mul_add] at a
  have comm (x y : Nat) : c*(x*y) = y*(c*x) := by
    rw [← Nat.mul_assoc, Nat.mul_comm (c*x) y]
  rw [comm n k, comm k k, ← Nat.mul_assoc c n n] at a
  omega

theorem square_frontier {c n : Nat} (hn : 0 < n) :
    frontier (c*n*n) c n = c*n + c*n := by
  have eq : ceiling (c*n*n) n = c*n := by
    have a := ceiling_iff (c*n*n) n (c*n) hn
    have b := (ceiling_iff (c*n*n) n (ceiling (c*n*n) n) hn).mp (Nat.le_refl _)
    have b' := Nat.le_trans (Nat.le_of_eq (Nat.mul_comm n (c*n))) b
    exact Nat.le_antisymm (a.mpr (Nat.le_of_eq (Nat.mul_comm _ _)))
      (Nat.le_of_mul_le_mul_left b' hn)
  rw [frontier, eq]

theorem square_optimum {c n : Nat} (hc : 0 < c) (hn : 0 < n) :
    Best noExtra (c*n*n) c (spread (c*n*n) n) ∧
    ∀ s, Best noExtra (c*n*n) c s → s.length = n := by
  have h : n ≤ c*n*n := Nat.le_mul_of_pos_left _ (Nat.mul_pos hc hn)
  have best : Best noExtra (c*n*n) c (spread (c*n*n) n) := by
    apply (best_iff hn h).mpr
    intro k hk _
    by_cases e : n = k
    · rw [e]; exact Nat.le_refl _
    · rw [square_frontier hn]
      exact Nat.le_of_lt (square_strict hc hk e)
  refine ⟨best, ?_⟩
  intro s hs
  have hi := hs.2 _ best.1
  rw [frontier_reached _ _ _ hn, square_frontier hn] at hi
  have hm : 0 < c*n*n := by omega
  have lo := frontier_lower hs.1 hm c
  apply Classical.byContradiction
  intro ne
  exact Nat.not_lt_of_ge (Nat.le_trans lo hi)
    (square_strict hc (count_positive hs.1 hm) (Ne.symm ne))

/-- The extra price can stall decentralization. With two facts, both prices
0 and 1 still favor one unit if coordinating two costs two. -/
def coordination (s : List Nat) := if s.length ≤ 1 then 0 else 2

theorem plateau (c : Nat) : Best coordination 2 c [2] := by
  refine ⟨by simp [Plan], ?_⟩
  intro t p
  have lo := count_positive p (by decide)
  have cap := capacity_bound t
  rw [p.1] at cap
  simp only [loss, coordination, List.length_cons, List.length_nil, peak]
  by_cases e : t.length = 1
  · rw [e, Nat.one_mul] at cap
    rw [e, Nat.mul_one]
    simp <;> omega
  · have mul := Nat.le_mul_of_pos_right c lo
    rw [if_neg (by omega : ¬t.length ≤ 1)]
    simp <;> omega

theorem uneven_split :
    retained [72,72] = 72 ∧ retained [72,36,36] = 72 ∧
    retained [48,48,48] = 96 ∧ retained [36,36,36,36] = 108 := by decide

end Specialists


/-! ## 5. Incentives after a disclosure

Consider a participant who can either cooperate or misuse a disclosure
for an immediate private bonus. A verified misuse causes a one-round
restriction on the offender's incoming observations. Other members keep
learning from each other. The lost observations must be fresh, valuable
and unavailable by another route. The restriction is automatic and cannot
be waived unilaterally. Only the offender's incentives are analyzed.

Payoffs are measured relative to continued cooperation. Sharing takes one
round. Misuse and its settlement occupy two rounds. Opportunities then reset.
A finite trace is followed by cooperation forever, including settlement of
its last misuse. The discount per round is p/q with 0 < p < q. The score is
the exact difference multiplied by q to the number of calendar rounds.
No assumption of constant choices, a last free defection or a grim trigger.
-/
namespace Incentives
open Specialists

structure Incident where
  bonus : Nat
  forgone : Nat
  deriving DecidableEq, Repr

abbrev Trace := List (Option Incident)

def factor (q : Nat) : Trace → Nat
  | [] => 1
  | none :: xs => q * factor q xs
  | some _ :: xs => q*q * factor q xs

def score (p q : Nat) : Trace → Int
  | [] => 0
  | none :: xs => (p : Int) * score p q xs
  | some a :: xs =>
    ((↑(q*a.bonus) : Int) - ↑(p*a.forgone)) * ↑(q * factor q xs) +
      ↑(p*p) * score p q xs

def Admissible (menu : Incident → Prop) (xs : Trace) : Prop :=
  ∀ a, some a ∈ xs → menu a

def Stable (p q : Nat) (menu : Incident → Prop) : Prop :=
  ∀ xs, Admissible menu xs → score p q xs ≤ 0

theorem single (p q : Nat) (hq : 0 < q) (a : Incident) :
    score p q [some a] ≤ 0 ↔ q*a.bonus ≤ p*a.forgone := by
  simp only [score, factor, Nat.mul_one, Int.mul_zero, Int.add_zero]
  constructor
  · intro h
    apply Classical.byContradiction
    intro bad
    have pos : 0 < ((↑(q*a.bonus) : Int) - ↑(p*a.forgone)) := by omega
    have posprod := Int.mul_pos pos (show 0 < (q : Int) by omega)
    omega
  · intro h
    exact Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)

/-- Exact test against all finite deviations, in any order. -/
theorem stable_iff (p q : Nat) (hq : 0 < q) (menu : Incident → Prop) :
    Stable p q menu ↔ ∀ a, menu a → q*a.bonus ≤ p*a.forgone := by
  constructor
  · intro h a allowed
    apply (single p q hq a).mp
    apply h
    intro b mem
    simp at mem
    rwa [mem]
  · intro test xs
    induction xs with
    | nil => simp [score]
    | cons x xs ih =>
      intro ok
      have tail := ih (fun a h => ok a (List.mem_cons_of_mem _ h))
      cases x with
      | none =>
        rw [score]
        exact Int.mul_nonpos_of_nonneg_of_nonpos (by omega) tail
      | some a =>
        have le := test a (ok a (by simp))
        rw [score]
        exact Int.add_nonpos
          (Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega))
          (Int.mul_nonpos_of_nonneg_of_nonpos (by omega) tail)

/-- Pooled response. Each member can be the offender. Its own observations
are never taken away. All others withhold from it for the next round. -/
def shared (s : List Nat) (g : Nat) (a : Incident) : Prop :=
  a.bonus = g ∧ ∃ x ∈ s, a.forgone = s.sum - x

/-- Bilateral response. With at least two members, each can be a victim.
Only the victim's next contribution is withheld from the offender. -/
def bilateral (s : List Nat) (g : Nat) (a : Incident) : Prop :=
  a.bonus = g ∧ a.forgone ∈ s

theorem shared_iff {s : List Nat} (ne : s ≠ []) (p q g : Nat) (hq : 0 < q) :
    Stable p q (shared s g) ↔ q*g ≤ p*retained s := by
  rw [stable_iff p q hq]
  constructor
  · intro h
    exact h ⟨g, retained s⟩ ⟨rfl, peak s, peak_mem ne, rfl⟩
  · rintro h a ⟨eq, x, mem, same⟩
    rw [eq, same]
    exact Nat.le_trans h (Nat.mul_le_mul_left _ ((retained_iff ne _).mp
      (Nat.le_refl _) x mem))

theorem bilateral_iff (s : List Nat) (p q g : Nat) (hq : 0 < q) :
    Stable p q (bilateral s g) ↔ ∀ x ∈ s, q*g ≤ p*x := by
  rw [stable_iff p q hq]
  constructor
  · intro h x mem
    exact h ⟨g,x⟩ ⟨rfl,mem⟩
  · rintro h a ⟨eq, mem⟩
    rw [eq]
    exact h _ mem

theorem bilateral_bound {s : List Nat} {p q g : Nat} (hq : 0 < q)
    (ok : Stable p q (bilateral s g)) : s.length * (q*g) ≤ p*s.sum := by
  have bound := (bilateral_iff s _ _ _ hq).mp ok
  clear ok
  induction s with
  | nil => simp
  | cons x t ih =>
    have a := bound x (by simp)
    have b := ih (fun y mem => bound y (List.mem_cons_of_mem _ mem))
    rw [List.sum_cons, Nat.mul_add, List.length_cons, Nat.succ_mul]
    omega

/-- Any number of supporters may withhold independently. This is a rule
about the lost flow, not an assumption that they form a single controller. -/
def support (size backers g : Nat) (a : Incident) :=
  a.bonus = g ∧ a.forgone = backers * size

theorem support_iff (size backers g p q : Nat) (hq : 0 < q) :
    Stable p q (support size backers g) ↔ q*g ≤ p*(backers*size) := by
  rw [stable_iff _ _ hq]
  constructor
  · intro h
    exact h ⟨g, backers*size⟩ ⟨rfl, rfl⟩
  · rintro h a ⟨hg, hw⟩
    rwa [hg, hw]

/-- A design can also reduce the maximum immediate reward from exploitation.
Here at most half the value of the victim's next report is exposed. -/
theorem limited_exposure (s : List Nat) {p q : Nat} (hq : 0 < q) (patient : q ≤ 2*p) :
    Stable p q (fun a => a.forgone ∈ s ∧ 2*a.bonus ≤ a.forgone) := by
  apply (stable_iff _ _ hq _).mpr
  rintro a ⟨_, bound⟩
  have le := Nat.mul_le_mul_right a.bonus patient
  rw [Nat.mul_comm 2 p, Nat.mul_assoc] at le
  exact Nat.le_trans le (Nat.mul_le_mul_left _ bound)

/-- Same 144 facts, same temptation, same time preference. -/
theorem fourth_member :
    Stable 9 10 (bilateral [48,48,48] 36) ∧
    ¬Stable 9 10 (bilateral [36,36,36,36] 36) ∧
    Stable 9 10 (shared [36,36,36,36] 36) ∧
    ¬Stable 9 10 (support 36 1 36) ∧ Stable 9 10 (support 36 2 36) := by
  simp only [bilateral_iff _ _ _ _ (by decide : 0 < 10),
    shared_iff (by decide : [36,36,36,36] ≠ []) _ _ _ (by decide : 0 < 10),
    support_iff _ _ _ _ _ (by decide : 0 < 10)]
  simp [retained, peak]

/-- At c = 9, four is the unconstrained optimum. Under the bilateral
condition, no division into four or more units is stable. Three equal
specialists attain the best possible loss among all stable designs. -/
theorem constrained_optimum :
    Best noExtra 144 9 [36,36,36,36] ∧
    Stable 9 10 (bilateral [48,48,48] 36) ∧
    ∀ s, Plan 144 s → Stable 9 10 (bilateral s 36) →
      s.length ≤ 3 ∧ loss noExtra 9 [48,48,48] ≤ loss noExtra 9 s := by
  refine ⟨(square_optimum (by decide : 0 < 9) (by decide : 0 < 4)).1,
    fourth_member.1, ?_⟩
  intro s plan safe
  have lim := bilateral_bound (by decide : 0 < 10) safe
  rw [plan.1] at lim
  have n := count_positive plan (by decide)
  have lo := frontier_lower plan (by decide) 9
  refine ⟨by omega, Nat.le_trans ?_ lo⟩
  have cases : s.length = 1 ∨ s.length = 2 ∨ s.length = 3 := by omega
  rcases cases with a|a|a <;> rw [a] <;> decide

end Incentives


/-! ## 6. Who can stop a message?

A listener can receive each report along any of several routes. A route
lists all controllers whose permission it requires. These may include the
source itself. A blocked controller disables every route it controls. The
listener can tell which sources remain audible. Relays can block a message
but cannot forge a source. The additional fault budget concerns sources.
The same criterion can be checked separately for every listener.
-/
namespace Routes
open Evidence

variable {W B G Y Z : Type} [DecidableEq G] [DecidableEq B] [DecidableEq Y]

abbrev Paths (B G : Type) := B → List (List G)

def arrives (paths : Paths B G) (lost : List G) (i : B) :=
  (paths i).any (fun route => route.all (fun g => decide (g ∉ lost)))

def live (bs : List B) (paths : Paths B G) (lost : List G) :=
  bs.filter (arrives paths lost)

def Resilient (bs : List B) (paths : Paths B G) (read : W → B → Y) (goal : W → Z)
    (r f : Nat) : Prop :=
  ∀ lost : List G, lost.length ≤ r → Recover (live bs paths lost) read goal 0 f

omit [DecidableEq B] in
theorem arrival_iff (paths : Paths B G) (lost : List G) (i : B) :
    arrives paths lost i = true ↔ ∃ route ∈ paths i, ∀ g ∈ route, g ∉ lost := by
  simp [arrives, List.any_eq_true, List.all_eq_true]

theorem resilient_iff [Nonempty Z] {bs : List B} (nd : bs.Nodup)
    (paths : Paths B G) (read : W → B → Y) (goal : W → Z) (r f : Nat) :
    Resilient bs paths read goal r f ↔
      ∀ lost : List G, lost.length ≤ r → ∀ u v, goal u ≠ goal v →
        2*f < distance (live bs paths lost) read u v := by
  unfold Resilient
  apply forall_congr'
  intro lost
  apply forall_congr'
  intro _
  have sub : (live bs paths lost).Nodup := nd.sublist List.filter_sublist
  rw [recovery_iff sub, Nat.zero_add]
  rfl

/-- With one possible gate closure and honest sources, every distinction
must have some surviving route. Different pairs may use different routes. -/
theorem one_closure_iff [Nonempty Z] {bs : List B} (nd : bs.Nodup)
    (paths : Paths B G) (read : W → B → Y) (goal : W → Z) :
    Resilient bs paths read goal 1 0 ↔
      ∀ lost : List G, lost.length ≤ 1 → ∀ u v, goal u ≠ goal v →
        ∃ i ∈ bs, read u i ≠ read v i ∧ ∃ path ∈ paths i, ∀ g ∈ path, g ∉ lost := by
  rw [resilient_iff nd]
  constructor
  · intro h lost cap u v diff
    have pos := h lost cap u v diff
    unfold distance at pos
    cases e : dissent (live bs paths lost) read u v with
    | nil => simp [e] at pos
    | cons i t =>
      have mem : i ∈ dissent (live bs paths lost) read u v := by rw [e]; simp
      obtain ⟨hit, sep⟩ := (mem_dissent _ _ _ _ _).mp mem
      obtain ⟨src, way⟩ := List.mem_filter.mp hit
      exact ⟨i, src, sep, (arrival_iff _ _ _).mp way⟩
  · intro h lost cap u v diff
    obtain ⟨i, src, sep, way⟩ := h lost cap u v diff
    exact List.length_pos_of_mem ((mem_dissent _ _ _ _ _).mpr
      ⟨List.mem_filter.mpr ⟨src, (arrival_iff _ _ _).mpr way⟩, sep⟩)

/-- Even perfect measurements are lost behind one shared veto. -/
theorem common_gate [Nonempty Z] {bs : List B} (nd : bs.Nodup) {paths : Paths B G}
    {read : W → B → Y} {goal : W → Z} {u v : W} (diff : goal u ≠ goal v)
    (gate : G) (veto : ∀ i ∈ bs, read u i ≠ read v i → ∀ path ∈ paths i, gate ∈ path) :
    ¬Resilient bs paths read goal 1 0 := by
  intro safe
  obtain ⟨i, src, sep, path, mem, pass⟩ :=
    (one_closure_iff nd _ _ _).mp safe [gate] (by simp) u v diff
  exact pass gate (veto i src sep path mem) (by simp)

/-- The three physical observers are unchanged. The listener pays for an
additional independent relay. Either relay can now carry all three reports.
The observer itself can still withdraw. -/
def hub (i : Nat) : List (List Nat) := [[i,3]]
def dual (i : Nat) : List (List Nat) := [[i,3], [i,4]]

theorem hub_fails : ¬Resilient [0,1,2] hub Pair.view id 1 0 := by
  apply common_gate (by decide) (u := (false,false)) (v := (false,true)) (by decide) 3
  intro i _ _ path h
  simp [hub] at h
  simp [h]

theorem dual_works : Resilient [0,1,2] dual Pair.view id 1 0 := by
  apply (one_closure_iff (by decide : [0,1,2].Nodup) _ _ _).mpr
  intro lost cap u v diff
  have sep := (recovery_iff (by decide : [0,1,2].Nodup) Pair.view id 1 0).mp
    ((Pair.three 1 0).mpr (by decide)) u v diff
  let d := dissent [0,1,2] Pair.view u v
  have unique : d.Nodup := (by decide : [0,1,2].Nodup).sublist List.filter_sublist
  have someLive : ∃ i ∈ d, i ∉ lost := by
    apply Classical.byContradiction
    intro no
    have sub : d ⊆ lost := by
      intro i mem
      exact Classical.byContradiction (fun h => no ⟨i,mem,h⟩)
    have le := unique.length_le_of_subset sub
    change 1 + 2*0 < d.length at sep
    omega
  obtain ⟨i, mem, alive⟩ := someLive
  obtain ⟨src, different⟩ := (mem_dissent _ _ _ _ _).mp mem
  refine ⟨i, src, different, ?_⟩
  by_cases a : 3 ∈ lost
  · have b : 4 ∉ lost := by
      intro bad
      have sub : [3,4] ⊆ lost := by simp [List.cons_subset, a, bad]
      have h := (by decide : [3,4].Nodup).length_le_of_subset sub
      simp at h
      omega
    exact ⟨[i,4], by simp [dual], by simp [alive,b]⟩
  · exact ⟨[i,3], by simp [dual], by simp [alive,a]⟩

theorem sponsor_bypass (award cost : Nat) :
    returnToSponsor (Resilient [0,1,2] hub Pair.view id 1 0) award 0 <
      returnToSponsor (Resilient [0,1,2] dual Pair.view id 1 0) award cost ↔ cost < award := by
  rw [investment_iff]
  simp [hub_fails, dual_works]

end Routes

/-! ## 7. Who would pay to train the third observer?

A has its own setting and must infer B's. B sometimes faces the symmetric
problem. Each stress panel scores a decision rule on all four equally weighted
worlds, with no case index or current answer given to the rule. One point per
correct answer. Normal cases, in which both settings are available, cancel.
This is a counterfactual score on a menu of cases, not a predictable sequence.

In a stress panel, a candidate who merely processes the listener's own bit
cannot improve the best score. An independent comparison at the devices can.
The contract uses gains in correct predictions as transferable units of
value. All fees are contingent on all three accepting. The additional party
bears the training and service cost. A refusal restores the baseline.
-/
namespace Training
open CollectiveCapacity

abbrev Rule := Bool → Bool → Bool

def hit (guess truth : Bool) : Nat := if guess = truth then 1 else 0

def panel (signal guess : Rule) : Nat :=
  hit (guess false (signal false false)) false +
  hit (guess false (signal false true)) true +
  hit (guess true (signal true false)) false +
  hit (guess true (signal true true)) true

def independent (own other : Bool) := parity (own,other)

theorem one_of_two (b : Bool) : hit b false + hit b true = 1 := by cases b <;> decide

theorem own_only (process : Bool → Bool) (guess : Rule) :
    panel (fun x _ => process x) guess = 2 := by
  simp only [panel]
  have a := one_of_two (guess false (process false))
  have b := one_of_two (guess true (process true))
  omega

theorem decode (own other : Bool) : xor own (independent own other) = other := by
  cases own <;> cases other <;> decide

theorem trained : panel independent xor = 4 := by decide

theorem panel_cap (signal guess : Rule) : panel signal guess ≤ 4 := by
  unfold panel hit
  have cap (x y : Bool) : (if x = y then 1 else 0 : Nat) ≤ 1 := by split <;> decide
  exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add (cap _ _) (cap _ _))
    (cap _ _)) (cap _ _)

/-- The gap concerns the missing partner's bit. One could equivalently
score the full pair since the listener always knows its own bit. -/
def gain (d : Nat) := d * panel independent xor - d * panel (fun x _ => x) xor

theorem learning_gain (d : Nat) : gain d = 2*d := by
  rw [gain, trained, show panel (fun x _ => x) xor = 2 from own_only id xor]
  omega

theorem pay_alone (d cost : Nat) :
    d * panel (fun x _ => x) xor + cost < d * panel independent xor ↔ cost < 2*d := by
  rw [trained, show panel (fun x _ => x) xor = 2 from own_only id xor]
  omega

structure Pay where
  a : Int
  b : Int
  c : Int
  deriving DecidableEq, Repr

def contract (da db cost feeA feeB : Nat) (a b c : Bool) : Pay :=
  if a && b && c then
    ⟨(gain da : Int) - feeA, (gain db : Int) - feeB, ((feeA+feeB : Nat) : Int) - cost⟩
  else ⟨0,0,0⟩

/-- Three independent yes/no choices under a fixed, enforceable offer. -/
def Strict (da db cost feeA feeB : Nat) : Prop :=
  let u := contract da db cost feeA feeB
  (u false true true).a < (u true true true).a ∧
  (u true false true).b < (u true true true).b ∧
  (u true true false).c < (u true true true).c

theorem accept_iff (da db cost feeA feeB : Nat) :
    Strict da db cost feeA feeB ↔ feeA < 2*da ∧ feeB < 2*db ∧ cost < feeA+feeB := by
  simp [Strict, contract, learning_gain] <;> omega

/-- The extra three units buy a strict gain of at least one for each of
the three participants. This is the integer version. Zero fees are allowed. -/
theorem cofinance_iff (da db cost : Nat) :
    (∃ feeA feeB, Strict da db cost feeA feeB) ↔
      0 < da ∧ 0 < db ∧ cost + 3 ≤ 2*da + 2*db := by
  constructor
  · rintro ⟨x,y,h⟩
    rw [accept_iff] at h
    omega
  · intro h
    exact ⟨2*da-1, 2*db-1, (accept_iff _ _ _ _ _).mpr (by omega)⟩

theorem join_together :
    gain 3 < 9 ∧ Strict 3 3 9 5 5 ∧ contract 3 3 9 5 5 true true true = ⟨1,1,1⟩ := by
  rw [accept_iff]
  decide

/-- The agreement is not selected automatically. With both other parties
out, no one can activate it by joining alone. -/
theorem no_start (da db cost x y : Nat) :
    let u := contract da db cost x y
    u true false false = u false false false ∧
    u false true false = u false false false ∧
    u false false true = u false false false := by
  exact ⟨rfl,rfl,rfl⟩

end Training
/-! ## 8. Two additions: fear, and the double edge of a response

Section 1 lets the listener know which reports are missing.  In part I a
frightened person is silent, and silence reads as "nothing is wrong".  Section 5
assumes that a correction never sets off the response to misuse.  Here both
assumptions are dropped.
-/
namespace Fear
open Evidence PowerAndCorrection

variable {W B Z : Type} [DecidableEq B]

/-- What the listener hears when each witness faces a price for speaking. -/
def heard (x : B → Party) (price : B → Nat) (c : Nat) (read : W → B → Bool) (u : W)
    (i : B) : Bool := speaks (x i) ⟨price i, 0, c⟩ (read u i)

omit [DecidableEq B] in
/-- Frightened witnesses fit within the budget for false reports. -/
theorem frightened_fit {roster scared : List B} {x : B → Party} {price : B → Nat}
    {c f : Nat} (ready : ∀ i ∈ roster, CanTell (x i) ⟨0, 0, c⟩)
    (few : scared.length ≤ f)
    (calm : ∀ i ∈ roster, i ∉ scared → price i < (x i).care + (x i).gain)
    (read : W → B → Bool) (u : W) :
    Fits roster read f [] (heard x price c read u) u :=
  ⟨scared, few, fun i hi _ notScared =>
    CollectiveCapacity.faithful_below (x i) (ready i hi) (calm i hi notScared) _⟩

/-- **Enough independent voices survive fear.**  If more than 2f witnesses differ
between any two worlds with different answers, one way of listening gives the
right answer whoever is frightened, as long as they are at most f.  The listener
need not know who they are or how large the threats are. -/
theorem enough_voices_survive_fear [Nonempty Z] {roster : List B}
    (unique : roster.Nodup) (read : W → B → Bool) (goal : W → Z) (f : Nat)
    (enough : Enough roster read goal (2*f)) :
    ∃ decode : (B → Bool) → Z, ∀ (x : B → Party) (price : B → Nat) (c : Nat)
      (scared : List B) (u : W), (∀ i ∈ roster, CanTell (x i) ⟨0, 0, c⟩) →
      scared.length ≤ f →
      (∀ i ∈ roster, i ∉ scared → price i < (x i).care + (x i).gain) →
      decode (heard x price c read u) = goal u := by
  obtain ⟨decode, ok⟩ := (recovery_iff unique read goal 0 f).mpr (by simpa using enough)
  exact ⟨decode [], fun x price c scared u ready few calm =>
    ok [] (by simp) _ u (frightened_fit ready few calm read u)⟩

/-- Witnesses who would raise an alarm in world u and not in world v. -/
def onlyIn (roster : List B) (read : W → B → Bool) (u v : W) : List B :=
  roster.filter fun i => read u i && !read v i

/-- A speaker who is truthful once it is safe either reports truthfully or, under
a price that is too high, says nothing.  Fear never creates an alarm. -/
theorem truthful_or_silent {x : Party} {c : Nat} (ready : CanTell x ⟨0, 0, c⟩)
    (price : Nat) (b : Bool) :
    speaks x ⟨price, 0, c⟩ b = b ∨ speaks x ⟨price, 0, c⟩ b = false := by
  by_cases low : price < x.care + x.gain
  · exact .inl (CollectiveCapacity.faithful_below x ready low b)
  · exact .inr (fear_hides x (Nat.le_of_not_lt low) b)

omit [DecidableEq B] in
/-- Whoever would raise the alarm in u only, and is not heard, is frightened. -/
theorem hidden_are_scared {roster scared : List B} (unique : roster.Nodup)
    {read : W → B → Bool} {msg : B → Bool} {u v : W} {f : Nat}
    (few : scared.length ≤ f)
    (fromU : ∀ i ∈ roster, i ∉ scared → msg i = read u i)
    (fromV : ∀ i ∈ roster, msg i = read v i ∨ msg i = false) :
    (onlyIn roster read u v).length ≤ f := by
  refine Nat.le_trans ((unique.sublist List.filter_sublist).length_le_of_subset ?_) few
  intro i hi
  obtain ⟨mem, sees⟩ := List.mem_filter.mp hi
  simp only [Bool.and_eq_true, Bool.not_eq_true'] at sees
  apply Classical.byContradiction
  intro calm
  have loud := (fromU i mem calm).trans sees.1
  rcases fromV i mem with h | h
  · rw [h, sees.2] at loud
    contradiction
  · rw [h] at loud
    contradiction

/-- **Exactly what fear costs.**  One way of listening works whoever is
frightened, as long as they are at most f, exactly when for any two worlds with
different answers more than f witnesses would raise the alarm in one of them and
not in the other.  This lies between the price of a missing report (more than f
differ) and that of a false one (more than 2f differ). -/
theorem survives_fear_iff [Nonempty Z] {roster : List B} (unique : roster.Nodup)
    (read : W → B → Bool) (goal : W → Z) (f : Nat) :
    (∃ decode : (B → Bool) → Z, ∀ (x : B → Party) (price : B → Nat) (c : Nat)
      (scared : List B) (u : W), (∀ i ∈ roster, CanTell (x i) ⟨0, 0, c⟩) →
      scared.length ≤ f →
      (∀ i ∈ roster, i ∉ scared → price i < (x i).care + (x i).gain) →
      decode (heard x price c read u) = goal u) ↔
    ∀ u v, goal u ≠ goal v →
      f < (onlyIn roster read u v).length ∨ f < (onlyIn roster read v u).length := by
  constructor
  · rintro ⟨decode, ok⟩ u v diff
    apply Classical.byContradiction
    intro small
    have bounds : (onlyIn roster read u v).length ≤ f ∧
        (onlyIn roster read v u).length ≤ f := by omega
    -- Frighten exactly those whose alarm would tell the two worlds apart.
    let price (a b : W) (i : B) : Nat :=
      if i ∈ roster ∧ (read a i && !read b i) = false then 0 else 1
    have run (a b : W) (h : (onlyIn roster read a b).length ≤ f) :
        decode (heard (fun _ => ⟨1, 0, 0⟩) (price a b) 0 read a) = goal a := by
      refine ok _ _ 0 (onlyIn roster read a b) a
        (fun _ _ => (can_tell_iff _ _).mpr (by decide)) h ?_
      intro i mem out
      have no : (read a i && !read b i) = false := by
        apply Bool.eq_false_iff.mpr
        exact fun yes => out (List.mem_filter.mpr ⟨mem, yes⟩)
      show (if i ∈ roster ∧ (read a i && !read b i) = false then 0 else 1) < 1 + 0
      rw [if_pos ⟨mem, no⟩]
      decide
    have same : heard (fun _ => ⟨1, 0, 0⟩) (price u v) 0 read u =
        heard (fun _ => ⟨1, 0, 0⟩) (price v u) 0 read v := by
      funext i
      by_cases mem : i ∈ roster <;> cases a : read u i <;> cases b : read v i <;>
        simp [heard, price, speaks, mem, a, b]
    exact diff ((run u v bounds.1).symm.trans
      ((congrArg decode same).trans (run v u bounds.2)))
  · intro sep
    classical
    let Fit (msg : B → Bool) (u : W) : Prop :=
      (∃ scared : List B, scared.length ≤ f ∧
        ∀ i ∈ roster, i ∉ scared → msg i = read u i) ∧
      ∀ i ∈ roster, msg i = read u i ∨ msg i = false
    refine ⟨fun msg => if h : ∃ w, Fit msg w then goal (Classical.choose h)
      else Classical.choice inferInstance, ?_⟩
    intro x price c scared u ready few calm
    have fits : Fit (heard x price c read u) u :=
      ⟨⟨scared, few, fun i mem out =>
        CollectiveCapacity.faithful_below (x i) (ready i mem) (calm i mem out) _⟩,
        fun i mem => truthful_or_silent (ready i mem) _ _⟩
    have h : ∃ w, Fit (heard x price c read u) w := ⟨u, fits⟩
    simp only [dif_pos h]
    apply Classical.byContradiction
    intro diff
    obtain ⟨⟨scared', few', near'⟩, quiet'⟩ := Classical.choose_spec h
    obtain ⟨⟨scared₀, few₀, near₀⟩, quiet₀⟩ := fits
    have a := hidden_are_scared unique few' near' quiet₀
    have b := hidden_are_scared unique few₀ near₀ quiet'
    have := sep _ _ diff
    omega

/-- **For a plain alarm, one more witness than there are frightened ones is
enough.**  Everyone sees whether something is wrong, and the question is only
whether it is. -/
theorem alarm_survives_iff {roster : List B} (unique : roster.Nodup) (f : Nat) :
    (∃ decode : (B → Bool) → Bool, ∀ (x : B → Party) (price : B → Nat) (c : Nat)
      (scared : List B) (wrong : Bool), (∀ i ∈ roster, CanTell (x i) ⟨0, 0, c⟩) →
      scared.length ≤ f →
      (∀ i ∈ roster, i ∉ scared → price i < (x i).care + (x i).gain) →
      decode (heard x price c (fun w _ => w) wrong) = wrong) ↔ f < roster.length := by
  have exact := survives_fear_iff unique (fun (w : Bool) (_ : B) => w) (id : Bool → Bool) f
  simp only [id] at exact
  rw [exact]
  have all : onlyIn roster (fun (w : Bool) (_ : B) => w) true false = roster :=
    List.filter_eq_self.mpr (fun _ _ => rfl)
  have none : onlyIn roster (fun (w : Bool) (_ : B) => w) false true = [] :=
    List.filter_eq_nil_iff.mpr (fun _ _ => by simp)
  constructor
  · intro h
    have := h true false (by decide)
    rw [all, none] at this
    simpa using this
  · intro many u v diff
    cases u <;> cases v
    · exact absurd rfl diff
    · exact .inr (by rw [all]; exact many)
    · exact .inl (by rw [all]; exact many)
    · exact absurd rfl diff

/-- One witness j faces a threat of one unit; the others face none. -/
def oneScared (j : Nat) (u : CollectiveCapacity.Reports) : Nat → Bool :=
  heard (fun _ => ⟨1, 0, 0⟩) (fun i => if i = j then 1 else 0) 0 Pair.view u

/-- **An unnoticed silence can cost more than a missing report.**  Here silence is
also an answer.  The three observers of section 1 can lose one report if the
listener knows which one (`Pair.three`).  They cannot lose one to fear. -/
theorem three_do_not_survive_one :
    Recover [0,1,2] Pair.view id 1 0 ∧
    ¬ ∃ decode : Bool → Bool → Bool → CollectiveCapacity.Reports, ∀ u j,
      decode (oneScared j u 0) (oneScared j u 1) (oneScared j u 2) = u := by
  refine ⟨(Pair.three 1 0).mpr (by decide), ?_⟩
  rintro ⟨decode, ok⟩
  have a := ok (false, true) 2
  have b := ok (true, true) 0
  have same : decode (oneScared 2 (false, true) 0) (oneScared 2 (false, true) 1)
      (oneScared 2 (false, true) 2) = decode (oneScared 0 (true, true) 0)
      (oneScared 0 (true, true) 1) (oneScared 0 (true, true) 2) := by
    rw [show oneScared 2 (false, true) 0 = oneScared 0 (true, true) 0 by decide,
      show oneScared 2 (false, true) 1 = oneScared 0 (true, true) 1 by decide,
      show oneScared 2 (false, true) 2 = oneScared 0 (true, true) 2 by decide]
  rw [a, b] at same
  exact absurd same (by decide)

/-- With five observers one frightened witness is no longer a problem. -/
theorem five_survive_one :
    ∃ decode : (Nat → Bool) → CollectiveCapacity.Reports, ∀ u j,
      decode (oneScared j u) = u := by
  have unique : [0,1,2,3,4].Nodup := by decide
  have enough : Enough [0,1,2,3,4] Pair.view id (2*1) :=
    (recovery_iff unique Pair.view id 0 1).mp ((Pair.five 0 1).mpr (by decide))
  obtain ⟨decode, ok⟩ := enough_voices_survive_fear unique Pair.view id 1 enough
  refine ⟨decode, fun u j => ok _ _ 0 [j] u ?_ (by simp) ?_⟩
  · intro _ _
    exact (can_tell_iff _ _).mpr (by decide)
  · intro i _ other
    simp only [List.mem_singleton] at other
    simp [other]

end Fear

namespace Incentives
open PowerAndCorrection

/-- **The double edge.**  Suppose the response to misuse can also be set off by a
correction, so that its size w is a price on speaking.  Some w both deters a gain
g and keeps the speaker faithful exactly when q*g ≤ p*(H-1), where H is what
correcting is worth to that speaker. -/
theorem response_window (x : Party) {c : Nat} (ready : CanTell x ⟨0, 0, c⟩)
    (p q g : Nat) (hq : 0 < q) :
    (∃ w, Stable p q (fun a => a = ⟨g, w⟩) ∧ CanTell x ⟨w, 0, c⟩) ↔
      q*g ≤ p*(x.care + x.gain - 1) := by
  have worth := (can_tell_iff _ _).mp ready
  simp at worth
  constructor
  · rintro ⟨w, deters, speaks⟩
    have d := (stable_iff p q hq _).mp deters _ rfl
    have t := ((can_tell_iff _ _).mp speaks).1
    simp at t d
    exact Nat.le_trans d (Nat.mul_le_mul_left p (by omega))
  · intro room
    refine ⟨x.care + x.gain - 1, (stable_iff p q hq _).mpr ?_, (can_tell_iff _ _).mpr ?_⟩
    · intro a eq
      rw [eq]
      exact room
    · simp
      omega

/-- In the worked example two responders deter misuse by withholding 72.  If the
same response can follow a correction, it silences everyone to whom correcting
is worth 72 or less. -/
theorem two_responders_can_silence :
    Stable 9 10 (support 36 2 36) ∧
    ∀ (x : Party) (c : Nat), x.care + x.gain ≤ 72 → ¬ CanTell x ⟨2*36, 0, c⟩ :=
  ⟨fourth_member.2.2.2.2, fun x _ h => fear_blinds x h⟩

end Incentives

end CumulativeAccessibility.IndependentCollaborators
