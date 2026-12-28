/-!
# A constitution for cooperation: what its rules can and cannot do (D130)

Part V of the series on power and correction. The supplied file has 47 theorems,
kept as stated. The section `Incentive.Speaking` is added. Three questions, and a
fourth:
1. When does a record support the claim "we currently agree"?
2. Can a reader tell whether the rule was followed if records can be hidden?
3. Can following a rule be in a powerful participant's own interest without
   a separate enforcer? Can the very same rule be ignored in equilibrium?
4. What if the review starts only when someone dares to ask for it?

**What the addition proves**, for this small game:
* `Speaking.voice_bound`: if silence counts as "all is well", fair handling can
  only last while gain times the partner's stake is at most what speaking brings
  the partner times the holder's stake, however accurate the review is.
* `Speaking.nothing_for_speaking`: if speaking brings nothing, no temptation is
  withstood at all.
* `Speaking.careful_iff`: the exact two conditions for the convention of the text.
* `Speaking.shut_out`: ending the cooperation after any complaint is as stable
  afterwards as ending it after a confirmed one.
* `Speaking.check_first`: a check that is always done removes the problem, at the
  price of its false reports.

**Known before.** That a stage with more than one stable outcome lets later play
discipline earlier play is standard in the theory of repeated games. No literature
audit has been done, so nothing is claimed to be new.

**Limits.** Two parties, one decision, one later project, deterministic plans,
payoffs and probabilities known to both. Fear, conscience, reputation and outside
protection are not in it. All conclusions are conditional. Nothing here proves a
moral or legal duty.

Core Lean only, no Mathlib.
-/
set_option autoImplicit false
namespace Cooperation

inductive Party where | a | b
  deriving DecidableEq, Repr

namespace Record

/-!
One file concerns one proposed decision. A 'contest' is explicit dissent
from attributing the proposal to both parties. A question, a complaint
about harm or a request for help need not withdraw endorsement. An assent
is an authenticated, voluntary endorsement of the current proposal.
Those classifications are inputs. The program cannot detect coercion.

An earlier assent remains a historical fact. A contest resets both marks
for the purpose of making a NEW joint attribution. An edit changes the
proposal, never the safeguards in the constitution. The process does not
grant, block or adjudicate separate authority to act.
-/
inductive Event where
  | assent (who : Party)
  | contest (who : Party)
  | edit
  | concern (who : Party)
  | answer (who : Party)
  | review
  | act (who : Party) (inBothNames : Bool)
  deriving DecidableEq, Repr
open Event

abbrev Marks := Party → Bool
def blank : Marks := fun _ => false
def joint (m : Marks) : Bool := m .a && m .b

def next (m : Marks) : Event → Marks
  | .assent i => fun j => if i = j then true else m j
  | .contest _ | .edit => blank
  | _ => m

def run (m : Marks) (es : List Event) : Marks := es.foldl next m

theorem append (m : Marks) (x y : List Event) :
    run m (x ++ y) = run (run m x) y := List.foldl_append

theorem contest_effect (m : Marks) (i : Party) :
    run m [contest i] = blank := rfl

theorem can_still_act (m : Marks) (i j : Party) (claim : Bool) :
    joint (run m [contest i,act j claim]) = false := rfl

theorem asking_is_neutral (m : Marks) (i j : Party) :
    run m [concern i,answer j,review] = m := rfl

theorem edited_terms (m : Marks) (tail : List Event) :
    run m (edit :: tail) = run blank tail := rfl

def stable : Event → Prop
  | .contest _ | .edit => False
  | _ => True

/-- No sequence of other acts, responses, reviews or new proposals can
supply an absent person's endorsement. -/
theorem cannot_supply (m : Marks) (i : Party) (es : List Event) (old : m i = false)
    (absent : assent i ∉ es) : run m es i = false := by
  induction es generalizing m with
  | nil => exact old
  | cons e es ih =>
    have ne : assent i ≠ e := fun eq => absent (List.mem_cons.mpr (.inl eq))
    have no : assent i ∉ es := fun mem => absent (List.mem_cons.mpr (.inr mem))
    apply ih (next m e) _ no
    cases e with
    | assent j =>
      have d : j ≠ i := fun same => ne (congrArg assent same.symm)
      simp [next,d,old]
    | contest _ | edit => rfl
    | _ => exact old

theorem after_contest (m : Marks) (i k : Party) (tail : List Event)
    (absent : assent k ∉ tail) : joint (run m (contest i :: tail)) = false := by
  have eq := cannot_supply blank k tail rfl absent
  change joint (run blank tail) = false
  cases k <;> simp [joint,eq]

theorem fresh (m : Marks) (i : Party) (es : List Event)
    (fixed : ∀ e ∈ es, stable e) :
    run m es i = true ↔ m i = true ∨ assent i ∈ es := by
  induction es generalizing m with
  | nil => simp [run]
  | cons e es ih =>
    have good := fixed e (by simp)
    have rest : ∀ d ∈ es, stable d := fun d h => fixed d (List.mem_cons_of_mem _ h)
    change run (next m e) es i = true ↔ _
    rw [ih _ rest]
    cases e with
    | contest _ | edit => exact False.elim good
    | assent j =>
      by_cases h : j = i
      · subst j; simp [next]
      · simp [next,h,Ne.symm h]
    | _ => simp [next]

/-- Characterization for an arbitrary finite suffix after the last contest.
Order of the two new endorsements does not privilege a more powerful role. -/
theorem renew_iff (m : Marks) (i : Party) (es : List Event)
    (fixed : ∀ e ∈ es, stable e) :
    joint (run m (contest i :: es)) = true ↔
      assent .a ∈ es ∧ assent .b ∈ es := by
  change joint (run blank es) = true ↔ _
  rw [joint,Bool.and_eq_true,fresh blank .a es fixed,fresh blank .b es fixed]
  simp [blank]

/-- Audit the state *at the time* of each public attribution. This tests
one safety property only. It is not a test of the truth of the proposal. -/
def bad (m : Marks) : Event → Bool
  | .act _ true => !(joint m)
  | _ => false

def breach (m : Marks) : List Event → Bool
  | [] => false
  | e :: tail => bad m e || breach (next m e) tail

theorem audit_append (m : Marks) (es later : List Event) :
    breach m (es ++ later) = (breach m es || breach (run m es) later) := by
  induction es generalizing m with
  | nil => simp [run,breach]
  | cons e es ih =>
    rw [List.cons_append,breach,breach,ih]
    exact (Bool.or_assoc ..).symm

theorem past_stands (m : Marks) (es later : List Event) (h : breach m es = true) :
    breach m (es ++ later) = true := by rw [audit_append,h]; rfl

theorem later_agreement_cannot_rewrite (m : Marks) (i j : Party) :
    let story := [contest i, act j true, assent .a, assent .b]
    breach m story = true ∧ joint (run m story) = true := by
  exact ⟨rfl,rfl⟩

theorem separate_authority (m : Marks) (i j : Party) :
    breach m [contest i, act j false] = false ∧
    breach m [contest i, act j true] = true := ⟨rfl,rfl⟩

end Record


namespace Witness
open Record Record.Event

/-- A historical audit reads what reached it. There is no assumption
that the team with authority has delivered the entire history. -/
def clean : List Event := [assent .a,assent .b,act .a true]

def disputed : List Event := [assent .a,assent .b,contest .b,act .a true]

def visible : Event → Bool
  | .contest .b => false
  | _ => true

theorem hidden_contest :
    clean.filter visible = disputed.filter visible ∧
    breach blank clean = false ∧ breach blank disputed = true := by
  decide +kernel

/-- A reader of the edited file cannot serve both desiderata. Always
declining to certify is possible, but fails the first one. -/
theorem cannot_audit (judge : List Event → Bool) :
    ¬(judge (clean.filter visible) = false ∧ judge (disputed.filter visible) = true) := by
  rw [hidden_contest.1]
  exact fun h => Bool.false_ne_true (h.1.symm.trans h.2)

/-!
Each route below is a potential way to deliver an authentic, minimal
receipt of this specific contest before a particular decision. A viable
route must be usable by the person in question, given their resources.
A controller may obstruct all routes it controls. It cannot forge evidence.
A receipt establishes that notice was given, not that the allegation is true.
-/

variable {Route : Type}

structure Channel (Route : Type) where
  allowed : Route → Prop
  cost : Route → Nat
  delay : Route → Nat
  blocked : Route → Prop

def usable (c : Channel Route) (money time : Nat) (r : Route) :=
  c.allowed r ∧ c.cost r ≤ money ∧ c.delay r ≤ time ∧ ¬c.blocked r

def delivers (c : Channel Route) (money time : Nat) :=
  ∃ r, usable c money time r

noncomputable def observe (c : Channel Route) (money time : Nat) (challenged : Bool) : Bool := by
  classical
  exact challenged && decide (delivers c money time)

/-- Distinguishing the two cases by the deadline is possible exactly
when at least one route survives the resource and control constraints. -/
theorem distinguish_iff (c : Channel Route) (money time : Nat) :
    (∃ read : Bool → Bool, ∀ b, read (observe c money time b) = b) ↔
      delivers c money time := by
  classical
  constructor
  · rintro ⟨read,h⟩
    apply Classical.byContradiction
    intro no
    have a := h false
    have b := h true
    simp [observe,no] at a b
    exact Bool.false_ne_true (a.symm.trans b)
  · intro yes
    exact ⟨id,fun b => by simp [observe,yes]⟩

/-- Adding routes under the same veto does not help. -/
theorem sole_control (c : Channel Route) (money time : Nat)
    (control : ∀ r, c.allowed r → c.blocked r) :
    ¬delivers c money time := by
  rintro ⟨r,h,_,_,ok⟩
  exact ok (control r h)

/-- An unblocked service among the routes is useless if it cannot be
reached on this budget before the choice is lost. -/
theorem only_nominal (c : Channel Route) (money time : Nat)
    (costly : ∀ r, c.allowed r → ¬c.blocked r → money < c.cost r ∨ time < c.delay r) :
    ¬delivers c money time := by
  rintro ⟨r,h,a,b,ok⟩
  rcases costly r h ok with high|late <;> omega

/-- A route remains usable under a weak increase in resources or time. -/
theorem more_room {c : Channel Route} {money time m t : Nat}
    (can : delivers c money time) (funds : money ≤ m) (window : time ≤ t) :
    delivers c m t := by
  obtain ⟨r,h,a,b,ok⟩ := can
  exact ⟨r,h,Nat.le_trans a funds,Nat.le_trans b window,ok⟩

/-- A third party recognises which story is present without changing the
underlying actions. This example does not require the actor's permission. -/
theorem outside_copy (c : Channel Route) (money time : Nat) (can : delivers c money time) :
    ∃ read : Bool → Bool,
      read (observe c money time false) = breach blank clean ∧
      read (observe c money time true) = breach blank disputed := by
  obtain ⟨read,h⟩ := (distinguish_iff c money time).mpr can
  exact ⟨read,(h false).trans hidden_contest.2.1.symm,(h true).trans hidden_contest.2.2.symm⟩

end Witness

namespace Incentive
/-!
One person has power over the current decision. Both people later have a
free choice over a DIFFERENT, optional project. Attempting it alone costs
effort. Joining together gives a net surplus to each relative to the outside
option, already discounted back to today. No fine, court or police appear.

A public finding concerns the handling of the contested decision, not the
act of objecting. Its probability is p after fair handling and q after
bypass. A finding can be wrong. The decision maker gets an immediate net
benefit g by bypassing. Later actions are simultaneous. No private benefit
from keeping a promise has been added. All payoffs and probabilities are
common knowledge in this example.
-/

structure Project where
  value : Rat
  effort : Rat
  valuable : 0 < value
  costly : 0 < effort

def payoff (j : Project) (mine theirs : Bool) : Rat :=
  if mine then (if theirs then j.value else -j.effort) else 0

def reply (j : Project) (mine theirs : Bool) : Prop :=
  ∀ alt, payoff j alt theirs ≤ payoff j mine theirs

theorem best_iff (j : Project) (mine theirs : Bool) :
    reply j mine theirs ↔ mine = theirs := by
  have v := j.valuable
  have c := j.costly
  cases mine <;> cases theirs <;> simp [reply,payoff] <;> grind

/-- There are two pure continuations. Neither relies on a power to
compel participation. -/
theorem continuation_iff (i j : Project) (a b : Bool) :
    reply i a b ∧ reply j b a ↔ a = b := by
  rw [best_iff,best_iff]
  exact ⟨fun h => h.1,fun e => ⟨e,e.symm⟩⟩

structure Case where
  holder : Project
  partner : Project
  gain : Rat
  p : Rat
  q : Rat
  pValid : 0 ≤ p ∧ p ≤ 1
  qValid : 0 ≤ q ∧ q ≤ 1

inductive Handling where | fair | bypass
  deriving DecidableEq, Repr
open Handling

def flag (c : Case) : Handling → Rat
  | fair => c.p
  | bypass => c.q

def immediate (c : Case) : Handling → Rat
  | fair => 0
  | bypass => c.gain

/-- A plan specifies the next participation choice given the public finding. -/
abbrev Plan := Bool → Bool

def expected (c : Case) (h : Handling) (mine other : Plan) : Rat :=
  immediate c h + (1-flag c h) * payoff c.holder (mine false) (other false)
    + flag c h * payoff c.holder (mine true) (other true)

/-- Pure strategies using the finding as their public reference.
Check best replies after either finding, including zero-probability branches.
The holder can jointly deviate in handling and in both later actions.
The holder knows its past action, but the partner uses only the public
finding. This is a restricted strategy model, not an unrestricted claim
about repeated games, collusion, or private histories. -/
def stable (c : Case) (h : Handling) (mine other : Plan) : Prop :=
  (∀ f, reply c.holder (mine f) (other f) ∧ reply c.partner (other f) (mine f)) ∧
  ∀ d alt, expected c d alt other ≤ expected c h mine other

/-- The strongest deviation against a fixed continuation matches the
other person's action at each public finding. -/
theorem match_best (c : Case) (d : Handling) (alt other : Plan) :
    expected c d alt other ≤ expected c d other other := by
  have hp : 0 ≤ flag c d ∧ flag c d ≤ 1 := by
    cases d with | fair => exact c.pValid | bypass => exact c.qValid
  have hn : 0 ≤ 1-flag c d := by have := hp.2; grind
  have a := (best_iff c.holder (other false) (other false)).mpr rfl (alt false)
  have b := (best_iff c.holder (other true) (other true)).mpr rfl (alt true)
  have u := Rat.mul_le_mul_of_nonneg_left a hn
  have v := Rat.mul_le_mul_of_nonneg_left b hp.1
  unfold expected
  grind

/-- A matched public plan is stable precisely when the holder has no
profitable change of initial handling under matched continuations. -/
theorem stable_iff (c : Case) (h : Handling) (what : Plan) :
    stable c h what what ↔ ∀ d, expected c d what what ≤ expected c h what what := by
  constructor
  · exact fun st d => st.2 d what
  · intro no
    exact ⟨fun _ => (continuation_iff _ _ _ _).mpr rfl,
      fun d alt => Rat.le_trans (match_best c d alt what) (no d)⟩

/-- If review reports bypass, both independently decline the next project.
Otherwise both opt in. This is one possible convention, not a duty. -/
def conditional : Plan := fun finding => !finding
def always : Plan := fun _ => true

theorem conditional_value (c : Case) (d : Handling) :
    expected c d conditional conditional =
      immediate c d + (1-flag c d)*c.holder.value := by
  unfold expected conditional payoff
  simp
  <;> grind

theorem margin (c : Case) :
    expected c fair conditional conditional - expected c bypass conditional conditional =
      (c.q-c.p)*c.holder.value - c.gain := by
  rw [conditional_value,conditional_value]
  unfold immediate flag
  grind

/-- The incentive effect of future cooperation is exactly the difference
in finding probabilities times the value *to the holder of power*. -/
theorem respect_iff (c : Case) :
    stable c fair conditional conditional ↔ c.gain ≤ (c.q-c.p)*c.holder.value := by
  rw [stable_iff]
  have e := margin c
  constructor
  · intro h
    have := h bypass
    grind
  · intro bound d
    cases d with
    | fair => exact Rat.le_refl
    | bypass => grind


theorem match_required {c : Case} {h : Handling} {mine other : Plan}
    (st : stable c h mine other) : mine = other := by
  funext f
  exact (continuation_iff _ _ _ _).mp (st.1 f)

theorem any_margin (c : Case) (plan : Plan) :
    expected c fair plan plan - expected c bypass plan plan =
      (c.q-c.p)*(payoff c.holder (plan false) (plan false) -
        payoff c.holder (plan true) (plan true)) - c.gain := by
  unfold expected immediate flag
  grind

/-- Among pure conventions keyed only to this finding, a reliable finding
(q >= p) makes conditional renewal the strongest incentive possible.
Allowing different plans for the two people does not improve the bound. -/
theorem possible_iff (c : Case) (reliable : c.p ≤ c.q) :
    (∃ mine other : Plan, stable c fair mine other) ↔
      c.gain ≤ (c.q-c.p)*c.holder.value := by
  constructor
  · rintro ⟨mine,other,st⟩
    have e := match_required st
    subst other
    have choice := (stable_iff c fair mine).mp st bypass
    have m := any_margin c mine
    have nn : 0 ≤ c.q - c.p := by grind
    have value := c.holder.valuable
    have diff : payoff c.holder (mine false) (mine false) -
        payoff c.holder (mine true) (mine true) ≤ c.holder.value := by
      cases mine false <;> cases mine true <;> simp [payoff] <;> grind
    have bound := Rat.mul_le_mul_of_nonneg_left diff nn
    grind
  · exact fun h => ⟨conditional,conditional,(respect_iff c).mpr h⟩

/-- Public reaction to an objection alone gives no differential incentive
when the same signal distribution arises under either handling. -/
theorem blind (c : Case) (same : c.p = c.q) (tempting : 0 < c.gain) :
    ¬∃ mine other : Plan, stable c fair mine other := by
  have reliable : c.p ≤ c.q := by grind
  rw [possible_iff c reliable]
  grind

theorem always_value (c : Case) (d : Handling) :
    expected c d always always = immediate c d + c.holder.value := by
  unfold expected payoff always
  simp
  <;> grind

/-- The rules on the page remain unchanged. If both always rejoin, a
profitable shortcut can be taken in a stable outcome at the same parameters.
Even perfect visibility alone does not select the cooperative outcome. -/
theorem ignore_stable (c : Case) (tempting : 0 ≤ c.gain) :
    stable c bypass always always := by
  rw [stable_iff]
  intro d
  rw [always_value,always_value]
  cases d <;> unfold immediate <;> grind

theorem coexist (c : Case) (tempting : 0 < c.gain)
    (bound : c.gain ≤ (c.q-c.p)*c.holder.value) :
    stable c fair conditional conditional ∧ stable c bypass always always :=
  ⟨(respect_iff c).mpr bound,ignore_stable c (Rat.le_of_lt tempting)⟩

/-- Withdrawal after a finding is vulnerable to joint renegotiation.
The theorem above checks unilateral deviations, not coalition resistance. -/
theorem renewal_preferred (i j : Project) :
    payoff i false false < payoff i true true ∧ payoff j false false < payoff j true true :=
  ⟨i.valuable,j.valuable⟩

/-- If both roles can control different decisions, each role has to pass
its own test. Aggregate gains alone cannot substitute for either condition. -/
theorem both_roles (x y : Case) (hx : x.p ≤ x.q) (hy : y.p ≤ y.q) :
    ((∃ a b, stable x fair a b) ∧ (∃ a b, stable y fair a b)) ↔
      x.gain ≤ (x.q-x.p)*x.holder.value ∧ y.gain ≤ (y.q-y.p)*y.holder.value := by
  rw [possible_iff _ hx,possible_iff _ hy]

/-- Holding review and the immediate gain fixed, increasing only the other
party's stake cannot make fair handling stable in this example. -/
theorem only_partner_changes (c : Case) (j : Project) :
    stable {c with partner := j} fair conditional conditional ↔
      stable c fair conditional conditional := by
  rw [respect_iff,respect_iff]

namespace Example

def high : Project := ⟨10,1,by decide +kernel,by decide +kernel⟩
def low : Project := ⟨2,1,by decide +kernel,by decide +kernel⟩
def base : Case :=
  ⟨high,low,3,1/10,7/10, by decide +kernel,by decide +kernel⟩

def reversed : Case := {base with holder := low, partner := high}
def uninformative : Case := {base with q := base.p, qValid := base.pValid}

theorem same_words_two_outcomes :
    stable base fair conditional conditional ∧ stable base bypass always always :=
  coexist base (by decide +kernel) (by decide +kernel)

theorem numbers :
    expected base fair conditional conditional = 9 ∧
    expected base bypass conditional conditional = 6 ∧
    expected reversed fair conditional conditional = 9/5 ∧
    expected reversed bypass conditional conditional = 18/5 ∧
    expected base fair always always = 10 ∧ expected base bypass always always = 13 := by
  decide +kernel

theorem asymmetry :
    (∃ mine other, stable base fair mine other) ∧
    ¬(∃ mine other, stable reversed fair mine other) ∧
    ¬(∃ mine other, stable uninformative fair mine other) := by
  rw [possible_iff base (by decide +kernel),possible_iff reversed (by decide +kernel),
    possible_iff uninformative (by decide +kernel)]
  decide +kernel

end Example

/-! ## Before the relationship begins

The partner chooses whether to expose themselves to this decision. If
they decline, neither the original activity nor the project it enables
takes place and both receive zero. The first activity may benefit the
partner under fair handling and hurt them under bypass. A stable profile
must specify credible continuation play even after an off-path entry.
This additional outside option is not a feature of all relationships.
-/
namespace Entry

def value (c : Case) (benefit : Handling → Rat) (h : Handling)
    (partner holder : Plan) : Rat :=
  benefit h + (1-flag c h)*payoff c.partner (partner false) (holder false)
    + flag c h*payoff c.partner (partner true) (holder true)

def returnIf (enter : Bool) (x : Rat) : Rat := if enter then x else 0

def credible (c : Case) (benefit : Handling → Rat) (enter : Bool)
    (h : Handling) (mine other : Plan) : Prop :=
  stable c h mine other ∧
  ∀ (choice : Bool) (alt : Plan),
    returnIf choice (value c benefit h alt mine) ≤
      returnIf enter (value c benefit h other mine)

theorem partner_best (c : Case) (b : Handling → Rat) (h : Handling) (plan alt : Plan) :
    value c b h alt plan ≤ value c b h plan plan := by
  have hp : 0 ≤ flag c h ∧ flag c h ≤ 1 := by
    cases h with | fair => exact c.pValid | bypass => exact c.qValid
  have hn : 0 ≤ 1-flag c h := by have := hp.2; grind
  have a := (best_iff c.partner (plan false) (plan false)).mpr rfl (alt false)
  have d := (best_iff c.partner (plan true) (plan true)).mpr rfl (alt true)
  have u := Rat.mul_le_mul_of_nonneg_left a hn
  have v := Rat.mul_le_mul_of_nonneg_left d hp.1
  unfold value
  grind

theorem enter_iff (c : Case) (b : Handling → Rat) (h : Handling) (plan : Plan) :
    credible c b true h plan plan ↔
      stable c h plan plan ∧ 0 ≤ value c b h plan plan := by
  constructor
  · intro ok
    exact ⟨ok.1,ok.2 false plan⟩
  · rintro ⟨st,benefit⟩
    refine ⟨st,?_⟩
    intro choice alt
    cases choice with
    | false => exact benefit
    | true => exact partner_best _ _ _ _ _

theorem decline_iff (c : Case) (b : Handling → Rat) (h : Handling) (plan : Plan) :
    credible c b false h plan plan ↔
      stable c h plan plan ∧ value c b h plan plan ≤ 0 := by
  constructor
  · intro ok
    exact ⟨ok.1,ok.2 true plan⟩
  · rintro ⟨st,cost⟩
    refine ⟨st,?_⟩
    intro choice alt
    cases choice with
    | false => exact Rat.le_refl
    | true => exact Rat.le_trans (partner_best _ _ _ _ _) cost

/-- Two separate inequalities must hold for voluntary entry and fair
handling under the conditional plan. -/
theorem cooperation_iff (c : Case) (b : Handling → Rat) :
    credible c b true fair conditional conditional ↔
      c.gain ≤ (c.q-c.p)*c.holder.value ∧
      0 ≤ b fair + (1-c.p)*c.partner.value := by
  have eq : value c b fair conditional conditional =
      b fair + (1-c.p)*c.partner.value := by
    unfold value flag conditional payoff
    simp
    <;> grind
  rw [enter_iff,respect_iff,eq]

open Example

def stakes : Handling → Rat
  | fair => 1
  | bypass => -4

theorem figures :
    value base stakes fair conditional conditional = 14/5 ∧
    value base stakes bypass always always = -2 ∧
    expected base fair conditional conditional = 9 := by decide +kernel

/-- Same feasible actions, probabilities and payoffs in both profiles.
In one, entry and fair handling occur. In the other, entry is declined
because bypass is anticipated. Bypass in the latter is off the path. -/
theorem two_futures :
    credible base stakes true fair conditional conditional ∧
    credible base stakes false bypass always always ∧
    ¬credible base stakes true bypass always always ∧
    ¬credible base stakes false fair conditional conditional := by
  have st := same_words_two_outcomes
  rw [enter_iff,decline_iff,enter_iff,decline_iff,figures.1,figures.2.1]
  exact ⟨⟨st.1,by decide +kernel⟩,⟨st.2,by decide +kernel⟩,
    fun h => (by decide +kernel : ¬(0:Rat) ≤ -2) h.2,
    fun h => (by decide +kernel : ¬(14:Rat)/5 ≤ 0) h.2⟩

theorem both_benefit_from_entry :
    0 < expected base fair conditional conditional ∧
    0 < value base stakes fair conditional conditional := by decide +kernel

end Entry

/-! ## If someone has to speak first

Added to the supplied file. Above, the review simply happens. Here it starts
only if the partner raises a concern, and the partner decides that knowing how
they were treated. What speaking brings them today, repair minus trouble, is
`r`. Afterwards everyone sees one of three things: silence, a review that found
nothing, or a review that reported a bypass. Both then choose about the next
project, as before. All other assumptions of the model stay.
-/
namespace Speaking

inductive Seen where | silence | clear | found
  deriving DecidableEq, Repr
open Seen

/-- What someone does about the next project after each thing they may see. -/
abbrev Course := Seen → Bool
/-- Whether the partner speaks, given how they were treated. -/
abbrev Voice := Handling → Bool

def later (c : Case) (h : Handling) (j : Project) (mine theirs : Course) (speak : Bool) : Rat :=
  if speak then
    (1-flag c h)*payoff j (mine clear) (theirs clear) + flag c h*payoff j (mine found) (theirs found)
  else payoff j (mine silence) (theirs silence)

def partnerGets (c : Case) (r : Handling → Rat) (h : Handling) (mine theirs : Course)
    (speak : Bool) : Rat :=
  (if speak then r h else 0) + later c h c.partner mine theirs speak

def holderGets (c : Case) (h : Handling) (mine theirs : Course) (speak : Bool) : Rat :=
  immediate c h + later c h c.holder mine theirs speak

/-- Nobody gains by a change of their own, not even one that combines today's
choice with a different answer about the next project. Fair handling results. -/
def Holds (c : Case) (r : Handling → Rat) (mine other : Course) (voice : Voice) : Prop :=
  (∀ s, reply c.holder (mine s) (other s) ∧ reply c.partner (other s) (mine s)) ∧
  (∀ h speak alt, partnerGets c r h alt mine speak ≤ partnerGets c r h other mine (voice h)) ∧
  ∀ h alt, holderGets c h alt other (voice h) ≤ holderGets c fair mine other (voice fair)

theorem flag_range (c : Case) (h : Handling) : 0 ≤ flag c h ∧ flag c h ≤ 1 := by
  cases h with | fair => exact c.pValid | bypass => exact c.qValid

theorem later_best (c : Case) (h : Handling) (j : Project) (alt plan : Course) (speak : Bool) :
    later c h j alt plan speak ≤ later c h j plan plan speak := by
  have hp := flag_range c h
  have hn : 0 ≤ 1-flag c h := by have := hp.2; grind
  have best (s : Seen) := (best_iff j (plan s) (plan s)).mpr rfl (alt s)
  have u := Rat.mul_le_mul_of_nonneg_left (best clear) hn
  have v := Rat.mul_le_mul_of_nonneg_left (best found) hp.1
  have w := best silence
  unfold later
  cases speak <;> simp <;> grind

theorem same_course {c : Case} {r : Handling → Rat} {mine other : Course} {voice : Voice}
    (st : Holds c r mine other voice) : mine = other :=
  funext fun s => (continuation_iff _ _ _ _).mp (st.1 s)

/-- With one shared course, only two questions are left: does the partner speak
when that is best for them, and does the holder then prefer fair handling? -/
theorem holds_iff (c : Case) (r : Handling → Rat) (plan : Course) (voice : Voice) :
    Holds c r plan plan voice ↔
      (∀ h speak, partnerGets c r h plan plan speak ≤ partnerGets c r h plan plan (voice h)) ∧
      holderGets c bypass plan plan (voice bypass) ≤ holderGets c fair plan plan (voice fair) := by
  constructor
  · exact fun st => ⟨fun h speak => st.2.1 h speak plan, st.2.2 bypass plan⟩
  · rintro ⟨speaks,fairer⟩
    refine ⟨fun _ => (continuation_iff _ _ _ _).mpr rfl, fun h speak alt => ?_, fun h alt => ?_⟩
    · have a := later_best c h c.partner alt plan speak
      have b := speaks h speak
      unfold partnerGets at *
      grind
    · have a := later_best c h c.holder alt plan (voice h)
      cases h with
      | fair => unfold holderGets; grind
      | bypass => unfold holderGets at *; grind

def share (c : Case) (h : Handling) (plan : Course) (speak : Bool) : Rat :=
  if speak then (1-flag c h)*(if plan clear then 1 else 0) + flag c h*(if plan found then 1 else 0)
  else if plan silence then 1 else 0

/-- Both lose the same share of the next project. Only its worth differs. -/
theorem later_share (c : Case) (h : Handling) (j : Project) (plan : Course) (speak : Bool) :
    later c h j plan plan speak = share c h plan speak * j.value := by
  unfold later share payoff
  cases speak <;> cases plan silence <;> cases plan clear <;> cases plan found <;> simp <;> grind

theorem share_range (c : Case) (h : Handling) (plan : Course) (speak : Bool) :
    0 ≤ share c h plan speak ∧ share c h plan speak ≤ 1 := by
  have hp := flag_range c h
  unfold share
  cases speak <;> cases plan silence <;> cases plan clear <;> cases plan found <;> simp <;> grind

/-- **The limit set by what speaking is worth.** If silence counts as "all is
well", no course supports fair handling beyond this bound, however accurate
the review is. `g*W ≤ r*V`: the temptation times what the partner stands to
lose, against what speaking brings the partner times what the holder can lose. -/
theorem voice_bound {c : Case} {r : Handling → Rat} {mine other : Course} {voice : Voice}
    (st : Holds c r mine other voice) (tempting : 0 < c.gain) (accepted : mine silence = true) :
    c.gain * c.partner.value ≤ r bypass * c.holder.value := by
  have e := same_course st
  subst e
  obtain ⟨speaks,fairer⟩ := (holds_iff c r mine voice).mp st
  have quiet := speaks bypass false
  unfold partnerGets at quiet
  unfold holderGets at fairer
  rw [later_share,later_share] at quiet fairer
  have top := (share_range c fair mine (voice fair)).2
  have V := c.holder.valuable
  have W := c.partner.valuable
  have full : share c bypass mine false = 1 := by simp [share,accepted]
  rw [full] at quiet
  have cap := Rat.mul_le_mul_of_nonneg_right top (Rat.le_of_lt V)
  have i1 : immediate c bypass = c.gain := rfl
  have i2 : immediate c fair = 0 := rfl
  rw [i1,i2] at fairer
  cases spoke : voice bypass with
  | false =>
    rw [spoke,full] at fairer
    grind
  | true =>
    rw [spoke] at quiet fairer
    simp at quiet
    generalize share c bypass mine true = x at *
    have a : c.gain ≤ (1-x)*c.holder.value := by grind
    have b : (1-x)*c.partner.value ≤ r bypass := by grind
    have a' := Rat.mul_le_mul_of_nonneg_right a (Rat.le_of_lt W)
    have b' := Rat.mul_le_mul_of_nonneg_right b (Rat.le_of_lt V)
    grind

/-- If speaking brings the partner nothing today and silence counts as "all is
well", nothing in this model keeps a tempted holder fair. -/
theorem nothing_for_speaking (c : Case) (r : Handling → Rat) (tempting : 0 < c.gain)
    (nothing : r bypass ≤ 0) :
    ¬∃ mine other voice, mine silence = true ∧ Holds c r mine other voice := by
  rintro ⟨mine,other,voice,accepted,st⟩
  have bound := voice_bound st tempting accepted
  have a := Rat.mul_pos tempting c.partner.valuable
  have b := Rat.mul_le_mul_of_nonneg_right nothing (Rat.le_of_lt c.holder.valuable)
  grind

/-- The convention of the text: go on, unless a bypass was reported. -/
def careful : Course := fun s => match s with | found => false | _ => true

/-- Under that convention a confirmed concern also costs the one who raised it
the next project. They speak only if that is made good. -/
theorem speaks_iff (c : Case) (r : Handling → Rat) (h : Handling) :
    partnerGets c r h careful careful false ≤ partnerGets c r h careful careful true ↔
      flag c h * c.partner.value ≤ r h := by
  unfold partnerGets
  rw [later_share,later_share]
  simp [share,careful]
  constructor <;> intro x <;> grind

/-- **Two conditions, not one.** With nothing to gain from a complaint after
fair handling, the convention keeps a tempted holder fair exactly when the
review can cost the holder enough and speaking is made good to the partner. -/
theorem careful_iff (c : Case) (r : Handling → Rat) (tempting : 0 < c.gain)
    (honest : r fair ≤ c.p * c.partner.value) :
    (∃ voice, Holds c r careful careful voice) ↔
      c.q * c.partner.value ≤ r bypass ∧ c.gain ≤ c.q * c.holder.value := by
  have V := c.holder.valuable
  have key (h : Handling) := speaks_iff c r h
  have i1 : immediate c bypass = c.gain := rfl
  have i2 : immediate c fair = 0 := rfl
  have f1 : flag c bypass = c.q := rfl
  have f2 : flag c fair = c.p := rfl
  constructor
  · rintro ⟨voice,st⟩
    obtain ⟨speaks,fairer⟩ := (holds_iff c r careful voice).mp st
    have top := (share_range c fair careful (voice fair)).2
    have cap := Rat.mul_le_mul_of_nonneg_right top (Rat.le_of_lt V)
    unfold holderGets at fairer
    rw [later_share,later_share,i1,i2] at fairer
    cases spoke : voice bypass with
    | false =>
      rw [spoke] at fairer
      simp [share,careful] at fairer cap
      grind
    | true =>
      have s := speaks bypass false
      rw [spoke] at s fairer
      refine ⟨f1 ▸ (key bypass).mp s, ?_⟩
      have x : share c bypass careful true = 1 - c.q := by simp [share,careful,flag]; try grind
      rw [x] at fairer
      grind
  · rintro ⟨made,enough⟩
    refine ⟨fun h => match h with | fair => false | bypass => true, (holds_iff ..).mpr ⟨?_,?_⟩⟩
    · intro h speak
      cases h with
      | bypass =>
        cases speak with
        | false => exact (key bypass).mpr made
        | true => exact Rat.le_refl
      | fair =>
        cases speak with
        | false => exact Rat.le_refl
        | true =>
          unfold partnerGets
          rw [later_share,later_share]
          simp [share,careful,f2]
          grind
    · unfold holderGets
      rw [later_share,later_share,i1,i2]
      simp [share,careful,f1]
      grind

/-- Ending the cooperation whenever a concern is raised. -/
def shutOut : Course := fun s => match s with | silence => true | _ => false

/-- **The freedom to leave can be used as a punishment.** This course is as
stable afterwards as the careful one: nobody can do better alone. Under it,
speaking costs the partner the whole next project, right or wrong. -/
theorem shut_out (c : Case) (r : Handling → Rat) (h : Handling) :
    (∀ s, reply c.holder (shutOut s) (shutOut s) ∧ reply c.partner (shutOut s) (shutOut s)) ∧
    (partnerGets c r h shutOut shutOut false ≤ partnerGets c r h shutOut shutOut true ↔
      c.partner.value ≤ r h) := by
  refine ⟨fun _ => (continuation_iff _ _ _ _).mpr rfl, ?_⟩
  unfold partnerGets
  rw [later_share,later_share]
  simp [share,shutOut]
  try grind

/-- Going on only after a check has been done, whether or not anyone complains. -/
def checkFirst : Course := fun s => match s with | clear => true | _ => false

/-- **A check that waits for nobody's courage.** If neither goes on before a
check has been done, asking for one costs nothing, even if it brings nothing.
The supplied condition returns, false reports included. -/
theorem check_first (c : Case) (r : Handling → Rat) (free : ∀ h, 0 ≤ r h) :
    Holds c r checkFirst checkFirst (fun _ => true) ↔ c.gain ≤ (c.q-c.p)*c.holder.value := by
  rw [holds_iff]
  have i1 : immediate c bypass = c.gain := rfl
  have i2 : immediate c fair = 0 := rfl
  have speaks : ∀ h speak, partnerGets c r h checkFirst checkFirst speak ≤
      partnerGets c r h checkFirst checkFirst true := by
    intro h speak
    cases speak with
    | true => exact Rat.le_refl
    | false =>
      unfold partnerGets
      rw [later_share,later_share]
      have a := (share_range c h checkFirst true).1
      have b := Rat.mul_nonneg a (Rat.le_of_lt c.partner.valuable)
      have z : share c h checkFirst false = 0 := by simp [share,checkFirst]
      rw [z]
      have := free h
      grind
  unfold holderGets
  rw [later_share,later_share,i1,i2]
  simp only [share,checkFirst,flag]
  constructor
  · intro x; have := x.2; simp at this; grind
  · intro x; exact ⟨speaks,by simp; grind⟩

open Example

/-- What speaking brings the partner, only after a bypass. -/
def repair (x : Rat) : Handling → Rat
  | fair => 0
  | bypass => x

/-- The worked example again, with a holder tempted by 3 and a review that
notices a bypass seven times in ten. Without repair nobody speaks and the
holder does not stay fair. Repair worth 1.4 is exactly enough. A check that is
always done works without any repair. -/
theorem worked :
    (¬∃ mine other voice, mine silence = true ∧ Holds base (repair 0) mine other voice) ∧
    (∀ x, (∃ voice, Holds base (repair x) careful careful voice) ↔ 7/5 ≤ x) ∧
    Holds base (repair 0) checkFirst checkFirst (fun _ => true) := by
  refine ⟨nothing_for_speaking _ _ (by decide +kernel) (by decide +kernel), fun x => ?_, ?_⟩
  · rw [careful_iff base (repair x) (by decide +kernel) (by show (0:Rat) ≤ _; decide +kernel)]
    have a : base.q * base.partner.value = 7/5 := by decide +kernel
    have b : base.gain ≤ base.q * base.holder.value := by decide +kernel
    rw [a]
    exact ⟨fun h => h.1,fun h => ⟨h,b⟩⟩
  · exact (check_first _ _ (fun h => by cases h <;> decide +kernel)).mpr (by decide +kernel)

end Speaking

end Incentive
end Cooperation
