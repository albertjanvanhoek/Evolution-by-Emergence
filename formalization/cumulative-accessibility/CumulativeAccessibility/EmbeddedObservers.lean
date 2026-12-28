/-!
# What can an observer inside the world know? (D128)

Part IV of the series on power and correction, exact part.  The quantitative part
is `VerificationBridge`.  The note is
`research/power-and-correction/README.md`.

The possible worlds say what may vary.  A record is everything available for a
decision, including accessible outside memory.  A fact is settled at a world if
it has the same value in every world with that record.  No beliefs or
probabilities are needed.

**What it proves.**
* `Capacity.perfect_finite_observer`, `Capacity.free_external_bit`: being finite
  does not by itself make an observer fallible.  What matters is what can change
  while its record stays the same.
* `Capacity.some_gap`, `Capacity.local_bound`: with fewer records than relevant
  situations, some question stays open somewhere, and it matters which
  distinctions the old record kept.
* `Catalogue.compression`, `Catalogue.persistent_iff`: with N possible situations
  and fixed checks, N - 1 checks can do all that the whole pool can.  What they
  leave open, no other member of that pool can close.
* `Inspection.persistent`: in an unbounded world there are questions that every
  finite investigation leaves open, even with perfect readings.
* `Reports.mirror_iff`: yes-or-no reports leave the truth open exactly when the
  reversed pattern of mistakes is possible.
* `Network.reach_iff`, `Team.whole_team_iff`: comparisons settle a state exactly
  when they lead to a direct reading, and a chain can be worthless without any
  one of its members.

**Already in the repository.**  `Knows` has the shape of
`PowerAndCorrection.Counterfactual.Knows`, and `counterworld` is close to
`ModelOfLargerReality.inside_view_cannot_settle`.  `Capacity` is a counting
argument.

**Limits.**  To know means here that every other answer is ruled out, which is far
stricter than having good grounds to act.  The set of possible worlds is given.
Results about reports and comparisons assume exact delivery.  No literature audit
has been done, so nothing is claimed to be new.

Core Lean only, no Mathlib.
-/
set_option autoImplicit false
namespace EmbeddedObservers

variable {W R S X : Type}

def Knows (read : W → R) (fact : W → X) (w : W) : Prop :=
  ∀ v, read w = read v → fact w = fact v

def Settles (read : W → R) (fact : W → X) : Prop :=
  ∀ w, Knows read fact w

theorem determined (read : W → R) (f : R → X) :
    Settles read (fun w => f (read w)) :=
  fun _ _ h => congrArg f h

/-- Keeping a copy, a calculation, or a deterministic conversation derived
from the current record cannot distinguish any newly possible pair. -/
theorem recompute (read : W → R) (f : R → S) (fact : W → X) (w : W) :
    Knows (fun u => (read u, f (read u))) fact w ↔ Knows read fact w := by
  constructor
  · intro h v e
    exact h v (Prod.ext e (congrArg f e))
  · intro h v e
    exact h v (congrArg Prod.fst e)

theorem counterworld (read : W → R) (fact : W → X) (w : W) :
    ¬Knows read fact w ↔ ∃ v, read w = read v ∧ fact w ≠ fact v := by
  constructor
  · intro h
    obtain ⟨v,hv⟩ := Classical.not_forall.mp h
    exact ⟨v,not_imp.mp hv⟩
  · rintro ⟨v,e,d⟩ h
    exact d (h v e)

/-- A new observation can resolve a fact locally even when it does not
resolve it everywhere. The test only has to separate relevant alternatives. -/
theorem resolves_here (read : W → R) (signal : W → S) (fact : W → X) (w : W) :
    Knows (fun v => (read v, signal v)) fact w ↔
      ∀ v, read w = read v → fact w ≠ fact v → signal w ≠ signal v := by
  constructor
  · intro h v e d a
    exact d (h v (Prod.ext e a))
  · intro h v e
    exact Classical.byContradiction fun d =>
      h v (congrArg Prod.fst e) d (congrArg Prod.snd e)

namespace Capacity

/-- An embedded counterexample. There is an internal bit and an external
bit, with a physical constraint that they coincide. The observer reads
only the internal bit. Both settings of the environment are possible. -/
abbrev Locked := {p : Bool × Bool // p.1 = p.2}

def inside (w : Locked) : Bool := w.val.1
def outside (w : Locked) : Bool := w.val.2

theorem perfect_finite_observer :
    (∃ u v, outside u ≠ outside v) ∧ (∀ fact : Locked → Bool, Settles inside fact) := by
  constructor
  · exact ⟨⟨(false,false),rfl⟩, ⟨(true,true),rfl⟩, by decide +kernel⟩
  · intro fact w v same
    have e : w = v := Subtype.ext (Prod.ext same (w.property.symm.trans (same.trans v.property)))
    exact congrArg fact e

/-- Remove the physical constraint. Both bits are still finite. -/
theorem free_external_bit (w : Bool × Bool) : ¬Knows Prod.fst Prod.snd w := by
  apply (counterworld _ _ _).mpr
  exact ⟨(w.1,!w.2), rfl, by simp⟩

/-- At one possible world the same finite memory can pin down the whole
state even though that is impossible uniformly. -/
theorem sometimes_complete :
    let read : Fin 3 → Bool := fun i => decide (i.val = 0)
    Knows read id 0 ∧ ¬Knows read id 1 := by
  intro read
  constructor
  · intro v e
    have ev : v.val = 0 := of_decide_eq_true e.symm
    exact Fin.ext ev.symm
  · exact (counterworld _ _ _).mpr ⟨2,rfl,by decide +kernel⟩

variable {k m b : Nat}

theorem size_bound {f : Fin k → Fin m} (inj : Function.Injective f) : k ≤ m := by
  have nd : ((List.finRange k).map f).Nodup := by
    apply List.pairwise_map.mpr
    exact List.Pairwise.imp (fun ne eq => ne (inj eq)) (List.nodup_finRange k)
  have incl : (List.finRange k).map f ⊆ List.finRange m :=
    fun {a} _ => List.mem_finRange a
  simpa only [List.length_map, List.length_finRange] using nd.length_le_of_subset incl

/-- Each row represents a realizable answer profile for the chosen task.
The questions may be fixed after the record is stored. -/
def Distinct {Q : Type} (facts : W → Q → Bool) (row : Fin k → W) : Prop :=
  ∀ i j, i ≠ j → ∃ q, facts (row i) q ≠ facts (row j) q

theorem capacity {Q : Type} (facts : W → Q → Bool) (row : Fin k → W)
    (diff : Distinct facts row) (read : W → Fin m)
    (all : ∀ q, Settles read (fun w => facts w q)) : k ≤ m := by
  apply size_bound (f := fun i => read (row i))
  intro i j e
  exact Classical.byContradiction fun h => by
    obtain ⟨q,hq⟩ := diff i j h
    exact hq (all q (row i) (row j) e)

/-- This quantifier order matters. There is a question and a world at
which the record fails. The question and world can depend on the encoding. -/
theorem some_gap {Q : Type} (facts : W → Q → Bool) (row : Fin k → W)
    (diff : Distinct facts row) (read : W → Fin m) (small : m < k) :
    ∃ q w, ¬Knows read (fun v => facts v q) w := by
  apply Classical.byContradiction
  intro h
  apply Nat.not_le.mpr small
  apply capacity facts row diff read
  intro q w
  exact Classical.byContradiction fun bad => h ⟨q,w,bad⟩

/-- An independent report with b possible values raises the upper bound
on the total number of distinguishable profiles to m*b. -/
def pack (p : Fin m × Fin b) : Fin (m*b) :=
  ⟨p.1.val*b + p.2.val, by
    have le := Nat.mul_le_mul_right b p.1.isLt
    rw [Nat.succ_mul] at le
    have := p.2.isLt
    omega⟩

theorem pack_injective : Function.Injective (@pack m b) := by
  rintro ⟨⟨x,hx⟩,⟨y,hy⟩⟩ ⟨⟨s,hs⟩,⟨t,ht⟩⟩ eq
  have e : x*b + y = s*b + t := congrArg Fin.val eq
  have f : x = s := by
    have bp : 0 < b := by omega
    rw [Nat.mul_comm x, Nat.mul_comm s] at e
    have ed := congrArg (fun z => z / b) e
    simpa only [Nat.mul_add_div bp, Nat.div_eq_of_lt hy, Nat.div_eq_of_lt ht,
      Nat.add_zero] using ed
  subst s
  have g : y = t := Nat.add_left_cancel e
  subst t
  rfl

theorem group_bound {Q : Type} (facts : W → Q → Bool) (row : Fin k → W)
    (diff : Distinct facts row) (read : W → Fin m) (signal : W → Fin b)
    (all : ∀ q, Settles (fun w => (read w,signal w)) (fun w => facts w q)) :
    k ≤ m*b := by
  apply capacity facts row diff (fun w => pack (read w,signal w))
  exact fun q w v e => all q w v (pack_injective e)

/-- Even when m*b is large enough, the largest group of distinct profiles
behind any one old record has to fit in the new report alone. -/
theorem local_bound {Q : Type} (facts : W → Q → Bool) (row : Fin k → W)
    (diff : Distinct facts row) (read : W → R) (signal : W → Fin b)
    (same : ∀ i j, read (row i) = read (row j))
    (all : ∀ q, Settles (fun w => (read w,signal w)) (fun w => facts w q)) :
    k ≤ b := by
  apply size_bound (f := fun i => signal (row i))
  intro i j e
  exact Classical.byContradiction fun h => by
    obtain ⟨q,hq⟩ := diff i j h
    exact hq (all q (row i) (row j) (Prod.ext (same i j) e))

end Capacity

/-! ## Can verification be exhausted in a finite environment?

There is a fixed pool of available checks, possibly infinite. Each gives
a definite response in each complete world. A world must therefore include
any latent conditions that determine the answers of the checks. The group
can retain and combine all selected replies without losing the old ones.
-/
namespace Catalogue

variable {I : Type}

def answers (query : I → W → R) (chosen : List I) (w : W) : List R :=
  chosen.map (fun i => query i w)

def Covers (query : I → W → R) (worlds : List W) (chosen : List I) : Prop :=
  ∀ u, u ∈ worlds → ∀ v, v ∈ worlds → answers query chosen u = answers query chosen v →
    ∀ i, query i u = query i v

/-- Add one situation to the catalogue. It can coincide with at most
one class of old replies. One check separates it from that entire class
whenever any possible check would distinguish it from a member. -/
theorem select (query : I → W → R) (worlds : List W) :
    ∃ chosen : List I, chosen.length ≤ worlds.length - 1 ∧ Covers query worlds chosen := by
  induction worlds with
  | nil => exact ⟨[], Nat.le_refl _, by simp [Covers]⟩
  | cons u us ih =>
    obtain ⟨qs,size,old⟩ := ih
    by_cases missing : ∃ v, v ∈ us ∧ answers query qs u = answers query qs v ∧
        ∃ i, query i u ≠ query i v
    · obtain ⟨v,hv,agree,i,diff⟩ := missing
      have pos : 0 < us.length := List.length_pos_of_mem hv
      have sep : ∀ t, t ∈ us → answers query (i::qs) u ≠ answers query (i::qs) t := by
        intro t ht e
        have pair := List.cons.inj e
        have ev := old t ht v hv (pair.2.symm.trans agree) i
        exact diff (pair.1.trans ev)
      refine ⟨i::qs, by simp only [List.length_cons]; omega, ?_⟩
      intro a ha b hb eq
      rcases List.mem_cons.mp ha with rfl|a' <;> rcases List.mem_cons.mp hb with rfl|b'
      · exact fun _ => rfl
      · exact False.elim (sep _ b' eq)
      · exact False.elim (sep _ a' eq.symm)
      · exact old _ a' _ b' (List.cons.inj eq).2
    · have covered : ∀ v, v ∈ us → answers query qs u = answers query qs v →
          ∀ i, query i u = query i v :=
        fun v hv e i => Classical.byContradiction fun d => missing ⟨v,hv,e,i,d⟩
      refine ⟨qs, by simp only [List.length_cons]; omega, ?_⟩
      intro a ha b hb eq
      rcases List.mem_cons.mp ha with rfl|a' <;> rcases List.mem_cons.mp hb with rfl|b'
      · exact fun _ => rfl
      · exact covered _ b' eq
      · exact fun i => (covered _ a' eq.symm i).symm
      · exact old _ a' _ b' eq

theorem any_selection (query : I → W → R) (us : List I) (w v : W)
    (same : ∀ i, query i w = query i v) :
    answers query us w = answers query us v :=
  congrArg (fun f => us.map f) (funext same)

/-- One short selection works simultaneously for every actual situation,
every target, and even an arbitrary pre-existing record. -/
theorem compression (query : I → W → R) (worlds : List W) (full : ∀ w, w ∈ worlds) :
    ∃ qs : List I, qs.length ≤ worlds.length - 1 ∧
      ∀ w v, answers query qs w = answers query qs v ↔ ∀ i, query i w = query i v := by
  obtain ⟨qs,h,ok⟩ := select query worlds
  exact ⟨qs,h,fun w v => ⟨ok w (full w) v (full v), any_selection _ _ _ _⟩⟩

/-- The extra record here may be the group's entire state right now.
In a finite catalogue, failure of all finite panels is equivalent to
ONE fixed alternative that evades EVERY check in the available pool. -/
theorem persistent_iff (query : I → W → R) (worlds : List W) (full : ∀ w, w ∈ worlds)
    (read : W → S) (fact : W → X) (w : W) :
    (∀ qs : List I, ¬Knows (fun u => (read u,answers query qs u)) fact w) ↔
      ∃ v, read w = read v ∧ fact w ≠ fact v ∧ ∀ i, query i w = query i v := by
  constructor
  · intro h
    obtain ⟨qs,_,ok⟩ := compression query worlds full
    obtain ⟨v,e,d⟩ := (counterworld _ _ _).mp (h qs)
    exact ⟨v,congrArg Prod.fst e,d,(ok w v).mp (congrArg Prod.snd e)⟩
  · rintro ⟨v,e,d,all⟩ qs
    exact (counterworld _ _ _).mpr ⟨v,Prod.ext e (any_selection query qs w v all),d⟩

/-- A sharpness example. The n+1 worlds are a default and n possible
exceptions. Test i only detects exception i. Every test is needed to
certify the default world, even for this one binary question. -/
def exception {n : Nat} (i : Fin n) (w : Option (Fin n)) : Bool := decide (w = some i)

theorem all_needed {n : Nat} (qs : List (Fin n))
    (ok : Knows (answers exception qs) Option.isSome none) : n ≤ qs.length := by
  have every : List.finRange n ⊆ qs := by
    intro i _
    apply Classical.byContradiction
    intro absent
    have same : answers exception qs none = answers exception qs (some i) := by
      unfold answers
      apply List.map_congr_left
      intro j hj
      have ne : i ≠ j := fun eq => absent (eq.symm ▸ hj)
      simp [exception,ne]
    exact Bool.false_ne_true (ok _ same)
  simpa only [List.length_finRange] using (List.nodup_finRange n).length_le_of_subset every

end Catalogue

/-! ## The arrangement of the old information matters -/
namespace Four

abbrev World := Bool × Bool

def question (w : World) (second : Bool) : Bool := if second then w.2 else w.1

def uneven (w : World) : Bool := w.1 && w.2

theorem balanced :
    ∀ q, Settles (fun w : World => (w.1,w.2)) (fun w => question w q) :=
  fun q _ _ e => congrArg (fun w => question w q) e

/-- The extra bit can be an arbitrary function of the whole world. -/
theorem uneven_fails (signal : World → Bool) :
    ¬∀ q, Settles (fun w => (uneven w,signal w)) (fun w => question w q) := by
  intro all
  let a : World := (false,false)
  let b : World := (false,true)
  let c : World := (true,false)
  have ab : signal a ≠ signal b := fun e => by
    have d := all true a b (Prod.ext rfl e)
    exact Bool.false_ne_true d
  have ac : signal a ≠ signal c := fun e => by
    have d := all false a c (Prod.ext rfl e)
    exact Bool.false_ne_true d
  have bc : signal b ≠ signal c := fun e => by
    have d := all false b c (Prod.ext rfl e)
    exact Bool.false_ne_true d
  cases ha : signal a <;> cases hb : signal b <;> cases hc : signal c <;> grind

/-- Alphabet size is sufficient if the group can assign distinct labels
locally, reusing labels across distinguishable records. No implementability
of the local encoders by a particular individual is assumed. -/
theorem local_codes {b : Nat} (read : W → R) (fact : W → X) :
    (∃ signal : W → Fin b, Settles (fun w => (read w,signal w)) fact) ↔
    ∀ r : R, ∃ code : {w : W // read w = r} → Fin b,
      ∀ u v, code u = code v → fact u.val = fact v.val := by
  constructor
  · rintro ⟨signal,h⟩ r
    exact ⟨fun w => signal w.val, fun u v e =>
      h _ _ (Prod.ext (u.property.trans v.property.symm) e)⟩
  · intro h
    let label := fun r => Classical.choose (h r)
    refine ⟨fun w => label (read w) ⟨w,rfl⟩, ?_⟩
    intro w v eq
    have same := congrArg Prod.fst eq
    change read w = read v at same
    have codeEq : label (read w) ⟨w,rfl⟩ = label (read v) ⟨v,rfl⟩ :=
      congrArg Prod.snd eq
    have transport : ∀ (r : R) (e : read v = r),
        label r ⟨v,e⟩ = label (read v) ⟨v,rfl⟩ := by
      intro r e
      subst r
      rfl
    exact Classical.choose_spec (h (read w)) ⟨w,rfl⟩ ⟨v,same.symm⟩
      (codeEq.trans (transport _ same.symm).symm)
end Four

/-! ## Finite access to an open environment

At each location a lamp can be off or on. Every binary assignment is
admissible. For time series the index can instead name a moment in time.
A finite inspection has a local bound at each actual world. No uniform
bound on all observers, dates or histories is imposed.
-/
namespace Inspection

abbrev World := Nat → Bool

def SameBelow (n : Nat) (w v : World) : Prop := ∀ i, i < n → w i = v i

def Local (record : World → R) : Prop :=
  ∀ w, ∃ n, ∀ v, SameBelow n w v → record w = record v

theorem data (i : Nat) : Local (fun w => w i) :=
  fun _ => ⟨i+1, fun _ same => same i (Nat.lt_succ_self i)⟩

theorem constant (r : R) : Local (fun _ => r) :=
  fun _ => ⟨0,fun _ _ => rfl⟩

theorem process {read : World → R} (h : Local read) (f : R → S) :
    Local (fun w => f (read w)) := by
  intro w
  obtain ⟨n,ok⟩ := h w
  exact ⟨n,fun v eq => congrArg f (ok v eq)⟩

/-- A new procedure may be chosen after observing the entire record. -/
theorem adaptive {read : World → R} (h : Local read) (next : R → World → S)
    (step : ∀ r, Local (next r)) :
    Local (fun w => (read w,next (read w) w)) := by
  intro w
  obtain ⟨a,prior⟩ := h w
  obtain ⟨b,now⟩ := step (read w) w
  refine ⟨max a b, ?_⟩
  intro v same
  have e := prior v (fun i hi => same i (Nat.lt_of_lt_of_le hi (Nat.le_max_left a b)))
  have d := now v (fun i hi => same i (Nat.lt_of_lt_of_le hi (Nat.le_max_right a b)))
  exact Prod.ext e (d.trans (congrArg (fun r => next r v) e))

/-- The entire transcript is retained. The next site is chosen using
all previous answers, most recent first. -/
abbrev Strategy := List Bool → Nat

def transcript (ask : Strategy) : Nat → World → List Bool
  | 0, _ => []
  | n+1, w =>
    let past := transcript ask n w
    w (ask past) :: past

theorem transcript_local (ask : Strategy) (n : Nat) : Local (transcript ask n) := by
  induction n with
  | zero => exact constant []
  | succ n ih =>
    exact process (adaptive ih (fun past w => w (ask past)) (fun past => data (ask past)))
      (fun z => z.2 :: z.1)

/-- Two continuations with identical data below n. -/
def extend (w : World) (n : Nat) (b : Bool) : World :=
  fun i => if i < n then w i else b

theorem same_start (w : World) (n : Nat) (b : Bool) :
    SameBelow n w (extend w n b) := fun _ h => (if_pos h).symm

theorem at_or_beyond (w : World) {i n : Nat} (le : n ≤ i) (b : Bool) :
    extend w n b i = b := if_neg (Nat.not_lt.mpr le)

/-- At every world all sufficiently remote sites remain open. -/
theorem many_gaps {read : World → R} (h : Local read) (w : World) :
    ∃ n, ∀ i, n ≤ i → ¬Knows read (fun v => v i) w := by
  obtain ⟨n,ok⟩ := h w
  refine ⟨n,fun i hi => (counterworld _ _ _).mpr ?_⟩
  refine ⟨extend w n (!w i), ok _ (same_start _ _ _), ?_⟩
  rw [at_or_beyond _ hi]
  simp

/-- This is one fixed question about the world, posed before any inquiry.
Do lit lamps occur arbitrarily far along the line? -/
def Recurs (w : World) : Prop := ∀ n : Nat, ∃ i, n ≤ i ∧ w i = true

noncomputable def returns (w : World) : Bool := by
  classical
  exact decide (Recurs w)

theorem tail_yes (w : World) (n : Nat) : returns (extend w n true) = true := by
  classical
  unfold returns
  apply decide_eq_true
  exact fun k => ⟨max n k, Nat.le_max_right _ _, at_or_beyond w (Nat.le_max_left _ _) true⟩

theorem tail_no (w : World) (n : Nat) : returns (extend w n false) = false := by
  classical
  unfold returns
  apply decide_eq_false
  intro r
  obtain ⟨i,le,yes⟩ := r n
  exact Bool.false_ne_true ((at_or_beyond w le false).symm.trans yes)

/-- At EVERY world, BOTH answers to the SAME question remain possible.
No errors in observation, memory or computation were introduced. -/
theorem fixed_question {read : World → R} (h : Local read) (w : World) :
    ¬Knows read returns w := by
  obtain ⟨n,ok⟩ := h w
  intro settled
  have a := (settled _ (ok _ (same_start w n true))).trans (tail_yes w n)
  have b := (settled _ (ok _ (same_start w n false))).trans (tail_no w n)
  exact Bool.false_ne_true (b.symm.trans a)

theorem persistent (ask : Strategy) (w : World) (n : Nat) :
    ¬Knows (transcript ask n) returns w :=
  fixed_question (transcript_local ask n) w

/-- A finite inquiry can settle any specified lamp. The new record
still cannot settle recurrence. -/
theorem targeted {read : World → R} (h : Local read) (w : World) (i : Nat) :
    let plus := fun v => (read v, v i)
    Knows plus (fun v => v i) w ∧ ¬Knows plus returns w :=
  ⟨fun _ eq => congrArg Prod.snd eq, fixed_question (adaptive h (fun _ v => v i)
      (fun _ => data i)) w⟩

/-- A fixed fact can be resolved at a given world by some local record
exactly when a finite prefix already forces its value there. -/
theorem finite_decision_iff (fact : World → X) (w : World) :
    (∃ read : World → Bool, Local read ∧ Knows read fact w) ↔
      ∃ n, ∀ v, SameBelow n w v → fact w = fact v := by
  classical
  constructor
  · rintro ⟨read,h,k⟩
    obtain ⟨n,ok⟩ := h w
    exact ⟨n,fun v same => k v (ok v same)⟩
  · rintro ⟨n,forced⟩
    refine ⟨fun v => decide (SameBelow n w v), ?_, ?_⟩
    · intro u
      refine ⟨n, ?_⟩
      intro v same
      have e : SameBelow n w u ↔ SameBelow n w v := by
        exact ⟨fun a i hi => (a i hi).trans (same i hi),
               fun a i hi => (a i hi).trans (same i hi).symm⟩
      simp only [e]
    · intro v e
      have self : SameBelow n w w := fun _ _ => rfl
      exact forced v (of_decide_eq_true (e.symm.trans (decide_eq_true self)))

end Inspection

/-! ## A finite present fact and the exact missing premise

Each person answers the same binary question. A possible world consists
of the truth and the pattern of mistaken judgments. The set of admissible
patterns may depend on the truth and may encode arbitrary dependencies.
The network has all the answers and knows whose answer is whose.
-/
namespace Reports

variable {I : Type}

abbrev Law (I : Type) := Bool → (I → Bool) → Prop

structure World (allow : Law I) where
  truth : Bool
  errors : I → Bool
  possible : allow truth errors

variable {allow : Law I}

def invert (e : I → Bool) : I → Bool := fun i => !(e i)

def reports (w : World allow) (i : I) := w.truth ^^ w.errors i

theorem same_reports {u v : World allow} (d : u.truth ≠ v.truth) :
    reports u = reports v ↔ v.errors = invert u.errors := by
  constructor
  · intro eq
    funext i
    have e : (u.truth ^^ u.errors i) = (v.truth ^^ v.errors i) := congrFun eq i
    unfold invert
    revert e d
    cases u.truth <;> cases v.truth <;> cases u.errors i <;> cases v.errors i <;> decide
  · intro eq
    funext i
    unfold reports
    rw [eq]
    unfold invert
    revert d
    cases u.truth <;> cases v.truth <;> cases u.errors i <;> decide

/-- At this particular report vector there is exactly one candidate
explanation with the opposite truth. The only question is admissibility. -/
theorem mirror_iff (w : World allow) :
    ¬Knows reports World.truth w ↔ allow (!w.truth) (invert w.errors) := by
  constructor
  · intro h
    obtain ⟨v,e,d⟩ := (counterworld _ _ _).mp h
    have rev : v.truth = !w.truth := by
      revert d
      cases w.truth <;> cases v.truth <;> decide
    rw [← rev, ← (same_reports d).mp e]
    exact v.possible
  · intro ok
    let v : World allow := ⟨!w.truth,invert w.errors,ok⟩
    have diff : w.truth ≠ v.truth := by change w.truth ≠ !w.truth; simp
    exact (counterworld _ _ _).mpr ⟨v, (same_reports diff).mpr rfl, diff⟩

/-- A structural characterization, allowing any population and any
correlations. The possibility set matters, not how likely a pattern is. -/
theorem every_report_open (allow : Law I) :
    (∀ w : World allow, ¬Knows reports World.truth w) ↔
    (∀ t e, allow t e → allow (!t) (invert e)) := by
  constructor
  · exact fun h t e ok => (mirror_iff ⟨t,e,ok⟩).mp (h _)
  · exact fun h w => (mirror_iff w).mpr (h w.truth w.errors w.possible)

theorem exact_recovery (allow : Law I) :
    Settles (@reports I allow) World.truth ↔
    ∀ t e, allow t e → ¬allow (!t) (invert e) := by
  constructor
  · intro h t e ok mirror
    exact (mirror_iff ⟨t,e,ok⟩).mpr mirror (h _)
  · intro h w
    exact Classical.byContradiction fun g =>
      h _ _ w.possible ((mirror_iff w).mp g)

/-- This allowance may be strict. For example, everybody could be right
together or mistaken together, with no mixed patterns permitted. -/
def shared (I : Type) : Law I := fun _ e => ∀ i j, e i = e j

theorem common_mode (w : World (shared I)) : ¬Knows reports World.truth w := by
  apply (mirror_iff w).mpr
  exact fun i j => congrArg (!·) (w.possible i j)

/-- Any finite interaction that depends only on the votes, and even an
arbitrary summary of those votes, preserves the missing distinction. -/
theorem still_open {w : World allow} (ok : allow (!w.truth) (invert w.errors))
    (conversation : (I → Bool) → S) :
    ¬Knows (fun u => conversation (reports u)) World.truth w :=
  fun known => (mirror_iff w).mpr ok
    (fun v same => known v (congrArg conversation same))

/-- A different premise. Among three people, at most one can be wrong.
Each individual can be mistaken. The ensemble is conclusive. -/
inductive Person where | a | b | c
  deriving DecidableEq

def oneError : Law Person := fun _ e => ∀ i j, e i = true → e j = true → i = j

theorem every_person_fallible (i : Person) (t : Bool) :
    ∃ w : World oneError, w.truth = t ∧ reports w i ≠ t := by
  let e := fun j : Person => decide (j = i)
  have ok : oneError t e := fun _ _ h g => (of_decide_eq_true h).trans (of_decide_eq_true g).symm
  refine ⟨⟨t,e,ok⟩,rfl,?_⟩
  simp [reports,e]

theorem three_can_know : Settles (@reports Person oneError) World.truth := by
  apply (exact_recovery _).mpr
  intro t e h m
  have ab := h .a .b
  have bc := h .b .c
  have ac := h .a .c
  have nab := m .a .b
  have nbc := m .b .c
  have nac := m .a .c
  unfold invert at nab nbc nac
  revert ab bc ac nab nbc nac
  cases e .a <;> cases e .b <;> cases e .c <;> decide

/-- Even unanimous agreement can be reversed if no common failure
mode is excluded. No probability threshold is part of this theorem. -/
theorem unanimity {t : Bool} (clean : allow t (fun _ => false))
    (common : allow (!t) (fun _ => true)) :
    let w : World allow := ⟨t, fun _ => false,clean⟩
    (∀ i, reports w i = t) ∧ ¬Knows reports World.truth w := by
  intro w
  exact ⟨fun _ => Bool.xor_false _, (mirror_iff w).mpr common⟩

end Reports

/-! ## A network of comparisons

Each site has a binary state. A link returns whether its endpoints differ.
A direct check supplies the state of one endpoint. All assignments are
possible, all delivered results exact. Edges can be listed in either order.
-/
namespace Network

variable {V : Type}

abbrev Links (V : Type) := V → V → Prop
abbrev States (V : Type) := V → Bool
abbrev File (g : Links V) (a : V → Prop) :=
  ({i // a i} → Bool) × ({p : V × V // g p.1 p.2} → Bool)

def record (g : Links V) (a : V → Prop) (w : States V) : File g a :=
  (fun i => w i.val, fun p => w p.val.1 ^^ w p.val.2)

inductive Reached (g : Links V) (a : V → Prop) : V → Prop where
  | start {i} (h : a i) : Reached g a i
  | forward {i j} (prior : Reached g a i) (edge : g i j) : Reached g a j
  | back {i j} (prior : Reached g a j) (edge : g i j) : Reached g a i

def Joined (g : Links V) (i j : V) := Reached g (fun k => k = i) j

variable {g : Links V} {a : V → Prop} {u v : States V} {i j : V}

theorem edge_info (agree : record g a u = record g a v) (e : g i j) :
    (u i ^^ u j) = (v i ^^ v j) :=
  congrFun (congrArg Prod.snd agree) ⟨(i,j),e⟩

theorem propagate (r : Reached g a i) (agree : record g a u = record g a v) :
    u i = v i := by
  induction r with
  | start h => exact congrFun (congrArg Prod.fst agree) ⟨_,h⟩
  | forward _ edge prior =>
    have data := edge_info agree edge
    rw [prior] at data
    exact Bool.xor_right_inj.mp data
  | back _ edge prior =>
    have data := edge_info agree edge
    rw [prior] at data
    exact Bool.xor_left_inj.mp data

noncomputable def toggle (g : Links V) (a : V → Prop) (w : States V) : States V := by
  classical
  exact fun k => if Reached g a k then w k else !(w k)

/-- Change the state of every site outside the reach of a direct check.
No item in the record changes. -/
theorem hidden_change (g : Links V) (a : V → Prop) (w : States V) :
    record g a w = record g a (toggle g a w) := by
  apply Prod.ext
  · funext k
    change w k.val = toggle g a w k.val
    exact (if_pos (Reached.start k.property)).symm
  · funext p
    obtain ⟨⟨k,l⟩,e⟩ := p
    change (w k ^^ w l) = (toggle g a w k ^^ toggle g a w l)
    by_cases h : Reached g a k
    · have h' : Reached g a l := .forward h e
      simp [toggle,h,h']
    · have h' : ¬Reached g a l := fun r => h (.back r e)
      simp [toggle,h,h']

/-- The criterion is exact at each assignment, for graphs of any size. -/
theorem reach_iff (g : Links V) (a : V → Prop) (w : States V) (k : V) :
    Knows (record g a) (fun v => v k) w ↔ Reached g a k := by
  constructor
  · intro known
    apply Classical.byContradiction
    intro no
    have d := known _ (hidden_change g a w)
    simp [toggle,no] at d
  · intro r v agree
    exact propagate r agree

theorem comparisons_alone (g : Links V) (w : States V) (k : V) :
    ¬Knows (record g (fun _ => False)) (fun v => v k) w := by
  rw [reach_iff]
  intro path
  induction path with
  | start h => exact h
  | forward _ _ prior | back _ _ prior => exact prior

theorem union_reach (g : Links V) (a b : V → Prop) (k : V) :
    Reached g (fun x => a x ∨ b x) k ↔ Reached g a k ∨ Reached g b k := by
  constructor
  · intro path
    induction path with
    | start h => exact h.imp Reached.start Reached.start
    | forward _ e prior => exact prior.imp (fun r => .forward r e) (fun r => .forward r e)
    | back _ e prior => exact prior.imp (fun r => .back r e) (fun r => .back r e)
  · rintro (p|p)
    · induction p with
      | start h => exact .start (.inl h)
      | forward _ e prior => exact .forward prior e
      | back _ e prior => exact .back prior e
    · induction p with
      | start h => exact .start (.inr h)
      | forward _ e prior => exact .forward prior e
      | back _ e prior => exact .back prior e

/-- Precisely whose questions does an additional direct check resolve? -/
theorem one_more (g : Links V) (a : V → Prop) (w : States V) (source target : V) :
    Knows (record g (fun i => a i ∨ i = source)) (fun v => v target) w ↔
      Knows (record g a) (fun v => v target) w ∨ Joined g source target := by
  rw [reach_iff, reach_iff, union_reach]
  rfl

/-- Even where the absolute state is unknown, the difference between
the source and each connected site is determined exactly. -/
theorem relative (a : V → Prop) (path : Joined g i j) :
    Settles (record g a) (fun v => v i ^^ v j) := by
  intro w z same
  unfold Joined at path
  induction path with
  | start h => simp [h]
  | forward _ edge prior =>
    have e := edge_info same edge
    exact (show ∀ x y t r s b : Bool, (x ^^ y) = (r ^^ s) → (y ^^ t) = (s ^^ b) →
      (x ^^ t) = (r ^^ b) by decide) _ _ _ _ _ _ prior e
  | back _ edge prior =>
    have e := edge_info same edge
    exact (show ∀ x y t r s b : Bool, (x ^^ y) = (r ^^ s) → (t ^^ y) = (b ^^ s) →
      (x ^^ t) = (r ^^ b) by decide) _ _ _ _ _ _ prior e

end Network


/-! ## A team that has value only together for one chosen question

For n intervals there are n+1 required roles. Person k < n compares
sites k and k+1. Person n can inspect site n directly. The question is
the state of site 0. No one can directly inspect 0 when n > 0.
-/
namespace Team
open Network

def links (n : Nat) (member : Nat → Prop) (i j : Nat) : Prop :=
  i < n ∧ member i ∧ j = i+1

def checks (n : Nat) (member : Nat → Prop) (i : Nat) : Prop :=
  i = n ∧ member n

def file (n : Nat) (member : Nat → Prop) := record (links n member) (checks n member)

theorem necessary {n : Nat} {member : Nat → Prop} {i : Nat}
    (path : Reached (links n member) (checks n member) i) :
    ∀ k, i ≤ k → k ≤ n → member k := by
  induction path with
  | start h =>
    obtain ⟨eq,ok⟩ := h
    intro k lo hi
    have e : k = n := by omega
    exact e.symm ▸ ok
  | forward _ edge prior =>
    obtain ⟨_,_,eq⟩ := edge
    intro k lo hi
    exact prior k (by omega) hi
  | back _ edge prior =>
    obtain ⟨_,ok,eq⟩ := edge
    intro k lo hi
    rcases Nat.eq_or_lt_of_le lo with e|lt
    · exact e ▸ ok
    · exact prior k (by omega) hi

theorem sufficient {n : Nat} {member : Nat → Prop}
    (all : ∀ k, k ≤ n → member k) (i : Nat) (le : i ≤ n) :
    Reached (links n member) (checks n member) i := by
  if e : i = n then
    exact .start ⟨e,all n (Nat.le_refl _)⟩
  else
    have lt : i < n := by omega
    exact .back (sufficient all (i+1) lt) ⟨lt,all i le,rfl⟩
termination_by n-i

/-- This holds at every assignment and for every subset of people. -/
theorem whole_team_iff (n : Nat) (member : Nat → Prop) (w : States Nat) :
    Knows (file n member) (fun v => v 0) w ↔ ∀ k, k ≤ n → member k := by
  unfold file
  rw [reach_iff]
  exact ⟨fun path k hi => necessary path k (Nat.zero_le k) hi,
         fun all => sufficient all 0 (Nat.zero_le n)⟩

theorem each_necessary {n k : Nat} (le : k ≤ n) (w : States Nat) :
    Knows (file n (fun _ => True)) (fun v => v 0) w ∧
    ¬Knows (file n (fun j => j ≠ k)) (fun v => v 0) w := by
  rw [whole_team_iff,whole_team_iff]
  exact ⟨fun _ _ => trivial,fun h => h k le rfl⟩

/-- The order matters for payment by immediate success. Coming alone,
a given member cannot settle the target. Coming last, the very same
member is decisive. -/
theorem no_single_member {n : Nat} (long : 0 < n) (k : Nat) (w : States Nat) :
    ¬Knows (file n (fun j => j = k)) (fun v => v 0) w := by
  rw [whole_team_iff]
  intro all
  have one := all 1 long
  have zero := all 0 (Nat.zero_le n)
  omega

end Team

end EmbeddedObservers
