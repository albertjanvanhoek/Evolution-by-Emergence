import EbEModel.SecondLoss.Trace

/-!
# Does recovery restore the ability to recover? (D101)

One six-triangle ring learned under D100. The first loss is repaired.
All six again follow the nine-step orbit, but their phases have changed.
A specified loss of the next triangle now leads to permanent silence.
The matched control keeps rotating. Suppressing one directed input at
the first update after the second loss also gives lasting rotation.

The numerical witness uses no supplied pulses after initialisation.
The six sites, D100 clock, rest, weight rules and ports remain supplied.
The intervention uses knowledge of the history. No control policy is learned.
-/
namespace EbEModel.SecondLoss

def walk (s : Ring) : Nat → Ring
  | 0 => s
  | t+1 => step6 (walk s t)

theorem walk_add (s : Ring) (m n : Nat) :
    walk s (m+n) = walk (walk s m) n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change step6 (walk s (m+n)) = step6 (walk (walk s m) n)
    rw [ih]

theorem follow {r : Nat → Ring} {endTime : Nat}
    (steps : ∀ i, i < endTime → step6 (r i) = r (i+1))
    (t : Nat) (ht : t ≤ endTime) : walk (r 0) t = r t := by
  induction t with
  | zero => rfl
  | succ t ih =>
    change step6 (walk (r 0) t) = r (t+1)
    rw [ih (by omega), steps t (by omega)]

theorem loop_rows {r : Nat → Ring} {m p : Nat} (hp : 0 < p)
    (steps : ∀ i, i < m+p → step6 (r i) = r (i+1))
    (closed : r (m+p) = r m) (t : Nat) :
    walk (r m) t = r (m + t % p) := by
  have cycle : walk (r m) p = r m := by
    conv => lhs; arg 1; rw [← follow steps m (by omega)]
    rw [← walk_add, follow steps (m+p) (by omega), closed]
  have turns (n : Nat) : walk (r m) (p*n) = r m := by
    induction n with
    | zero => rfl
    | succ n ih => rw [Nat.mul_succ, walk_add, ih, cycle]
  conv => lhs; arg 2; rw [← Nat.div_add_mod t p]
  rw [walk_add, turns]
  have lt := Nat.mod_lt t hp
  conv => lhs; arg 1; rw [← follow steps m (by omega)]
  rw [← walk_add, follow steps _ (by omega)]

/-- Entire frames advance exactly one D93 phase each tick. -/
def Turns (s : Ring) (i j k : Nat) : Prop :=
  ∀ t, spinning (walk s t) i j (k+t) = true

private theorem turns_of_rows {r : Nat → Ring} {m i j k : Nat}
    (steps : ∀ x, x < m+72 → step6 (r x) = r (x+1))
    (closed : r (m+72) = r m)
    (rows : ∀ t, t < 72 → spinning (r (m+t)) i j (k+t) = true) :
    Turns (r m) i j k := by
  intro t
  rw [loop_rows (m:=m) (p:=72) (by decide) steps closed]
  have h := rows (t % 72) (Nat.mod_lt _ (by decide))
  unfold spinning at h ⊢
  rw [show (k+t)%9 = (k+t%72)%9 by omega,
      show (k+t+i)%9 = (k+t%72+i)%9 by omega,
      show (k+t+j)%9 = (k+t%72+j)%9 by omega]
  exact h

theorem before_loss : Turns (base 73) 0 0 1 :=
  turns_of_rows (m:=73) base_steps closes.1 fun t h => (spin_rows t h).1

theorem after_loss : Turns (first 8) 2 0 0 := by
  apply turns_of_rows (m:=8) first_steps closes.2.1
  intro t h
  rw [Nat.zero_add]
  exact (spin_rows t h).2.1

theorem one_to_one (t : Nat) :
    wired (walk (base 73) t) = true ∧ wired (walk (first 8) t) = true := by
  rw [loop_rows (m:=73) (p:=72) (by decide) base_steps closes.1,
      loop_rows (m:=8) (p:=72) (by decide) first_steps closes.2.1]
  exact learned_rows _ (Nat.mod_lt _ (by decide))

def learned := walk initial 73
def recovered := walk (eraseA learned) 8
def intactAt (delay : Nat) := walk learned (9 + 72*delay)
def repairedAt (delay : Nat) := walk (eraseA learned) (9 + 72*delay)

theorem preparation : learned = base 73 ∧ recovered = first 8 := by
  have hl : learned = base 73 := by
    unfold learned
    rw [← starts.1, follow base_steps 73 (by decide)]
  refine ⟨hl, ?_⟩
  unfold recovered
  rw [hl, ← starts.2.1, follow first_steps 8 (by decide)]

/-- The risky state recurs no matter how many complete periods we wait. -/
theorem probes (d : Nat) : intactAt d = base 82 ∧ repairedAt d = first 9 := by
  unfold intactAt repairedAt
  rw [preparation.1, ← starts.2.1, loop_rows (m:=73) (p:=72) (by decide) base_steps closes.1,
      show 9+72*d = 8+(1+72*d) by omega, walk_add, follow first_steps 8 (by decide),
      loop_rows (m:=8) (p:=72) (by decide) first_steps closes.2.1,
      show (8+(1+72*d))%72 = 9 by omega, show (1+72*d)%72 = 1 by omega]
  exact ⟨rfl, rfl⟩

theorem control_turns (d : Nat) :
    Turns (walk (eraseB (intactAt d)) 7) 0 2 8 := by
  rw [(probes d).1, ← starts.2.2.1, follow control_steps 7 (by decide)]
  exact turns_of_rows (m:=7) control_steps closes.2.2.1 fun t h => (spin_rows t h).2.2.1

theorem second_silences (d t : Nat) :
    silent (walk (eraseB (repairedAt d)) t) = true ↔ 123 ≤ t := by
  rw [(probes d).2, ← starts.2.2.2.1]
  by_cases h : t < 123
  · rw [follow failure_steps t (by omega), silence_rows.1 _ h]
    simp [show ¬123 ≤ t by omega]
  have e : silent (walk (failure 0) t) = true := by
    by_cases small : t < 159
    · rw [follow failure_steps t (by omega)]
      simpa [show 123 + (t-123) = t by omega] using silence_rows.2 (t-123) (by omega)
    rw [show t = 159+(t-159) by omega, walk_add, follow failure_steps 159 (by decide),
        loop_rows (m:=159) (p:=8) (by decide) failure_steps closes.2.2.2.1]
    rw [show 159 + (t-159)%8 = 123 + (36 + (t-159)%8) by omega]
    exact silence_rows.2 _ (by omega)
  simp [e, show 123 ≤ t by omega]

/-- At the next update only, withhold A's drive to B, leaving learning in place. -/
theorem muted_turns (d : Nat) :
    Turns (walk (advance (eraseB (repairedAt d)) true) 27) 2 2 2 := by
  rw [(probes d).2, ← starts.2.2.2.1, ← starts.2.2.2.2, follow rescue_steps 27 (by decide)]
  exact turns_of_rows (m:=27) rescue_steps closes.2.2.2.2 fun t h => (spin_rows t h).2.2.2

/-- One complete comparison. The first loss heals within eight updates.
Probe its neighbour one tick later or any number of 72-step periods later.
The same probe given without that history heals. With that history, all
activity ends at tick 123. One omitted transmission reverses this outcome. -/
theorem recovery_can_lose_repair (d : Nat) :
    Turns learned 0 0 1 ∧ Turns recovered 2 0 0 ∧
    (∀ t, wired (walk learned t) = true ∧ wired (walk recovered t) = true) ∧
    Turns (walk (eraseB (intactAt d)) 7) 0 2 8 ∧
    (∀ t, silent (walk (eraseB (repairedAt d)) t) = true ↔ 123 ≤ t) ∧
    Turns (walk (advance (eraseB (repairedAt d)) true) 27) 2 2 2 := by
  refine ⟨?_, ?_, ?_, control_turns d, second_silences d, muted_turns d⟩
  · rw [preparation.1]; exact before_loss
  · rw [preparation.2]; exact after_loss
  · rw [preparation.1, preparation.2]; exact one_to_one

end EbEModel.SecondLoss
