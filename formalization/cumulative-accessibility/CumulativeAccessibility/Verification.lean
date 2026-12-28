/-!
# The need for verification (D127)

Every report may get through and everyone may be honest, and still the people
comparing the reports can all be mistaken.  When does one more check help?  This
opens part III of the series on power and correction, before
`IndependentCollaborators` (D126).  The note is
`research/power-and-correction/README.md`.

**What it proves.**
* `Records.limit`, `Records.reprocessing`, `Records.complete_check`: a question is
  settled by a record exactly when no two possible worlds share that record and
  need different answers.  Thinking longer about the same record does not change
  that; a new check does if it separates every such pair.
* `gain_iff`: a report lowers the expected squared error of the group's estimate
  exactly when, given all the group already knows, it is more likely under one
  answer than under the other.
* `finite_uncertainty`, `next_check`: if every report is possible under either
  answer, doubt never disappears.
* `heard_iff`: a check is worth nothing when the replies that get through do not
  depend on what was found.
* `budget`, `price_bound`: all checks together can remove at most a quarter of a
  unit of error on one question, so one question cannot pay for endless checks.

**An addition (section 7): when the group misjudges the check.**
* `misjudged`, `trusting_le`: what misjudging costs.
* `helps_iff`: if the group moves its estimate k times as far as the evidence
  warrants, after either answer, a useful report helps exactly when 0 < k < 2.
* `echo_harms`: an echo taken for a fresh look always does harm on average.
* `Example.overtrust`: a check with real information can do harm too, when the
  group overrates its independence.

**Known before.**  That free information never has negative expected value for
someone who updates correctly is due to L. J. Savage and I. J. Good (Good 1967, On
the Principle of Total Evidence; stated in P. R. Graves 1989, The Total Evidence
Theorem for Probability Kinematics).  `Records.limit` is close to
`ModelOfLargerReality.inside_view_cannot_settle`.  No literature audit has been
done, so nothing is claimed to be new.

**Limits.**  One yes-or-no question.  The value of a check is measured in squared
error of a probability; a group that only wants a verdict can have no reason to
pay for a check that will not change it (`Example.same_verdict`).  Sections 2 to 6
assume that the conditional probabilities are known and right.  That every
observer can be wrong is a premise, not a result.

Core Lean only, no Mathlib.
-/

set_option autoImplicit false
namespace CumulativeAccessibility.Verification

/-! ## 1. The limits of the information already held

A record can include the entire transcript, any stored observations and
all earlier reasoning. A gap is a distinction that matters for this question
and is absent from that record. This definition concerns information even
if computation is free and the listener has no memory bound.
-/
namespace Records

variable {W H Y : Type}

def Gap (record : W → H) (truth : W → Bool) : Prop :=
  ∃ u v, record u = record v ∧ truth u ≠ truth v

def Settled (record : W → H) (truth : W → Bool) : Prop :=
  ∃ rule : H → Bool, ∀ w, rule (record w) = truth w

theorem limit (record : W → H) (truth : W → Bool) :
    Settled record truth ↔ ¬Gap record truth := by
  constructor
  · rintro ⟨rule, ok⟩ ⟨u,v,same,diff⟩
    exact diff ((ok u).symm.trans ((congrArg rule same).trans (ok v)))
  · intro no
    classical
    refine ⟨fun h => decide (∃ w, record w = h ∧ truth w = true), ?_⟩
    intro w
    cases e : truth w with
    | true => exact decide_eq_true ⟨w,rfl,e⟩
    | false =>
      apply decide_eq_false
      rintro ⟨v, eq, hit⟩
      exact no ⟨v, w, eq, by rw [hit,e]; decide⟩

/-- A new calculation on the old evidence may make an answer accessible
to a bounded reasoner. It cannot remove a gap in this information model. -/
theorem reprocessing {record : W → H} {truth : W → Bool} (gap : Gap record truth)
    (derived : H → Y) : Gap (fun w => (record w, derived (record w))) truth := by
  obtain ⟨u,v,eq,diff⟩ := gap
  exact ⟨u,v,by simp [eq],diff⟩

/-- A new test settles the question exactly when it separates *all*
remaining pairs that require different answers. -/
theorem complete_check (record : W → H) (check : W → Y) (truth : W → Bool) :
    Settled (fun w => (record w, check w)) truth ↔
      ∀ u v, record u = record v → truth u ≠ truth v → check u ≠ check v := by
  rw [limit]
  constructor
  · intro no u v eq diff same
    exact no ⟨u,v,Prod.ext eq same,diff⟩
  · rintro split ⟨u,v,pair,diff⟩
    exact split u v (congrArg Prod.fst pair) diff (congrArg Prod.snd pair)

/-- Individual uncertainty does not entail joint uncertainty. Each party
holds a bit and the question is whether they differ. -/
theorem two_can_settle :
    let truth := fun w : Bool × Bool => xor w.1 w.2
    Gap Prod.fst truth ∧ Gap Prod.snd truth ∧ Settled id truth := by
  exact ⟨⟨(false,false),(false,true),rfl,by decide⟩,
    ⟨(false,false),(true,false),rfl,by decide⟩, ⟨fun p => xor p.1 p.2, fun _ => rfl⟩⟩

end Records

/-! ## 2. What is gained by consulting a fallible observer?

p is the probability of the claim conditional on the entire current record.
A forecast x is scored against the actual outcome by squared error. The
identity below proves that reporting p minimizes the conditional expected
loss. No reward is assumed for novelty, disagreement or agreement.
-/

def Open (p : Rat) : Prop := 0 < p ∧ p < 1

def mix (w x y : Rat) := w*x + (1-w)*y

def loss (p x : Rat) := mix p ((1-x)*(1-x)) (x*x)

def risk (p : Rat) := p*(1-p)

theorem loss_identity (p x : Rat) : loss p x = risk p + (x-p)*(x-p) := by
  unfold loss mix risk
  grind

theorem square_pos {x : Rat} (h : x ≠ 0) : 0 < x*x := by
  by_cases a : 0 < x
  · exact Rat.mul_pos a a
  · have g : 0 < -x := by grind
    have := Rat.mul_pos g g
    grind

theorem truthful (p : Rat) : loss p p = risk p := by
  rw [loss_identity]
  grind

theorem unique_best {p x : Rat} (h : x ≠ p) : loss p p < loss p x := by
  rw [truthful, loss_identity]
  have g := square_pos (x := x-p) (by grind)
  grind

theorem risk_range {p : Rat} (h : Open p) : 0 < risk p ∧ risk p ≤ 1/4 := by
  have pos := Rat.mul_pos h.1 (show 0 < 1-p by unfold Open at h; grind)
  have sq : 0 ≤ (2*p-1)*(2*p-1) := by
    by_cases e : 2*p-1 = 0
    · rw [e]; grind
    · have lt := square_pos e
      grind
  unfold risk
  constructor
  · exact pos
  · have quarter : (1:Rat)/4 * 4 = 1 := Rat.div_mul_cancel (by decide)
    grind

/-- w is the probability of a positive report. u and v are the two
conditional forecasts. The current forecast is their weighted mean. -/
def improvement (w u v : Rat) := risk (mix w u v) - mix w (risk u) (risk v)

theorem gain_identity (w u v : Rat) :
    improvement w u v = (w*(1-w))*((u-v)*(u-v)) := by
  unfold improvement risk mix
  grind

theorem valuable_iff {w : Rat} (hw : Open w) (u v : Rat) :
    0 < improvement w u v ↔ u ≠ v := by
  rw [gain_identity]
  constructor
  · intro h eq
    rw [eq] at h
    grind
  · intro ne
    exact Rat.mul_pos (risk_range hw).1 (square_pos (by grind))

theorem already_known (u v : Rat) :
    improvement 0 u v = 0 ∧ improvement 1 u v = 0 := by
  rw [gain_identity, gain_identity]
  grind


/-! ## 3. A conditional model of verification

A test describes the probability of reporting yes conditional on the truth
and on the WHOLE previous record. No independence between different observers
is required. Conditional probabilities strictly between zero and one are the
explicit fallibility assumption. A report that perfectly determines the
answer would violate that premise.
-/
structure Test where
  yesIfTrue : Rat
  yesIfFalse : Rat
  trueOpen : Open yesIfTrue
  falseOpen : Open yesIfFalse

def Test.fresh (t : Test) := t.yesIfTrue ≠ t.yesIfFalse

def chance (p : Rat) (t : Test) := mix p t.yesIfTrue t.yesIfFalse

def afterYes (p : Rat) (t : Test) := p*t.yesIfTrue / chance p t

def afterNo (p : Rat) (t : Test) := p*(1-t.yesIfTrue) / (1-chance p t)

def update (p : Rat) (t : Test) (answer : Bool) :=
  if answer then afterYes p t else afterNo p t

def gain (p : Rat) (t : Test) :=
  risk p - mix (chance p t) (risk (afterYes p t)) (risk (afterNo p t))

theorem complement {p : Rat} (h : Open p) : Open (1-p) := by
  unfold Open at *
  grind

theorem chance_open {p : Rat} (h : Open p) (t : Test) : Open (chance p t) := by
  have x := Rat.mul_pos h.1 t.trueOpen.1
  have y := Rat.mul_pos (complement h).1 t.falseOpen.1
  have a := Rat.mul_lt_mul_of_pos_left t.trueOpen.2 h.1
  have b := Rat.mul_lt_mul_of_pos_left t.falseOpen.2 (complement h).1
  unfold chance mix Open
  grind

theorem ratio_open {x y : Rat} (lo : 0 < x) (hi : x < y) : Open (x / y) := by
  have pos : 0 < y := by grind
  unfold Open
  rw [Rat.lt_div_iff pos, Rat.div_lt_iff pos]
  grind

theorem yes_open {p : Rat} (h : Open p) (t : Test) : Open (afterYes p t) := by
  apply ratio_open (Rat.mul_pos h.1 t.trueOpen.1)
  have := Rat.mul_pos (complement h).1 t.falseOpen.1
  unfold chance mix
  grind

theorem no_open {p : Rat} (h : Open p) (t : Test) : Open (afterNo p t) := by
  apply ratio_open (Rat.mul_pos h.1 (complement t.trueOpen).1)
  have := Rat.mul_pos (complement h).1 (complement t.falseOpen).1
  unfold chance mix
  grind

theorem update_open {p : Rat} (h : Open p) (t : Test) (b : Bool) :
    Open (update p t b) := by
  cases b
  · exact no_open h t
  · exact yes_open h t

theorem conditional_masses {p : Rat} (h : Open p) (t : Test) :
    afterYes p t * chance p t = p*t.yesIfTrue ∧
    afterNo p t * (1-chance p t) = p*(1-t.yesIfTrue) := by
  have hw := chance_open h t
  exact ⟨Rat.div_mul_cancel (Rat.ne_of_gt hw.1),
    Rat.div_mul_cancel (Rat.ne_of_gt (complement hw).1)⟩

theorem consistent {p : Rat} (h : Open p) (t : Test) :
    mix (chance p t) (afterYes p t) (afterNo p t) = p := by
  obtain ⟨a,b⟩ := conditional_masses h t
  unfold mix
  grind

theorem separation_identity {p : Rat} (h : Open p) (t : Test) :
    risk (chance p t) * (afterYes p t - afterNo p t) =
      risk p * (t.yesIfTrue - t.yesIfFalse) := by
  obtain ⟨a,b⟩ := conditional_masses h t
  have c := consistent h t
  have f : chance p t = p*t.yesIfTrue + (1-p)*t.yesIfFalse := rfl
  unfold mix at c
  unfold risk
  grind

theorem changes_forecast_iff {p : Rat} (h : Open p) (t : Test) :
    afterYes p t ≠ afterNo p t ↔ t.fresh := by
  have key := separation_identity h t
  have nw := Rat.ne_of_gt (risk_range (chance_open h t)).1
  have np := Rat.ne_of_gt (risk_range h).1
  unfold Test.fresh
  constructor
  · intro different same
    have e : risk (chance p t) * (afterYes p t - afterNo p t) = 0 := by
      rw [key, same]
      grind
    have eq := (Rat.mul_eq_zero.mp e).resolve_left nw
    grind
  · intro different same
    have e : risk p * (t.yesIfTrue - t.yesIfFalse) = 0 := by
      rw [← key, same]
      grind
    have eq := (Rat.mul_eq_zero.mp e).resolve_left np
    grind

theorem exact_gain {p : Rat} (h : Open p) (t : Test) :
    gain p t = risk (chance p t) *
      ((afterYes p t - afterNo p t)*(afterYes p t - afterNo p t)) := by
  have id := gain_identity (chance p t) (afterYes p t) (afterNo p t)
  unfold improvement at id
  rw [consistent h t] at id
  exact id

/-- Central criterion. There is a strict improvement in expected squared
error exactly when the report still distinguishes truth from falsity
after accounting for what the group already knows. -/
theorem gain_iff {p : Rat} (h : Open p) (t : Test) :
    0 < gain p t ↔ t.fresh := by
  have result := valuable_iff (chance_open h t) (afterYes p t) (afterNo p t)
  unfold improvement at result
  rw [consistent h t, changes_forecast_iff h t] at result
  exact result

theorem no_gain {p : Rat} (h : Open p) (t : Test) (same : ¬t.fresh) :
    gain p t = 0 := by
  have eq : afterYes p t = afterNo p t :=
    Classical.byContradiction (fun ne => same ((changes_forecast_iff h t).mp ne))
  rw [exact_gain h t, eq]
  grind

/-- The expected value of a prospective check is evaluated before seeing
the outcome. The actual change in risk can have either sign. -/
theorem gain_nonneg {p : Rat} (h : Open p) (t : Test) : 0 ≤ gain p t := by
  by_cases e : t.fresh
  · have := (gain_iff h t).mpr e
    grind
  · rw [no_gain h t e]
    exact Rat.le_refl


/-! ## When control changes what the group can hear

If the observer privately sees a positive result, let a be the chance
that a positive message reaches the group. If the private result is
negative, use b. Conditional on the private result and the past, this
reporting mechanism has no further access to the underlying fact.
-/
def forwarded (t : Test) (a b : Rat) (out : Test) : Prop :=
  out.yesIfTrue = mix t.yesIfTrue a b ∧ out.yesIfFalse = mix t.yesIfFalse a b

theorem signal_difference {t out : Test} {a b : Rat} (link : forwarded t a b out) :
    out.yesIfTrue - out.yesIfFalse = (t.yesIfTrue - t.yesIfFalse)*(a-b) := by
  obtain ⟨x,y⟩ := link
  rw [x,y]
  unfold mix
  grind

/-- If the listener receives the same distribution of replies regardless
of the private finding, it gets zero information. For a known reporting
mechanism even a reversed but distinguishable signal can carry information.
The constant-output boundary is handled by already_known. -/
theorem heard_iff {p a b : Rat} {t out : Test} (h : Open p)
    (link : forwarded t a b out) : 0 < gain p out ↔ t.fresh ∧ a ≠ b := by
  have eq := signal_difference link
  rw [gain_iff h]
  unfold Test.fresh
  constructor
  · intro diff
    constructor
    · intro same
      rw [same] at eq
      grind
    · intro same
      rw [same] at eq
      grind
  · rintro ⟨d,e⟩ same
    have zero : (t.yesIfTrue - t.yesIfFalse)*(a-b) = 0 := by
      rw [← eq, same]; grind
    rcases Rat.mul_eq_zero.mp zero with h|h <;> grind

/-! ## 4. Every finite group can remain uncertain about the same claim

The next observer may depend on the earlier replies. Lists store the newest
answer first. The policy supplies a conditional law for each history. Thus
the definition does not silently count repeated messages as new evidence.
-/
abbrev History := List Bool
abbrev Policy := History → Test

def posterior (start : Rat) (π : Policy) : History → Rat
  | [] => start
  | b :: past => update (posterior start π past) (π past) b

theorem finite_uncertainty {start : Rat} (h : Open start) (π : Policy) (past : History) :
    Open (posterior start π past) := by
  induction past with
  | nil => exact h
  | cons b past ih => exact update_open ih _ _

/-- Under full support neither truth value has been ruled out. Which next
observer helps is a separate, testable property of the observation law. -/
theorem next_check {start : Rat} (h : Open start) (π : Policy) (past : History)
    (t : Test) : 0 < gain (posterior start π past) t ↔ t.fresh :=
  gain_iff (finite_uncertainty h π past) t

/-- The extra premise needed to go from a remaining uncertainty to the
availability of another useful collaborator. A pool can be exhausted. -/
theorem recruitment_iff {I : Type} {start : Rat} (h : Open start) (π : Policy)
    (past : History) (available : I → Prop) (supply : I → Test) :
    (∃ i, available i ∧ 0 < gain (posterior start π past) (supply i)) ↔
    ∃ i, available i ∧ (supply i).fresh := by
  simp only [next_check h π past]

/-! ## 5. The value of checking and the cost of sustaining it

All values below measure reductions in the same expected squared loss.
The stock of remaining error on ONE fixed question is bounded. An ongoing
stream of useful questions or additional payoffs is a different model.
-/
theorem mix_above {w x y z : Rat} (hw : Open w) (a : z < x) (b : z < y) :
    z < mix w x y := by
  have g := Rat.mul_lt_mul_of_pos_left a hw.1
  have f := Rat.mul_lt_mul_of_pos_left b (complement hw).1
  unfold mix
  grind

/-- Expected residual error at the end of a finite adaptive sequence. -/
def residual (start : Rat) (π : Policy) (past : History) : Nat → Rat
  | 0 => risk (posterior start π past)
  | n+1 =>
      mix (chance (posterior start π past) (π past))
        (residual start π (true :: past) n) (residual start π (false :: past) n)

/-- Expected sum of the incremental improvements over the same sequence. -/
def total (start : Rat) (π : Policy) (past : History) : Nat → Rat
  | 0 => 0
  | n+1 =>
      gain (posterior start π past) (π past) +
        mix (chance (posterior start π past) (π past))
          (total start π (true :: past) n) (total start π (false :: past) n)

theorem residual_pos {start : Rat} (h : Open start) (π : Policy) (past : History)
    (n : Nat) : 0 < residual start π past n := by
  induction n generalizing past with
  | zero => exact (risk_range (finite_uncertainty h π past)).1
  | succ n ih =>
    rw [residual]
    exact mix_above (chance_open (finite_uncertainty h π past) _) (ih _) (ih _)

theorem accounting (start : Rat) (π : Policy) (past : History) (n : Nat) :
    total start π past n + residual start π past n = risk (posterior start π past) := by
  induction n generalizing past with
  | zero => rw [total, residual]; grind
  | succ n ih =>
    have pos := ih (true :: past)
    have neg := ih (false :: past)
    rw [posterior, update, if_pos rfl] at pos
    rw [posterior, update, if_neg (by decide : ¬ false = true)] at neg
    rw [total, residual]
    unfold gain mix
    grind

theorem budget {start : Rat} (h : Open start) (π : Policy) (past : History)
    (n : Nat) :
    total start π past n < risk (posterior start π past) ∧ total start π past n < 1/4 := by
  have a := accounting start π past n
  have b := residual_pos h π past n
  have c := (risk_range (finite_uncertainty h π past)).2
  grind

/-- If the sequence as a whole strictly pays for n checks at a common price,
then n times that price is strictly below the initial remaining risk. -/
theorem price_bound {start cost : Rat} (h : Open start) (π : Policy) (past : History)
    (n : Nat) (pays : (n : Rat)*cost < total start π past n) :
    (n : Rat)*cost < risk (posterior start π past) ∧ (n : Rat)*cost < 1/4 := by
  have both := budget h π past n
  grind

/-- With transferable utility and a fee paid for the check regardless of
its answer, both sides can gain strictly iff the benefit exceeds the cost.
This prices the service. It says nothing about a person's worth. -/
theorem price_interval (p value cost : Rat) (t : Test) :
    (∃ fee : Rat, cost < fee ∧ fee < value*gain p t) ↔ cost < value*gain p t := by
  constructor
  · rintro ⟨fee, h, h'⟩
    grind
  · intro gt
    refine ⟨(cost + value*gain p t)/2, ?_, ?_⟩
    · rw [Rat.lt_div_iff (by decide : (0:Rat) < 2)]
      grind
    · rw [Rat.div_lt_iff (by decide : (0:Rat) < 2)]
      grind


/-! ## 6. Concrete examples and limits

A positive report has probability 3/4 when the claim is true and 1/4
when it is false. In 'independent' this remains so after every possible
history. 'noise' can disagree just as loudly but adds no information.
-/
namespace Example

def observer : Test where
  yesIfTrue := 3/4
  yesIfFalse := 1/4
  trueOpen := by unfold Open; decide +kernel
  falseOpen := by unfold Open; decide +kernel

def independent : Policy := fun _ => observer

def noise : Test where
  yesIfTrue := 1/2
  yesIfFalse := 1/2
  trueOpen := by unfold Open; decide +kernel
  falseOpen := by unfold Open; decide +kernel

theorem half_open : Open (1/2) := by unfold Open; decide +kernel

/-- An indefinite supply is assumed here. At every finite history the
next measurement is useful, even if all earlier answers agreed. -/
theorem always_another (past : History) :
    Open (posterior (1/2) independent past) ∧
    0 < gain (posterior (1/2) independent past) observer ∧
    gain (posterior (1/2) independent past) noise = 0 := by
  have h := finite_uncertainty half_open independent past
  exact ⟨h, (gain_iff h observer).mpr (by unfold Test.fresh; decide +kernel),
    no_gain h noise (by unfold Test.fresh; decide +kernel)⟩

theorem two_agree : posterior (1/2) independent [true,true] = 9/10 := by decide +kernel
theorem two_differ : posterior (1/2) independent [false,true] = 1/2 := by decide +kernel

theorem third :
    chance (9/10) observer = 7/10 ∧
    afterYes (9/10) observer = 27/28 ∧
    afterNo (9/10) observer = 3/4 ∧
    gain (9/10) observer = 27/2800 ∧
    gain (1/2) observer = 1/16 := by decide +kernel

/-- Either answer leaves yes as the more likely conclusion. Expected
correctness of that binary verdict is unchanged. The forecast improves. -/
theorem same_verdict :
    1/2 < afterYes (9/10) observer ∧ 1/2 < afterNo (9/10) observer ∧
    mix (chance (9/10) observer) (afterYes (9/10) observer) (afterNo (9/10) observer)
      = 9/10 ∧ 0 < gain (9/10) observer := by decide +kernel

theorem same_check_different_value :
    gain (9/10) observer < 1/50 ∧ 1/50 < gain (1/2) observer := by decide +kernel

/-- After two positive reports, echoing one of them is a known reply.
If the group counts it as fresh, it moves to 27/28 though the correct
conditional probability remains 9/10. That makes its forecast worse. -/
theorem false_confirmation :
    loss (9/10) (27/28) - loss (9/10) (9/10) = 81/19600 := by decide +kernel

/-- Positive information does not promise that observed uncertainty falls
on every branch. A dissenting report can increase it. -/
theorem useful_doubt :
    risk (9/10) < risk (afterNo (9/10) observer) ∧
    0 < gain (9/10) observer := by decide +kernel

theorem useful_but_costly :
    (∀ past, 0 < gain (posterior (1/2) independent past) observer) ∧
    total (1/2) independent [] 13 < (13:Rat)*(1/50) := by
  refine ⟨fun past => (always_another past).2.1, ?_⟩
  have le := (budget half_open independent [] 13).2
  have hi : (1:Rat)/4 < 13*(1/50) := by decide +kernel
  grind only

/-- For comparison, give the same person one independent check on each
of n new, equally weighted claims, each starting at probability one half.
At this price the total gross benefit exceeds the cost for every n > 0. -/
theorem renewed_work {n : Nat} (positive : 0 < n) :
    (n : Rat)*(1/50) < (n : Rat)*gain (1/2) observer := by
  apply Rat.mul_lt_mul_of_pos_left same_check_different_value.2
  obtain ⟨k,e⟩ := Nat.exists_eq_add_of_le (show 1 ≤ n from positive)
  have := Rat.natCast_nonneg (a := k)
  have step : ((k+1 : Nat) : Rat) = (k:Rat) + 1 := by grind
  rw [e, Nat.add_comm, step]
  grind

end Example
/-! ## 7. When the group misjudges the check

Everything above assumes that the group knows how much each report is worth.
Here it does not.  The report follows the test t, while the group updates as if
it were another test, for instance because it takes an echo for a fresh look.
All losses are expected under the true law.
-/

/-- The expected improvement when the true forecasts after yes and no are u and v
and the group uses x and y instead. -/
def realized (w u v x y : Rat) := risk (mix w u v) - mix w (loss u x) (loss v y)

/-- **What misjudging costs.**  The gain from the report, less the average
squared distance between the forecasts used and the right ones. -/
theorem misjudged (w u v x y : Rat) :
    realized w u v x y =
      improvement w u v - mix w ((x-u)*(x-u)) ((y-v)*(y-v)) := by
  unfold realized improvement
  rw [loss_identity, loss_identity]
  unfold mix
  grind

/-- **Moving too far.**  Let k say how far the group moves its estimate, as a
multiple of what the evidence warrants.  The improvement is k(2-k) times the
gain. -/
theorem overreaction (w u v k : Rat) :
    realized w u v (mix w u v + k*(u - mix w u v)) (mix w u v + k*(v - mix w u v)) =
      k*(2-k)*improvement w u v := by
  rw [misjudged, gain_identity]
  unfold mix
  grind

/-- So a useful report helps exactly when the group moves in the right direction
and less than twice as far as warranted.  Moving too little is always safe. -/
theorem helps_iff {w u v : Rat} (useful : 0 < improvement w u v) (k : Rat) :
    0 < realized w u v (mix w u v + k*(u - mix w u v)) (mix w u v + k*(v - mix w u v)) ↔
      0 < k ∧ k < 2 := by
  rw [overreaction]
  constructor
  · intro h
    have pos : 0 < k*(2-k) := by
      apply Classical.byContradiction
      intro no
      have le : 0 ≤ -(k*(2-k)) := by grind
      have := Rat.mul_nonneg le (Rat.le_of_lt useful)
      grind
    constructor
    · apply Classical.byContradiction
      intro no
      have a : 0 ≤ -k := by grind
      have b : 0 ≤ 2-k := by grind
      have := Rat.mul_nonneg a b
      grind
    · apply Classical.byContradiction
      intro no
      have a : 0 ≤ k := by grind
      have b : 0 ≤ k-2 := by grind
      have := Rat.mul_nonneg a b
      grind
  · rintro ⟨a, b⟩
    exact Rat.mul_pos (Rat.mul_pos a (by grind)) useful

/-- The expected improvement when the report follows t and the group believes
that it follows another test. -/
def trusting (p : Rat) (t believed : Test) : Rat :=
  realized (chance p t) (afterYes p t) (afterNo p t)
    (afterYes p believed) (afterNo p believed)

/-- Trust can never add to what the report is worth. -/
theorem trusting_le {p : Rat} (h : Open p) (t believed : Test) :
    trusting p t believed ≤ gain p t := by
  have sq (x : Rat) : 0 ≤ x*x := by
    by_cases e : x = 0
    · rw [e]; grind
    · exact Rat.le_of_lt (square_pos e)
  have hw := chance_open h t
  have a := Rat.mul_nonneg (Rat.le_of_lt hw.1) (sq (afterYes p believed - afterYes p t))
  have b := Rat.mul_nonneg (Rat.le_of_lt (complement hw).1)
    (sq (afterNo p believed - afterNo p t))
  unfold trusting
  rw [misjudged, gain_identity, exact_gain h t]
  unfold mix
  unfold risk
  grind

/-- **An echo taken for a fresh look always does harm.**  If the report says
nothing new and the group believes that it does, asking makes the forecast worse
on average. -/
theorem echo_harms {p : Rat} (h : Open p) {t believed : Test}
    (echo : ¬t.fresh) (naive : believed.fresh) : trusting p t believed < 0 := by
  have same : afterYes p t = afterNo p t :=
    Classical.byContradiction fun ne => echo ((changes_forecast_iff h t).mp ne)
  have differ := (changes_forecast_iff h believed).mpr naive
  have hw := chance_open h t
  have zero : improvement (chance p t) (afterYes p t) (afterNo p t) = 0 := by
    rw [gain_identity, same]
    grind
  unfold trusting
  rw [misjudged, zero, same]
  have sq (x : Rat) : 0 ≤ x*x := by
    by_cases e : x = 0
    · rw [e]; grind
    · exact Rat.le_of_lt (square_pos e)
  have harm : 0 < mix (chance p t)
      ((afterYes p believed - afterNo p t)*(afterYes p believed - afterNo p t))
      ((afterNo p believed - afterNo p t)*(afterNo p believed - afterNo p t)) := by
    unfold mix
    by_cases e : afterYes p believed = afterNo p t
    · have a := Rat.mul_nonneg (Rat.le_of_lt hw.1) (sq (afterYes p believed - afterNo p t))
      have b := Rat.mul_pos (complement hw).1
        (square_pos (x := afterNo p believed - afterNo p t) (by grind))
      grind
    · have a := Rat.mul_pos hw.1
        (square_pos (x := afterYes p believed - afterNo p t) (by grind))
      have b := Rat.mul_nonneg (Rat.le_of_lt (complement hw).1)
        (sq (afterNo p believed - afterNo p t))
      grind
  grind

namespace Example

/-- After two positive reports, C repeats A half of the time and otherwise looks
for itself. -/
def halfEcho : Test where
  yesIfTrue := 7/8
  yesIfFalse := 5/8
  trueOpen := by unfold Open; decide +kernel
  falseOpen := by unfold Open; decide +kernel

/-- C repeats A three times out of four and otherwise looks for itself. -/
def mostlyEcho : Test where
  yesIfTrue := 15/16
  yesIfFalse := 13/16
  trueOpen := by unfold Open; decide +kernel
  falseOpen := by unfold Open; decide +kernel

/-- **Real information can still leave the group worse off.**  Both checks add
something.  Taken for a fully independent look, the first still helps and the
second does harm. -/
theorem overtrust :
    0 < gain (9/10) halfEcho ∧ 0 < trusting (9/10) halfEcho observer ∧
    0 < gain (9/10) mostlyEcho ∧ trusting (9/10) mostlyEcho observer < 0 := by
  decide +kernel

end Example

end CumulativeAccessibility.Verification
