import Std

/-!
# Does the rule apply to me?

Standalone Lean 4.33.0. Check with
    lean -DwarningAsError=true RuleReciprocity.lean

The ethical premise is that a rule I would impose on someone else should also
govern me in the same relevant circumstances. A case specifies the role,
ability, prior agreements, evidence and facts that matter. A true verdict
requires repair. A false verdict leaves me free to decline it.

The proofs concern implementation, information, shared maintenance and a
worked example. They cannot choose a just rule or infer motives. In particular,
a wrong verdict does not by itself establish an intention to exploit.
-/

namespace CumulativeAccessibility.RuleReciprocity

/-! ## 1. One rule, two directions

The two functions give verdicts on exactly the same case with only the
identity of the person under review changed. Permissions count as well as
duties. A rule about taking care can protect the carer too. -/

variable {W X M : Type}

def NoExemption (other own : W → Bool) : Prop :=
  ∀ w, other w = true → own w = true

def SameRule (other own : W → Bool) : Prop :=
  ∀ w, own w = other w

theorem sameRule_iff (other own : W → Bool) :
    SameRule other own ↔ NoExemption other own ∧ NoExemption own other := by
  constructor
  · intro h
    exact ⟨fun w hw => (h w).trans hw, fun w hw => (h w).symm.trans hw⟩
  · rintro ⟨outward, inward⟩ w
    have a := outward w
    have b := inward w
    cases a1 : own w <;> cases b1 : other w <;> simp_all

theorem counterexample_iff (other own : W → Bool) :
    ¬ NoExemption other own ↔ ∃ w, other w = true ∧ own w = false := by
  simp [NoExemption]

/-- On a case where I require repair of you, only two verdicts remain for me. -/
theorem demanded_case {other own : W → Bool} {w : W} (d : other w = true) :
    (own w = other w ↔ own w = true) ∧ (own w ≠ other w ↔ own w = false) := by
  simp [d]

/-- Never letting myself off can be stricter than the rule I apply to you. -/
theorem excessive_self_demand {other : W → Bool} {w : W} (free : other w = false) :
    NoExemption other (fun _ => true) ∧ ¬ SameRule other (fun _ => true) := by
  refine ⟨fun _ _ => rfl, fun h => ?_⟩
  exact Bool.noConfusion ((h w).trans free)

/-! ## 2. A decision about my own exemption

The reviewer is another possible source of evidence. A report may itself
be inconclusive, wrong or silent. The relation lists all possible reports
available by the deadline in each case. Silence can be one of the messages.
The gate decides whether the evidence is allowed to reach me, using only
information I already have. The decision maker can use the report critically.
-/
namespace Review

structure Channel (W M : Type) where
  possible : W → M → Prop
  total : ∀ w, ∃ m, possible w m

def receipt (gate : X → Bool) (x : X) (m : M) : Option M :=
  if gate x then some m else none

/-- Two cases look identical to me but the common rule requires opposite verdicts. -/
def Ambiguous (see : W → X) (rule : W → Bool) (x : X) : Prop :=
  ∃ u v, see u = x ∧ see v = x ∧ rule u ≠ rule v

def Covers (see : W → X) (rule : W → Bool) (gate : X → Bool) : Prop :=
  ∀ x, Ambiguous see rule x → gate x = true

/-- Joint sufficiency. Reports may be noisy within a verdict class. -/
def Resolves (see : W → X) (rule : W → Bool) (ch : Channel W M) : Prop :=
  ∀ u v m, see u = see v → ch.possible u m → ch.possible v m → rule u = rule v

/-- A decision may be impossible even when one knows which action is called for. -/
def Feasible (rule : W → Bool) (canDo : W → Bool → Prop) : Prop :=
  ∀ w, canDo w (rule w)

def Implements (see : W → X) (rule : W → Bool) (ch : Channel W M)
    (canDo : W → Bool → Prop) (gate : X → Bool) (judge : X → Option M → Bool) : Prop :=
  ∀ w m, ch.possible w m →
    let a := judge (see w) (receipt gate (see w) m)
    a = rule w ∧ canDo w a

def Possible (see : W → X) (rule : W → Bool) (ch : Channel W M)
    (canDo : W → Bool → Prop) (gate : X → Bool) : Prop :=
  ∃ judge, Implements see rule ch canDo gate judge

variable {see : W → X} {rule : W → Bool} {ch : Channel W M}
  {canDo : W → Bool → Prop} {gate : X → Bool}

theorem can_act (h : Possible see rule ch canDo gate) : Feasible rule canDo := by
  obtain ⟨judge, ok⟩ := h
  intro w
  obtain ⟨m, hm⟩ := ch.total w
  have a := ok w m hm
  exact a.1 ▸ a.2

theorem report_required (h : Possible see rule ch canDo gate) : Resolves see rule ch := by
  obtain ⟨judge, ok⟩ := h
  intro u v m same hu hv
  have a := (ok u m hu).1
  rw [same] at a
  exact a.symm.trans (ok v m hv).1

theorem must_hear (h : Possible see rule ch canDo gate) : Covers see rule gate := by
  obtain ⟨judge, ok⟩ := h
  rintro x ⟨u, v, hu, hv, differ⟩
  obtain ⟨mu, pu⟩ := ch.total u
  obtain ⟨mv, pv⟩ := ch.total v
  have a := (ok u mu pu).1
  have b := (ok v mv pv).1
  cases g : gate x with
  | true => rfl
  | false =>
    simp only [hu, hv, receipt, g, Bool.false_eq_true, ↓reduceIte] at a b
    exact (differ (a.symm.trans b)).elim

/-- The gate can collapse two observations only if their verdicts already agree. -/
theorem visible_agreement (enough : Resolves see rule ch) (openOn : Covers see rule gate)
    {u v : W} {m l : M} (hu : ch.possible u m) (hv : ch.possible v l)
    (same : see u = see v) (heard : receipt gate (see u) m = receipt gate (see v) l) :
    rule u = rule v := by
  apply Classical.byContradiction
  intro different
  have g := openOn (see v) ⟨u, v, same, rfl, different⟩
  have ml : m = l := by simpa [same, receipt, g] using heard
  subst l
  exact different (enough u v m same hu hv)

/-- Witness for sufficiency. This is a specification by existence, not an
algorithm for searching an infinite case space. Section 5 has an executable reader. -/
noncomputable def reader (see : W → X) (rule : W → Bool) (ch : Channel W M)
    (gate : X → Bool) (x : X) (y : Option M) : Bool := by
  classical
  exact if ∃ w m, ch.possible w m ∧ see w = x ∧ receipt gate (see w) m = y ∧
                    rule w = true then true else false

theorem implement (able : Feasible rule canDo) (enough : Resolves see rule ch)
    (openOn : Covers see rule gate) :
    Implements see rule ch canDo gate (reader see rule ch gate) := by
  intro w m hw
  have eq : reader see rule ch gate (see w) (receipt gate (see w) m) = rule w := by
    unfold reader
    split
    · rename_i h
      obtain ⟨v, l, hv, same, heard, demand⟩ := h
      exact demand.symm.trans (visible_agreement enough openOn hv hw same heard)
    · rename_i h
      cases val : rule w with
      | false => rfl
      | true => exact (h ⟨w, m, hw, rfl, rfl, val⟩).elim
  exact ⟨eq, eq.symm ▸ able w⟩

/-- Main equivalence. Accurate self-application across every allowed case and
report needs all three conditions. Together the three suffice. -/
theorem possible_iff :
    Possible see rule ch canDo gate ↔
      Feasible rule canDo ∧ Resolves see rule ch ∧ Covers see rule gate := by
  constructor
  · intro h
    exact ⟨can_act h, report_required h, must_hear h⟩
  · rintro ⟨able, enough, openOn⟩
    exact ⟨_, implement able enough openOn⟩

/-! ## 3. How much review is essential? -/

noncomputable def leastGate (see : W → X) (rule : W → Bool) (x : X) : Bool := by
  classical
  exact if Ambiguous see rule x then true else false

theorem leastGate_exact (x : X) :
    leastGate see rule x = true ↔ Ambiguous see rule x := by
  simp [leastGate]

/-- At every private observation, the least sufficient gate requests review
exactly when no successful policy can safely omit it. -/
theorem least_review (able : Feasible rule canDo) (enough : Resolves see rule ch) :
    Possible see rule ch canDo (leastGate see rule) ∧
    ∀ x, leastGate see rule x = true ↔
      ∀ g, Possible see rule ch canDo g → g x = true := by
  have covers : Covers see rule (leastGate see rule) :=
    fun x => (leastGate_exact x).mpr
  have works := possible_iff.mpr ⟨able, enough, covers⟩
  refine ⟨works, fun x => ⟨?_, fun all => all _ works⟩⟩
  intro chosen g h
  exact must_hear h x ((leastGate_exact x).mp chosen)

/-- If a common silence is possible in two conflicting cases, opening the
gate is insufficient. A nominal right to object cannot guarantee detection. -/
theorem shared_silence {u v : W} {silence : M} (same : see u = see v)
    (different : rule u ≠ rule v) (a : ch.possible u silence) (b : ch.possible v silence) :
    ¬ Possible see rule ch canDo gate := by
  intro h
  exact different (report_required h u v silence same a b)

/-- A decision using my private evidence alone faces a sharp dilemma. If it
never waives a duty, it also denies permission in the matching innocent case. -/
theorem cost_of_caution (prior : X → Bool) {u v : W} (same : see u = see v)
    (due : rule u = true) (free : rule v = false)
    (safe : NoExemption rule (prior ∘ see)) :
    prior (see v) = true ∧ prior (see v) ≠ rule v := by
  have a : prior (see u) = true := safe u due
  rw [same] at a
  exact ⟨a, by simp [a, free]⟩

/-- Review must sometimes be allowed even when my original answer is right.
The gate must be chosen before I learn which case I am in. -/
theorem must_review_some_correct_answers (prior : X → Bool)
    (h : Possible see rule ch canDo gate) {x : X} (amb : Ambiguous see rule x) :
    ∃ good bad, see good = x ∧ see bad = x ∧ prior x = rule good ∧
      prior x ≠ rule bad ∧ gate (see good) = true ∧ gate (see bad) = true := by
  have opened := must_hear h x amb
  obtain ⟨u, v, hu, hv, d⟩ := amb
  by_cases a : prior x = rule u
  · exact ⟨u, v, hu, hv, a, a ▸ d, hu.symm ▸ opened, hv.symm ▸ opened⟩
  · have b : prior x = rule v := by
      cases h1 : prior x <;> cases h2 : rule u <;> cases h3 : rule v <;> simp_all
    exact ⟨v, u, hv, hu, b, a, hv.symm ▸ opened, hu.symm ▸ opened⟩

theorem no_review_only_on_mistakes (prior : X → Bool)
    {x : X} (amb : Ambiguous see rule x)
    (only : ∀ w, gate (see w) = true → prior (see w) ≠ rule w) :
    ¬ Possible see rule ch canDo gate := by
  intro h
  obtain ⟨good, _, hg, _, eq, _, opened, _⟩ :=
    must_review_some_correct_answers prior h amb
  exact only good opened (by rw [hg, eq])

/-- For a fixed provisional verdict, a second binary question is whether
that verdict disagrees with the common rule. The provisional verdict is
known to the reviewer who decodes the evidence. -/
def mistaken (see : W → X) (rule : W → Bool) (prior : X → Bool) (w : W) : Bool :=
  prior (see w) != rule w

/-- This predicate isolates information. Enforcement and costs are separate. -/
def CanTell (see : W → X) (target : W → Bool) (ch : Channel W M)
    (gate : X → Bool) : Prop :=
  Possible see target ch (fun _ _ => True) gate

theorem mistake_from_answer (prior : X → Bool)
    (h : CanTell see rule ch gate) : CanTell see (mistaken see rule prior) ch gate := by
  obtain ⟨judge, ok⟩ := h
  refine ⟨fun x m => prior x != judge x m, ?_⟩
  intro w m hm
  exact ⟨congrArg (fun b => prior (see w) != b) (ok w m hm).1, trivial⟩

theorem double_check (prior : X → Bool) :
    mistaken see (mistaken see rule prior) prior = rule := by
  funext w
  unfold mistaken
  cases prior (see w) <;> cases rule w <;> rfl

/-- With two verdicts the error bit and the answer are interconvertible
given my initial judgment. The same observations and gate suffice for both
questions. This says nothing about equality of computational cost. -/
theorem self_audit_iff (prior : X → Bool) :
    CanTell see (mistaken see rule prior) ch gate ↔ CanTell see rule ch gate := by
  constructor
  · intro h
    have result := mistake_from_answer prior h
    rw [double_check] at result
    exact result
  · exact mistake_from_answer prior

end Review

/-! ## 4. Who covers the work?

One recurring period, divisible into equal integer units. Each person has
one entry. The assigned shares are agreed before evaluating departures and
may differ or be zero. They reflect ability, care, genuine productivity
gains and voluntary transfers. A gap need not be deliberate.

Need is measured independently, net of any continuing outside provision.
The reserve is finite. Stored work substitutes one for one, there is no
borrowing, and the same period repeats. -/
namespace Commons

structure Entry where
  assigned : Nat
  done : Nat
  deriving Repr, DecidableEq

abbrev Roster := List Entry

def assigned (r : Roster) := (r.map Entry.assigned).sum
def done (r : Roster) := (r.map Entry.done).sum
def gaps (r : Roster) := (r.map fun e => e.assigned - e.done).sum
def extra (r : Roster) := (r.map fun e => e.done - e.assigned).sum

theorem balance (r : Roster) : done r + gaps r = assigned r + extra r := by
  induction r with
  | nil => rfl
  | cons e r ih =>
    simp [assigned, done, gaps, extra] at ih ⊢
    omega

theorem extra_has_provider {r : Roster} (h : 0 < extra r) :
    ∃ e ∈ r, e.assigned < e.done := by
  induction r with
  | nil => simp [extra] at h
  | cons e r ih =>
    have eq : extra (e :: r) = (e.done - e.assigned) + extra r := by simp [extra]
    by_cases bigger : e.assigned < e.done
    · exact ⟨e, List.mem_cons_self, bigger⟩
    · obtain ⟨f, member, more⟩ := ih (by omega)
      exact ⟨f, List.mem_cons_of_mem _ member, more⟩

/-- Enough work must have been funded at *each* deadline up to t. -/
def Through (need reserve supply t : Nat) : Prop :=
  ∀ k, k ≤ t → k * need ≤ reserve + k * supply

def Lasts (need reserve supply : Nat) : Prop :=
  ∀ t, Through need reserve supply t

/-- Stationarity reduces all prefix tests to a single deficit test. -/
theorem through_iff (need reserve supply t : Nat) :
    Through need reserve supply t ↔ t * (need - supply) ≤ reserve := by
  constructor
  · intro h
    have := h t (Nat.le_refl _)
    rw [Nat.mul_sub]
    omega
  · intro h k le
    have e := Nat.le_trans (Nat.mul_le_mul_right (need - supply) le) h
    rw [Nat.mul_sub] at e
    omega

theorem deadline {need supply : Nat} (short : supply < need) (reserve t : Nat) :
    Through need reserve supply t ↔ t ≤ reserve / (need - supply) := by
  rw [through_iff, Nat.le_div_iff_mul_le (by omega : 0 < need - supply)]

theorem first_failure {need supply : Nat} (short : supply < need) (reserve : Nat) :
    let t := reserve / (need - supply)
    Through need reserve supply t ∧ ¬ Through need reserve supply (t+1) := by
  dsimp only
  rw [deadline short, deadline short]
  omega

theorem lasts_iff (need reserve supply : Nat) :
    Lasts need reserve supply ↔ need ≤ supply := by
  constructor
  · intro h
    by_cases enough : need ≤ supply
    · exact enough
    · exact ((first_failure (by omega : supply < need) reserve).2 (h _)).elim
  · intro h t
    rw [through_iff, Nat.sub_eq_zero_of_le h]
    simp

/-- A calibrated roster allocates exactly the work the common service needs.
If it lasts, every missed unit has a counterpart in someone else's extra work. -/
theorem sustained_iff_covered {r : Roster} {need : Nat}
    (calibrated : assigned r = need) (reserve : Nat) :
    Lasts need reserve (done r) ↔ gaps r ≤ extra r := by
  have b := balance r
  rw [lasts_iff]
  omega

theorem somebody_else {me : Entry} {others : Roster} {need reserve : Nat}
    (calibrated : assigned (me :: others) = need)
    (less : me.done < me.assigned) (lasting : Lasts need reserve (done (me :: others))) :
    me.assigned - me.done ≤ extra others ∧ ∃ e ∈ others, e.assigned < e.done := by
  have c := (sustained_iff_covered calibrated reserve).mp lasting
  have g : gaps (me :: others) = me.assigned - me.done + gaps others := by simp [gaps]
  have e : extra (me :: others) = me.done - me.assigned + extra others := by simp [extra]
  exact ⟨by omega, extra_has_provider (by omega)⟩

/-- If the shortfall is larger than all the extra work, the reserve pays
the difference. The next deadline after this bound will be missed. -/
theorem uncovered_deadline {r : Roster} {need : Nat} (calibrated : assigned r = need)
    (h : extra r < gaps r) (reserve t : Nat) :
    Through need reserve (done r) t ↔ t ≤ reserve / (gaps r - extra r) := by
  have b := balance r
  have d : need - done r = gaps r - extra r := by omega
  rw [deadline (by omega : done r < need), d]

/-- Compliance is enough for renewal only under an adequate plan. -/
theorem contributions_suffice {r : Roster} {need : Nat} (adequate : need ≤ assigned r)
    (honour : ∀ e ∈ r, e.assigned ≤ e.done) (reserve : Nat) :
    Lasts need reserve (done r) := by
  have zero : gaps r = 0 := by
    clear adequate
    induction r with
    | nil => rfl
    | cons e r ih =>
      have a := honour e List.mem_cons_self
      have b := ih (fun f mem => honour f (List.mem_cons_of_mem _ mem))
      change gaps (e :: r) = _
      simp [gaps] at b ⊢
      omega
  have b := balance r
  rw [lasts_iff]
  omega

/-- Every positive assignment is underfilled, and nobody volunteers extra. -/
def AllWithhold (r : Roster) : Prop :=
  ∀ e ∈ r, e.done ≤ e.assigned ∧ (0 < e.assigned → e.done < e.assigned)

theorem universal_shortfall {r : Roster} (all : AllWithhold r) (positive : 0 < assigned r) :
    done r < assigned r := by
  have bound : done r ≤ assigned r ∧ (0 < assigned r → done r < assigned r) := by
    clear positive
    induction r with
    | nil => simp [done, assigned]
    | cons e r ih =>
      have a := all e List.mem_cons_self
      have b := ih (fun f mem => all f (List.mem_cons_of_mem _ mem))
      have c : done (e :: r) = e.done + done r := by simp [done]
      have d : assigned (e :: r) = e.assigned + assigned r := by simp [assigned]
      omega
  exact bound.2 positive

theorem universal_withholding_fails {r : Roster} {need : Nat}
    (calibrated : assigned r = need) (positive : 0 < need) (all : AllWithhold r)
    (reserve : Nat) : ¬ Lasts need reserve (done r) := by
  have b := universal_shortfall all (by omega)
  rw [lasts_iff]
  omega

/-- The beneficiary conclusion requires dependence on the service.
The theorem deliberately makes no claim about unrelated benefits. -/
theorem all_dependents_lose {Person : Type} {need supply : Nat}
    (short : supply < need) (reserve : Nat) (benefit : Person → Nat → Prop)
    (dependsOn : ∀ i t, benefit i t → Through need reserve supply t) :
    ∀ t, reserve / (need - supply) < t → ∀ i, ¬ benefit i t := by
  intro t late i receives
  have yes := (deadline short reserve t).mp (dependsOn i t receives)
  omega

/-- Equal treatment alone cannot certify that the rule supplies enough. -/
theorem symmetric_underfunding :
    (∀ e ∈ ([⟨1,1⟩, ⟨1,1⟩] : Roster), e.assigned = e.done) ∧
    ¬ Lasts 3 12 (done [⟨1,1⟩, ⟨1,1⟩]) := by
  rw [lasts_iff]
  simp [done]

/-- The matched comparison changes effort, keeping assignments fixed. -/
def fulfilled (r : Roster) : Roster := r.map fun e => ⟨e.assigned, e.assigned⟩

theorem same_assignments (r : Roster) :
    assigned (fulfilled r) = assigned r ∧ done (fulfilled r) = assigned r := by
  simp [assigned, done, fulfilled, List.map_map, Function.comp_def]

/-- The "everybody / nobody" statement for one specified common benefit.
Shared access and complete dependence on continuity are explicit assumptions.
The population is fixed in advance. It includes the decision maker. -/
theorem everyone_or_nobody {Person : Type} [Nonempty Person]
    {r : Roster} {need : Nat} (calibrated : assigned r = need)
    (positive : 0 < need) (withhold : AllWithhold r) (reserve : Nat)
    (benefit : Person → Nat → Nat → Prop)
    (access : ∀ i supply t, Through need reserve supply t → benefit i supply t)
    (depend : ∀ i supply t, benefit i supply t → Through need reserve supply t) :
    (∀ i t, benefit i (done (fulfilled r)) t) ∧
    (∀ t, reserve / (need - done r) < t → ∀ i, ¬ benefit i (done r) t) := by
  have enough : need ≤ done (fulfilled r) := by
    rw [(same_assignments r).2, calibrated]
    exact Nat.le_refl _
  have gap := universal_shortfall withhold (by omega)
  constructor
  · intro i t
    exact access i _ t (((lasts_iff _ _ _).mpr enough) t)
  · exact all_dependents_lose (by omega : done r < need) reserve
      (fun i t => benefit i (done r) t) (fun i t => depend i _ t)

end Commons

/-! ## 5. Friday. Two ways to see exactly the same private result

I propose a schedule. The eventual workload after real savings is measured
independently of my belief. My private record shows my hours and any draw on
the reserve. The other person can document whether they work beyond their
agreed share. A positive verdict means that the proposal requires repair.

Scope of this test. Only my assignment can be short. My colleague covers
zero, some or all of that gap, with no unnecessary overproduction. Agreed
reassignments are already included in the baseline. Each assigned workload
is feasible here. -/

namespace Friday

open Commons Review

structure Week where
  me : Entry
  colleague : Entry
  ownBound : me.done ≤ me.assigned
  otherBound : colleague.assigned ≤ colleague.done
  noSurplus : me.done + colleague.done ≤ me.assigned + colleague.assigned

def roster (w : Week) : Roster := [w.me, w.colleague]
def need (w : Week) := w.me.assigned + w.colleague.assigned
def draw (w : Week) := need w - done (roster w)
def shifted (w : Week) := w.colleague.done - w.colleague.assigned
def rule (w : Week) : Bool := decide (w.me.done < w.me.assigned)
def see (w : Week) : Nat × Nat := (w.me.done, draw w)
def testimony (w : Week) : Bool := decide (w.colleague.assigned < w.colleague.done)

/-- The amount of unpaid responsibility splits exactly into two destinations. -/
theorem incidence (w : Week) :
    w.me.assigned - w.me.done = shifted w + draw w := by
  have a := w.ownBound
  have b := w.otherBound
  have c := w.noSurplus
  simp [shifted, draw, need, done, roster]
  omega

theorem decision_iff (w : Week) :
    rule w = true ↔ 0 < draw w ∨ testimony w = true := by
  have e := incidence w
  simp only [rule, testimony, decide_eq_true_eq]
  unfold shifted at e
  omega

def verified : Channel Week Bool where
  possible w m := m = testimony w
  total w := ⟨testimony w, rfl⟩

/-- Here the message "no excess" is always possible, even when evidence of
extra work is suppressed. This channel also permits truthful reports. -/
def suppressible : Channel Week Bool where
  possible w m := m = testimony w ∨ m = false
  total _ := ⟨false, Or.inr rfl⟩

def feasible (_ : Week) (_ : Bool) : Prop := True

/-- A reserve draw already requires repair. A balanced account leaves open
whether the workload was really saved. -/
def ask (x : Nat × Nat) : Bool := decide (x.2 = 0)
def judge (x : Nat × Nat) (m : Option Bool) : Bool :=
  decide (0 < x.2) || m.getD false

theorem correct (w : Week) :
    judge (see w) (receipt ask (see w) (testimony w)) = rule w := by
  have h := decision_iff w
  by_cases d : draw w = 0
  · simp [d] at h
    simp [judge, receipt, ask, see, d]
    cases a : rule w <;> cases b : testimony w <;> simp_all
  · have p : 0 < draw w := by omega
    have r := h.mpr (Or.inl p)
    simp [judge, see, p, r]

theorem executable_policy : Implements see rule verified feasible ask judge := by
  intro w m proof
  change m = testimony w at proof
  subst m
  exact ⟨correct w, trivial⟩

/-- The selected hours n can be arbitrary. The contested part is four hours. -/
def saved (n : Nat) : Week :=
  ⟨⟨n,n⟩, ⟨4,4⟩, Nat.le_refl _, by decide, Nat.le_refl _⟩

def transferred (n : Nat) : Week :=
  ⟨⟨n+4,n⟩, ⟨4,8⟩, by change n ≤ n+4; omega, by decide,
    by change n+8 ≤ n+4+4; omega⟩

def deferred : Week := ⟨⟨4,0⟩, ⟨4,4⟩, by decide, by decide, by decide⟩

theorem same_record (n : Nat) :
    see (saved n) = (n,0) ∧ see (transferred n) = (n,0) ∧
    rule (saved n) = false ∧ rule (transferred n) = true := by
  simp [see, draw, need, roster, done, saved, transferred, rule]

/-- Every balanced private observation admits both kinds of explanation in
this family. Every positive draw forces the same verdict across cases. -/
theorem ambiguity_iff (x : Nat × Nat) : Ambiguous see rule x ↔ x.2 = 0 := by
  constructor
  · rintro ⟨u, v, hu, hv, d⟩
    apply Classical.byContradiction
    intro nz
    have p : 0 < x.2 := by omega
    have a : 0 < draw u := by rw [← hu] at p; exact p
    have b : 0 < draw v := by rw [← hv] at p; exact p
    exact d (((decision_iff u).mpr (Or.inl a)).trans
      ((decision_iff v).mpr (Or.inl b)).symm)
  · rcases x with ⟨n,b⟩
    intro zero
    change b = 0 at zero
    subst b
    obtain ⟨u, v, a, d⟩ := same_record n
    exact ⟨saved n, transferred n, u, v, by simp [a, d]⟩

/-- This particular rule can be implemented exactly if and only if review
is open at every balanced private record. The reviewer sends just one bit. -/
theorem minimal_access (g : Nat × Nat → Bool) :
    Possible see rule verified feasible g ↔ ∀ n, g (n,0) = true := by
  have works : Possible see rule verified feasible ask := ⟨judge, executable_policy⟩
  constructor
  · intro h n
    exact must_hear h _ ((ambiguity_iff (n,0)).mpr rfl)
  · intro openAt
    refine possible_iff.mpr ⟨can_act works, report_required works, ?_⟩
    rintro ⟨n,b⟩ a
    have eq : b = 0 := (ambiguity_iff _).mp a
    subst b
    exact openAt n

theorem veto_defeats_guarantee (g : Nat × Nat → Bool) :
    ¬ Possible see rule suppressible feasible g := by
  obtain ⟨u, v, a, d⟩ := same_record 0
  exact shared_silence (silence := false) (u.trans v.symm) (by simp [a, d])
    (Or.inr rfl) (Or.inr rfl)

/-- Caution without outside evidence sacrifices even genuinely saved time. -/
theorem lost_freedom (prior : Nat × Nat → Bool)
    (safe : NoExemption rule (prior ∘ see)) (n : Nat) :
    prior (see (saved n)) = true ∧ rule (saved n) = false := by
  obtain ⟨u, v, a, d⟩ := same_record n
  exact ⟨(cost_of_caution prior (v.trans u.symm) d a safe).1, a⟩

/-- The service can last for both schedules even though one needs repair. -/
theorem stable_is_not_reciprocal (n reserve : Nat) :
    Lasts (need (saved n)) reserve (done (roster (saved n))) ∧
    Lasts (need (transferred n)) reserve (done (roster (transferred n))) ∧
    rule (saved n) ≠ rule (transferred n) := by
  obtain ⟨_, _, a, b⟩ := same_record n
  simp only [lasts_iff, a, b]
  simp [need, done, roster, saved, transferred]

/-- In a repaired schedule I supply the missing hours. My colleague returns
to the agreed workload. No new resource is assumed for already saved work. -/
def settle (w : Week) (repair : Bool) : Roster :=
  if repair then [⟨w.me.assigned, w.me.assigned⟩,
                  ⟨w.colleague.assigned, w.colleague.assigned⟩] else roster w

/-- An end-to-end guarantee for every week in this family. The reader sees
only its private record and the permitted bit. It preserves warranted time off,
eliminates unagreed extra work, and covers the common service every period. -/
theorem reviewed_outcome (w : Week) (reserve : Nat) :
    let a := judge (see w) (receipt ask (see w) (testimony w))
    let final := settle w a
    (a = false ↔ w.me.done = w.me.assigned) ∧
    extra final = 0 ∧ gaps final = 0 ∧ Lasts (need w) reserve (done final) := by
  dsimp only
  rw [correct, lasts_iff]
  have u := w.ownBound
  have v := w.otherBound
  have z := w.noSurplus
  by_cases owes : w.me.done < w.me.assigned
  · simp [settle, rule, owes, extra, gaps, done, need]
    omega
  · have m : w.me.done = w.me.assigned := by omega
    have c : w.colleague.done = w.colleague.assigned := by omega
    simp [settle, rule, roster, m, c, extra, gaps, done, need]

theorem traces :
    (see (saved 0), testimony (saved 0), rule (saved 0)) = ((0,0),false,false) ∧
    (see (transferred 0), testimony (transferred 0), rule (transferred 0)) =
      ((0,0),true,true) ∧
    (see deferred, testimony deferred, rule deferred) = ((0,4),false,true) ∧
    12 / (need deferred - done (roster deferred)) = 3 ∧ 12 / (8-0) = 1 := by
  decide +kernel

end Friday

/-! ## 6. The deadline for a correction that preserves continuity

A different question from whether an initial allocation was fair. Suppose
a fixed gap h remains each period until it is repaired. In any period a
colleague can draw on their finite additional hours P and the service can
draw on its stock R. Both are measured in hours of work, one for one, with
no replenishment of either buffer. The split may change in every period.
Repair removes the recurrent gap from the next period. -/

namespace Delay

/-- Exists a feasible schedule of splits for t periods. -/
def Cover (h : Nat) : Nat → Nat → Nat → Prop
  | 0, _, _ => True
  | t+1, p, r => ∃ a b, a ≤ p ∧ b ≤ r ∧ a+b = h ∧ Cover h t (p-a) (r-b)

/-- Necessity allows arbitrary reallocations over time. Sufficiency follows
by using at most the available private buffer and covering the remainder
from the shared reserve. This construction makes no moral recommendation. -/
theorem cover_iff (h t p r : Nat) : Cover h t p r ↔ t*h ≤ p+r := by
  induction t generalizing p r with
  | zero => simp [Cover]
  | succ t ih =>
    rw [Cover, Nat.succ_mul]
    constructor
    · rintro ⟨a, b, pa, rb, hab, future⟩
      have left := (ih (p-a) (r-b)).mp future
      omega
    · intro enough
      refine ⟨min p h, h - min p h, by omega, by omega, by omega, ?_⟩
      apply (ih _ _).mpr
      omega

theorem deadline {h : Nat} (positive : 0 < h) (t p r : Nat) :
    Cover h t p r ↔ t ≤ (p+r)/h := by
  rw [cover_iff, Nat.le_div_iff_mul_le positive]

/-- A strictly positive repeated gap cannot be hidden indefinitely in finite
buffers. After genuine savings have eliminated it, no buffer is required. -/
theorem indefinitely_iff (h p r : Nat) : (∀ t, Cover h t p r) ↔ h = 0 := by
  constructor
  · intro survive
    by_cases zero : h = 0
    · exact zero
    · have a := (deadline (by omega : 0 < h) ((p+r)/h + 1) p r).mp (survive _)
      omega
  · intro zero t
    rw [cover_iff, zero]
    simp

/-- This particular footprint is determined by the audited hours. -/
theorem from_friday (w : Friday.Week) (t p r : Nat) :
    Cover (Friday.shifted w + Friday.draw w) t p r ↔
      t * (w.me.assigned - w.me.done) ≤ p+r := by
  rw [← Friday.incidence, cover_iff]

/-- Once a verdict is implemented, a correctly settled plan has no gap left. -/
theorem after_review (w : Friday.Week) (p r : Nat) :
    let a := Friday.judge (Friday.see w)
      (Review.receipt Friday.ask (Friday.see w) (Friday.testimony w))
    ∀ t, Cover (Commons.gaps (Friday.settle w a)) t p r := by
  apply (indefinitely_iff _ _ _).mpr
  exact (Friday.reviewed_outcome w r).2.2.1

theorem five_fridays :
    Cover 4 5 8 12 ∧ ¬ Cover 4 6 8 12 ∧
    Cover 4 2 8 0 ∧ ¬ Cover 4 3 8 0 ∧
    Cover 4 3 0 12 ∧ ¬ Cover 4 4 0 12 ∧
    Cover 8 1 0 12 ∧ ¬ Cover 8 2 0 12 := by
  simp [cover_iff]

end Delay
end CumulativeAccessibility.RuleReciprocity
