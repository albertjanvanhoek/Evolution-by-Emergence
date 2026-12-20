import AnchoredEvolution.SCAPExamples

/-!
# Teaching a successor how to reach a source (D111)

Two routes are possible and one works. A carrier has one opportunity to
select the right route for an as-yet unknown report. We ask for a guarantee
for either report. This realizes one interpretation of the 'method' field.
It does not derive the prices of teaching or rediscovery from topology.
-/

namespace Anchored.SCAP.Teaching
open Archive Clock Network Succession

def receive {M : Type} (selected working : Bool) (message : M) : Option M :=
  if selected = working then some message else none

/-- Selection precedes the fresh reading. Only the inherited record and the
result of the attempt are available to the decoder. -/
def Recreates {X W : Type} (C : Content W) (packet : W → X) (port : W → Bool) :=
  ∃ (pick : X → Bool) (use : X → Option Bool → Bool), ∀ w, C w → ∀ fresh : Bool,
    use (packet w) (receive (pick (packet w)) (port w) fresh) = fresh

theorem recreate_iff {X W : Type} {C : Content W} {packet : W → X} {port : W → Bool} :
    Recreates C packet port ↔ Solves C packet port := by
  constructor
  · rintro ⟨pick,use,works⟩
    refine ⟨pick,fun w hw => ?_⟩
    by_cases ok : pick (packet w) = port w
    · exact ok
    · have a := works w hw false
      have b := works w hw true
      simp only [receive,if_neg ok] at a b
      exact False.elim (Bool.false_ne_true (a.symm.trans b))
  · rintro ⟨pick,h⟩
    refine ⟨pick,fun _ report => report.getD false,fun w hw fresh => ?_⟩
    simp [receive,h w hw]

/-- Apply the general clock to the instruction for reconstructing the
communication process itself. The instruction may change between cohorts. -/
theorem recreate_from_review (n g delay D : Nat) (trained : Bool) :
    Recreates anyWorld (output n g trained delay D) (fun w => w n) ↔
      0 < g ∧ ready trained delay D := by
  rw [recreate_iff,actual_answer_iff]
  unfold width
  by_cases h : ready trained delay D
  · rw [if_pos h, and_iff_left h]; omega
  · rw [if_neg h]
    exact ⟨fun bad => False.elim (Nat.lt_irrefl n bad),fun bad => False.elim (h bad.2)⟩

/-- Any re-encoding of the old answers alone fails on this independent
route choice. The two witness worlds are identical on the entire archive. -/
theorem answers_alone {X : Type} (n : Nat) (encode : Bits → X) :
    ¬ Recreates anyWorld (fun w => encode (archive n w)) (fun w => w n) := by
  intro h
  obtain ⟨pick,works⟩ := recreate_iff.mp h
  have eq : archive n dark = archive n (flash n) := by
    funext j
    by_cases hj : j < n
    · have ne : n ≠ j := by omega
      simp [archive,hj,dark,flash,ne]
    · simp [archive,hj]
  have miss := (works dark trivial).symm.trans
    ((congrArg (fun x => pick (encode x)) eq).trans (works (flash n) trivial))
  simp [dark,flash] at miss

/-- The lower bound is for a single attempt. Trying both restores access. -/
theorem two_attempts (working fresh : Bool) :
    (receive false working fresh).getD ((receive true working fresh).getD false) =
      fresh := by cases working <;> rfl

structure Legacy where
  answers : Bits
  guide : Bool

/-- An accessible source can return one new answer and the instruction
for finding the next source. The desk sees neither when it calls the
wrong port. The schedule of working ports may vary arbitrarily. -/
def handover (old : Legacy) (result ports : Bits) (i : Nat) : Legacy :=
  match receive old.guide (ports i) (result i,ports (i+1)) with
  | none => old
  | some (answer,guide) =>
    ⟨fun j => if j = i then answer else old.answers j, guide⟩

def sequence (old : Legacy) (result ports : Bits) (n : Nat) : Nat → Legacy
  | 0 => old
  | t+1 => handover (sequence old result ports n t) result ports (n+t)

/-- Each group starts with only what was handed over. A correct initial
instruction suffices however often the route changes, provided the working
source can supply its successor's instruction. -/
theorem reproduce (w ports : Bits) (n t : Nat) :
    sequence ⟨archive n w,ports n⟩ w ports n t =
      ⟨archive (n+t) w,ports (n+t)⟩ := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [sequence,ih]
    simp only [handover,receive,if_true,Nat.add_assoc]
    congr 1
    funext i
    by_cases a : i = n + t
    · subst i; simp [archive]
    · by_cases hi : i < n+t
      · have : i < n+(t+1) := by omega
        simp [archive,a,hi,this]
      · have : ¬ i < n+(t+1) := by omega
        simp [archive,a,hi,this]

/-- The concrete relay implements exactly the files of the paid one-test
history. The price includes sending the next guide with the answer. -/
theorem paid_relay (w ports : Bits) (t : Nat) :
    History ordinary (steady 2) (oneMore 2) ∧
    sequence ⟨archive 2 w,ports 2⟩ w ports 2 t =
      ⟨files ordinary (oneMore 2) (archive 2 w) w t, ports (2+t)⟩ := by
  refine ⟨trained_grows.1,?_⟩
  rw [reproduce]
  have h := faithful_lineage trained_grows.1 w t
  change files ordinary (oneMore 2) (archive 2 w) w t = archive (2+t) w at h
  rw [h]

end Anchored.SCAP.Teaching
