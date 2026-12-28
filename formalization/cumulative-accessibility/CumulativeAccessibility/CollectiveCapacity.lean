import CumulativeAccessibility.PowerAndCorrection

/-!
# Collective capacity and the power to exclude (D125)

Can a partnership lose the ability to correct itself as a consequence of its own
success?  This file studies that question for two parties.  It builds on
`PowerAndCorrection` (D124).  The note is
`research/power-and-correction/README.md`.

A joint task uses one private bit from each side.  Correct decisions create
productive capacity.  Who can withdraw access to that capacity affects the next
reports.

**What it proves.**
* `joint_iff_reciprocal` links the task to the earlier reporting model.
* `sustainable_iff`: unlimited progress is guaranteed, whatever the cases and
  threats, exactly when at every stage neither side can silence the other.
* `allocation_iff`, `least_repair`, `secure_share`: how much must be protected.
  With a bounded willingness to speak, the protected share has to approach the
  whole as capacity grows.
* `Contest.incentive_threshold`, `Contest.competing_paths`,
  `Contest.reversal_criterion`: when the weaker side keeps taking the lead, each
  change of leader raises the largest threat, while the lead stays one unit.
* `Contest.actual_stall`, `peaceful_growth`: the same rights can stall under
  threats and work for ever without them.
* `Interviews.repeated_price`, `Timing.cumulative_learning`: the same protection
  can be used twice if the facts stay the same.
* `Participation.visible_first_move`: in a separate game, one visible first
  contribution ends mutual withholding.

**Three additions (section 9).**
* `Contest.willingness_must_keep_up`: without protection the race stays safe
  exactly when, at every stage, both sides can withstand the largest threat.
* `Interviews.anyone_in_stages`, `Interviews.anyone_at_once`: hearing one side at
  a time needs the larger of the two powers, hearing both at once their sum, also
  when nothing is promised about whether people are truthful once it is safe.

**Already in the repository.**  `PowerDistribution` shows that whoever chooses the
transfer chooses who fails, and lists several powerful parties and how power is
gained as not covered.  This file treats two parties and one way of gaining power.

**Limits.**  These are conditional results about two parties with fixed,
noise-free replies.  Utility and access use the same unit by assumption, and
`Team` promises that both speakers are truthful once it is safe.  Threats are
possible costs of speaking, not a prediction that anyone will punish.  The
guarantee is a worst case: losing it does not mean that things go wrong.  The
contest assumes a private prize for leading and choices that look one step ahead.
In `Timing` the protection for the interviews is given, not produced: in the race
every new unit has already been claimed by one side.  It also needs facts that
stay the same and no revenge afterwards.  Costs of protection, more than two
parties and capture of the safeguard are not covered.  No literature audit has
been done, so nothing is claimed to be new.

Core Lean only, no Mathlib.
-/

set_option autoImplicit false

namespace CumulativeAccessibility.CollectiveCapacity
open PowerAndCorrection

/-! ## 1. Productive capacity and the ability to exclude

One unit is one useful service to which both participants currently have access.
A unit has either one unilateral controller or secure access for both. Withdrawing
a unit from the other party costs them one unit of reporting utility. Thus the
same unit can be productive and a source of pressure. A controller can threaten
any number up to their total, with no automatic transfer of the service.

A and B each see one private bit. Imagine aligning two devices. The required
action is to switch exactly when their settings differ. Every input pair is
possible. They send simultaneous reports to a joint decision procedure.
-/

structure Stock where
  heldA : Nat
  heldB : Nat
  secure : Nat
  deriving DecidableEq, Repr

def Stock.capacity (s : Stock) := s.heldA + s.heldB + s.secure

/-- Access remaining to B after maximal exclusion by A, and conversely. -/
def Stock.withoutA (s : Stock) := s.heldB + s.secure
def Stock.withoutB (s : Stock) := s.heldA + s.secure
def Stock.powerA (s : Stock) := s.capacity - s.withoutA
def Stock.powerB (s : Stock) := s.capacity - s.withoutB

@[simp] theorem powerA_eq (s : Stock) : s.powerA = s.heldA := by
  unfold Stock.powerA Stock.capacity Stock.withoutA
  omega

@[simp] theorem powerB_eq (s : Stock) : s.powerB = s.heldB := by
  unfold Stock.powerB Stock.capacity Stock.withoutB
  omega

/-- With no threat, both speakers would faithfully report their own bit.
The check concerns the local bit. It can be zero, as in all worked examples. -/
structure Team where
  a : Party
  b : Party
  check : Nat
  readyA : CanTell a ⟨0, 0, check⟩
  readyB : CanTell b ⟨0, 0, check⟩

/-- The subscript names the speaker whose incentive is at stake. -/
def Team.hA (d : Team) := d.a.care + d.a.gain
def Team.hB (d : Team) := d.b.care + d.b.gain

theorem positive_margins (d : Team) : 0 < d.hA ∧ 0 < d.hB := by
  have ha := (can_tell_iff _ _).mp d.readyA
  have hb := (can_tell_iff _ _).mp d.readyB
  simpa [Team.hA, Team.hB] using And.intro ha.1 hb.1

structure Trial where
  bitA : Bool
  bitB : Bool
  threatA : Nat
  threatB : Nat
  deriving Repr

abbrev Reports := Bool × Bool
abbrev Reader := Reports → Bool

def parity (m : Reports) : Bool := xor m.1 m.2
def Trial.answer (t : Trial) : Bool := xor t.bitA t.bitB

/-- Threats are capped by actual access rights. A's threat bears on B. -/
def messages (d : Team) (s : Stock) (t : Trial) : Reports :=
  (speaks d.a ⟨min t.threatB s.powerB, 0, d.check⟩ t.bitA,
   speaks d.b ⟨min t.threatA s.powerA, 0, d.check⟩ t.bitB)

/-- No one-bit procedure using just one of the local settings can always
select the correct action, even with no pressure. -/
theorem neither_alone :
    (¬ ∃ f : Bool → Bool, ∀ x y, f x = xor x y) ∧
    (¬ ∃ f : Bool → Bool, ∀ x y, f y = xor x y) := by
  constructor
  · rintro ⟨f, h⟩
    have e := (h false false).symm.trans (h false true)
    contradiction
  · rintro ⟨f, h⟩
    have e := (h false false).symm.trans (h true false)
    contradiction

/-- A fixed decision rule must handle all four cases and all feasible threats. -/
def Solvable (d : Team) (s : Stock) : Prop :=
  ∃ read : Reader, ∀ t, read (messages d s t) = t.answer

def Open (d : Team) (s : Stock) : Prop := s.heldA < d.hB ∧ s.heldB < d.hA

/-- The reporter on one side must be able to withstand the opposite
controller's maximum threat. Secure units already have their protection. -/
theorem open_iff_reciprocal (d : Team) (s : Stock) :
    Open d s ↔ Reciprocal d.a d.b s.powerA s.powerB 0 0 d.check := by
  have ha := (can_tell_iff _ _).mp d.readyA
  have hb := (can_tell_iff _ _).mp d.readyB
  simp at ha hb
  simp only [Open, Team.hA, Team.hB, Reciprocal, powerA_eq, powerB_eq,
    robust_iff, needed]
  omega

theorem faithful_below (x : Party) {c p : Nat} (ok : CanTell x ⟨0, 0, c⟩)
    (low : p < x.care + x.gain) (b : Bool) : speaks x ⟨p, 0, c⟩ b = b := by
  apply (can_tell_iff_faithful _ _).mp
  rw [can_tell_iff] at ok ⊢
  simp at ok ⊢
  omega

theorem open_reports {d : Team} {s : Stock} (h : Open d s) (t : Trial) :
    messages d s t = (t.bitA, t.bitB) := by
  simp only [messages, powerA_eq, powerB_eq]
  exact Prod.ext (faithful_below d.a d.readyA (Nat.lt_of_le_of_lt (Nat.min_le_right _ _) h.2) _)
    (faithful_below d.b d.readyB (Nat.lt_of_le_of_lt (Nat.min_le_right _ _) h.1) _)

/-- A constructive witness to lost information. It suffices to vary the bit
of one exposed speaker. The two trials require opposite joint decisions. -/
theorem collision {d : Team} {s : Stock} (h : ¬ Open d s) :
    ∃ t u, messages d s t = messages d s u ∧ t.answer ≠ u.answer := by
  by_cases a : d.hB ≤ s.heldA
  · refine ⟨⟨false, false, s.heldA, 0⟩, ⟨false, true, s.heldA, 0⟩, ?_, by simp [Trial.answer]⟩
    simp [messages, fear_hides d.b (c := d.check) a]
  · have b : d.hA ≤ s.heldB := by unfold Open at h; omega
    refine ⟨⟨false, false, 0, s.heldB⟩, ⟨true, false, 0, s.heldB⟩, ?_, by simp [Trial.answer]⟩
    simp [messages, fear_hides d.a (c := d.check) b]

theorem solvable_iff (d : Team) (s : Stock) : Solvable d s ↔ Open d s := by
  constructor
  · rintro ⟨read, correct⟩
    apply Classical.byContradiction
    intro bad
    obtain ⟨t, u, same, diff⟩ := collision bad
    exact diff ((correct t).symm.trans ((congrArg read same).trans (correct u)))
  · intro h
    exact ⟨parity, fun t => by rw [open_reports h]; rfl⟩

/-- Direct bridge to the previous formalization. -/
theorem joint_iff_reciprocal (d : Team) (s : Stock) :
    Solvable d s ↔ Reciprocal d.a d.b s.powerA s.powerB 0 0 d.check :=
  (solvable_iff d s).trans (open_iff_reciprocal d s)

/-- Power need not be exercised. Even an exposed system can work
indefinitely on a stream without threats. -/
theorem truthful_without_threats (d : Team) (s : Stock) (x y : Bool) :
    parity (messages d s ⟨x, y, 0, 0⟩) = xor x y := by
  simp [messages, parity, (can_tell_iff_faithful _ _).mp d.readyA,
    (can_tell_iff_faithful _ _).mp d.readyB]

/-! ## 2. A closed loop from information to production and back

A design fixes the rights and incentives in force after each number of
successful projects. A successful decision advances the system by one
project. Failure leaves those rights and incentives unchanged. The public
record contains the messages, decision and verdict of every previous round.
A policy may use all of it. Each round is a fresh task. No assumption says
that failure to guarantee a correct decision forces an actual error.
-/

structure Design where
  team : Nat → Team
  stock : Nat → Stock

structure Record where
  done : Nat
  past : List (Reports × Bool × Bool)
  deriving Repr

abbrev Policy := Record → Reader
abbrev Cases := Record → Trial

def step (g : Design) (π : Policy) (e : Cases) (r : Record) : Record :=
  let t := e r
  let m := messages (g.team r.done) (g.stock r.done) t
  let act := π r m
  let good := act == t.answer
  ⟨if good then r.done + 1 else r.done, (m, act, good) :: r.past⟩

def play (g : Design) (π : Policy) (e : Cases) : Nat → Record
  | 0 => ⟨0, []⟩
  | n + 1 => step g π e (play g π e n)

def cooperate : Policy := fun _ => parity

/-- Some policy completes arbitrarily many projects against every possible
sequence of cases. It can afford to make mistakes or wait between successes. -/
def Sustainable (g : Design) : Prop :=
  ∃ π, ∀ e : Cases, ∀ goal : Nat, ∃ t, goal ≤ (play g π e t).done

theorem done_step (g : Design) (π : Policy) (e : Cases) (r : Record) :
    (step g π e r).done =
      if π r (messages (g.team r.done) (g.stock r.done) (e r)) = (e r).answer
        then r.done + 1 else r.done := by simp [step]

/-- At every open stage the simple rule succeeds for every input and threat. -/
theorem full_speed_through {g : Design} {n : Nat}
    (good : ∀ i, i < n → Open (g.team i) (g.stock i)) (e : Cases) :
    (play g cooperate e n).done = n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have prev := ih (fun i hi => good i (by omega))
    rw [play, done_step, prev, open_reports (good n (by omega))]
    simp [cooperate, parity, Trial.answer]

/-- If even one stage permits a collision, for every deterministic policy
there exists a stream of trials that keeps the system from passing that
stage. Each case is selected from the policy and the past, before the
current messages or action. The case may change following each attempt. -/
theorem blocked_stage {g : Design} {n : Nat} (bad : ¬ Open (g.team n) (g.stock n))
    (π : Policy) : ∃ e, ∀ t, (play g π e t).done ≤ n := by
  obtain ⟨x, y, same, diff⟩ := collision bad
  let e : Cases := fun r =>
    if π r (messages (g.team n) (g.stock n) x) = x.answer then y else x
  have wrong (r : Record) :
      π r (messages (g.team n) (g.stock n) (e r)) ≠ (e r).answer := by
    unfold e
    split
    · rename_i h
      rw [← same, h]
      exact diff
    · assumption
  refine ⟨e, ?_⟩
  intro t
  induction t with
  | zero => exact Nat.zero_le _
  | succ t ih =>
    rw [play, done_step]
    by_cases atLimit : (play g π e t).done = n
    · rw [atLimit, if_neg (wrong _)]
      exact Nat.le_refl _
    · split <;> omega

/-- The worst-case guarantee is exact. Demanding only eventual progress
gives the same threshold as demanding a correct answer on every round. -/
theorem sustainable_iff (g : Design) :
    Sustainable g ↔ ∀ n, Open (g.team n) (g.stock n) := by
  constructor
  · rintro ⟨π, progress⟩ n
    apply Classical.byContradiction
    intro bad
    obtain ⟨e, bound⟩ := blocked_stage bad π
    obtain ⟨t, h⟩ := progress e (n + 1)
    have := bound t
    omega
  · intro h
    exact ⟨cooperate, fun e goal => ⟨goal, Nat.le_of_eq
      (full_speed_through (fun i _ => h i) e).symm⟩⟩

theorem exact_frontier {g : Design} {k : Nat}
    (before : ∀ i, i < k → Open (g.team i) (g.stock i))
    (stop : ¬ Open (g.team k) (g.stock k)) :
    (∀ e, (play g cooperate e k).done = k) ∧
    (∀ π, ∃ e, ∀ t, (play g π e t).done ≤ k) :=
  ⟨full_speed_through before, blocked_stage stop⟩

/-- The same architecture can generate unbounded successful collaboration
without coercion, even when its worst-case guarantee is finite. -/
theorem peaceful_growth (g : Design) (inputs : Record → Bool × Bool) (n : Nat) :
    let e : Cases := fun r => ⟨(inputs r).1, (inputs r).2, 0, 0⟩
    (play g cooperate e n).done = n := by
  intro e
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [play, done_step, ih]
    simp only [e, cooperate, truthful_without_threats, Trial.answer, if_true]

/-! ## 3. How much capacity must be protected?

A safeguard moves a unit into the secure stock. The service remains usable.
The right to withdraw it unilaterally disappears. Two different questions
arise depending on whether exclusive control can also be reassigned.
-/

/-- Maximum total number of units that can remain subject to unilateral
withdrawal if assignments can be chosen freely. -/
def budget (d : Team) := (d.hB - 1) + (d.hA - 1)

def floorSecure (d : Team) (total : Nat) := total - budget d

theorem exposure_bound {d : Team} {s : Stock} (h : Open d s) :
    s.heldA + s.heldB ≤ budget d ∧ floorSecure d s.capacity ≤ s.secure := by
  unfold Open at h
  unfold floorSecure Stock.capacity budget
  omega

/-- Fill A's safe allowance first, then B's. Protect the rest. -/
def allocate (d : Team) (total secure : Nat) : Stock :=
  let assigned := total - secure
  let a := min assigned (d.hB - 1)
  ⟨a, assigned - a, secure⟩

/-- Exact feasibility with transferable control. The necessity inequality
alone does not certify the particular allocation currently in force. -/
theorem allocation_iff (d : Team) (total secure : Nat) :
    (∃ s : Stock, s.capacity = total ∧ s.secure = secure ∧ Solvable d s) ↔
      secure ≤ total ∧ floorSecure d total ≤ secure := by
  constructor
  · rintro ⟨s, rfl, rfl, ok⟩
    exact ⟨by unfold Stock.capacity; omega, (exposure_bound ((solvable_iff _ _).mp ok)).2⟩
  · rintro ⟨le, room⟩
    have := positive_margins d
    unfold floorSecure budget at room
    refine ⟨allocate d total secure, ?_, rfl, (solvable_iff _ _).mpr ?_⟩
    · simp only [allocate, Stock.capacity]
      omega
    · simp only [allocate, Open]
      omega

/-- Protect only the excess in each direction. -/
def repair (d : Team) (s : Stock) : Stock :=
  let a := min s.heldA (d.hB - 1)
  let b := min s.heldB (d.hA - 1)
  ⟨a, b, s.secure + (s.heldA - a) + (s.heldB - b)⟩

def ProtectionOf (original revised : Stock) : Prop :=
  revised.capacity = original.capacity ∧ revised.heldA ≤ original.heldA ∧
  revised.heldB ≤ original.heldB

/-- This repair preserves capacity. Among changes that cannot give either
party new exclusive rights, it minimizes additional secure units. -/
theorem least_repair (d : Team) (s : Stock) :
    ProtectionOf s (repair d s) ∧ Solvable d (repair d s) ∧
    ∀ t, ProtectionOf s t → Solvable d t → (repair d s).secure ≤ t.secure := by
  have pos := positive_margins d
  simp only [ProtectionOf, Stock.capacity, solvable_iff, Open, repair]
  constructor
  · omega
  constructor
  · omega
  intro t h good
  omega

/-- The two directional protection costs are exactly the quantities
computed in the earlier one-speaker theorem. -/
theorem repair_price (d : Team) (s : Stock) :
    (repair d s).secure = s.secure + needed d.b s.powerA + needed d.a s.powerB := by
  have pos := positive_margins d
  simp only [repair, needed, powerA_eq, powerB_eq, Team.hA, Team.hB] at *
  omega

/-- The dynamic lower bound permits changing incentives. -/
theorem protection_must_keep_up {g : Design} (safe : Sustainable g) (n : Nat) :
    (g.stock n).capacity ≤ (g.stock n).secure + budget (g.team n) := by
  have h := (exposure_bound ((sustainable_iff _).mp safe n)).1
  unfold Stock.capacity
  omega

/-- If the budget stays bounded, arbitrarily large capacity requires
arbitrarily large secure capacity. -/
theorem secure_unbounded {g : Design} (safe : Sustainable g)
    {b : Nat} (bounded : ∀ n, budget (g.team n) ≤ b)
    (growth : ∀ k, ∃ n, k ≤ (g.stock n).capacity) :
    ∀ k, ∃ n, k ≤ (g.stock n).secure := by
  intro k
  obtain ⟨n, hn⟩ := growth (k + b)
  have := protection_must_keep_up safe n
  have := bounded n
  exact ⟨n, by omega⟩

/-- Above a computable scale the secure fraction exceeds any prescribed
(k - 1)/k, for k positive. Stated without division, including budget zero. -/
theorem secure_share {g : Design} (safe : Sustainable g) {n k : Nat} (hk : 0 < k)
    (large : k * budget (g.team n) < (g.stock n).capacity) :
    (k - 1) * (g.stock n).capacity < k * (g.stock n).secure := by
  have le := Nat.mul_le_mul_left k (protection_must_keep_up safe n)
  rw [Nat.mul_add] at le
  have eq : k * (g.stock n).capacity =
      (k - 1) * (g.stock n).capacity + (g.stock n).capacity := by
    conv => lhs; lhs; rw [← Nat.sub_add_cancel hk]
    rw [Nat.succ_mul]
  omega

def repaired (g : Design) : Design :=
  ⟨g.team, fun n => repair (g.team n) (g.stock n)⟩

/-- The pointwise repair restores sustainable learning for any stock path.
It assumes a safeguard can be installed before the next task. -/
theorem repaired_sustainable (g : Design) :
    Sustainable (repaired g) ∧
    ∀ n, ((repaired g).stock n).capacity = (g.stock n).capacity := by
  constructor
  · rw [sustainable_iff]
    intro n
    exact (solvable_iff _ _).mp (least_repair _ _).2.1
  · intro n
    exact (least_repair _ _).1.1

/-- The first directional violation gives a ceiling even if both parties
could perform flawlessly on earlier projects. -/
theorem excess_blocks {g : Design} {n : Nat}
    (h : (g.stock n).secure + budget (g.team n) < (g.stock n).capacity) :
    ∀ π, ∃ e, ∀ t, (play g π e t).done ≤ n := by
  apply blocked_stage
  intro op
  have := (exposure_bound op).1
  unfold Stock.capacity at h
  omega

/-! ## 4. A game of counterpower

Each successful project creates two additional units. The party with fewer
exclusive rights chooses k of them to control, at a private cost of one
point per right. The other units have secure access. Gaining a strict lead
is worth v points to the chooser. The common productive return is independent
of k and omitted from utility. The payoff is conditional on completion.
This is a myopic choice, not a repeated-game equilibrium claim.

The initial stock gives A one right. Starting one behind, the chooser can
take neither unit, draw level, or overtake. The rule does not prescribe
which option is taken or that leadership must change.
-/
namespace Contest

def initial : Stock := ⟨1, 0, 0⟩

def claim (s : Stock) (k : Nat) : Stock :=
  if s.heldA < s.heldB then
    ⟨s.heldA + k, s.heldB, s.secure + (2 - k)⟩
  else
    ⟨s.heldA, s.heldB + k, s.secure + (2 - k)⟩

theorem creates_two (s : Stock) {k : Nat} (hk : k ≤ 2) :
    (claim s k).capacity = s.capacity + 2 := by
  unfold claim
  split <;> simp only [Stock.capacity] <;> omega

/-- Two points of private endowment cover the cost of securing rights. -/
def payoff (v : Nat) (s : Stock) (k : Nat) : Nat :=
  (2 - k) + if max s.heldA s.heldB < min s.heldA s.heldB + k then v else 0

def Best (v : Nat) (s : Stock) (k : Nat) : Prop :=
  k ≤ 2 ∧ ∀ j, j ≤ 2 → payoff v s j ≤ payoff v s k

def GapOne (s : Stock) := max s.heldA s.heldB = min s.heldA s.heldB + 1

/-- The prize has an exact threshold. At equality both extremes are optimal.
Taking one unit is dominated since merely matching the leader earns no prize. -/
theorem best_iff (v : Nat) {s : Stock} (gap : GapOne s) (k : Nat) :
    Best v s k ↔ (k = 0 ∧ v ≤ 2) ∨ (k = 2 ∧ 2 ≤ v) := by
  have values (j : Nat) :
      payoff v s j = 2 - j + if 1 < j then v else 0 := by
    unfold payoff
    simp only [show max s.heldA s.heldB = _ from gap, Nat.add_lt_add_iff_left]
  constructor
  · rintro ⟨hk, h⟩
    have low := h 0 (by decide)
    have high := h 2 (by decide)
    by_cases h1 : 1 < k <;> simp [values, h1] at low high <;> omega
  · intro opt
    refine ⟨by omega, fun j hj => ?_⟩
    rw [values, values]
    split <;> split <;> omega

/-- A path is indexed by completed projects. If production stops, no
additional grants are made. -/
def Follows (v : Nat) (f : Nat → Stock) : Prop :=
  f 0 = initial ∧ ∀ n, ∃ k, Best v (f n) k ∧ f (n + 1) = claim (f n) k

theorem all_paths_grow {v : Nat} {f : Nat → Stock} (h : Follows v f) (n : Nat) :
    (f n).capacity = 1 + 2 * n := by
  induction n with
  | zero => rw [h.1]; rfl
  | succ n ih =>
    obtain ⟨k, opt, eq⟩ := h.2 n
    rw [eq, creates_two _ opt.1, ih]
    omega

def commons (n : Nat) : Stock := ⟨1, 0, 2 * n⟩

def race (n : Nat) : Stock :=
  if n % 2 = 0 then ⟨n + 1, n, 0⟩ else ⟨n, n + 1, 0⟩

theorem commons_gap (n : Nat) : GapOne (commons n) := by rfl

theorem race_gap (n : Nat) : GapOne (race n) := by
  unfold GapOne race
  split <;> simp only <;> omega

theorem commons_step (n : Nat) : commons (n + 1) = claim (commons n) 0 := by
  simp [commons, claim, Nat.mul_succ]

theorem race_step (n : Nat) : race (n + 1) = claim (race n) 2 := by
  by_cases even : n % 2 = 0
  · have odd : (n + 1) % 2 ≠ 0 := by omega
    simp [race, even, odd, claim]
  · have next : (n + 1) % 2 = 0 := by omega
    simp [race, even, next, claim]

theorem commons_optimal {v : Nat} (low : v ≤ 2) : Follows v commons :=
  ⟨rfl, fun n => ⟨0, (best_iff _ (commons_gap n) _).mpr (Or.inl ⟨rfl, low⟩), commons_step n⟩⟩

theorem race_optimal {v : Nat} (high : 2 ≤ v) : Follows v race :=
  ⟨rfl, fun n => ⟨2, (best_iff _ (race_gap n) _).mpr (Or.inr ⟨rfl, high⟩), race_step n⟩⟩

/-- The power paths are derived from choices. Alternation was not imposed. -/
theorem unique_low {v : Nat} (low : v < 2) {f : Nat → Stock} (h : Follows v f) :
    f = commons := by
  funext n
  induction n with
  | zero => exact h.1
  | succ n ih =>
    obtain ⟨k, opt, eq⟩ := h.2 n
    rw [ih] at opt eq
    rw [best_iff _ (commons_gap n)] at opt
    rw [eq, show k = 0 by omega, ← commons_step]

theorem unique_high {v : Nat} (high : 2 < v) {f : Nat → Stock} (h : Follows v f) :
    f = race := by
  funext n
  induction n with
  | zero => exact h.1
  | succ n ih =>
    obtain ⟨k, opt, eq⟩ := h.2 n
    rw [ih] at opt eq
    rw [best_iff _ (race_gap n)] at opt
    rw [eq, show k = 2 by omega, ← race_step]

theorem leader_reverses (n : Nat) :
    ((race (n + 1)).heldA > (race (n + 1)).heldB ↔ (race n).heldB > (race n).heldA) ∧
    max (race n).heldA (race n).heldB = n + 1 ∧
    min (race n).heldA (race n).heldB = n := by
  rw [race_step]
  unfold race
  split <;> simp [claim, show ¬ n + 1 < n by omega] <;> omega

/-- Identical amounts of productive capacity at every completed stage,
different assignments of the means of exclusion. -/
theorem equal_output (n : Nat) : (commons n).capacity = (race n).capacity := by
  rw [all_paths_grow (commons_optimal (v := 2) (by decide)),
    all_paths_grow (race_optimal (v := 2) (by decide))]

end Contest

/-! ## 5. Counting reversals and locating the first failure

For symmetric speakers, k is how many units of pressure either can
withstand. The reporting value is k+1. The actors have no gain from
speaking and there is no selective penalty or check.
-/

def equalTeam (k : Nat) : Team where
  a := ⟨k + 1, 0, 0⟩
  b := ⟨k + 1, 0, 0⟩
  check := 0
  readyA := by rw [can_tell_iff]; simp
  readyB := by rw [can_tell_iff]; simp

theorem equal_open (k : Nat) (s : Stock) :
    Open (equalTeam k) s ↔ max s.heldA s.heldB ≤ k := by
  simp only [Open, equalTeam, Team.hA, Team.hB]
  omega

namespace Contest

def economy (k : Nat) (f : Nat → Stock) : Design := ⟨fun _ => equalTeam k, f⟩

def leadsA (s : Stock) := decide (s.heldB < s.heldA)

def change (s t : Stock) := if leadsA s = leadsA t then 0 else 1

/-- Count actual changes of leader, including paths with ties in payoffs. -/
def reversals (f : Nat → Stock) : Nat → Nat
  | 0 => 0
  | n + 1 => reversals f n + change (f n) (f (n + 1))

theorem move_gap {v k : Nat} {s : Stock} (gap : GapOne s) (opt : Best v s k) :
    GapOne (claim s k) ∧
    max (claim s k).heldA (claim s k).heldB =
      max s.heldA s.heldB + change s (claim s k) := by
  have act := (best_iff _ gap _).mp opt
  unfold GapOne at *
  have either : s.heldA + 1 = s.heldB ∨ s.heldB + 1 = s.heldA := by omega
  have choice : k = 0 ∨ k = 2 := by omega
  rcases either with h | h <;> rcases choice with rfl | rfl
  · have lt : s.heldA < s.heldB := by omega
    simp [claim, lt, change, leadsA] <;> omega
  · have lt : s.heldA < s.heldB := by omega
    have inv : s.heldB < s.heldA + 2 := by omega
    have no : ¬ s.heldB < s.heldA := by omega
    simp [claim, lt, change, leadsA, inv, no] <;> omega
  · have ge : ¬ s.heldA < s.heldB := by omega
    simp [claim, ge, change, leadsA] <;> omega
  · have ge : ¬ s.heldA < s.heldB := by omega
    have inv : ¬ s.heldB + 2 < s.heldA := by omega
    have lt : s.heldB < s.heldA := by omega
    simp [claim, ge, change, leadsA, inv, lt] <;> omega

/-- A reversal increases the leader's power even though the lead stays
one unit. A protected addition leaves both quantities unchanged. -/
theorem power_by_reversals {f : Nat → Stock} {v : Nat} (h : Follows v f) (n : Nat) :
    GapOne (f n) ∧
    max (f n).heldA (f n).heldB = reversals f n + 1 := by
  induction n with
  | zero => rw [h.1]; exact ⟨by rfl, by rfl⟩
  | succ n ih =>
    obtain ⟨k, opt, eq⟩ := h.2 n
    have step := move_gap ih.1 opt
    rw [reversals, eq, step.2, ih.2]
    exact ⟨step.1, by omega⟩

/-- Sharp at the indifferent prize as well. Fewer than k exchanges of power
can be harmless, even over infinitely many productive projects. -/
theorem reversal_criterion {v : Nat} {f : Nat → Stock} (path : Follows v f) (k : Nat) :
    Sustainable (economy k f) ↔ ∀ n, reversals f n < k := by
  rw [sustainable_iff]
  simp only [economy, equal_open, (power_by_reversals path _).2, Nat.succ_le_iff]

theorem commons_sustainable {k : Nat} (h : 0 < k) : Sustainable (economy k commons) := by
  rw [sustainable_iff]
  intro n
  exact (equal_open k _).mpr (show max 1 0 ≤ k from h)

theorem race_open (k n : Nat) :
    Open (equalTeam k) (race n) ↔ n < k := by
  rw [equal_open, (leader_reverses n).2.1]
  omega

/-- Every sequence allows the first k successes under the joint rule.
After that, some continuation defeats even a history-dependent rule. -/
theorem race_frontier (k : Nat) :
    (∀ e, (play (economy k race) cooperate e k).done = k) ∧
    (∀ π, ∃ e, ∀ t, (play (economy k race) π e t).done ≤ k) := by
  apply exact_frontier
  · exact fun i hi => (race_open k i).mpr hi
  · exact fun h => (Nat.lt_irrefl k) ((race_open k k).mp h)

theorem race_unsustainable (k : Nat) : ¬ Sustainable (economy k race) := by
  intro h
  have op := (sustainable_iff _).mp h k
  exact (Nat.lt_irrefl k) ((race_open k k).mp op)

/-- The private prize, relative to the price of taking both units,
determines the guarantee away from the tie. -/
theorem incentive_threshold {k v : Nat} (positive : 0 < k) (strict : v ≠ 2)
    {f : Nat → Stock} (path : Follows v f) :
    Sustainable (economy k f) ↔ v < 2 := by
  constructor
  · intro h
    by_cases low : v < 2
    · exact low
    · rw [unique_high (by omega) path] at h
      exact (race_unsustainable k h).elim
  · intro low
    rw [unique_low low path]
    exact commons_sustainable positive

/-- At the tie the same initial rights, payoffs, incentives and total output
at each stage support two optimal paths with opposite learning guarantees. -/
theorem competing_paths {k : Nat} (positive : 0 < k) :
    Follows 2 commons ∧ Follows 2 race ∧ commons 0 = race 0 ∧
    (∀ n, (commons n).capacity = (race n).capacity) ∧
    Sustainable (economy k commons) ∧ ¬ Sustainable (economy k race) :=
  ⟨commons_optimal (Nat.le_refl _), race_optimal (Nat.le_refl _), rfl,
    equal_output, commons_sustainable positive, race_unsustainable k⟩

/-- A concrete history with neither strategic guesses nor an adapting
adversary. The requested sanctions are fixed at k+1 and both bits are true.
At the first bad stage exactly one speaker is silent. -/
def pressure (k : Nat) : Cases := fun _ => ⟨true, true, k + 1, k + 1⟩

theorem pressure_misleads (k : Nat) :
    parity (messages (equalTeam k) (race k) (pressure k ⟨0, []⟩)) = true ∧
    (pressure k ⟨0, []⟩).answer = false := by
  unfold race
  split <;> simp [messages, pressure, equalTeam, speaks, parity, Trial.answer,
    Nat.min_eq_right (Nat.le_succ k)]

theorem actual_stall (k t : Nat) :
    (play (economy k race) cooperate (pressure k) (k + t)).done = k := by
  induction t with
  | zero => exact (race_frontier k).1 _
  | succ t ih =>
    rw [Nat.add_succ, play, done_step, ih]
    exact if_neg (by
      change parity (messages (equalTeam k) (race k) (pressure k ⟨0, []⟩)) ≠
        (pressure k ⟨0, []⟩).answer
      rw [(pressure_misleads k).1, (pressure_misleads k).2]
      decide)

/-- Counterexample to an unconditional protection law. If reporting value
increases in step with the maximum threat, even the race remains solvable.
This specifies a changing incentive. It does not derive one from growth. -/
theorem rising_stakes :
    let g : Design := ⟨fun n => equalTeam (n + 1), race⟩
    Sustainable g ∧ (∀ n, (g.stock n).secure = 0) ∧
    (∀ n, (g.stock n).capacity = 1 + 2 * n) := by
  intro g
  refine ⟨(sustainable_iff _).mpr (fun n => (race_open (n + 1) n).mpr (Nat.lt_succ_self _)),
    ?_, all_paths_grow (race_optimal (v := 2) (by decide))⟩
  intro n
  change (race n).secure = 0
  unfold race
  split <;> rfl

end Contest

/-! ## 6. Learning fixed facts in more than one observation

Can the same protection be used twice? Keep both private facts fixed and
allow a sequence of interviews before any irrevocable action. A test selects
a temporary arrangement of access rights. The free response is both private
bits, as each speaker is faithful without retaliation. Cost attempts are
fixed in the world, capped separately by the effective rights at each test.
There is no feedback about the true facts during the interviews.

The earlier certainty gate is reused directly. Every possible world must
be identified up to its free response before the listener can stop testing.
-/
namespace Interviews
open PowerAndCorrection.Counterfactual

variable {Q : Type}

def evidence (d : Team) (menu : Q → Stock) : Replies Trial Q Reports
  | t, none => (t.bitA, t.bitB)
  | t, some q => messages d (menu q) t

def Learnable (d : Team) (menu : Q → Stock) : Prop :=
  ∃ π, Waits (evidence d menu) π ∧ EventuallyReleases (evidence d menu) π

/-- Two interviews suffice. There need not be a single safe opportunity for
both reports at once. The reader can take one coordinate from each test. -/
theorem two_interviews {d : Team} {menu : Q → Stock} {u v : Q}
    (protectA : (menu u).heldB < d.hA) (protectB : (menu v).heldA < d.hB) :
    Sufficient (evidence d menu) [u, v] := by
  intro t w diff
  by_cases a : t.bitA = w.bitA
  · refine ⟨v, by simp, fun same => ?_⟩
    have low (z : Trial) : (messages d (menu v) z).2 = z.bitB := by
      simp only [messages, powerA_eq]
      exact faithful_below d.b d.readyB
        (Nat.lt_of_le_of_lt (Nat.min_le_right _ _) protectB) _
    have eq : t.bitB = w.bitB :=
      (low t).symm.trans ((congrArg Prod.snd same).trans (low w))
    exact diff (Prod.ext a eq)
  · refine ⟨u, by simp, fun same => ?_⟩
    have low (z : Trial) : (messages d (menu u) z).1 = z.bitA := by
      simp only [messages, powerB_eq]
      exact faithful_below d.a d.readyA
        (Nat.lt_of_le_of_lt (Nat.min_le_right _ _) protectA) _
    exact a ((low t).symm.trans ((congrArg Prod.fst same).trans (low w)))

theorem learnable_iff (d : Team) (menu : Q → Stock) :
    Learnable d menu ↔
      (∃ q, (menu q).heldB < d.hA) ∧ (∃ q, (menu q).heldA < d.hB) := by
  constructor
  · rintro ⟨π, gate, progress⟩
    have sep := release_requires_separation gate progress
    constructor
    · obtain ⟨q, h⟩ := sep ⟨false, false, 0, d.hA⟩ ⟨true, false, 0, d.hA⟩
        (by simp [evidence])
      refine ⟨q, ?_⟩
      apply Classical.byContradiction
      intro no
      have le := Nat.le_of_not_gt no
      exact h (by simp [evidence, messages, Nat.min_eq_left le,
        fear_hides d.a (p := d.hA) (c := d.check) (Nat.le_refl _)])
    · obtain ⟨q, h⟩ := sep ⟨false, false, d.hB, 0⟩ ⟨false, true, d.hB, 0⟩
        (by simp [evidence])
      refine ⟨q, ?_⟩
      apply Classical.byContradiction
      intro no
      have le := Nat.le_of_not_gt no
      exact h (by simp [evidence, messages, Nat.min_eq_left le,
        fear_hides d.b (p := d.hB) (c := d.check) (Nat.le_refl _)])
  · rintro ⟨⟨u, p⟩, ⟨v, q⟩⟩
    obtain ⟨gate, timing⟩ := scheduled_release (two_interviews p q)
    exact ⟨schedule [u, v], gate, fun t => ⟨2, (timing t 2).mpr (by simp)⟩⟩

/-- One unit of temporary protection shields one exclusive right.
An unused part of the budget has no effect. -/
structure Permit (funds : Nat) where
  againstA : Nat
  againstB : Nat
  within : againstA + againstB ≤ funds

def screened (s : Stock) {funds : Nat} (q : Permit funds) : Stock :=
  ⟨s.heldA - q.againstA, s.heldB - q.againstB,
   s.secure + min q.againstA s.heldA + min q.againstB s.heldB⟩

theorem same_capacity (s : Stock) {funds : Nat} (q : Permit funds) :
    (screened s q).capacity = s.capacity := by
  simp only [Stock.capacity, screened]
  omega

def protectA (d : Team) (s : Stock) := needed d.a s.powerB
def protectB (d : Team) (s : Stock) := needed d.b s.powerA

theorem one_interview_price (d : Team) (s : Stock) (funds : Nat) :
    (∃ q : Permit funds, Solvable d (screened s q)) ↔
    protectA d s + protectB d s ≤ funds := by
  have pos := positive_margins d
  simp only [solvable_iff, Open, screened, protectA, protectB, needed, powerA_eq,
    powerB_eq, Team.hA, Team.hB] at *
  constructor
  · rintro ⟨q, ok⟩
    have := q.within
    omega
  · intro price
    refine ⟨⟨s.heldA + 1 - (d.b.care + d.b.gain),
      s.heldB + 1 - (d.a.care + d.a.gain), by omega⟩, ?_⟩
    simp only
    omega

/-- The budget is renewable per interview. Delayed retaliation is excluded.
Repeated tests cannot beat this bound, even with adaptive choice of tests. -/
theorem repeated_price (d : Team) (s : Stock) (funds : Nat) :
    Learnable d (screened s (funds := funds)) ↔
    max (protectA d s) (protectB d s) ≤ funds := by
  have pos := positive_margins d
  rw [learnable_iff]
  simp only [screened, protectA, protectB, needed, powerA_eq, powerB_eq,
    Team.hA, Team.hB] at *
  constructor
  · rintro ⟨⟨q, ok⟩, ⟨r, good⟩⟩
    have := q.within
    have := r.within
    omega
  · intro room
    exact ⟨⟨⟨0, funds, by omega⟩, by simp only; omega⟩,
      ⟨⟨funds, 0, by omega⟩, by simp only; omega⟩⟩

/-- At reporting value four, each side needs two units to withstand five.
No single interview with two units suffices. Two such interviews do. -/
theorem sharing_protection :
    let d := equalTeam 3
    let s : Stock := ⟨5, 5, 0⟩
    (¬ ∃ q : Permit 2, Solvable d (screened s q)) ∧
    Learnable d (screened s (funds := 2)) := by
  intro d s
  rw [one_interview_price, repeated_price]
  decide

end Interviews

/-! ## 7. Openness as a voluntary choice

A separate participation game asks whether the partners choose to share in
the first place. Before a task each can commit to contribute a verifiable
local summary. Participation costs p even if the other party stays out.
The benefit h is obtained only if both contribute. Utilities are signed.
These are explicit participation payoffs, not an additional deduction from
the per-report payoffs. We compare the same benefit and exposure thresholds.
-/
namespace Participation

def value (h p : Nat) (me other : Bool) : Int :=
  if me then (if other then (h : Int) else 0) - (p : Int) else 0

def Strict (a b pA pB : Nat) (x y : Bool) : Prop :=
  value a pA (!x) y < value a pA x y ∧
  value b pB (!y) x < value b pB y x

/-- A and B here index the party paying the cost, so pA is B's power. -/
theorem contribute_iff (a b pA pB : Nat) :
    Strict a b pA pB true true ↔ pA < a ∧ pB < b := by
  simp [Strict, value] <;> omega

theorem withhold_iff (a b pA pB : Nat) :
    Strict a b pA pB false false ↔ 0 < pA ∧ 0 < pB := by
  simp [Strict, value] <;> omega

theorem cooperation_iff_solvable (d : Team) (s : Stock) :
    Strict d.hA d.hB s.powerB s.powerA true true ↔ Solvable d s := by
  rw [contribute_iff, solvable_iff, powerA_eq, powerB_eq]
  exact and_comm

/-- An open architecture can still support mutual withholding as a strict
Nash equilibrium. The initial commitment problem is separate from access. -/
theorem two_equilibria (d : Team) (s : Stock) (ok : Solvable d s)
    (pa : 0 < s.powerB) (pb : 0 < s.powerA) :
    Strict d.hA d.hB s.powerB s.powerA true true ∧
    Strict d.hA d.hB s.powerB s.powerA false false :=
  ⟨(cooperation_iff_solvable d s).mpr ok, (withhold_iff _ _ _ _).mpr ⟨pa, pb⟩⟩

/-- A moves first and cannot retract the contribution. B observes the move
and chooses a best response after either possible action. A anticipates B's
response. This is subgame perfection in this two-move game. -/
def Sequential (a b pA pB : Nat) (x : Bool) (reply : Bool → Bool) : Prop :=
  (∀ u v, value b pB v u ≤ value b pB (reply u) u) ∧
  (∀ u, value a pA u (reply u) ≤ value a pA x (reply x))

/-- A credible first move removes the withholding equilibrium here. The
first mover can be either party provided the corresponding conditions hold. -/
theorem visible_first_move {a b pA pB : Nat} (aGain : pA < a)
    (bGain : pB < b) (bCost : 0 < pB) (x : Bool) (reply : Bool → Bool) :
    Sequential a b pA pB x reply ↔ x = true ∧ reply = id := by
  constructor
  · rintro ⟨bestB, bestA⟩
    have r : reply = id := by
      funext u
      have h := bestB u u
      cases u <;> cases hq : reply _ <;> simp [value, hq] at h ⊢ <;> omega
    subst reply
    have h := bestA true
    exact ⟨by cases x <;> simp [value] at h ⊢ <;> omega, rfl⟩
  · rintro ⟨rfl, rfl⟩
    constructor
    · intro u v
      cases u <;> cases v <;> simp [value] <;> omega
    · intro u
      cases u <;> simp [value] <;> omega

/-- A record contains two private fields. The task only needs to know
whether those fields differ, e.g. whether a local adjustment is needed. -/
abbrev PrivateRecord := Bool × Bool
def summary (z : PrivateRecord) := xor z.1 z.2
def required (x y : PrivateRecord) := xor (summary x) (summary y)

/-- One bit from each party suffices while neither of the two raw fields
can be recovered exactly in all cases from its summary. -/
theorem selective_disclosure :
    (∀ x y, parity (summary x, summary y) = required x y) ∧
    (¬ ∃ f : Bool → Bool, ∀ z, f (summary z) = z.1) ∧
    (¬ ∃ f : Bool → Bool, ∀ z, f (summary z) = z.2) := by
  refine ⟨fun _ _ => rfl, ?_, ?_⟩
  · rintro ⟨f, h⟩
    have a : f false = false := h (false, false)
    have b : f false = true := h (true, true)
    exact Bool.false_ne_true (a.symm.trans b)
  · rintro ⟨f, h⟩
    have a : f false = false := h (false, false)
    have b : f false = true := h (true, true)
    exact Bool.false_ne_true (a.symm.trans b)

/-- A contingent counterexample to maximizing disclosure. The raw record
is assumed to cost more to expose (5 versus 2), with no additional reward
for the task. At value 4, participation switches from strictly attractive
given cooperation to strictly dominated. -/
theorem exposure_example :
    Strict 4 4 2 2 true true ∧ Strict 4 4 2 2 false false ∧
    Sequential 4 4 2 2 true id ∧
    ∀ other, value 4 5 true other < value 4 5 false other :=
  ⟨(contribute_iff _ _ _ _).mpr (by decide), (withhold_iff _ _ _ _).mpr (by decide),
   (visible_first_move (by decide) (by decide) (by decide) true id).mpr ⟨rfl, rfl⟩,
   fun other => by cases other <;> decide⟩

end Participation

/-! ## 8. The effect of timing on the contest

Hold the nominal rights path fixed. Protection is available only for the
interview and does not change the prize for holding formal control. The
calculation compares information requirements at each possible stage.
The participation payoffs of section 7 are not assumed here.
-/
namespace Timing
open Contest Interviews

/-- After n projects in the race, the larger exposure is n+1 and the
smaller is n. The identity of the more exposed speaker alternates. -/
theorem race_prices (k n : Nat) :
    let a := protectA (equalTeam k) (race n)
    let b := protectB (equalTeam k) (race n)
    a + b = (n + 1 - k) + (n - k) ∧ max a b = n + 1 - k := by
  intro a b
  simp only [a, b, protectA, protectB, powerA_eq, powerB_eq, needed, equalTeam, race]
  split <;> simp only <;> omega

/-- Number of projects before the first stage lacking a successful test.
Each stage has a fresh budget, with or without reuse within that stage. -/
theorem first_unsafe_stage (k n funds : Nat) :
    ((∃ q : Permit funds, Solvable (equalTeam k) (screened (race n) q)) ↔
      n < k + (funds + 1) / 2) ∧
    (Learnable (equalTeam k) (screened (race n) (funds := funds)) ↔
      n < k + funds) := by
  rw [one_interview_price, repeated_price, (race_prices k n).1, (race_prices k n).2]
  omega

/-- One unit of interview protection per completed project has two
different outcomes. After 2*k projects even the best single allocation
falls short, but sequential learning stays possible at every stage. -/
theorem one_unit_per_project {k : Nat} (positive : 0 < k) :
    (∀ n, Learnable (equalTeam k) (screened (race n) (funds := n))) ∧
    (∀ n, (∃ q : Permit n, Solvable (equalTeam k) (screened (race n) q)) ↔ n < 2 * k) := by
  constructor
  · intro n
    exact (first_unsafe_stage k n n).2.mpr (by omega)
  · intro n
    rw [(first_unsafe_stage k n n).1]
    omega

/-- No sequence of single-interview assignments with that growing budget
can restore the fresh-task guarantee. The obstruction holds for every
assignment, even if selected with knowledge of the entire rights path. -/
theorem single_interview_ceiling (k : Nat) (assign : (n : Nat) → Permit n) :
    let g := economy k (fun n => screened (race n) (assign n))
    ∀ π, ∃ e, ∀ t, (play g π e t).done ≤ 2 * k := by
  intro g
  apply blocked_stage
  intro h
  have yes : ∃ q : Permit (2*k), Solvable (equalTeam k) (screened (race (2*k)) q) :=
    ⟨assign _, (solvable_iff _ _).mpr h⟩
  have := (first_unsafe_stage k (2*k) (2*k)).1.mp yes
  omega

/-- An explicit schedule attaining the bound for stable facts. Against A
and against B here refer to whose power is constrained. -/
def guardA (n : Nat) : Permit n := ⟨n, 0, by omega⟩
def guardB (n : Nat) : Permit n := ⟨0, n, by omega⟩

def stagedMessages (k n : Nat) (t : Trial) : Reports :=
  ((messages (equalTeam k) (screened (race n) (guardB n)) t).1,
   (messages (equalTeam k) (screened (race n) (guardA n)) t).2)

/-- A single trial record supplies both interviews. The result is the full
pair of previously private facts, sufficient to perform the joint task. -/
theorem staged_faithful {k : Nat} (positive : 0 < k) (n : Nat) (t : Trial) :
    stagedMessages k n t = (t.bitA, t.bitB) := by
  have bound := (leader_reverses n).2.1
  have a : (screened (race n) (guardB n)).heldB < (equalTeam k).hA := by
    simp only [screened, guardB, equalTeam, Team.hA]
    omega
  have b : (screened (race n) (guardA n)).heldA < (equalTeam k).hB := by
    simp only [screened, guardA, equalTeam, Team.hB]
    omega
  simp only [stagedMessages, messages, powerA_eq, powerB_eq]
  exact Prod.ext
    (faithful_below _ (equalTeam k).readyA (Nat.lt_of_le_of_lt (Nat.min_le_right _ _) a) _)
    (faithful_below _ (equalTeam k).readyB (Nat.lt_of_le_of_lt (Nat.min_le_right _ _) b) _)

/-- The n-th completed task writes a learned pair to durable memory. -/
def notebook (k : Nat) (stream : Nat → Trial) : Nat → List Reports
  | 0 => []
  | n + 1 =>
    let book := notebook k stream n
    let t := stream n
    let learned := stagedMessages k book.length t
    if parity learned = t.answer then learned :: book else book

/-- Correctness of the entire stored record, newest fact first. The number
of successful entries, not elapsed time, funds the next pair of tests. -/
theorem cumulative_learning {k : Nat} (positive : 0 < k) (stream : Nat → Trial) (n : Nat) :
    notebook k stream n =
      ((List.range n).map (fun i => ((stream i).bitA, (stream i).bitB))).reverse ∧
    (notebook k stream n).length = n := by
  induction n with
  | zero => exact ⟨rfl, rfl⟩
  | succ n ih =>
    simp [notebook, ih.1, List.range_succ, staged_faithful positive, parity, Trial.answer]

/-- Reusing the first bit after it changes can select the wrong action.
These two records differ only in the first bit. -/
theorem drift_example :
    let first : Trial := ⟨false, false, 0, 0⟩
    let later : Trial := ⟨true, false, 0, 0⟩
    parity ((stagedMessages 3 6 first).1, (stagedMessages 3 6 later).2) ≠ later.answer := by
  decide

end Timing

/-! ## 9. Three additions

The first replaces `Contest.rising_stakes` by an exact condition.  The other two
repeat section 6 without the promise in `Team` that both speakers are truthful
once it is safe, as `PowerAndCorrection.Anyone` does for one speaker.
-/
namespace Contest

/-- **Willingness must keep up with power.**  In the race without any protected
stock, the largest threat after n projects is n+1.  The guarantee holds exactly
when at every stage both sides can withstand at least that much. -/
theorem willingness_must_keep_up (k : Nat → Nat) :
    Sustainable ⟨fun n => equalTeam (k n), race⟩ ↔ ∀ n, n < k n := by
  rw [sustainable_iff]
  exact forall_congr' fun n => race_open (k n) n

end Contest

namespace Interviews
open PowerAndCorrection.Counterfactual

/-- Two speakers about whom only a margin m is known.  They may stay silent or
raise false alarms even when it is safe. -/
structure AnyPair (m : Nat) where
  a : Party
  b : Party
  marginA : m ≤ a.care + a.gain
  marginB : m ≤ b.care + b.gain
  bitA : Bool
  bitB : Bool
  threatA : Nat
  threatB : Nat

variable {m : Nat}

/-- A test shows both reports under the remaining threats.  Release shows what
both would say freely, true or not. -/
def anyEvidence (c : Nat) (s : Stock) (funds : Nat) :
    Replies (AnyPair m) (Permit funds) Reports
  | t, none => (speaks t.a ⟨0, 0, c⟩ t.bitA, speaks t.b ⟨0, 0, c⟩ t.bitB)
  | t, some q =>
    (speaks t.a ⟨min t.threatB (screened s q).heldB, 0, c⟩ t.bitA,
     speaks t.b ⟨min t.threatA (screened s q).heldA, 0, c⟩ t.bitB)

/-- Someone who raises false alarms when it is free, and someone who does not. -/
def loud (m c : Nat) : Party := ⟨m, 0, c + 1⟩
def quiet (m : Nat) : Party := ⟨m, 0, 0⟩

def pairA (m : Nat) (s : Stock) (x : Party) (h : m ≤ x.care + x.gain) : AnyPair m :=
  ⟨x, quiet m, h, by simp [quiet], false, false, 0, s.heldB⟩
def pairB (m : Nat) (s : Stock) (x : Party) (h : m ≤ x.care + x.gain) : AnyPair m :=
  ⟨quiet m, x, by simp [quiet], h, false, false, s.heldA, 0⟩

theorem test_for_A {c : Nat} {s : Stock} {funds : Nat} {q : Permit funds}
    (sep : anyEvidence c s funds (pairA m s (loud m c) (by simp [loud])) (some q) ≠
      anyEvidence c s funds (pairA m s (quiet m) (by simp [quiet])) (some q)) :
    s.heldB ≤ q.againstB := by
  apply Classical.byContradiction
  intro h
  apply sep
  simp [anyEvidence, pairA, loud, quiet, screened, speaks]
  omega

theorem test_for_B {c : Nat} {s : Stock} {funds : Nat} {q : Permit funds}
    (sep : anyEvidence c s funds (pairB m s (loud m c) (by simp [loud])) (some q) ≠
      anyEvidence c s funds (pairB m s (quiet m) (by simp [quiet])) (some q)) :
    s.heldA ≤ q.againstA := by
  apply Classical.byContradiction
  intro h
  apply sep
  simp [anyEvidence, pairB, loud, quiet, screened, speaks]
  omega

theorem free_differs_A (c : Nat) (s : Stock) (funds : Nat) :
    anyEvidence c s funds (pairA m s (loud m c) (by simp [loud])) none ≠
      anyEvidence c s funds (pairA m s (quiet m) (by simp [quiet])) none := by
  simp [anyEvidence, pairA, loud, quiet, speaks]

theorem free_differs_B (c : Nat) (s : Stock) (funds : Nat) :
    anyEvidence c s funds (pairB m s (loud m c) (by simp [loud])) none ≠
      anyEvidence c s funds (pairB m s (quiet m) (by simp [quiet])) none := by
  simp [anyEvidence, pairB, loud, quiet, speaks]

theorem shows_free_A {c : Nat} {s : Stock} {funds : Nat} {q : Permit funds}
    (full : s.heldB ≤ q.againstB) (t : AnyPair m) :
    (anyEvidence c s funds t (some q)).1 = (anyEvidence c s funds t none).1 := by
  simp [anyEvidence, screened, Nat.sub_eq_zero_of_le full]

theorem shows_free_B {c : Nat} {s : Stock} {funds : Nat} {q : Permit funds}
    (full : s.heldA ≤ q.againstA) (t : AnyPair m) :
    (anyEvidence c s funds t (some q)).2 = (anyEvidence c s funds t none).2 := by
  simp [anyEvidence, screened, Nat.sub_eq_zero_of_le full]

/-- **One side at a time needs the larger power**, whatever margin is known and
however the tests are chosen. -/
theorem anyone_in_stages (c : Nat) (s : Stock) (funds : Nat) :
    (∃ π, Waits (anyEvidence (m := m) c s funds) π ∧
      EventuallyReleases (anyEvidence (m := m) c s funds) π) ↔
    max s.heldA s.heldB ≤ funds := by
  constructor
  · rintro ⟨π, gate, progress⟩
    have sep := release_requires_separation gate progress
    obtain ⟨q, hq⟩ := sep _ _ (free_differs_A (m := m) c s funds)
    obtain ⟨r, hr⟩ := sep _ _ (free_differs_B (m := m) c s funds)
    have a := test_for_A hq
    have b := test_for_B hr
    have := q.within
    have := r.within
    omega
  · intro room
    let forA : Permit funds := ⟨0, funds, by omega⟩
    let forB : Permit funds := ⟨funds, 0, by omega⟩
    have fa : s.heldB ≤ forA.againstB := by simp only [forA]; omega
    have fb : s.heldA ≤ forB.againstA := by simp only [forB]; omega
    have enough : Sufficient (anyEvidence (m := m) c s funds) [forA, forB] := by
      intro t w diff
      apply Classical.byContradiction
      intro none
      have ea : anyEvidence c s funds t (some forA) = anyEvidence c s funds w (some forA) :=
        Classical.byContradiction fun h => none ⟨forA, by simp, h⟩
      have eb : anyEvidence c s funds t (some forB) = anyEvidence c s funds w (some forB) :=
        Classical.byContradiction fun h => none ⟨forB, by simp, h⟩
      exact diff (Prod.ext
        ((shows_free_A fa t).symm.trans ((congrArg Prod.fst ea).trans (shows_free_A fa w)))
        ((shows_free_B fb t).symm.trans ((congrArg Prod.snd eb).trans (shows_free_B fb w))))
    obtain ⟨gate, timing⟩ := scheduled_release enough
    exact ⟨schedule [forA, forB], gate, fun t => ⟨2, (timing t 2).mpr (by simp)⟩⟩

/-- **Both sides at once need the sum of the two powers.** -/
theorem anyone_at_once (c : Nat) (s : Stock) (funds : Nat) :
    (∃ q, Sufficient (anyEvidence (m := m) c s funds) [q]) ↔ s.heldA + s.heldB ≤ funds := by
  constructor
  · rintro ⟨q, ok⟩
    have room := q.within
    obtain ⟨x, hx, sx⟩ := ok _ _ (free_differs_A (m := m) c s funds)
    obtain ⟨y, hy, sy⟩ := ok _ _ (free_differs_B (m := m) c s funds)
    simp only [List.mem_singleton] at hx hy
    subst hx
    subst hy
    have a := test_for_A sx
    have b := test_for_B sy
    omega
  · intro room
    refine ⟨⟨s.heldA, s.heldB, room⟩, fun t w diff => ⟨_, List.mem_singleton.mpr rfl, ?_⟩⟩
    intro same
    exact diff (Prod.ext
      ((shows_free_A (Nat.le_refl _) t).symm.trans
        ((congrArg Prod.fst same).trans (shows_free_A (Nat.le_refl _) w)))
      ((shows_free_B (Nat.le_refl _) t).symm.trans
        ((congrArg Prod.snd same).trans (shows_free_B (Nat.le_refl _) w))))

end Interviews

end CumulativeAccessibility.CollectiveCapacity
