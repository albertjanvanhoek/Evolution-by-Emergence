import CumulativeAccessibility.RingMemory

/-!
# Order of erasures and the geometry of a repair (D98)

Each loss is followed by a new pulse at the same source. The first deadline
is the gap before the second loss. All writes are simultaneous at the end
of an episode. Only the two shortcut weights are erased.
-/

namespace CumulativeAccessibility.RepairWindow

open RingMemory PulseAccess

/-- After a long enough episode a latched pair copies the OR of the two bits.
This corrects a missing one but would also spread a spurious one. -/
theorem final_state (w : Links) (d : Nat) (hd : 8 ≤ d) :
    update w d = (if w.a || w.b then both else blank) := by
  obtain ⟨a, b⟩ := w
  cases a <;> cases b
  · exact blank_stays_blank d
  · exact (from_B d).mpr hd
  · exact (from_A d).mpr (by omega)
  · rfl

/-- B erased first needs a gap of six. A erased first needs eight.
The second recovery episode has the same duration in the two experiments. -/
theorem order_window (gap recovery : Nat) (h : 8 ≤ recovery) :
    update (eraseA (update (eraseB both) gap)) recovery =
           (if 6 ≤ gap then both else blank) ∧
    update (eraseB (update (eraseA both) gap)) recovery =
           (if 8 ≤ gap then both else blank) := by
  have ha : update onlyA gap = both ↔ hit onlyA gap 7 = true := by simp [update,onlyA,both]
  have hb : update onlyB gap = both ↔ hit onlyB gap 1 = true := by simp [update,onlyB,both]
  constructor
  · rw [final_state _ _ h]
    change (if false || (false || hit onlyA gap 7) then both else blank) = _
    simp [ha.symm.trans (from_A gap)]
  · rw [final_state _ _ h]
    change (if (false || hit onlyB gap 1) || false then both else blank) = _
    simp [hb.symm.trans (from_B gap)]

/-- Concrete order effect after six ticks, with eight ticks to recover. -/
theorem six_tick_witness :
    update (eraseA (update (eraseB both) 6)) 8 = both ∧
    update (eraseB (update (eraseA both) 6)) 8 = blank := by
  simpa using order_window 6 8 (by decide)

/-! ## The original ring with automatic retention removed -/

/-- At the end of the pulse a bit exists exactly if its source was coactive
during that pulse. Unrefreshed bits expire together. -/
def fresh (w : Links) (d : Nat) : Links := ⟨hit w d 1, hit w d 7⟩

private theorem threshold {w : Links} {j t : Nat}
    (no : hit w t j = false) (yes : hit w (t+1) j = true) (d : Nat) :
    hit w d j = true ↔ t+1 ≤ d := by
  constructor
  · intro met
    by_cases h : d ≤ t
    · have h' := hit_mono h met
      rw [no] at h'
      contradiction
    · omega
  · exact fun h => hit_mono h yes

/-- At the original deadline, a lone B hands the trace to A and disappears.
A second episode then recreates both. A alone suffices in one episode. -/
theorem handoff :
    fresh onlyB 8 = onlyA ∧ fresh onlyA 8 = both ∧ fresh both 8 = both ∧
    fresh blank 8 = blank := by decide

/-- The nonretaining ring needs fourteen ticks for guaranteed restoration
of both weights after either single erasure in just one episode. -/
theorem fresh_deadline (d : Nat) :
    (fresh onlyA d = both ∧ fresh onlyB d = both) ↔ 14 ≤ d := by
  have aa : hit onlyA d 1 = true ↔ 8 ≤ d :=
    threshold (t := 7) (by decide) (by decide) d
  have bb : hit onlyB d 7 = true ↔ 14 ≤ d :=
    threshold (t := 13) (by decide) (by decide) d
  have ab := threshold first_repair_times.1 first_repair_times.2.1 d
  have ba := threshold first_repair_times.2.2.1 first_repair_times.2.2.2 d
  simp only [fresh, both, Links.mk.injEq, aa, bb, ab, ba]
  omega

/-- The same pulse process withstands two consecutive erasures of A at
deadline eight with retention. Removing automatic retention loses the bit. -/
theorem repeated_loss :
    update (eraseA (update (eraseA both) 8)) 8 = both ∧
    fresh (eraseA (fresh (eraseA both) 8)) 8 = blank := by decide

section Geometry

variable {V : Type} {G : V → V → Prop} {s u v z : V} {d t p q : Nat}

/-- Add just one directed unit arrow to the ordinary network. -/
def insertEdge (G : V → V → Prop) (u v : V) (x y : V) : Prop :=
  G x y ∨ (x = u ∧ y = v)

/-- The pulse reaches z at an open gate by the inclusive deadline. -/
def ByTick (G : V → V → Prop) (s z : V) (d : Nat) : Prop :=
  ∃ t, t ≤ d ∧ t % 2 = 0 ∧ Live G s t z

def Shortest (G : V → V → Prop) (x y : V) (p : Nat) : Prop :=
  Live G x p y ∧ ∀ t, Live G x t y → p ≤ t

/-- Keep the prefix before the first and the suffix after the last use of
the new arrow. The shortened walk need not preserve parity in general. -/
theorem split_walk (walk : Live (insertEdge G u v) s t z) :
    Live G s t z ∨
    ∃ a b, Live G s a u ∧ Live G v b z ∧ a+1+b ≤ t := by
  induction t generalizing z with
  | zero => exact Or.inl walk
  | succ t ih =>
    obtain ⟨x, prev, last⟩ := walk
    rcases ih prev with old | ⟨a,b,left,right,h⟩
    · rcases last with e | ⟨rfl,rfl⟩
      · exact Or.inl ⟨x,old,e⟩
      · exact Or.inr ⟨t,0,old,rfl,by omega⟩
    · rcases last with e | ⟨rfl,rfl⟩
      · exact Or.inr ⟨a,b+1,left,⟨x,right,e⟩,by omega⟩
      · exact Or.inr ⟨a,0,left,rfl,by omega⟩

/-- Exact first open tick on any directed two-coloured backbone with the
stated routes. No symmetry, strong connectivity or finite size is needed. -/
theorem first_open_iff (c : V → Bool) (cross : ∀ x y, G x y → c x ≠ c y)
    (same : c u = c v) (off : c z ≠ c s)
    (left : Shortest G s u p) (right : Shortest G v z q) :
    ByTick (insertEdge G u v) s z d ↔ p+1+q ≤ d := by
  constructor
  · rintro ⟨t,ht,even,walk⟩
    rcases split_walk walk with old | ⟨a,b,pre,post,le⟩
    · exact (off ((parity c cross old).mpr even)).elim
    · have h₁ := left.2 a pre
      have h₂ := right.2 b post
      omega
  · intro h
    have sub : ∀ x y, G x y → insertEdge G u v x y := fun _ _ e => Or.inl e
    have first : Live (insertEdge G u v) s (p+1) v :=
      ⟨u,extend sub left.1,Or.inr ⟨rfl,rfl⟩⟩
    refine ⟨p+1+q,h,?_,follow first (extend sub right.1)⟩
    have flip : c z = c v ↔ ¬ (c u = c s) := by
      rw [same]
      cases hz : c z <;> cases hv : c v <;> cases hs : c s <;> simp_all
    rw [parity c cross right.1, parity c cross left.1] at flip
    omega

/-- Both possible losses are restored in one latched episode exactly when
the deadline covers the longer of the two directed routes.
A is u → v. B is x → y. With just A active we need a write at x and vice versa. -/
theorem pair_deadline {x y : V} {r l : Nat}
    (c : V → Bool) (cross : ∀ i j, G i j → c i ≠ c j)
    (a : c u = c v) (b : c x = c y) (hu : c u ≠ c s) (hx : c x ≠ c s)
    (su : Shortest G s u p) (vx : Shortest G v x q)
    (sx : Shortest G s x r) (yu : Shortest G y u l) :
    (ByTick (insertEdge G u v) s x d ∧ ByTick (insertEdge G x y) s u d) ↔
      max (p+1+q) (r+1+l) ≤ d := by
  rw [first_open_iff c cross a hx su vx, first_open_iff c cross b hu sx yu]
  omega

end Geometry
end CumulativeAccessibility.RepairWindow
