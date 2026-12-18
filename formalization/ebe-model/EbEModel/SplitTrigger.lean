import EbEModel.FiniteActivity

/-!
Link splitting can only ever be triggered by a locked pair.

Under `EbEModel.step` from the blank state, with any natural outside input,
a link that exceeds `cap N H = H + gain - 1` has both endpoints active at that
moment and at every later step. A rule that breaks links above the cap
therefore acts only on pairs that already keep one another active: in this
model, "string breaking" is a response to saturation. It can never interrupt
a rotation such as the three-node vortex, in which every node goes quiet.

The splitting rule itself grows the node set and is not formalised here.
This file states the trigger condition for the first split, which happens
in the unmodified network of #188.
-/

namespace EbEModel.FiniteActivity
variable {V : Type} [DecidableEq V] {N : Net V} {H : Nat} {u : Nat → V → Nat}

/-- Once above the cap, a link stays above it, whatever the later input. -/
theorem above_cap_persists (b : Bounds N H) {i j : V} (ne : i ≠ j) (t : Nat)
    (h : cap N H < (run N u (blank V) t).w i j) (k : Nat) (hk : t ≤ k) :
    cap N H < (run N u (blank V) k).w i j := by
  induction hk with
  | refl => exact h
  | @step k _ ih =>
    obtain ⟨hi,hj⟩ := (safe_run b u k).high i j ih
    rw [run, together_strengthens _ _ _ ne hi hj]
    omega

/-- A link above the cap joins two nodes that are active then and forever after. -/
theorem split_only_locked (b : Bounds N H) {i j : V} (ne : i ≠ j) (t : Nat)
    (h : cap N H < (run N u (blank V) t).w i j) :
    ∀ k, t ≤ k →
      (run N u (blank V) k).act i = true ∧ (run N u (blank V) k).act j = true :=
  fun k hk => (safe_run b u k).high i j (above_cap_persists b ne t h k hk)

end EbEModel.FiniteActivity
