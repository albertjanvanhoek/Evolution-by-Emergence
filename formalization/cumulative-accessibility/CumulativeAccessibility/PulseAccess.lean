/-!
# Simultaneous inputs on a network with unit delays (D98)

A source fires once at tick zero. Each pulse follows every outgoing edge.
The gate is synchronous, opens on even ticks, and cannot buffer a pulse.
No symmetry or finiteness of the graph is needed.
-/

namespace CumulativeAccessibility.PulseAccess

variable {V : Type} {G H : V → V → Prop} {s u v : V} {t : Nat}

/-- A pulse reaches v at tick t, allowing repeated vertices. -/
def Live (G : V → V → Prop) (s : V) : Nat → V → Prop
  | 0, v => v = s
  | t+1, v => ∃ u, Live G s t u ∧ G u v

def Eligible (G : V → V → Prop) (s v : V) : Prop :=
  ∃ t, Live G s t v ∧ t % 2 = 0

def Connected (G : V → V → Prop) : Prop := ∀ x y, ∃ t, Live G x t y

theorem extend (sub : ∀ x y, G x y → H x y) (p : Live G s t v) : Live H s t v := by
  induction t generalizing v with
  | zero => exact p
  | succ t ih =>
    obtain ⟨x, px, e⟩ := p
    exact ⟨x, ih px, sub _ _ e⟩

theorem follow {a b : Nat} (p : Live G s a u) (q : Live G u b v) :
    Live G s (a+b) v := by
  induction b generalizing v with
  | zero =>
    change v = u at q
    exact q.symm ▸ p
  | succ b ih =>
    obtain ⟨x, px, e⟩ := q
    exact ⟨x, ih px, e⟩

/-- On a strongly connected graph with an incoming edge to s, every site can
write exactly when some odd-length walk returns to s. -/
theorem all_iff_odd_return (conn : Connected G) (incoming : G u s) :
    (∀ v, Eligible G s v) ↔ ∃ t, Live G s t s ∧ t % 2 = 1 := by
  constructor
  · intro h
    obtain ⟨t, p, ht⟩ := h u
    exact ⟨t+1, ⟨u, p, incoming⟩, by omega⟩
  · rintro ⟨t, loop, ht⟩ v
    obtain ⟨d, p⟩ := conn s v
    by_cases h : d % 2 = 0
    · exact ⟨d, p, h⟩
    · exact ⟨t+d, follow loop p, by omega⟩

/-- In a two-coloured network where all edges cross colours, time determines
the colour of every arrival. -/
theorem parity (c : V → Bool) (cross : ∀ x y, G x y → c x ≠ c y)
    (p : Live G s t v) : c v = c s ↔ t % 2 = 0 := by
  induction t generalizing v with
  | zero =>
    change v = s at p
    simp [p]
  | succ t ih =>
    obtain ⟨x, px, e⟩ := p
    have h := ih px
    have ne := cross x v e
    have flip : c v = c s ↔ ¬ (c x = c s) := by
      cases hx : c x <;> cases hv : c v <;> cases hs : c s <;> simp_all
    rw [flip, h]
    omega

/-- Start from a strongly connected bipartite graph. Keep all its edges.
A site of the opposite colour becomes eligible exactly when the enlarged
network has at least one edge joining equal colours. -/
theorem opens_iff_same_colour (c : V → Bool)
    (conn : Connected G) (cross : ∀ x y, G x y → c x ≠ c y)
    (sub : ∀ x y, G x y → H x y) (diff : c v ≠ c s) :
    Eligible H s v ↔ ∃ x y, H x y ∧ c x = c y := by
  constructor
  · rintro ⟨t, p, ht⟩
    apply Classical.byContradiction
    intro no
    have alt : ∀ x y, H x y → c x ≠ c y := fun x y e h => no ⟨x, y, e, h⟩
    exact diff ((parity c alt p).mpr ht)
  · rintro ⟨x, y, e, hxy⟩
    obtain ⟨a, p⟩ := conn s x
    obtain ⟨b, q⟩ := conn y v
    have first : Live H s (a+1) y := ⟨x, extend sub p, e⟩
    refine ⟨a+1+b, follow first (extend sub q), ?_⟩
    have ha := parity c cross p
    have hb := parity c cross q
    have flip : c v = c y ↔ ¬ (c x = c s) := by
      rw [hxy]
      cases hv : c v <;> cases hy : c y <;> cases hs : c s <;> simp_all
    rw [hb, ha] at flip
    omega

end CumulativeAccessibility.PulseAccess
