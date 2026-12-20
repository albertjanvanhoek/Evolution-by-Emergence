/-!
# Reflective doubt (D103)

Three tests. Do reports oppose one another on the same question? Did my
own answer match a later check? Which reading rules still fit the checks?
All answers here are Boolean. A check is an input, never a proof of truth.
A scope fixes the referent, the time the claim is about and the question.
-/

namespace CumulativeAccessibility.ReflectiveDoubt

/-! ## Reports and truth -/

/-- Flags for reports supporting and opposing one proposition. Neither
flag asserts the proposition. This is the information part of a four-state
account. We do not change Lean's logic. -/
structure Evidence where
  pro : Bool
  con : Bool
  deriving DecidableEq, Repr

def conflict (e : Evidence) : Bool := e.pro && e.con
def balance (e : Evidence) : Int := (e.pro.toNat : Int) - (e.con.toNat : Int)

def ignorance : Evidence := ⟨false, false⟩
def clash : Evidence := ⟨true, true⟩

theorem reports_can_conflict (p : Prop) :
    (∃ e, conflict e = true) ∧ ¬ (p ∧ ¬p) :=
  ⟨⟨clash, rfl⟩, fun h => h.2 h.1⟩

/-- Pooling across questions can manufacture a conflict. -/
theorem scope_witness :
    ∃ reports : Bool → Evidence,
      (∀ q, conflict (reports q) = false) ∧
      (reports true).pro = true ∧ (reports false).con = true := by
  refine ⟨fun q => ⟨q, !q⟩, ?_, rfl, rfl⟩
  intro q
  cases q <;> rfl

theorem balance_loses_conflict :
    balance ignorance = balance clash ∧
    ¬ ∃ detect : Int → Bool, ∀ e, detect (balance e) = conflict e := by
  refine ⟨rfl, ?_⟩
  rintro ⟨detect, h⟩
  have contra : false = true := (h ignorance).symm.trans (h clash)
  contradiction

/-- With the balance already available, one more bit suffices. -/
def restore (b : Int) (both : Bool) : Evidence :=
  ⟨decide (0 < b) || both, decide (b < 0) || both⟩

theorem balance_with_flag (e : Evidence) :
    restore (balance e) (conflict e) = e := by
  rcases e with ⟨a,b⟩
  cases a <;> cases b <;> rfl

/-! ## Monitoring a past answer -/

/-- The check arrives *after* the record has been made. Every record must
work with either possible result. The target is mismatch, not truth. -/
def CanReview {X M : Type} (answer : X → Bool) (keep : X → M) : Prop :=
  ∃ monitor : M → Bool → Bool, ∀ x y, monitor (keep x) y = (answer x != y)

/-- No particular representation of the old answer is required. Applying
the monitor to a hypothetical false check extracts that answer. -/
theorem review_iff_recover {X M : Type} (answer : X → Bool) (keep : X → M) :
    CanReview answer keep ↔ ∃ read : M → Bool, ∀ x, read (keep x) = answer x := by
  constructor
  · rintro ⟨monitor, h⟩
    refine ⟨fun m => monitor m false, fun x => ?_⟩
    change monitor (keep x) false = _
    rw [h]
    cases answer x <;> rfl
  · rintro ⟨read, h⟩
    exact ⟨fun m y => read m != y, fun x y => congrArg (· != y) (h x)⟩

/-- If only checks equal to the old answer are allowed, a constant
monitor passes despite retaining nothing. This tests the quantifier above. -/
theorem restricted_check_witness :
    (∃ f : Unit → Bool → Bool, ∀ a : Bool, f () a = (a != a)) ∧
    ¬ CanReview (fun a : Bool => a) (fun _ => ()) := by
  refine ⟨⟨fun _ _ => false, fun a => by cases a <;> rfl⟩, ?_⟩
  intro h
  obtain ⟨read, hr⟩ := (review_iff_recover _ _).mp h
  exact Bool.noConfusion ((hr false).symm.trans (hr true))

/-- Each bit controls access to one input. An absent input always sends
zero. The decoder may be any Boolean function of the two received bits. -/
abbrev Access := Bool × Bool
abbrev Task := Bool → Bool → Bool

def computes (m : Access) (task : Task) : Prop :=
  ∃ f : Task, ∀ a y : Bool, f (m.1 && a) (m.2 && y) = task a y

def mismatch (old check : Bool) : Bool := old != check

theorem comparator_iff (m : Access) :
    computes m mismatch ↔ m = (true, true) := by
  constructor
  · rintro ⟨f, h⟩
    rcases m with ⟨a,b⟩
    cases a
    · exact False.elim (Bool.noConfusion ((h false false).symm.trans (h true false)))
    cases b
    · exact False.elim (Bool.noConfusion ((h false false).symm.trans (h false true)))
    rfl
  · rintro rfl
    exact ⟨fun a y => a != y, fun _ _ => rfl⟩

/-- Same access test, different question. Here the inputs are two reports
about one proposition, rather than a prediction and a later check. -/
theorem conflict_detector_iff (m : Access) :
    computes m (· && ·) ↔ m = (true, true) := by
  constructor
  · rintro ⟨f, h⟩
    rcases m with ⟨a,b⟩
    cases a
    · exact False.elim (Bool.noConfusion ((h false true).symm.trans (h true true)))
    cases b
    · exact False.elim (Bool.noConfusion ((h true false).symm.trans (h true true)))
    rfl
  · rintro rfl
    exact ⟨(· && ·), fun _ _ => rfl⟩

/-! ## A network that can revise its reader

Two named routes carry Boolean recommendations on each case. Each has
one retained enable bit. When both are enabled the left route is preferred.
If neither is enabled the reader abstains. A checked case stores the two
predictions as they were before the outcome arrived.
-/

inductive Side | left | right deriving DecidableEq, Repr
open Side
abbrev Votes := Side → Bool
abbrev Gates := Side → Bool

def pair (l r : Bool) : Votes
  | left => l
  | right => r

def evidence (v : Votes) : Evidence :=
  ⟨v left || v right, !v left || !v right⟩

theorem conflict_iff_disagree (v : Votes) :
    conflict (evidence v) = (v left != v right) := by
  unfold evidence conflict
  cases v left <;> cases v right <;> rfl

/-- Opposite assignments to the two sources give the very same evidence
flags. A reader preferring the left source gives opposite answers. -/
theorem anonymous_reports_lose_review :
    evidence (pair true false) = evidence (pair false true) ∧
    ¬ CanReview (fun v : Votes => v left) evidence := by
  refine ⟨rfl, ?_⟩
  intro h
  obtain ⟨read, hr⟩ := (review_iff_recover _ _).mp h
  exact Bool.noConfusion ((hr (pair false true)).symm.trans (hr (pair true false)))

structure Check where
  votes : Votes
  outcome : Bool

def select (g : Gates) : Option Side :=
  if g left then some left else if g right then some right else none

def answer (g : Gates) (v : Votes) : Option Bool := (select g).map v

/-- All four combinations occur with the initial left preference.
Conflict is neither necessary nor sufficient for the old answer to fail. -/
theorem conflict_and_mismatch (opposed wrong : Bool) :
    ∃ c : Check, conflict (evidence c.votes) = opposed ∧
      answer (pair true true) c.votes = some true ∧ mismatch true c.outcome = wrong := by
  refine ⟨⟨pair true (!opposed), !wrong⟩, ?_⟩
  cases opposed <;> cases wrong <;> decide

/-- Each route feeds its own stored prediction into the same comparator.
We expose the comparator output for an intervention in transfer_witness. -/
def updateWith (flag : Task) (g : Gates) (c : Check) : Gates :=
  fun s => g s && !(flag (c.votes s) c.outcome)

/-- A mismatch disables a route irreversibly. Only appropriate for exact checks. -/
def revise := updateWith mismatch

theorem selected_route_disabled_iff (g : Gates) (c : Check) (s : Side)
    (chosen : select g = some s) :
    revise g c s = false ↔ answer g c.votes ≠ some c.outcome := by
  have live : g s = true := by
    unfold select at chosen
    split at chosen
    · rename_i h
      cases chosen
      exact h
    · split at chosen
      · rename_i h
        cases chosen
        exact h
      · contradiction
  simp [answer, chosen, revise, updateWith, mismatch, live]

/-- At rest the two retained bits suffice. This definition from a log
gives the specification. The next theorem gives an online implementation. -/
def enabled (history : List Check) : Gates :=
  fun s => history.all fun c => c.votes s == c.outcome

theorem append_check (history : List Check) (c : Check) :
    enabled (history ++ [c]) = revise (enabled history) c := by
  funext s
  simp [enabled, revise, updateWith, mismatch, List.all_append]
  cases c.votes s <;> cases c.outcome <;> rfl

theorem survives_iff (history : List Check) (s : Side) :
    enabled history s = true ↔ ∀ c ∈ history, c.votes s = c.outcome := by
  simp [enabled, List.all_eq_true]

def testedDifference (history : List Check) : Prop :=
  ∃ c ∈ history, c.votes left ≠ c.votes right

/-- Exactly one survivor iff the checks fit some route and include a
disagreement. Empty and inconsistent histories are both allowed. -/
theorem identified_iff (h : List Check) :
    enabled h left ≠ enabled h right ↔
      (∃ s, enabled h s = true) ∧ testedDifference h := by
  constructor
  · intro diff
    constructor
    · cases hl : enabled h left with
      | true => exact ⟨left, hl⟩
      | false =>
        cases hr : enabled h right with
        | true => exact ⟨right, hr⟩
        | false => exact (diff (hl.trans hr.symm)).elim
    · apply Classical.byContradiction
      intro noDiff
      have agree : ∀ c ∈ h, c.votes left = c.votes right := by
        intro c mem
        exact Decidable.of_not_not fun ne => noDiff ⟨c, mem, ne⟩
      apply diff
      rw [Bool.eq_iff_iff, survives_iff, survives_iff]
      exact ⟨fun f c mem => (agree c mem).symm.trans (f c mem),
             fun f c mem => (agree c mem).trans (f c mem)⟩
  · rintro ⟨⟨s, ok⟩, c, mem, split⟩ eq
    have both : enabled h left = true ∧ enabled h right = true := by
      cases s
      · exact ⟨ok, eq.symm.trans ok⟩
      · exact ⟨eq.trans ok, ok⟩
    exact split (((survives_iff h left).mp both.1 c mem).trans
      ((survives_iff h right).mp both.2 c mem).symm)

/-- Transfer is conditional. If a fixed source is right on all checked
cases, one checked difference selects it. On a fresh case we follow it.
Correctness on that case still requires that source to be right there. -/
theorem follows_survivor (h : List Check) (s : Side)
    (fits : ∀ c ∈ h, c.votes s = c.outcome) (test : testedDifference h) (v : Votes) :
    answer (enabled h) v = some (v s) := by
  have ok := (survives_iff h s).mpr fits
  have diff := (identified_iff h).mpr ⟨⟨s, ok⟩, test⟩
  cases s
  · simp [answer, select, ok]
  · have off : enabled h left = false := by
      cases hl : enabled h left
      · rfl
      · exact (diff (hl.trans ok.symm)).elim
    simp [answer, select, ok, off]

/-- From both routes enabled, an actual reversal on the next case has
three necessary and sufficient conditions. Abstention is not a reversal. -/
theorem reversal_iff (c : Check) (later : Votes) :
    answer (revise (enabled []) c) later = some (!later left) ↔
      c.votes left ≠ c.outcome ∧ c.votes right = c.outcome ∧
      later left ≠ later right := by
  unfold answer select revise enabled updateWith mismatch
  simp only [List.all_nil, Bool.true_and]
  cases c.votes left <;> cases c.votes right <;> cases c.outcome <;>
    cases hl : later left <;> cases hr : later right <;> simp [hl, hr]

/-- Fixed past input, opposite possible checks, and a fresh input with the
votes reversed. The new answer follows a source rather than copying the label. -/
theorem transfer_witness :
    let first := pair true false
    let later := pair false true
    conflict (evidence first) = true ∧
    answer (enabled []) first = some true ∧
    answer (enabled []) later = some false ∧
    answer (enabled [⟨first, false⟩]) later = some true ∧
    answer (enabled [⟨first, true⟩]) later = some false ∧
    answer (revise (enabled []) ⟨first, false⟩) later = some true ∧
    answer (updateWith (fun _ _ => false) (enabled []) ⟨first, false⟩) later =
      some false := by decide

/-- Agreement can hide joint error. With this irreversible rule, even a
later contrary check cannot reopen a disabled route. -/
theorem failure_witness :
    let a : Check := ⟨pair true true, false⟩
    let b : Check := ⟨pair true false, false⟩
    let c : Check := ⟨pair true false, true⟩
    conflict (evidence a.votes) = false ∧
    select (enabled [a]) = none ∧
    select (enabled [b]) = some right ∧
    select (enabled [b,c]) = none := by decide

end CumulativeAccessibility.ReflectiveDoubt
