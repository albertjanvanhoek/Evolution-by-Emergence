import EbEModel

/-!
Eventual periodicity of activity under EbEModel.step, even with unbounded
weights. Starting from zero weights, all weights are symmetric. A link can
cross the cap only between endpoints that will henceforth keep one another
active. Clipping is exact for activity and clipped states along these runs.

This argument uses only the nodes in N.nodes. Covering the node type is
enough. Repeated entries would count a contribution more than once, which
does not invalidate the bound. There is no assumption of uniform thresholds.
-/

namespace EbEModel.FiniteActivity
variable {V : Type} [DecidableEq V]

def blank (V : Type) : State V := ⟨fun _ _ => 0, fun _ => false⟩
def clip (b : Nat) (s : State V) : State V :=
  ⟨fun i j => min (s.w i j) b, s.act⟩

/-- Uniform upper bound on the thresholds and a complete list of nodes. -/
structure Bounds (N : Net V) (H : Nat) : Prop where
  cover : ∀ i, i ∈ N.nodes
  upper : ∀ i, N.threshold i ≤ H
  gain : 0 < N.gain

def cap (N : Net V) (H : Nat) := H + N.gain - 1

structure Safe (b : Nat) (s : State V) : Prop where
  symm : ∀ i j, s.w i j = s.w j i
  high : ∀ i j, b < s.w i j → s.act i = true ∧ s.act j = true

omit [DecidableEq V] in
private theorem eq_state {s t : State V} (hw : ∀ i j, s.w i j = t.w i j)
    (ha : ∀ i, s.act i = t.act i) : s = t := by
  cases s
  cases t
  exact congr (congrArg State.mk (funext fun i => funext (hw i))) (funext ha)

omit [DecidableEq V] in
private theorem term_le (f : V → Nat) (i : V) (l : List V) (hi : i ∈ l) :
    f i ≤ total f l := by
  induction l with
  | nil => simp at hi
  | cons a l ih =>
    rw [total]
    rcases List.mem_cons.mp hi with rfl | h
    · omega
    · exact Nat.le_trans (ih h) (Nat.le_add_left _ _)

variable {N : Net V} {H : Nat} {s : State V} {u : Nat → V → Nat}

private theorem fires (b : Bounds N H) (v : V → Nat) {i j : V}
    (hi : s.act i = true) (hw : H ≤ s.w i j) : (step N v s).act j = true := by
  rw [active_next_iff, drive]
  have h := term_le (fun k => if s.act k then s.w k j else 0) i N.nodes (b.cover i)
  simp only [hi, if_true] at h
  exact Nat.le_trans (b.upper j) (Nat.le_trans hw (Nat.le_trans h (Nat.le_add_left _ _)))

theorem safe_step (b : Bounds N H) (v : V → Nat) (hs : Safe (cap N H) s) :
    Safe (cap N H) (step N v s) := by
  constructor
  · intro i j
    by_cases h : i = j
    · rw [h]
    · simp [step, h, Ne.symm h, hs.symm i j, and_comm]
  · intro i j h
    have hg := b.gain
    have hact : s.act i = true ∧ s.act j = true ∧ H ≤ s.w i j := by
      by_cases hj : i = j
      · simp [step, hj] at h
      by_cases ha : s.act i = true ∧ s.act j = true
      · simp [step, hj, ha.1, ha.2, cap] at h
        exact ⟨ha.1, ha.2, by omega⟩
      · simp [step, hj, ha] at h
        exact False.elim (ha (hs.high i j (by omega)))
    exact ⟨fires b v hact.2.1 (by rw [hs.symm]; exact hact.2.2), fires b v hact.1 hact.2.2⟩

theorem safe_run (b : Bounds N H) (u : Nat → V → Nat) (t : Nat) :
    Safe (cap N H) (run N u (blank V) t) := by
  induction t with
  | zero => exact ⟨fun _ _ => rfl, fun _ _ h => False.elim (Nat.not_lt_zero _ h)⟩
  | succ t ih => exact safe_step b _ ih

/-- One-step commutation on reachable states, with arbitrary natural input.
No assumption is made here that the input has already stopped. -/
theorem clip_step (b : Bounds N H) (v : V → Nat) (hs : Safe (cap N H) s) :
    clip (cap N H) (step N v s) =
      clip (cap N H) (step N v (clip (cap N H) s)) := by
  have hb : H ≤ cap N H := by unfold cap; have := b.gain; omega
  apply eq_state
  · intro i j
    by_cases h : s.w i j ≤ cap N H
    · simp [clip, step, Nat.min_eq_left h]
    · have ha := hs.high i j (by omega)
      by_cases hij : i = j
      · simp [clip, step, hij]
      · simp [clip, step, hij, ha.1, ha.2, Nat.min_eq_right (Nat.le_of_not_ge h)]
        omega
  · intro j
    change (step N v s).act j = (step N v (clip (cap N H) s)).act j
    by_cases h : ∃ i, s.act i = true ∧ cap N H < s.w i j
    · obtain ⟨i, hi, hw⟩ := h
      have ha := fires b v (i := i) (j := j) hi (by omega)
      have hd : (step N v (clip (cap N H) s)).act j = true :=
        fires b v (i := i) hi (by simp only [clip]; omega)
      rw [ha, hd]
    · have he :
          (fun i => if s.act i then s.w i j else 0) =
          (fun i => if (clip (cap N H) s).act i then (clip (cap N H) s).w i j else 0) := by
        funext i
        by_cases hi : s.act i = true
        · have hw : s.w i j ≤ cap N H := Nat.le_of_not_gt fun hw => h ⟨i,hi,hw⟩
          simp [clip, Nat.min_eq_left hw]
        · simp [clip, hi]
      rw [Bool.eq_iff_iff, active_next_iff, active_next_iff, drive, drive, he]

/-- Run with clipping after every step. -/
def boundedRun (N : Net V) (b : Nat) (u : Nat → V → Nat) : Nat → State V
  | 0 => blank V
  | t+1 => clip b (step N (u t) (boundedRun N b u t))

theorem clipping_exact (b : Bounds N H) (u : Nat → V → Nat) (t : Nat) :
    boundedRun N (cap N H) u t = clip (cap N H) (run N u (blank V) t) := by
  induction t with
  | zero => apply eq_state <;> simp [clip, run, boundedRun, blank]
  | succ t ih =>
    rw [boundedRun, run, ih]
    exact (clip_step b (u t) (safe_run b u t)).symm

/-! A finite-coordinate pigeonhole argument without a finiteness library. -/
private def Often (P : Nat → Prop) : Prop := ∀ n, ∃ t, n ≤ t ∧ P t

private theorem fixed_value (P : Nat → Prop) (h : Often P) (f : Nat → Nat)
    (m : Nat) (hf : ∀ t, P t → f t ≤ m) : ∃ a, Often (fun t => P t ∧ f t = a) := by
  induction m generalizing P with
  | zero =>
    refine ⟨0,fun n => ?_⟩
    obtain ⟨t, ht, hp⟩ := h n
    exact ⟨t, ht, hp, Nat.eq_zero_of_le_zero (hf t hp)⟩
  | succ m ih =>
    by_cases he : Often (fun t => P t ∧ f t = m+1)
    · exact ⟨m+1, he⟩
    · simp only [Often, Classical.not_forall, not_exists, not_and] at he
      obtain ⟨n, hn⟩ := he
      have h' : Often (fun t => n ≤ t ∧ P t) := by
        intro k
        obtain ⟨t, ht, hp⟩ := h (max k n)
        exact ⟨t,by omega,by omega,hp⟩
      obtain ⟨a, ha⟩ := ih _ h' (fun t ⟨ht,hp⟩ =>
        Nat.le_of_lt_succ (Nat.lt_of_le_of_ne (hf t hp) (hn t ht hp)))
      refine ⟨a,fun k => ?_⟩
      obtain ⟨t, ht, ⟨_, hp⟩, heq⟩ := ha k
      exact ⟨t,ht,hp,heq⟩

private theorem fixed_coords {I : Type} (l : List I) (P : Nat → Prop) (h : Often P)
    (f : Nat → I → Nat) (m : Nat) (hf : ∀ t i, f t i ≤ m) :
    ∃ Q : Nat → Prop, Often Q ∧ (∀ t, Q t → P t) ∧
      ∀ a b, Q a → Q b → ∀ i, i ∈ l → f a i = f b i := by
  induction l generalizing P with
  | nil => exact ⟨P,h,fun _ => id,by simp⟩
  | cons i l ih =>
    obtain ⟨c, hc⟩ := fixed_value P h (fun t => f t i) m (fun t _ => hf t i)
    obtain ⟨Q,hq,hp,ht⟩ := ih _ hc
    refine ⟨Q,hq,fun t h => (hp t h).1,?_⟩
    intro a b ha hb j hj
    rcases List.mem_cons.mp hj with rfl | hm
    · exact (hp a ha).2.trans (hp b hb).2.symm
    · exact ht a b ha hb j hm

omit [DecidableEq V] in
private theorem repeat_clip (b : Bounds N H) (s : Nat → State V) (T : Nat) :
    ∃ i j, T ≤ i ∧ i < j ∧ clip (cap N H) (s i) = clip (cap N H) (s j) := by
  have ht : Often (fun t => T ≤ t) := fun n => ⟨max n T, by omega, by omega⟩
  obtain ⟨P,hp,ha,hact⟩ := fixed_coords N.nodes _ ht
    (fun t i => if (s t).act i then 1 else 0) 1 (by intros; split <;> omega)
  let pairs := N.nodes.flatMap fun i => N.nodes.map fun j => (i,j)
  obtain ⟨Q,hq,hw,hweights⟩ := fixed_coords pairs P hp
    (fun t ij => min ((s t).w ij.1 ij.2) (cap N H)) (cap N H)
    (fun _ _ => Nat.min_le_right _ _)
  obtain ⟨i,hi,qi⟩ := hq T
  obtain ⟨j,hj,qj⟩ := hq (i+1)
  refine ⟨i,j,hi,hj,eq_state ?_ ?_⟩
  · intro a d
    exact hweights i j qi qj (a,d) (List.mem_flatMap.mpr
      ⟨a,b.cover a,List.mem_map.mpr ⟨d,b.cover d,rfl⟩⟩)
  · intro a
    have e := hact i j (hw i qi) (hw j qj) a (b.cover a)
    change (s i).act a = (s j).act a
    cases hx : (s i).act a <;> cases hy : (s j).act a <;> simp_all only [ite_true, ite_false,
      Bool.false_eq_true, Nat.zero_ne_one, Nat.one_ne_zero]

/-- The nonzero period is shared by all clipped weights and activities.
The prefix may have any length and any sequence of natural inputs. -/
theorem periodic_clip (b : Bounds N H) (T : Nat) (stop : ∀ t, T ≤ t → u t = fun _ => 0) :
    ∃ a p : Nat, T ≤ a ∧ 0 < p ∧ ∀ t, a ≤ t →
      clip (cap N H) (run N u (blank V) (t+p)) = clip (cap N H) (run N u (blank V) t) := by
  obtain ⟨i,j,hi,hij,e⟩ := repeat_clip b (run N u (blank V)) T
  refine ⟨i,j-i,hi,by omega,?_⟩
  intro t ht
  induction ht with
  | refl => rw [show i+(j-i)=j by omega]; exact e.symm
  | @step t ht ih =>
    have ht2 : T ≤ t := Nat.le_trans hi ht
    rw [show t+1+(j-i)=t+(j-i)+1 by omega, run, run,
        clip_step b _ (safe_run b u (t+(j-i))), clip_step b (u t) (safe_run b u t),
        ih, stop (t+(j-i)) (by omega), stop t (by omega)]

theorem periodic_activity (b : Bounds N H) (T : Nat) (stop : ∀ t, T ≤ t → u t = fun _ => 0) :
    ∃ a p : Nat, T ≤ a ∧ 0 < p ∧ ∀ t, a ≤ t →
      (run N u (blank V) (t+p)).act = (run N u (blank V) t).act := by
  obtain ⟨a,p,ha,hp,h⟩ := periodic_clip b T stop
  exact ⟨a,p,ha,hp,fun t ht => by have he := congrArg State.act (h t ht); exact he⟩

private theorem high_persists (b : Bounds N H) {i j : V} (ne : i ≠ j) (t : Nat)
    (h : cap N H < (run N u (blank V) t).w i j) (k : Nat) (hk : t ≤ k) :
    cap N H < (run N u (blank V) k).w i j := by
  induction hk with
  | refl => exact h
  | @step k _ ih =>
    obtain ⟨hi,hj⟩ := (safe_run b u k).high i j ih
    rw [run, together_strengthens _ _ _ ne hi hj]
    omega

def AlwaysOn (s : Nat → State V) (a : Nat) (i : V) : Prop :=
  ∀ t, a ≤ t → (s t).act i = true

/-- After the transient, a true weight either grows by exactly gain per
tick or is itself periodic. The growing edges are exactly the edges between
two permanently active nodes, excluding loops. -/
theorem split_weights (b : Bounds N H) (T : Nat) (stop : ∀ t, T ≤ t → u t = fun _ => 0) :
    let s := run N u (blank V)
    ∃ a p : Nat, T ≤ a ∧ 0 < p ∧
      (∀ t, a ≤ t → (s (t+p)).act = (s t).act) ∧
      ∀ i j, i ≠ j →
        ((AlwaysOn s a i ∧ AlwaysOn s a j) ∧
          ∀ t, a ≤ t → (s (t+1)).w i j = (s t).w i j + N.gain) ∨
        (¬(AlwaysOn s a i ∧ AlwaysOn s a j) ∧
          ∀ t, a ≤ t → (s (t+p)).w i j = (s t).w i j) := by
  intro s
  obtain ⟨a,p,ha,hp,h⟩ := periodic_clip b T stop
  have act : ∀ t, a ≤ t → (s (t+p)).act = (s t).act :=
    fun t ht => by have he := congrArg State.act (h t ht); exact he
  refine ⟨a,p,ha,hp,act,?_⟩
  intro i j ne
  by_cases on : AlwaysOn s a i ∧ AlwaysOn s a j
  · exact Or.inl ⟨on,fun t ht => together_strengthens N (u t) (s t) ne (on.1 t ht) (on.2 t ht)⟩
  right
  refine ⟨on,?_⟩
  have small : ∀ k, (s k).w i j ≤ cap N H := by
    intro k
    apply Nat.le_of_not_gt
    intro big
    apply on
    have both : ∀ t, a ≤ t → (s t).act i = true ∧ (s t).act j = true := by
      intro t ht
      have shift : ∀ n : Nat, (s (t+n*p)).act = (s t).act := by
        intro n
        induction n with
        | zero => simp
        | succ n ih =>
          rw [Nat.succ_mul, ← Nat.add_assoc, act _ (by omega), ih]
      rw [← shift k]
      have hk := Nat.mul_le_mul_left k hp
      have later : k ≤ t+k*p := by omega
      exact (safe_run b u _).high i j (high_persists b ne k big _ later)
    exact ⟨fun t ht => (both t ht).1,fun t ht => (both t ht).2⟩
  intro t ht
  have eqw : min ((s (t+p)).w i j) (cap N H) = min ((s t).w i j) (cap N H) :=
    congrArg (fun r : State V => r.w i j) (h t ht)
  rwa [Nat.min_eq_left (small (t+p)), Nat.min_eq_left (small t)] at eqw

/-! Checks on the two-node example supplied by the base model. -/
open Two

/-- On the published two-node example the cap hypotheses hold and input
ends at 3, yet the true weight is 4 + 2k after k further steps. -/
theorem growing_witness :
    Bounds loopNet 4 ∧ (∀ t, 3 ≤ t → pulse t = fun _ => 0) ∧
    ∀ k, let s := run loopNet pulse (blank Two) (3+k)
         s.act p = true ∧ s.act q = true ∧ s.w p q = 4+2*k ∧ s.w q p = 4+2*k := by
  refine ⟨⟨by intro i; cases i <;> decide, fun _ => Nat.le_refl _, by decide⟩, ?_, ?_⟩
  · intro t h
    funext i
    simp [pulse, Nat.not_lt_of_le h]
  · intro k
    induction k with
    | zero => decide
    | succ k ih =>
      let s := run loopNet pulse (blank Two) (3+k)
      obtain ⟨hp,hq,hw,hr⟩ := ih
      have b : Bounds loopNet 4 :=
        ⟨by intro i; cases i <;> decide, fun _ => Nat.le_refl _, by decide⟩
      let v := pulse (3+k)
      refine ⟨fires b v (s := s) hq (by change 4 ≤ (run _ _ _ _).w _ _; omega),
              fires b v (s := s) hp (by change 4 ≤ (run _ _ _ _).w _ _; omega), ?_, ?_⟩
      · change (step loopNet v s).w p q = _
        rw [together_strengthens _ _ _ (by decide) hp hq]
        change (run loopNet pulse (blank Two) (3+k)).w p q + 2 = _
        omega
      · change (step loopNet v s).w q p = _
        rw [together_strengthens _ _ _ (by decide) hq hp]
        change (run loopNet pulse (blank Two) (3+k)).w q p + 2 = _
        omega

/-- For two nodes grown from blank, losing their only link at any time
with zero current input silences both on the next step. Positive thresholds
are essential. Thus a pair cannot sustain the rotating triple's renewal. -/
theorem pair_loss {M : Net Two} {v : Nat → Two → Nat} (t : Nat)
    (pos : ∀ i, 0 < M.threshold i) (off : v t = fun _ => 0)
    (gone : (run M v (blank Two) t).w p q = 0) :
    ∀ i, (run M v (blank Two) (t+1)).act i = false := by
  have inv : ∀ k, let s := run M v (blank Two) k
                  s.w p q = s.w q p ∧ (∀ i, s.w i i = 0) := by
    intro k
    induction k with
    | zero => exact ⟨rfl, fun _ => rfl⟩
    | succ k ih =>
      obtain ⟨symm, _⟩ := ih
      simp [run, step, symm, and_comm]
  obtain ⟨symm, diag⟩ := inv t
  have zero : ∀ i j, (run M v (blank Two) t).w i j = 0 := by
    intro i j
    cases i <;> cases j
    · exact diag p
    · exact gone
    · exact symm.symm.trans gone
    · exact diag q
  intro i
  have drive0 : drive M (run M v (blank Two) t) (v t) i = 0 := by
    rw [drive, off, total_zero _ (by intro j; simp [zero])]
  rw [run]
  simp [step, drive0, Nat.ne_of_gt (pos i)]

end EbEModel.FiniteActivity
