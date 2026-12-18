/-!
# Reciprocal learning

A sends a signal. B changes, replies from that changed state, and thereby
helps change A. The general round makes the intervention point explicit.
The concrete example has two banks of directed routes. Each bank can store
a shortcut through the other. The timing rule for a further local write
is a separate assumption.

Standalone core Lean. See research/reciprocal-learning for the schedule,
observable capacities and controls. There is no noise, decay or resource
accounting in the route theorem.
-/

namespace CumulativeAccessibility.ReciprocalLearning

/-- Only retained states are carried from round to round. The signal types
can include a shared record if it is explicitly part of the state. -/
structure Protocol (A B M N : Type) where
  send : A → M
  reviseB : B → M → B
  reply : B → N
  reviseA : A → N → A

namespace Protocol
variable {A B M N : Type} (p : Protocol A B M N)

/-- The intervention edits the state exposed to A, leaving B's memory intact. -/
def roundWith (expose : B → B) (s : A × B) : A × B :=
  let b := p.reviseB s.2 (p.send s.1)
  (p.reviseA s.1 (p.reply (expose b)), b)

def round (s : A × B) := p.roundWith id s

/-- A changed B cannot change A by this channel if the reply is unchanged. -/
theorem hidden_update (s : A × B)
    (h : p.reply (p.reviseB s.2 (p.send s.1)) = p.reply s.2) :
    p.round s = p.roundWith (fun _ => s.2) s := by
  simp only [round, roundWith, id, h]

end Protocol

/-- One bank's input and the other bank's input use the same set of labels.
The active bank disambiguates the ports. A route is one directed handover. -/
abbrev Routes (V : Type) := V → V → Prop

variable {V : Type}

/-- Retain a direct response to a three-handover journey through the partner.
All three legs use the same snapshot. The final leg belongs to the first bank. -/
def learn (a b : Routes V) : Routes V :=
  fun x y => a x y ∨ ∃ u v, a x u ∧ b u v ∧ a v y

def exchange : Protocol (Routes V) (Routes V) (Routes V) (Routes V) :=
  ⟨id, learn, id, learn⟩

def run (a b : Routes V) : Nat → Routes V × Routes V
  | 0 => (a, b)
  | t + 1 => exchange.round (run a b t)

/-- Exact length in the original network, starting in the first bank.
A walk with an odd number of handovers ends in the opposite bank. -/
def walk (a b : Routes V) (n : Nat) (x y : V) : Prop :=
  match n with
  | 0 => x = y
  | k + 1 => ∃ z, a x z ∧ walk b a k z y

theorem walk_one (a b : Routes V) (x y : V) :
    walk a b 1 x y ↔ a x y := by
  simp [walk]

/-- Cut an alternating walk after any odd-length prefix. -/
theorem cut_odd (a b : Routes V) (i n : Nat) (x y : V) :
    walk a b (2*i+1+n) x y ↔
      ∃ z, walk a b (2*i+1) x z ∧ walk b a n z y := by
  induction i generalizing x with
  | zero =>
    rw [show 2*0+1+n = n+1 by omega, walk]
    simp [walk_one]
  | succ i ih =>
    rw [show 2*(i+1)+1+n = (2*i+1+n)+1+1 by omega,
        show 2*(i+1)+1 = (2*i+1)+1+1 by omega]
    simp only [walk]
    constructor
    · rintro ⟨u, hu, v, hv, h⟩
      obtain ⟨z, hz, tail⟩ := (ih v).mp h
      exact ⟨z, ⟨u, hu, v, hv, hz⟩, tail⟩
    · rintro ⟨z, ⟨u, hu, v, hv, hz⟩, tail⟩
      exact ⟨u, hu, v, hv, (ih v).mpr ⟨z, hz, tail⟩⟩

/-- The extra one in the index pays for the two joins between odd pieces. -/
theorem three_parts (a b : Routes V) (i j k : Nat) (x y : V) :
    walk a b (2*(i+j+k+1)+1) x y ↔
      ∃ u v, walk a b (2*i+1) x u ∧ walk b a (2*j+1) u v ∧ walk a b (2*k+1) v y := by
  rw [show 2*(i+j+k+1)+1 = 2*i+1+(2*j+1+(2*k+1)) by omega, cut_odd]
  constructor
  · rintro ⟨u, hu, h⟩
    obtain ⟨v, hv, hw⟩ := (cut_odd b a j (2*k+1) u y).mp h
    exact ⟨u, v, hu, hv, hw⟩
  · rintro ⟨u, v, hu, hv, hw⟩
    exact ⟨u, hu, (cut_odd b a j (2*k+1) u y).mpr ⟨v, hv, hw⟩⟩

/-- Index r allows odd lengths from 1 through 2r+1. -/
def within (a b : Routes V) (r : Nat) : Routes V :=
  fun x y => ∃ k, k ≤ r ∧ walk a b (2*k+1) x y

theorem within_zero (a b : Routes V) : within a b 0 = a := by
  funext x y
  apply propext
  simp [within, walk_one]

/-- Exact, including all shorter odd lengths. No regularity of the graph is needed. -/
theorem learn_within (a b : Routes V) (m n : Nat) :
    learn (within a b m) (within b a n) = within a b (m+n+m+1) := by
  funext x y
  apply propext
  constructor
  · rintro (⟨k, hk, h⟩ | ⟨u, v, ⟨i, hi, h₁⟩, ⟨j, hj, h₂⟩, ⟨k, hk, h₃⟩⟩)
    · exact ⟨k, by omega, h⟩
    · exact ⟨i+j+k+1, by omega, (three_parts a b i j k x y).mpr ⟨u, v, h₁, h₂, h₃⟩⟩
  · rintro ⟨l, hl, h⟩
    by_cases small : l ≤ m
    · exact Or.inl ⟨l, small, h⟩
    · let j := min n (l - m - 1)
      let k := l - m - 1 - j
      have hj : j ≤ n := by unfold j; omega
      have hk : k ≤ m := by unfold k j; omega
      have he : l = m+j+k+1 := by unfold k j; omega
      rw [he] at h
      obtain ⟨u, v, hu, hv, hw⟩ := (three_parts a b m j k x y).mp h
      exact Or.inr ⟨u, v, ⟨m, Nat.le_refl _, hu⟩, ⟨j, hj, hv⟩, ⟨k, hk, hw⟩⟩

/-- Number of extra pairs of handovers available to B after t full rounds. -/
def depth : Nat → Nat
  | 0 => 0
  | t+1 => 4 * depth t + 1

theorem depth_closed (t : Nat) : 3 * depth t + 1 = 4^t := by
  induction t with
  | zero => rfl
  | succ t ih => rw [depth, Nat.pow_succ]; omega

theorem depth_ge (t : Nat) : t ≤ depth t := by
  induction t with
  | zero => exact Nat.zero_le _
  | succ t ih => rw [depth]; omega

/-- A sends first. B learns first. A can already use what B has just learned. -/
theorem round_characterization (a b : Routes V) (t : Nat) :
    run a b t = (within a b (2 * depth t), within b a (depth t)) := by
  induction t with
  | zero => simp [run, depth, within_zero]
  | succ t ih =>
    rw [run, ih]
    simp only [Protocol.round, Protocol.roundWith, exchange, id, learn_within]
    rw [depth]
    congr 2 <;> omega

/-- Control with the same two update operations. Both read the old routes. -/
def parallelRun (a b : Routes V) : Nat → Routes V × Routes V
  | 0 => (a, b)
  | t+1 =>
    let s := parallelRun a b t
    (learn s.1 s.2, learn s.2 s.1)

def parallelDepth : Nat → Nat
  | 0 => 0
  | t+1 => 3 * parallelDepth t + 1

theorem parallel_closed (t : Nat) : 2 * parallelDepth t + 1 = 3^t := by
  induction t with
  | zero => rfl
  | succ t ih => rw [parallelDepth, Nat.pow_succ]; omega

theorem parallel_characterization (a b : Routes V) (t : Nat) :
    parallelRun a b t = (within a b (parallelDepth t), within b a (parallelDepth t)) := by
  induction t with
  | zero => simp [parallelRun, parallelDepth, within_zero]
  | succ t ih =>
    rw [parallelRun, ih]
    simp only [learn_within, parallelDepth]
    rw [show parallelDepth t + parallelDepth t + parallelDepth t + 1 =
        3 * parallelDepth t + 1 by omega]

/-- Every direct route learned by A had an original alternating walk, and every
such odd walk is eventually available in a single response. -/
theorem eventual_route (a b : Routes V) (x y : V) :
    (∃ t, (run a b t).1 x y) ↔ ∃ k, walk a b (2*k+1) x y := by
  constructor
  · rintro ⟨t, h⟩
    rw [round_characterization] at h
    obtain ⟨k, _, hk⟩ := h
    exact ⟨k, hk⟩
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    rw [round_characterization]
    have := depth_ge k
    exact ⟨k, by omega, hk⟩

/-- An infinite alternating line attains the upper bound. -/
def line : Routes Nat := fun x y => y = x+1

theorem line_walk (n x y : Nat) : walk line line n x y ↔ y = x+n := by
  induction n generalizing x with
  | zero => simp [walk, eq_comm]
  | succ n ih =>
    rw [walk]
    simp only [line, ih]
    constructor
    · rintro ⟨z, hz, hy⟩; omega
    · intro hy; exact ⟨x+1, rfl, by omega⟩

theorem line_sharp (t k : Nat) :
    (run line line t).1 0 (2*k+1) ↔ k ≤ 2 * depth t := by
  rw [round_characterization]
  constructor
  · rintro ⟨l, hl, h⟩
    rw [line_walk] at h
    omega
  · intro hk
    exact ⟨k, hk, (line_walk _ _ _).mpr (by omega)⟩

/-- A pulse starts at x. Are two ports in B ever on at the same tick?
Signals propagate one edge per tick, with no waiting and no second pulse. -/
def coincide (a b : Routes V) (x y z : V) : Prop :=
  ∃ k, walk a b (2*k+1) x y ∧ walk a b (2*k+1) x z

/-- A pair of different B ports that fire together can acquire a local
association. Its readout is a later probe of y in isolation. -/
def write (a : Routes V) (x y z : V) : Prop :=
  y ≠ z ∧ a x y ∧ a x z

/-- The extra operation is co-activation at a single time. Separate reachability
is enough to arrange it after sufficiently many reciprocal updates. -/
theorem eventual_write (a b : Routes V) (x y z : V) :
    (∃ t, write (run a b t).1 x y z) ↔
      y ≠ z ∧ (∃ i, walk a b (2*i+1) x y) ∧ (∃ j, walk a b (2*j+1) x z) := by
  constructor
  · rintro ⟨t, ne, hy, hz⟩
    exact ⟨ne, (eventual_route a b x y).mp ⟨t, hy⟩, (eventual_route a b x z).mp ⟨t, hz⟩⟩
  · rintro ⟨ne, ⟨i, hi⟩, ⟨j, hj⟩⟩
    refine ⟨i+j, ?_⟩
    rw [round_characterization]
    have := depth_ge (i+j)
    exact ⟨ne, ⟨i, by omega, hi⟩, ⟨j, by omega, hj⟩⟩

/-- If the original paths to y and z have disjoint arrival times, the
coincidence is genuinely newly reachable under this pulse protocol. -/
theorem creates_coincidence (a b : Routes V) (x y z : V)
    (ne : y ≠ z) (hy : ∃ i, walk a b (2*i+1) x y) (hz : ∃ j, walk a b (2*j+1) x z)
    (apart : ∀ i j, walk a b (2*i+1) x y → walk a b (2*j+1) x z → i ≠ j) :
    ¬ coincide a b x y z ∧ ∃ t, coincide (run a b t).1 (run a b t).2 x y z := by
  constructor
  · rintro ⟨k, h, h'⟩
    exact apart k k h h' rfl
  · obtain ⟨t, _, u, v⟩ := (eventual_write a b x y z).mpr ⟨ne, hy, hz⟩
    exact ⟨t, 0, (walk_one _ _ _ _).mpr u, (walk_one _ _ _ _).mpr v⟩

/-! ## Exact arrival times after learning -/

/-- After r pairs of ticks and one last A tick, the original path index
lies in a whole interval. Each A tick can absorb up to m extra pairs
and each B tick up to n. -/
theorem compressed_pulse (a b : Routes V) (m n r : Nat) (x y : V) :
    walk (within a b m) (within b a n) (2*r+1) x y ↔
      ∃ i, r ≤ i ∧ i ≤ m+(m+n+1)*r ∧ walk a b (2*i+1) x y := by
  induction r generalizing x with
  | zero =>
    rw [show 2*0+1 = 1 by rfl, walk_one]
    simp [within]
  | succ r ih =>
    rw [show 2*(r+1)+1 = (2*r+1)+1+1 by omega, Nat.mul_succ]
    constructor
    · rintro ⟨u, ⟨p, hp, hu⟩, v, ⟨q, hq, hv⟩, rest⟩
      obtain ⟨k, hlo, hhi, hw⟩ := (ih v).mp rest
      exact ⟨p+q+k+1, by omega, by omega,
        (three_parts a b p q k x y).mpr ⟨u, v, hu, hv, hw⟩⟩
    · rintro ⟨i, hlo, hhi, hw⟩
      let p := min m (i-r-1)
      let q := min n (i-r-1-p)
      let k := i-1-p-q
      have hp : p ≤ m := by unfold p; omega
      have hq : q ≤ n := by unfold q; omega
      have hk : r ≤ k := by unfold k q p; omega
      have hb := Nat.mul_le_mul_right r (show 1 ≤ m+n+1 by omega)
      rw [Nat.one_mul] at hb
      have hk' : k ≤ m+(m+n+1)*r := by unfold k q p; omega
      have he : i = p+q+k+1 := by unfold k q p; omega
      rw [he] at hw
      obtain ⟨u, v, h₁, h₂, h₃⟩ := (three_parts a b p q k x y).mp hw
      exact ⟨u, ⟨p, hp, h₁⟩, v, ⟨q, hq, h₂⟩, (ih v).mpr ⟨k, hk, hk', h₃⟩⟩

/-- Some pair of original arrival times must fit in the same interval.
Taking the smaller index as the new observation time maximises its upper end. -/
theorem timing_criterion (a b : Routes V) (m n : Nat) (x y z : V) :
    coincide (within a b m) (within b a n) x y z ↔
      ∃ i j, walk a b (2*i+1) x y ∧ walk a b (2*j+1) x z ∧
        max i j ≤ m + (m+n+1)*min i j := by
  constructor
  · rintro ⟨r, h, h'⟩
    obtain ⟨i, hi, hi', wi⟩ := (compressed_pulse _ _ _ _ _ _ _).mp h
    obtain ⟨j, hj, hj', wj⟩ := (compressed_pulse _ _ _ _ _ _ _).mp h'
    have hmul := Nat.mul_le_mul_left (m+n+1) (show r ≤ min i j by omega)
    exact ⟨i, j, wi, wj, by omega⟩
  · rintro ⟨i, j, wi, wj, h⟩
    refine ⟨min i j, ?_, ?_⟩
    · exact (compressed_pulse _ _ _ _ _ _ _).mpr ⟨i, by omega, by omega, wi⟩
    · exact (compressed_pulse _ _ _ _ _ _ _).mpr ⟨j, by omega, by omega, wj⟩

/-- With unique odd arrival lengths d ≤ e the fresh reply makes the
difference after one round precisely when 3d < e ≤ 4d+1. Both schedules
perform two bank updates. The serial one has a longer dependency chain. -/
theorem return_window (a b : Routes V) (x y z : V) (i j : Nat)
    (ord : i ≤ j) (hy : ∀ l, walk a b (2*l+1) x y ↔ l = i)
    (hz : ∀ l, walk a b (2*l+1) x z ↔ l = j) :
    (coincide (run a b 1).1 (run a b 1).2 x y z ∧
      ¬ coincide (parallelRun a b 1).1 (parallelRun a b 1).2 x y z) ↔
      3*(2*i+1) < 2*j+1 ∧ 2*j+1 ≤ 4*(2*i+1)+1 := by
  rw [round_characterization, parallel_characterization]
  change (coincide (within a b 2) (within b a 1) x y z ∧
    ¬ coincide (within a b 1) (within b a 1) x y z) ↔ _
  rw [timing_criterion, timing_criterion]
  simp [hy, hz, Nat.min_eq_left ord, Nat.max_eq_right ord]
  omega

/-- A later, isolated episode. Add a fresh local port (none) with one
fixed incoming branch from the cue. No existing port has this role. -/
def extend (memory : Routes V) (cue : V) : Routes (Option V)
  | some i, some j => memory i j
  | some i, none => i = cue
  | none, _ => False

/-- After one cue pulse install local connections between distinct outputs. -/
def pairUpdate (m : Routes V) (x : V) : Routes V :=
  fun i j => m i j ∨ write m x i j

/-- With the cue port removed after the write, this direct association
still joins the other two ports. It had no direct predecessor. -/
theorem reuse_iff (m : Routes V) (x y : V) (h : x ≠ y) :
    ¬ extend m x (some y) none ∧
    (pairUpdate (extend m x) (some x) (some y) none ↔ m x y) := by
  simp [pairUpdate, write, extend, Ne.symm h]

namespace Fork

/-!
Seven relevant ports. All other natural labels are isolated.
The initial directed edges are 0→1→2→3→4→5 and 0→6.
Even ports 0, 2, 4 belong to A and 1, 3, 5, 6 to B.
-/

def a : Routes Nat := fun x y =>
  (x = 0 ∧ (y = 1 ∨ y = 6)) ∨ (x = 2 ∧ y = 3) ∨ (x = 4 ∧ y = 5)
def b : Routes Nat := fun x y => (x = 1 ∧ y = 2) ∨ (x = 3 ∧ y = 4)

/-- The first new B route requires a particular A transmission. -/
theorem first_product (sent : Routes Nat) : learn b sent 1 4 ↔ sent 2 3 := by
  constructor
  · rintro (h | ⟨u, v, hu, h, hv⟩)
    · unfold b at h; omega
    · unfold b at hu hv
      have eu : u = 2 := by omega
      have ev : v = 3 := by omega
      rwa [← eu, ← ev]
  · exact fun h => Or.inr ⟨2, 3, Or.inl ⟨rfl, rfl⟩, h, Or.inr ⟨rfl, rfl⟩⟩

/-- All possible replies of B after seeing the full A. -/
theorem reply_routes (i j : Nat) :
    learn b a i j ↔ b i j ∨ (i = 1 ∧ j = 4) := by
  constructor
  · rintro (h | ⟨u, v, hu, hv, hw⟩)
    · exact Or.inl h
    · right; unfold b at hu hw; unfold a at hv; omega
  · rintro (h | ⟨hi, hj⟩)
    · exact Or.inl h
    · subst i; subst j
      exact (first_product a).mpr (Or.inr (Or.inl ⟨rfl, rfl⟩))

def honest (r : Routes Nat) := ∀ i j, r i j → learn b a i j

/-- Even partial replies are allowed. The one route 1→4 is necessary and
sufficient to give A a one-tick response 0→5. -/
theorem second_product (r : Routes Nat) (ok : honest r) :
    learn a r 0 5 ↔ r 1 4 := by
  constructor
  · rintro (h | ⟨u, v, hu, h, hv⟩)
    · unfold a at h; omega
    · have h' := (reply_routes u v).mp (ok u v h)
      unfold b at h'
      unfold a at hu hv
      have eu : u = 1 := by omega
      have ev : v = 4 := by omega
      rwa [← eu, ← ev]
  · exact fun h => Or.inr ⟨1, 4, Or.inl ⟨rfl, Or.inl rfl⟩, h, Or.inr (Or.inr ⟨rfl, rfl⟩)⟩

/-- Nothing returns to port 0. Hence port 6 can fire only on the first tick. -/
theorem six_once (s t : Routes Nat)
    (last : ∀ x, s x 6 → x = 0) (noBack : ∀ x, ¬ t x 0)
    (k x : Nat) (h : walk s t (2*k+1) x 6) : k = 0 ∧ x = 0 := by
  induction k generalizing x with
  | zero => exact ⟨rfl, last x ((walk_one s t x 6).mp h)⟩
  | succ k ih =>
    rw [show 2*(k+1)+1 = (2*k+1)+1+1 by omega] at h
    change ∃ u, s x u ∧ ∃ v, t u v ∧ walk s t (2*k+1) v 6 at h
    obtain ⟨u, hu, v, hv, tail⟩ := h
    obtain ⟨_, rfl⟩ := ih v tail
    exact False.elim (noBack u hv)

/-- Before training each target fires, but they never fire together, however
long the undisturbed single pulse is allowed to propagate. -/
theorem before :
    walk a b 5 0 5 ∧ walk a b 1 0 6 ∧ ¬ coincide a b 0 5 6 := by
  refine ⟨?_, ?_, ?_⟩
  · exact ⟨1, by unfold a; decide, 2, by unfold b; decide, 3, by unfold a; decide,
      4, by unfold b; decide, 5, by unfold a; decide, rfl⟩
  · exact (walk_one _ _ _ _).mpr (Or.inl ⟨rfl, Or.inr rfl⟩)
  · rintro ⟨k, h, h'⟩
    obtain ⟨rfl, _⟩ := six_once a b (by unfold a; intros; omega)
      (by unfold b; intros; omega) k 0 h'
    have hh := (walk_one a b 0 5).mp h
    unfold a at hh; omega

/-- B keeps all its own learned routes. Only the return message to A is
edited. The conclusion quantifies over *all* observation times. -/
theorem coincidence_iff_returned (r t : Routes Nat) (ok : honest r) (valid : honest t) :
    coincide (learn a r) t 0 5 6 ↔ r 1 4 := by
  have nb : ∀ x, ¬ learn b a x 0 := by
    intro x h
    have hh := (reply_routes x 0).mp h
    unfold b at hh; omega
  have last : ∀ x, learn a r x 6 → x = 0 := by
    rintro x (h | ⟨u, v, hu, hv, hw⟩)
    · unfold a at h; omega
    · unfold a at hw
      have ev : v = 0 := by omega
      subst v; exact False.elim (nb u (ok u 0 hv))
  constructor
  · rintro ⟨k, h, h'⟩
    obtain ⟨rfl, _⟩ := six_once _ _ last (fun i hi => nb i (valid i 0 hi)) k 0 h'
    exact (second_product r ok).mp ((walk_one _ _ _ _).mp h)
  · intro h
    exact ⟨0, (walk_one _ _ _ _).mpr ((second_product r ok).mpr h),
      (walk_one _ _ _ _).mpr (Or.inl (Or.inl ⟨rfl, Or.inr rfl⟩))⟩

/-- A local association in B. An initially empty B memory acquires links
between distinct ports co-active on any tick of the single-pulse episode. -/
def store (s t : Routes Nat) : Routes Nat :=
  fun i j => i ≠ j ∧ coincide s t 0 i j

/-- Signal propagation has stopped. Only the local B memory is queried. -/
def recall (memory : Routes Nat) (cue target : Nat) := memory cue target

theorem transfer_iff_returned (r : Routes Nat) (ok : honest r) :
    recall (store (learn a r) (learn b a)) 5 6 ↔ r 1 4 := by
  exact and_iff_right (by decide : (5:Nat) ≠ 6) |>.trans (coincidence_iff_returned r (learn b a) ok (fun _ _ h => h))

/-- Block the new reply before A reads it, or send only that one route.
The isolated B probe is identical across arms. -/
theorem fork_witness :
    ¬ recall (store a b) 5 6 ∧
    recall (store (run a b 1).1 (run a b 1).2) 5 6 ∧
    ¬ recall (store (learn a b) (learn b a)) 5 6 ∧
    recall (store (learn a (fun i j => i = 1 ∧ j = 4)) (learn b a)) 5 6 := by
  refine ⟨fun h => before.2.2 h.2, ?_, ?_, ?_⟩
  · exact (transfer_iff_returned (learn b a) (fun _ _ h => h)).mpr
      ((reply_routes 1 4).mpr (Or.inr ⟨rfl, rfl⟩))
  · intro h
    have hh := (transfer_iff_returned b (fun _ _ h => Or.inl h)).mp h
    unfold b at hh; omega
  · exact (transfer_iff_returned (fun i j => i = 1 ∧ j = 4)
      (fun i j h => (reply_routes i j).mpr (Or.inr h))).mpr ⟨rfl, rfl⟩

/-- A partial transmission from A is allowed. B's new reply must both
be generated and survive the return channel. Everything else is immaterial
for this particular transfer. Neither bank sees a success label. -/
theorem round_trip (sent : Routes Nat) (sub : ∀ i j, sent i j → a i j)
    (keep : Routes Nat) :
    recall (store (learn a (fun i j => learn b sent i j ∧ keep i j)) (learn b sent)) 5 6
      ↔ sent 2 3 ∧ keep 1 4 := by
  have valid : honest (learn b sent) := by
    intro i j h
    rcases h with h | ⟨u, v, hu, hv, hw⟩
    · exact Or.inl h
    · exact Or.inr ⟨u, v, hu, sub u v hv, hw⟩
  have ok : honest (fun i j => learn b sent i j ∧ keep i j) := fun i j h => valid i j h.1
  unfold recall store
  rw [and_iff_right (by decide : (5:Nat) ≠ 6), coincidence_iff_returned _ _ ok valid]
  exact and_congr_left' (first_product sent)

/-- Disconnect A. Give B the same fixed side branch from 5 in all cases.
The second local write to a fresh port is a consequence of two specific
transmissions in the earlier interaction. After learning, the final direct
probe starts at 6 and needs neither port 5 nor the original banks. -/
theorem second_generation (sent : Routes Nat) (sub : ∀ i j, sent i j → a i j)
    (keep : Routes Nat) :
    let m := store (learn a (fun i j => learn b sent i j ∧ keep i j)) (learn b sent)
    pairUpdate (extend m 5) (some 5) (some 6) none ↔ sent 2 3 ∧ keep 1 4 := by
  dsimp only
  exact (reuse_iff _ 5 6 (by decide : (5:Nat) ≠ 6)).2.trans (round_trip sent sub keep)

end Fork

/-! A separate control. Two perfectly coupled conventions can be
perfectly incompatible. This does not assume the route learning law. -/
namespace Convention

abbrev Pair := Bool × Bool

def answer (s : Pair) (x : Bool) : Bool := (x ^^ s.1) ^^ s.2

def repair (s : Pair) (left right : Bool) : Pair :=
  if s.1 = s.2 then s else (s.1 ^^ left, s.2 ^^ right)

theorem correct_iff (s : Pair) (x : Bool) : answer s x = x ↔ s.1 = s.2 := by
  rcases s with ⟨a, b⟩
  cases a <;> cases b <;> cases x <;> decide

/-- In a mismatch exactly one endpoint must switch for one-step repair. -/
theorem repair_iff (s : Pair) (left right : Bool) (x : Bool) :
    answer (repair s left right) x = x ↔ s.1 = s.2 ∨ left ≠ right := by
  rw [correct_iff]
  rcases s with ⟨a, b⟩
  cases a <;> cases b <;> cases left <;> cases right <;> decide

theorem simultaneous_cycle :
    repair (false, true) true true = (true, false) ∧
    repair (true, false) true true = (false, true) ∧
    ∀ x, answer (false, true) x ≠ x ∧ answer (true, false) x ≠ x := by
  refine ⟨rfl, rfl, ?_⟩
  intro x
  cases x <;> decide

end Convention

end CumulativeAccessibility.ReciprocalLearning
