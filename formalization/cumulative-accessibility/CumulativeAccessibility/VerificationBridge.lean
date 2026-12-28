import CumulativeAccessibility.EmbeddedObservers
import CumulativeAccessibility.Verification

/-!
# What is an independent way to check a shared source worth? (D128)

Part IV of the series on power and correction, quantitative part, after
`EmbeddedObservers`.  All probabilities are exact rational numbers.  A shared
yes-or-no source S can differ from the target T.  Access through the source means
that P(T=1 | S,H) is fixed at every history H, including the results of any
further checks on S.  This restricts how the evidence arrives.  It is not a claim
about all networks.

**What it proves.**
* `ceiling_bound`, `sharp`: how much all further study of one source can still
  add, and that a perfect reading reaches it.
* `near_certainty`: once the source is known well enough, one direct look that can
  tell truth from error is worth more than everything left in the source.
* `Example.threshold`: in the example this happens from the sixth agreeing reader.

**Three additions.**
* `near_certainty_any`: the same without assuming that the source errs equally
  often in both directions.
* `certainty_sees_no_value`, `turns_down`: whoever is nearly certain sees almost no
  value in any check, whether the certainty is deserved or not.
* `Unaware.stops_listening`, `Unaware.after_six`: in the example, a group that does
  not know that its readers share a source ends up turning down the direct look at
  any price below its lasting worth.

**Known before.**  `ceiling_bound` is close to the data processing inequality of
information theory: processing a signal cannot add information about its source.
No literature audit has been done, so nothing is claimed to be new.

**Limits.**  One yes-or-no question, squared error of a probability.  The direct
look must keep telling truth from error given everything heard before.  The
example takes the path on which every reader says yes, with invented rates.

Core Lean only, no Mathlib.
-/
set_option autoImplicit false
namespace EmbeddedObservers.Bridge
open CumulativeAccessibility.Verification

/-- Compatibility with the exact recovery definition from part III. -/
theorem agrees {W R : Type} (read : W → R) (fact : W → Bool) :
    Settles read fact ↔ Records.Settled read fact := by
  rw [Records.limit]
  constructor
  · rintro all ⟨w,v,e,h⟩
    exact h (all w v e)
  · intro no w v e
    exact Classical.byContradiction fun d => no ⟨w,v,e,d⟩

/-- If the fault pattern and its reversal are both possible, the full
vector of answers has a gap in the earlier sense. -/
theorem report_gap {I : Type} {allow : Reports.Law I} (w : Reports.World allow)
    (mirror : allow (!w.truth) (Reports.invert w.errors)) :
    Records.Gap (@Reports.reports I allow) Reports.World.truth := by
  obtain ⟨v,e,d⟩ := (counterworld _ _ _).mp ((Reports.mirror_iff w).mpr mirror)
  exact ⟨w,v,e,d⟩

/-! ## Exact comparisons and one fallible check -/

def orient (d : Bool) (p : Rat) := if d then 1-p else p

theorem flip_risk (d : Bool) (p : Rat) : risk (orient d p) = risk p := by
  cases d <;> unfold orient risk <;> simp <;> grind

/-- Every target known to be either the same as the source or its
opposite obtains the same reduction in expected squared error. -/
theorem same_gain (d : Bool) (p : Rat) (t : Test) :
    risk (orient d p) -
      mix (chance p t) (risk (orient d (afterYes p t))) (risk (orient d (afterNo p t)))
      = gain p t := by
  rw [flip_risk, flip_risk, flip_risk]
  rfl

theorem connected_gain {V : Type} {g : Network.Links V} (a : V → Prop)
    {i j : V} (path : Network.Joined g i j) (w : Network.States V)
    (p : Rat) (t : Test) :
    ∃ d : Bool, (∀ v, Network.record g a w = Network.record g a v → (v i ^^ v j) = d) ∧
    risk (orient d p) -
      mix (chance p t) (risk (orient d (afterYes p t))) (risk (orient d (afterNo p t)))
      = gain p t :=
  ⟨w i ^^ w j, fun v e => (Network.relative a path w v e).symm, same_gain _ p t⟩

/-! ## Conditional uncertainty with one common source -/

def Valid (p : Rat) := 0 ≤ p ∧ p ≤ 1

theorem mix_mono {w x y u v : Rat} (hw : Valid w) (a : x ≤ u) (b : y ≤ v) :
    mix w x y ≤ mix w u v := by
  have p := Rat.mul_le_mul_of_nonneg_left a hw.1
  have c : 0 ≤ 1-w := by have := hw.2; grind
  have q := Rat.mul_le_mul_of_nonneg_left b c
  unfold mix
  grind

theorem mix_valid {w x y : Rat} (hw : Valid w) (hx : Valid x) (hy : Valid y) :
    Valid (mix w x y) := by
  have lo := mix_mono hw hx.1 hy.1
  have hi := mix_mono hw hx.2 hy.2
  unfold mix at *
  unfold Valid
  grind

theorem nonneg_square (x : Rat) : 0 ≤ x*x := by
  by_cases z : x = 0
  · rw [z]; decide +kernel
  · exact Rat.le_of_lt (square_pos z)

theorem nonneg_risk {p : Rat} (h : Valid p) : 0 ≤ risk p := by
  have := h.2
  exact Rat.mul_nonneg h.1 (by grind)

/-- The only information about the target in any descendant is carried
by S. Conditional on S=1 its probability is a, on S=0 it is b. -/
def forecast (a b p : Rat) := mix p a b

def floorRisk (a b p : Rat) := mix p (risk a) (risk b)

def ceiling (a b p : Rat) := risk p * ((a-b)*(a-b))

theorem decomposition (a b p : Rat) :
    risk (forecast a b p) = floorRisk a b p + ceiling a b p := by
  have e := gain_identity p a b
  unfold improvement at e
  unfold forecast floorRisk ceiling risk at *
  grind

/-- A finite binary experiment with an explicit source probability at
every node. The weighted mean of the children's probabilities must equal
the parent's. Perfect revelations and early stopping are permitted.
No independence or identical accuracy of different reports is required. -/
inductive Tree : Rat → Type where
  | stop {p} : Valid p → Tree p
  | split {w u v} : Valid w → Tree u → Tree v → Tree (mix w u v)

theorem tree_valid {p : Rat} (tree : Tree p) : Valid p := by
  induction tree with
  | stop h => exact h
  | split h _ _ ih ig => exact mix_valid h ih ig

/-- Expected squared error on T at the leaves, with optimal forecasts
given the stipulated conditional law. -/
def finalRisk (a b : Rat) {p : Rat} : Tree p → Rat
  | .stop (p := x) _ => risk (forecast a b x)
  | .split (w := w) _ yes no => mix w (finalRisk a b yes) (finalRisk a b no)

def worth (a b : Rat) {p : Rat} (tree : Tree p) :=
  risk (forecast a b p) - finalRisk a b tree

theorem floor_linear (w u v a b : Rat) :
    floorRisk a b (mix w u v) = mix w (floorRisk a b u) (floorRisk a b v) := by
  unfold floorRisk mix
  grind

theorem floor_bound (a b : Rat) {p : Rat} (tree : Tree p) :
    floorRisk a b p ≤ finalRisk a b tree := by
  induction tree with
  | @stop x h =>
    rw [finalRisk,decomposition]
    have le : 0 ≤ ceiling a b x := Rat.mul_nonneg (nonneg_risk h) (nonneg_square _)
    grind
  | split hw _ _ left right =>
    rw [floor_linear,finalRisk]
    exact mix_mono hw left right

/-- The ceiling applies to any finite sequence of adaptive reports through
the same source. The error-rate parameters a and b are fixed throughout. -/
theorem ceiling_bound (a b : Rat) {p : Rat} (tree : Tree p) :
    worth a b tree ≤ ceiling a b p := by
  have := floor_bound a b tree
  unfold worth
  rw [decomposition]
  grind

/-- The upper bound is sharp. A perfect reading of S attains it. -/
theorem sharp (a b p : Rat) (hp : Valid p) :
    ∃ tree : Tree p, worth a b tree = ceiling a b p := by
  have eq : mix p 1 0 = p := by unfold mix; grind
  have h : ∃ tree : Tree (mix p 1 0),
      worth a b tree = ceiling a b (mix p 1 0) := by
    refine ⟨.split hp (.stop (by unfold Valid; decide +kernel)) (.stop (by unfold Valid; decide +kernel)), ?_⟩
    unfold worth
    rw [finalRisk, finalRisk, finalRisk, eq, decomposition]
    have hi : forecast a b 1 = a := by unfold forecast mix; grind
    have lo : forecast a b 0 = b := by unfold forecast mix; grind
    rw [hi,lo]
    unfold floorRisk
    grind
  rwa [eq] at h


/-- With symmetric error e in the source, this is the error that remains
even with complete access to S. -/
theorem symmetric_floor (e p : Rat) : floorRisk (1-e) e p = risk e := by
  unfold floorRisk mix risk
  grind

theorem irreducible {e : Rat} (he : Open e) {p : Rat} (tree : Tree p) :
    0 < risk e ∧ risk e ≤ finalRisk (1-e) e tree := by
  have b := floor_bound (1-e) e tree
  rw [symmetric_floor] at b
  exact ⟨(risk_range he).1,b⟩

/-- This lower bound concerns a *different* observation, one that tests T
directly. Its conditional signal must be specified after the current data. -/
theorem direct_identity {p : Rat} (h : Open p) (t : Test) :
    risk (chance p t) * gain p t =
      (risk p * risk p) * ((t.yesIfTrue-t.yesIfFalse)*(t.yesIfTrue-t.yesIfFalse)) := by
  have e := separation_identity h t
  rw [exact_gain h t]
  have sq := congrArg (fun x : Rat => x*x) e
  grind

theorem direct_lower {p : Rat} (h : Open p) (t : Test) :
    4 * (risk p * risk p) * ((t.yesIfTrue-t.yesIfFalse)*(t.yesIfTrue-t.yesIfFalse))
      ≤ gain p t := by
  have ub := (risk_range (chance_open h t)).2
  have step := Rat.mul_le_mul_of_nonneg_right ub (gain_nonneg h t)
  rw [direct_identity h t] at step
  have four : (0:Rat) ≤ 4 := by decide
  have step' := Rat.mul_le_mul_of_nonneg_left step four
  have eq : 4 * ((1:Rat)/4) = 1 := by decide +kernel
  rw [← Rat.mul_assoc 4 ((1:Rat)/4),eq] at step'
  grind

theorem interior_forecast {a b p : Rat} (ha : Open a) (hb : Open b) (hp : Valid p) :
    Open (forecast a b p) := by
  by_cases z : p = 0
  · rw [z]
    have f : forecast a b 0 = b := by unfold forecast mix; grind
    rwa [f]
  by_cases o : p = 1
  · rw [o]
    have f : forecast a b 1 = a := by unfold forecast mix; grind
    rwa [f]
  have h : Open p := by unfold Open; unfold Valid at hp; grind
  have lo := mix_above h ha.1 hb.1
  have hi := mix_above h (complement ha).1 (complement hb).1
  unfold mix at lo hi
  unfold Open forecast mix
  grind

def advantageFloor (e : Rat) (t : Test) :=
  4 * (risk e * risk e) * ((t.yesIfTrue-t.yesIfFalse)*(t.yesIfTrue-t.yesIfFalse))

/-- The expected value of a direct informative test stays bounded away
from zero if the common source has residual error and the conditional
test law is held fixed across histories. -/
theorem uniform_lower {e p : Rat} (he : Open e) (hp : Valid p) (t : Test) :
    advantageFloor e t ≤ gain (forecast (1-e) e p) t := by
  have base := floor_bound (1-e) e (.stop hp)
  rw [symmetric_floor, finalRisk] at base
  have h := interior_forecast (complement he) he hp
  have lo := direct_lower h t
  have x := Rat.mul_le_mul_of_nonneg_left base (Rat.le_of_lt (risk_range he).1)
  have y := Rat.mul_le_mul_of_nonneg_right base (Rat.le_of_lt (risk_range h).1)
  have z := Rat.mul_le_mul_of_nonneg_left (Rat.le_trans x y) (show (0:Rat) ≤ 4 by decide)
  exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_right z (nonneg_square _)) lo

theorem positive_lower {e : Rat} (he : Open e) {t : Test} (hf : t.fresh) :
    0 < advantageFloor e t := by
  have pos := (risk_range he).1
  have d : t.yesIfTrue - t.yesIfFalse ≠ 0 := by unfold Test.fresh at hf; grind
  exact Rat.mul_pos (Rat.mul_pos (by decide) (Rat.mul_pos pos pos)) (square_pos d)

/-- An easily checked sufficient condition. This comparison concerns
expected squared loss, before learning the outcome of either experiment. -/
theorem independent_wins {e p : Rat} (he : Open e) (t : Test)
    (small : ceiling (1-e) e p < advantageFloor e t) (tree : Tree p) :
    worth (1-e) e tree < gain (forecast (1-e) e p) t := by
  have cap := ceiling_bound (1-e) e tree
  have lo := uniform_lower he (tree_valid tree) t
  grind

/-- No shared accuracy target is necessary. For each fixed informative
test there is a strictly positive margin around complete source knowledge
where that one test beats all further investigations of S. -/
theorem near_certainty {e : Rat} (he : Open e) {t : Test} (hf : t.fresh) :
    ∃ delta : Rat, 0 < delta ∧ ∀ {p : Rat}, (p < delta ∨ 1-p < delta) →
      ∀ tree : Tree p, worth (1-e) e tree < gain (forecast (1-e) e p) t := by
  refine ⟨advantageFloor e t,positive_lower he hf, ?_⟩
  intro p close tree
  apply independent_wins he t _ tree
  have hp := tree_valid tree
  have r := nonneg_risk hp
  have e0 := he.1
  have e1 := he.2
  have en : 0 ≤ e * (1-e) := nonneg_risk ⟨Rat.le_of_lt e0,Rat.le_of_lt e1⟩
  have unit : (1-e-e)*(1-e-e) ≤ 1 := by grind
  have b := Rat.mul_le_mul_of_nonneg_left unit r
  have c := nonneg_square p
  have d := nonneg_square (1-p)
  unfold ceiling risk at *
  grind

/-- A single test of the source inherits exactly the squared difference
between the two conditional truth probabilities as a scaling factor. -/
theorem one_source_test {p : Rat} (hp : Open p) (a b : Rat) (t : Test) :
    improvement (chance p t) (forecast a b (afterYes p t)) (forecast a b (afterNo p t))
      = ((a-b)*(a-b)) * gain p t := by
  rw [gain_identity,exact_gain hp t]
  have e (u v : Rat) : forecast a b u - forecast a b v = (a-b)*(u-v) := by
    unfold forecast mix
    grind
  rw [e]
  unfold risk
  grind

namespace Example

def direct : Test where
  yesIfTrue := 3/5
  yesIfFalse := 2/5
  trueOpen := by unfold Open; decide +kernel
  falseOpen := by unfold Open; decide +kernel

/-- The source is equally likely to say yes or no at the start. Reporters
independently read the source with accuracy 3/4. The source matches the
target with probability 9/10 for either source state. The direct checker
has only 3/5 accuracy on the target, conditional on all previous reports. -/
def error : Rat := 1/10

def shared (n : Nat) := posterior (1/2) CumulativeAccessibility.Verification.Example.independent
    (List.replicate n true)

def target (n : Nat) := forecast (1-error) error (shared n)

theorem one_reader :
    mix (1-error) (3/4) (1/4) = 7/10 ∧
    direct.yesIfTrue < (7:Rat)/10 ∧ 1-direct.yesIfFalse < (7:Rat)/10 ∧
    gain (target 0) direct < ceiling (1-error) error (shared 0) ∧
    gain (target 5) direct < ceiling (1-error) error (shared 5) := by decide +kernel

theorem after_six :
    shared 6 = 729/730 ∧ target 6 = 3281/3650 ∧
    afterYes (target 6) direct = 3281/3527 ∧ afterNo (target 6) direct = 6562/7669 ∧
    ceiling (1-error) error (shared 6) = 2916/3330625 ∧
    gain (target 6) direct = 488589284907/360354480567500 ∧
    advantageFloor error direct = 81/62500 := by decide +kernel

theorem weaker_reader_wins (tree : Tree (shared 6)) :
    worth (1-error) error tree < gain (target 6) direct :=
  independent_wins (by unfold Open; decide +kernel) direct (by decide +kernel) tree

theorem pay_for_access (tree : Tree (shared 6)) :
    worth (1-error) error tree < 1/1000 ∧
    1/1000 < (11:Rat)/10000 ∧ (11:Rat)/10000 < gain (target 6) direct := by
  have upper := ceiling_bound (1-error) error tree
  have cap : ceiling (1-error) error (shared 6) < 1/1000 := by decide +kernel
  exact ⟨by grind, by decide +kernel⟩

def nextReader (n : Nat) :=
  improvement (chance (shared n) CumulativeAccessibility.Verification.Example.observer)
    (forecast (1-error) error (afterYes (shared n) CumulativeAccessibility.Verification.Example.observer))
    (forecast (1-error) error (afterNo (shared n) CumulativeAccessibility.Verification.Example.observer))

theorem seventh : nextReader 6 = 177147/111132964375 := by decide +kernel

theorem shared_open (n : Nat) : Open (shared n) :=
  finite_uncertainty CumulativeAccessibility.Verification.Example.half_open _ _

theorem increasing (n : Nat) : shared n ≤ shared (n+1) := by
  let t := CumulativeAccessibility.Verification.Example.observer
  have h := shared_open n
  have low := h.1
  have hi := h.2
  have rel : t.yesIfFalse ≤ t.yesIfTrue := by decide +kernel
  have less := Rat.mul_le_mul_of_nonneg_left rel (Rat.le_of_lt (complement h).1)
  have bound : chance (shared n) t ≤ t.yesIfTrue := by unfold chance mix; grind
  have next : shared (n+1) = afterYes (shared n) t := by
    unfold shared
    rw [List.replicate_succ]
    rfl
  rw [next]
  apply Rat.le_of_mul_le_mul_right _ (chance_open h t).1
  rw [(conditional_masses h t).1]
  exact Rat.mul_le_mul_of_nonneg_left bound (Rat.le_of_lt low)

theorem from_six {n : Nat} (hn : 6 ≤ n) : shared 6 ≤ shared n := by
  induction hn with
  | refl => exact Rat.le_refl
  | step _ ih => exact Rat.le_trans ih (increasing _)

theorem later_ceiling {n : Nat} (hn : 6 ≤ n) :
    ceiling (1-error) error (shared n) ≤ ceiling (1-error) error (shared 6) := by
  have le := from_six hn
  have half : 1 ≤ shared 6 + shared 6 := by decide +kernel
  have z : 0 ≤ shared n - shared 6 := by grind
  have s : 0 ≤ shared n + shared 6 - 1 := by grind
  have plus := Rat.mul_nonneg z s
  apply Rat.mul_le_mul_of_nonneg_right _ (nonneg_square _)
  unfold risk
  grind

/-- Along the all-yes path, six is the first point at which the direct
test strictly outperforms even a perfect revelation of the common source. -/
theorem threshold (n : Nat) :
    ceiling (1-error) error (shared n) < gain (target n) direct ↔ 6 ≤ n := by
  constructor
  · intro win
    apply Classical.byContradiction
    intro small
    have old : ∀ i : Fin 6, gain (target i.val) direct < ceiling (1-error) error (shared i.val) :=
      by decide +kernel
    have bad : gain (target n) direct < ceiling (1-error) error (shared n) := old ⟨n,by omega⟩
    grind
  · intro hn
    have ub := later_ceiling hn
    have sep : ceiling (1-error) error (shared 6) < advantageFloor error direct := by decide +kernel
    have h := shared_open n
    have val : Valid (shared n) := ⟨Rat.le_of_lt h.1,Rat.le_of_lt h.2⟩
    have lo := uniform_lower (e := error) (by unfold Open; decide +kernel) val direct
    unfold target
    grind

end Example
/-! ## Three additions

The first drops the assumption that the source errs equally often in both
directions.  The other two ask what happens when a group does not know that its
members share a source.
-/

/-- `near_certainty` for a source that may be wrong more often in one direction
than in the other. -/
theorem near_certainty_any {a b : Rat} (ha : Open a) (hb : Open b) {t : Test}
    (hf : t.fresh) :
    ∃ delta : Rat, 0 < delta ∧ ∀ {p : Rat}, (p < delta ∨ 1-p < delta) →
      ∀ tree : Tree p, worth a b tree < gain (forecast a b p) t := by
  have least : ∃ m : Rat, 0 < m ∧ m ≤ risk a ∧ m ≤ risk b := by
    by_cases le : risk a ≤ risk b
    · exact ⟨risk a, (risk_range ha).1, Rat.le_refl, le⟩
    · exact ⟨risk b, (risk_range hb).1, by grind, Rat.le_refl⟩
  obtain ⟨m, pos, la, lb⟩ := least
  have d : t.yesIfTrue - t.yesIfFalse ≠ 0 := by unfold Test.fresh at hf; grind
  have sq := square_pos d
  refine ⟨4*(m*m)*((t.yesIfTrue-t.yesIfFalse)*(t.yesIfTrue-t.yesIfFalse)),
    Rat.mul_pos (Rat.mul_pos (by decide) (Rat.mul_pos pos pos)) sq, ?_⟩
  intro p close tree
  have hp := tree_valid tree
  have cap := ceiling_bound a b tree
  have base := floor_bound a b (.stop hp)
  rw [finalRisk] at base
  have floor : m ≤ floorRisk a b p := by
    have := mix_mono hp la lb
    unfold floorRisk
    unfold mix at this ⊢
    grind
  have low : m ≤ risk (forecast a b p) := Rat.le_trans floor base
  have h := interior_forecast ha hb hp
  have x := Rat.mul_le_mul_of_nonneg_left low (Rat.le_of_lt pos)
  have y := Rat.mul_le_mul_of_nonneg_right low (Rat.le_of_lt (risk_range h).1)
  have z := Rat.mul_le_mul_of_nonneg_left (Rat.le_trans x y) (show (0:Rat) ≤ 4 by decide)
  have lo := Rat.le_trans (Rat.mul_le_mul_of_nonneg_right z (Rat.le_of_lt sq)) (direct_lower h t)
  have r := nonneg_risk hp
  have unit : (a-b)*(a-b) ≤ 1 := by
    have a0 := ha.1; have a1 := ha.2; have b0 := hb.1; have b1 := hb.2
    have u := Rat.mul_nonneg (show 0 ≤ 1-(a-b) by grind) (show 0 ≤ 1+(a-b) by grind)
    grind
  have s := Rat.mul_le_mul_of_nonneg_left unit r
  have c := nonneg_square p
  have e := nonneg_square (1-p)
  unfold ceiling risk at *
  grind

/-- **Whoever is nearly certain sees almost no value in any check.**  This holds
whether the certainty is deserved or not. -/
theorem certainty_sees_no_value {p : Rat} (h : Open p) (t : Test) :
    gain p t < risk p := by
  have left := mix_above (chance_open h t) (risk_range (yes_open h t)).1
    (risk_range (no_open h t)).1
  unfold gain
  grind

/-- So a group whose certainty is not deserved turns down a check that it needs:
at any price between what its own estimate p' says and what the check is worth
at the right estimate p. -/
theorem turns_down {p p' price : Rat} (h' : Open p') (t : Test)
    (sure : risk p' ≤ price) (needed : price < gain p t) :
    gain p' t < price ∧ price < gain p t := by
  have := certainty_sees_no_value h' t
  exact ⟨by grind, needed⟩

namespace Unaware
open Example

/-- One reader alone is right about the lamp 70% of the time
(`Example.one_reader`).  The group does not know that the readers share a
photograph, and takes each for a separate look at the lamp. -/
def separateLook : Test where
  yesIfTrue := 7/10
  yesIfFalse := 3/10
  trueOpen := by unfold Open; decide +kernel
  falseOpen := by unfold Open; decide +kernel

/-- What this group believes after n readers said yes.  The right estimate is
`Example.target n`. -/
def believed (n : Nat) := posterior (1/2) (fun _ => separateLook) (List.replicate n true)

theorem believed_open (n : Nat) : Open (believed n) :=
  finite_uncertainty CumulativeAccessibility.Verification.Example.half_open _ _

theorem natCast_succ (n : Nat) : ((n+1 : Nat) : Rat) = (n:Rat) + 1 := by grind

/-- Its doubt disappears at least as fast as 1/(n+2). -/
theorem doubt_shrinks (n : Nat) : (1 - believed n) * ((n:Rat) + 2) ≤ 1 := by
  induction n with
  | zero => decide +kernel
  | succ n ih =>
    have h := believed_open n
    have next : believed (n+1) = afterYes (believed n) separateLook := by
      unfold believed
      rw [List.replicate_succ]
      rfl
    have mass := (conditional_masses h separateLook).1
    rw [← next] at mass
    have w := (chance_open h separateLook).1
    have cv : chance (believed n) separateLook =
        believed n * (7/10) + (1 - believed n) * (3/10) := rfl
    have yt : separateLook.yesIfTrue = 7/10 := rfl
    rw [yt] at mass
    have nn : (0:Rat) ≤ n := Rat.natCast_nonneg
    rw [natCast_succ]
    apply Rat.le_of_mul_le_mul_right _ w
    have q0 : 0 ≤ 1 - believed n := by have := h.2; grind
    have qn := Rat.mul_nonneg q0 nn
    have left : (1 - believed (n+1)) * chance (believed n) separateLook =
        (3/10) * (1 - believed n) := by grind
    have move : (1 - believed (n+1)) * ((n:Rat) + 1 + 2) * chance (believed n) separateLook =
        (3/10) * (1 - believed n) * ((n:Rat) + 3) := by
      rw [← left]
      grind
    rw [move, cv]
    grind

/-- The value that a direct look keeps, however many readers agree. -/
theorem still_needed (n : Nat) : advantageFloor error direct ≤ gain (target n) direct := by
  have h := shared_open n
  exact uniform_lower (e := error) (by unfold Open; decide +kernel)
    ⟨Rat.le_of_lt h.1, Rat.le_of_lt h.2⟩ direct

theorem small_step {price : Rat} (pos : 0 < price) :
    ∃ N : Nat, ∀ n : Nat, N ≤ n → 1 < price * ((n:Rat) + 2) := by
  refine ⟨((1/price).floor + 1).toNat, fun n hn => ?_⟩
  have up : (1/price).floor + 1 ≤ (n : Int) := by omega
  have cast := Rat.intCast_le_intCast.mpr up
  have lt := Rat.lt_floor_add_one (1/price)
  have size : 1/price < (n:Rat) := by
    have e : (((n:Int)) : Rat) = (n:Rat) := rfl
    rw [e] at cast
    grind
  have h := (Rat.div_lt_iff pos).mp size
  grind

/-- **The more a group repeats itself, the less it listens.**  Take any price
below what a direct look keeps being worth.  Once enough readers of the same
photograph have agreed, a group that takes them for separate looks turns the
direct look down at that price, although it is worth more, and stays that way. -/
theorem stops_listening {price : Rat} (pos : 0 < price)
    (fair : price < advantageFloor error direct) :
    ∃ N : Nat, ∀ n : Nat, N ≤ n →
      gain (believed n) direct < price ∧ price < gain (target n) direct := by
  obtain ⟨N, ok⟩ := small_step pos
  refine ⟨N, fun n hn => turns_down (believed_open n) direct ?_
    (by have := still_needed n; grind)⟩
  have h := believed_open n
  have shrink := doubt_shrinks n
  have big := ok n hn
  have two : (0:Rat) < (n:Rat) + 2 := by have : (0:Rat) ≤ n := Rat.natCast_nonneg; grind
  have doubt : 1 - believed n ≤ price := by
    apply Rat.le_of_mul_le_mul_right _ two
    grind
  have r := nonneg_square (1 - believed n)
  unfold risk
  grind

/-- After six readers.  The group believes 99.4% where 89.9% is right.  It puts
the direct look at less than a tenth of a point, where 13.5 points is right.  If
the direct look says no, the group stays above 99%, where 85.6% is right. -/
theorem after_six :
    believed 6 = 117649/118378 ∧ target 6 = 3281/3650 ∧
    gain (believed 6) direct < 1/100000 ∧ 135/100000 < gain (target 6) direct ∧
    99/100 < afterNo (believed 6) direct ∧ afterNo (target 6) direct < 86/100 := by
  decide +kernel

end Unaware
end EmbeddedObservers.Bridge
