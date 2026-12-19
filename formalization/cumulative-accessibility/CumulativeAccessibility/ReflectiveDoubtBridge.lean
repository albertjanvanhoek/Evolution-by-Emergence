import CumulativeAccessibility.ReflectiveDoubt
import CumulativeAccessibility.EmergentCapacity

/-!
# D103. Which capacity is compositional?

The cut is the pair of input channels at a fixed comparator interface.
A decoder is free to use any Boolean function. Proper parts are obtained
by deleting one or both channels. A decoder operating on an already
computed alarm bit would be a different cut.
-/

namespace CumulativeAccessibility.ReflectiveDoubt
open CumulativeAccessibility.RecursiveAccessibility

def properAccess (small large : Access) : Prop :=
  small ≠ large ∧ (small.1 = true → large.1 = true) ∧ (small.2 = true → large.2 = true)

private theorem needs_both (task : Task)
    (needs : ∀ m : Access, computes m task ↔ m = (true,true)) :
    EmergentUnder properAccess (fun m (_ : Unit) => computes m) (true,true) () task :=
  ⟨(needs _).mpr rfl, fun m cut can => cut.1 ((needs m).mp can)⟩

/-- Both signs of evidence are needed to detect simultaneous support and opposition. -/
theorem conflict_emergent :
    EmergentUnder properAccess (fun m (_ : Unit) => computes m)
      (true,true) () (· && ·) :=
  needs_both _ conflict_detector_iff

/-- Both the old answer and the check are needed for exact error detection. -/
theorem mismatch_emergent :
    EmergentUnder properAccess (fun m (_ : Unit) => computes m)
      (true,true) () mismatch :=
  needs_both _ comparator_iff

/-- The cut really has parts. For a task that ignores the second input,
even when both inputs are available, compositional emergence fails. -/
theorem projection_not_emergent :
    ¬ EmergentUnder properAccess (fun m (_ : Unit) => computes m)
      (true,true) () (fun a _ => a) := by
  intro h
  exact h.2 (true,false) ⟨by decide, fun _ => rfl, fun _ => rfl⟩
    ⟨fun a _ => a, fun _ _ => rfl⟩

end CumulativeAccessibility.ReflectiveDoubt
