import CumulativeAccessibility.EmergentCapacity
import CumulativeAccessibility.PulseRenewal

/-!
# Three capacities under explicit decompositions (D98)

A smaller closed ring is a rewiring, not a deletion of transport edges.
An erased weight can be reacquired because the substrate for it remains.
-/

namespace CumulativeAccessibility.RingMemory

open RecursiveAccessibility PrimeRing

/-- Subsets of the n labelled transport edges. Ignore indices outside the ring. -/
def Cut (n : Nat) (small big : Nat → Prop) : Prop :=
  (∀ i, i < n → small i → big i) ∧ ∃ i, i < n ∧ big i ∧ ¬ small i

/-- The gate and detector are fixed in the context. The first capacity is
a coincidence at site 1. Every proper edge deletion defeats it. -/
theorem first_emergence {n k : Nat} (hn : 2 ≤ n) (hk : 2 ≤ k) :
    EmergentUnder (Cut n) (Writes · n · ·) (fun _ => True) k 1 ↔ n.gcd k = 1 := by
  have full := writes_one_iff hn hk (fun _ => True)
  have cond : reaches n k 1 = true ↔ n.gcd k = 1 :=
    (reaches_iff_gcd (by omega : 1 < n)).trans Nat.dvd_one
  constructor
  · intro h
    exact cond.mp (full.mp h.1).1
  · intro hg
    refine ⟨full.mpr ⟨cond.mpr hg, fun _ _ => trivial⟩, ?_⟩
    rintro mask ⟨_, i, hi, _, absent⟩ hit
    exact absent (((writes_one_iff hn hk mask).mp hit).2 i hi)

theorem seven_emergence :
    EmergentUnder (Cut 7) (Writes · 7 · ·) (fun _ => True) 2 1 :=
  (first_emergence (by decide : 2 ≤ 7) (by decide : 2 ≤ 2)).mpr (by decide)

/-- Subsets of the active shortcuts, with both slots still writable. -/
def Fewer (small big : Links) : Prop :=
  (small.a = true → big.a = true) ∧ (small.b = true → big.b = true) ∧ small ≠ big

/-- The pair, unlike either singleton, withstands an arbitrary single loss
with a subsequent pulse. The exact deadline is part of the context. -/
theorem repair_emergence (d : Nat) :
    EmergentUnder Fewer (fun w t (_ : Unit) => Repairs w t) both d () ↔ 8 ≤ d := by
  constructor
  · intro h
    exact ((repair_iff both d).mp h.1).2
  · intro hd
    refine ⟨(repair_iff both d).mpr ⟨rfl, hd⟩, ?_⟩
    intro w sub rep
    exact sub.2.2 ((repair_iff w d).mp rep).1

/-- The two capacities occur successively with the prescribed growth rule. -/
theorem successive_emergence :
    EmergentUnder (Cut 7) (Writes · 7 · ·) (fun _ => True) 2 1 ∧
    EmergentUnder Fewer (fun w d (_ : Unit) => Repairs w d) (update (grow 14) 6) 8 () ∧
    ∀ d, ¬ Repairs (update blank d) 8 := by
  refine ⟨seven_emergence, ?_, ?_⟩
  · rw [transfer.1, (from_A 6).mpr (by decide)]
    exact (repair_emergence 8).mpr (by decide)
  · intro d
    rw [blank_stays_blank, repair_iff]
    simp [blank, both]

end CumulativeAccessibility.RingMemory

namespace CumulativeAccessibility.PulseRenewal
open RecursiveAccessibility

/-- Ordinary sites and relays stay put. A proper part disables some writable
positions. Only the remaining positions participate in the test. -/
def Restricts (small big : Fin 3 → Prop) : Prop :=
  (∀ i, small i → big i) ∧ ∃ i, big i ∧ ¬ small i

/-- A nonempty set of positions. From all but any one of them, regenerate
all of them within one pulse. Empty sets are excluded to avoid vacuity. -/
def Rebuilds (P : Fin 3 → Prop) : Prop :=
  (∃ i, P i) ∧ ∀ i, P i → ∀ j, P j → renew (fun k => P k ∧ k ≠ i) j

theorem renewal_emergence :
    EmergentUnder Restricts (fun P (_ : Unit) (_ : Unit) => Rebuilds P)
      (fun _ => True) () () := by
  constructor
  · refine ⟨⟨0,trivial⟩, ?_⟩
    intro i _ j _
    obtain ⟨k,ki,kj⟩ := third triple i j
    exact renew_iff.mpr ⟨k,⟨trivial,ki⟩,kj⟩
  · rintro P ⟨_,x,_,hx⟩ ⟨⟨i,hi⟩,rep⟩
    obtain ⟨j,⟨hj,ji⟩,_⟩ := renew_iff.mp (rep i hi i hi)
    obtain ⟨k,⟨hk,ki⟩,kj⟩ := renew_iff.mp (rep i hi j hj)
    have xi : x ≠ i := fun e => hx (e.symm ▸ hi)
    have xj : x ≠ j := fun e => hx (e.symm ▸ hj)
    have xk : x ≠ k := fun e => hx (e.symm ▸ hk)
    omega

end CumulativeAccessibility.PulseRenewal
