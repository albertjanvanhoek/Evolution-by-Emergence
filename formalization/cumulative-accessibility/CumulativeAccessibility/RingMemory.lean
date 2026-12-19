import CumulativeAccessibility.PulseAccess
import CumulativeAccessibility.PrimeRing

/-!
# When a ring makes new connections possible (D98)

A pulse takes one edge per tick. The local gate opens at multiples of k,
including zero. A coincidence latches a switch for the next episode.
First relate real ticks to PrimeRing passes. Then let a latched switch
affect propagation, with two specified, removable shortcuts.

No waiting, noise, cost, decay, benefit or choice of plastic sites is inferred.
-/

namespace CumulativeAccessibility.RingMemory

open PrimeRing

/-- The finite check in D97 captures all future sample times. -/
theorem reaches_iff_ever {n k j : Nat} (hn : 0 < n) :
    reaches n k j = true ↔ ∃ t, (k*t) % n = j := by
  simp only [reaches, List.any_eq_true, List.mem_range, beq_iff_eq, position]
  constructor
  · rintro ⟨t, _, ht⟩
    exact ⟨t, ht⟩
  · rintro ⟨t, ht⟩
    exact ⟨t % n, Nat.mod_lt t hn, (Nat.mul_mod_mod k t n).trans ht⟩

-- Reachable residues include n and k and are closed under taking remainders.
private def Generated (n k a : Nat) : Prop := ∃ t, k*t % n = a % n

private theorem scale {n k a : Nat} (ha : Generated n k a) (c : Nat) :
    Generated n k (a*c) := by
  obtain ⟨t, ht⟩ := ha
  exact ⟨t*c, by rw [← Nat.mul_assoc, ← Nat.mod_mul_mod, ht, Nat.mod_mul_mod]⟩

private theorem add {n k a b : Nat} (ha : Generated n k a) (hb : Generated n k b) :
    Generated n k (a+b) := by
  obtain ⟨s, hs⟩ := ha
  obtain ⟨t, ht⟩ := hb
  exact ⟨s+t, by rw [Nat.mul_add, Nat.add_mod, hs, ht, ← Nat.add_mod]⟩

private theorem remainder {n k a b : Nat} (hn : 0 < n)
    (ha : Generated n k a) (hb : Generated n k b) : Generated n k (a % b) := by
  -- a = (a % b) + d. Add n-1 copies of d to eliminate it modulo n.
  obtain ⟨t, ht⟩ := add ha (scale (scale hb (a/b)) (n-1))
  have h : a + b*(a/b)*(n-1) = a % b + b*(a/b)*n := by
    have e := Nat.mod_add_div a b
    have q := Nat.mul_succ (b*(a/b)) (n-1)
    rw [show (n-1).succ = n by omega] at q
    omega
  exact ⟨t, by rw [ht, h, Nat.add_mul_mod_self_right]⟩

private theorem generated_gcd {n k : Nat} (hn : 0 < n) (a b : Nat) :
    Generated n k a → Generated n k b → Generated n k (a.gcd b) := by
  induction a, b using Nat.gcd.induction with
  | H0 b => intro _ hb; simpa using hb
  | H1 a b hp ih =>
    intro ha hb
    rw [Nat.gcd_rec]
    exact ih (remainder hn hb ha) ha

/-- Exactly the multiples of the common divisor can write, without a deadline. -/
theorem reaches_iff_gcd {n k j : Nat} (hj : j < n) :
    reaches n k j = true ↔ n.gcd k ∣ j := by
  have hn : 0 < n := by omega
  rw [reaches_iff_ever hn]
  constructor
  · rintro ⟨t, rfl⟩
    exact (Nat.dvd_mod_iff (Nat.gcd_dvd_left n k)).mpr
      (Nat.dvd_mul_right_of_dvd (Nat.gcd_dvd_right n k) t)
  · rintro ⟨c, hc⟩
    have g := generated_gcd (k := k) hn n k ⟨0, by simp⟩ ⟨1, by simp⟩
    obtain ⟨t, ht⟩ := scale g c
    exact ⟨t, by rw [← hc, Nat.mod_eq_of_lt hj] at ht; exact ht⟩

/-- The elementary divisor formulation of primality for all sizes at least two. -/
theorem every_rhythm_iff {n : Nat} (hn : 2 ≤ n) :
    everyRhythmReachesAll n = true ↔ ∀ d, 0 < d → d < n → d ∣ n → d = 1 := by
  simp only [everyRhythmReachesAll, reachesAll, List.all_eq_true, List.mem_range,
    Bool.or_eq_true, beq_iff_eq]
  constructor
  · intro h d hd lt dvd
    have one : 1 < n := by omega
    have hg := (reaches_iff_gcd (k := d) one).mp
      ((h d lt).resolve_left (by omega) 1 one)
    exact Nat.eq_one_of_dvd_one (Nat.dvd_trans (Nat.dvd_gcd dvd (Nat.dvd_refl d)) hg)
  · intro h k hk
    by_cases hz : k = 0
    · exact Or.inl hz
    refine Or.inr fun j hj => (reaches_iff_gcd hj).mpr ?_
    have hp : 0 < k := by omega
    rw [h (n.gcd k) (Nat.gcd_pos_of_pos_right n hp)
        (Nat.lt_of_le_of_lt (Nat.gcd_le_right n hp) hk) (Nat.gcd_dvd_left n k)]
    exact Nat.one_dvd _

/-- With the local gate fixed at period two, node 1 detects odd size. -/
theorem node_one_iff_odd {n : Nat} (hn : 2 ≤ n) :
    reaches n 2 1 = true ↔ n % 2 = 1 := by
  rw [reaches_iff_ever (by omega : 0 < n)]
  constructor
  · rintro ⟨t, ht⟩
    apply Classical.byContradiction
    intro h
    have he : 2 ∣ n := Nat.dvd_of_mod_eq_zero (by omega)
    have hmod := Nat.mod_mod_of_dvd (2*t) he
    rw [ht] at hmod
    omega
  · intro h
    refine ⟨n/2 + 1, ?_⟩
    rw [show 2*(n/2+1) = n+1 by omega, Nat.add_mod_left, Nat.mod_eq_of_lt (by omega)]

/-- A mask selects which unit transport edges i → i+1 mod n are present.
The ring keeps its labels and size. Deletion never rewires the gap. -/
def Writes (mask : Nat → Prop) (n k j : Nat) : Prop :=
  ∃ t, (k*t) % n = j ∧ ∀ i, i < k*t → mask (i % n)

/-- An enabled first successor needs every edge when its initial tick is closed.
This quantifies over all masked subgraphs and all waiting horizons. -/
theorem writes_one_iff {n k : Nat} (hn : 2 ≤ n) (hk : 2 ≤ k) (mask : Nat → Prop) :
    Writes mask n k 1 ↔ reaches n k 1 = true ∧ ∀ i, i < n → mask i := by
  have pos : 0 < n := by omega
  rw [reaches_iff_ever pos]
  constructor
  · rintro ⟨t, ht, live⟩
    refine ⟨⟨t, ht⟩, ?_⟩
    have long : n ≤ k*t := by
      apply Classical.byContradiction
      intro short
      rw [Nat.mod_eq_of_lt (by omega : k*t < n)] at ht
      have := Nat.le_of_dvd (by omega : 0 < k*t) (Nat.dvd_mul_right k t)
      omega
    intro i hi
    have h := live i (by omega)
    rwa [Nat.mod_eq_of_lt hi] at h
  · rintro ⟨⟨t, ht⟩, full⟩
    exact ⟨t, ht, fun i _ => full _ (Nat.mod_lt i pos)⟩

/-- Sampling times include the deadline. The gate opens every two ticks. -/
def recorded (n d j : Nat) : Bool :=
  (List.range (d/2+1)).any fun t => position n 2 t == j

theorem recorded_iff {n d j : Nat} :
    recorded n d j = true ↔ ∃ t, 2*t ≤ d ∧ (2*t) % n = j := by
  simp only [recorded, List.any_eq_true, List.mem_range, beq_iff_eq, position]
  exact ⟨fun ⟨t, h, e⟩ => ⟨t, by omega, e⟩, fun ⟨t, h, e⟩ => ⟨t, by omega, e⟩⟩

theorem recorded_implies_reaches {n d j : Nat} (hn : 0 < n) (h : recorded n d j = true) :
    reaches n 2 j = true := by
  obtain ⟨t, _, he⟩ := recorded_iff.mp h
  exact (reaches_iff_ever hn).mpr ⟨t, he⟩

theorem first_contact :
    recorded 7 7 1 = false ∧ recorded 7 8 1 = true ∧
    recorded 7 14 1 = true ∧ 14 % 7 = 0 ∧ 14 % 2 = 0 := by decide

theorem neighbours_miss (d : Nat) :
    recorded 6 d 1 = false ∧ recorded 8 d 1 = false := by
  constructor
  · cases h : recorded 6 d 1 with
    | false => rfl
    | true => have := recorded_implies_reaches (by decide : 0 < 6) h
              simp [ring6_rhythm2_misses_node1] at this
  · cases h : recorded 8 d 1 with
    | false => rfl
    | true => have := recorded_implies_reaches (by decide : 0 < 8) h
              simp [ring8_rhythm2_misses_node1] at this

/-! ## Read the record in a subsequent pulse episode

The fixed backbone is now 0 → 1 → ... → 7 → 0. Only two plastic slots
are supplied. A coincidence at 1 enables 1 → 3. One at 7 enables 7 → 1.
Both skip one relay. Writes become effective together between episodes.
-/

open PulseAccess

structure Links where
  a : Bool
  b : Bool
deriving DecidableEq, Repr

def blank : Links := ⟨false, false⟩
def onlyA : Links := ⟨true, false⟩
def onlyB : Links := ⟨false, true⟩
def both : Links := ⟨true, true⟩

def dest (w : Links) (i : Nat) : List Nat :=
  [(i+1) % 8] ++ (if i == 1 && w.a then [3] else []) ++
    (if i == 7 && w.b then [1] else [])

/-- Duplicates represent different walks. Only membership is observed. -/
def front (w : Links) : Nat → List Nat
  | 0 => [0]
  | t+1 => (front w t).flatMap (dest w)

def edge (w : Links) (i j : Nat) : Prop := j ∈ dest w i

theorem mem_front {w : Links} {t v : Nat} :
    v ∈ front w t ↔ Live (edge w) 0 t v := by
  induction t generalizing v with
  | zero => simp [front, Live]
  | succ t ih => simp only [front, List.mem_flatMap, ih, Live, edge]

def hit (w : Links) (d j : Nat) : Bool :=
  (List.range (d/2+1)).any fun t => (front w (2*t)).contains j

theorem hit_iff {w : Links} {d j : Nat} :
    hit w d j = true ↔ ∃ t, t ≤ d ∧ t % 2 = 0 ∧ Live (edge w) 0 t j := by
  simp only [hit, List.any_eq_true, List.mem_range, List.contains_iff_mem, mem_front]
  constructor
  · rintro ⟨t, h, p⟩
    exact ⟨2*t, by omega, by omega, p⟩
  · rintro ⟨t, h, e, p⟩
    exact ⟨t/2, by omega, by rwa [show 2*(t/2) = t by omega]⟩

/-- Each slot latches if its source was coactive. No signal is carried over. -/
def update (w : Links) (d : Nat) : Links :=
  ⟨w.a || hit w d 1, w.b || hit w d 7⟩

theorem blank_front (t : Nat) : front blank t = [t % 8] := by
  induction t with
  | zero => rfl
  | succ t ih => rw [front, ih]; simp [dest, blank, Nat.mod_add_mod]

theorem blank_hit (d j : Nat) : hit blank d j = recorded 8 d j := by
  apply Bool.eq_iff_iff.mpr
  simp only [hit, List.any_eq_true, List.contains_iff_mem, List.mem_range,
    blank_front, List.mem_singleton, recorded_iff]
  constructor <;> rintro ⟨t, h, e⟩ <;> exact ⟨t, by omega, e.symm⟩

/-- Neither slot can bootstrap the other from silence, at any deadline. -/
theorem blank_stays_blank (d : Nat) : update blank d = blank := by
  have h7 : recorded 8 d 7 = false := by
    cases h : recorded 8 d 7 with
    | false => rfl
    | true =>
      obtain ⟨t, _, e⟩ := recorded_iff.mp h
      omega
  rw [update, blank_hit, blank_hit, (neighbours_miss d).2, h7]
  rfl

/-- A first enables a write at 7 on tick 6. B enables one at 1 on tick 8. -/
theorem first_repair_times :
    hit onlyA 5 7 = false ∧ hit onlyA 6 7 = true ∧
    hit onlyB 7 1 = false ∧ hit onlyB 8 1 = true := by decide

/-- First contact stays available when the deadline is relaxed. -/
theorem hit_mono {w : Links} {d e j : Nat} (le : d ≤ e) (h : hit w d j = true) :
    hit w e j = true := by
  obtain ⟨t, ht, he, p⟩ := hit_iff.mp h
  exact hit_iff.mpr ⟨t, by omega, he, p⟩

theorem from_A (d : Nat) : update onlyA d = both ↔ 6 ≤ d := by
  have h : update onlyA d = both ↔ hit onlyA d 7 = true := by
    simp [update, onlyA, both]
  rw [h]
  constructor
  · intro met
    by_cases hd : 6 ≤ d
    · exact hd
    · have h5 := hit_mono (by omega : d ≤ 5) met
      rw [first_repair_times.1] at h5
      contradiction
  · intro hd
    exact hit_mono hd first_repair_times.2.1

theorem from_B (d : Nat) : update onlyB d = both ↔ 8 ≤ d := by
  have h : update onlyB d = both ↔ hit onlyB d 1 = true := by
    simp [update, onlyB, both]
  rw [h]
  constructor
  · intro met
    by_cases hd : 8 ≤ d
    · exact hd
    · have h7 := hit_mono (by omega : d ≤ 7) met
      rw [first_repair_times.2.2.1] at h7
      contradiction
  · intro hd
    exact hit_mono hd first_repair_times.2.2.2

/-- If the record is read at the episode boundary, time spent at seven
can be detected at the new site even after removing A. -/
def grow (d : Nat) : Links := ⟨recorded 7 d 1, false⟩

def eraseA (w : Links) : Links := ⟨false, w.b⟩
def eraseB (w : Links) : Links := ⟨w.a, false⟩

theorem transfer :
    grow 14 = onlyA ∧ eraseA (update (grow 14) 6) = onlyB ∧
    eraseA (update blank 6) = blank ∧ update (eraseA (grow 14)) 6 = blank := by
  decide

/-- Equal elapsed time, ordinary pulse position and clock phase. The slots
were isolated from propagation throughout the preparation. -/
theorem matched_preparation :
    56 % 7 = 0 ∧ 56 % 8 = 0 ∧ 56 % 2 = 0 ∧
    grow 56 = onlyA ∧ update blank 56 = blank := by
  exact ⟨rfl, rfl, rfl, by decide, blank_stays_blank 56⟩

/-- Probe a direct response from a fresh source, with writing disabled. -/
def probe (w : Links) (src dst : Nat) : Bool := (dest w src).contains dst

/-- For the two matched histories, each readout recovers the *same* choice.
Probing 7 → 1 still works after erasing A. Erasing A before copying removes
the difference. An isolated probe cannot itself train the network. -/
theorem history_readout (viaSeven : Bool) :
    let w := if viaSeven then grow 56 else update blank 56
    let u := update w 6
    probe w 1 3 = viaSeven ∧ probe u 1 3 = viaSeven ∧
    probe u 7 1 = viaSeven ∧ probe (eraseA u) 7 1 = viaSeven ∧
    probe (update (eraseA w) 6) 7 1 = false := by
  simp only [matched_preparation.2.2.2.1, blank_stays_blank]
  cases viaSeven <;> decide

/-- Knock out either one of the *active weights*. Its physical slot survives. -/
def Repairs (w : Links) (d : Nat) : Prop :=
  update (eraseA w) d = both ∧ update (eraseB w) d = both

theorem repair_iff (w : Links) (d : Nat) :
    Repairs w d ↔ w = both ∧ 8 ≤ d := by
  obtain ⟨a,b⟩ := w
  cases a <;> cases b
  · change (update blank d = both ∧ update blank d = both) ↔ _
    rw [blank_stays_blank]; simp [blank, both]
  · change (update onlyB d = both ∧ update blank d = both) ↔ _
    rw [blank_stays_blank]; simp [blank, both]
  · change (update blank d = both ∧ update onlyA d = both) ↔ _
    rw [blank_stays_blank]; simp [blank, both]
  · change (update onlyB d = both ∧ update onlyA d = both) ↔ both = both ∧ _
    rw [from_B, from_A, eq_self, true_and]
    omega

/-- A fresh pulse follows each single loss. True erases A, false erases B. -/
def repeatRepair (d : Nat) : Links → List Bool → Links
  | w, [] => w
  | w, i :: is => repeatRepair d (update (if i then eraseA w else eraseB w) d) is

theorem repeat_repair {d : Nat} (hd : 8 ≤ d) (losses : List Bool) :
    repeatRepair d both losses = both := by
  induction losses with
  | nil => rfl
  | cons i is ih =>
    have h := (repair_iff both d).mpr ⟨rfl, hd⟩
    cases i
    · change repeatRepair d (update (eraseB both) d) is = both
      rwa [h.2]
    · change repeatRepair d (update (eraseA both) d) is = both
      rwa [h.1]

end CumulativeAccessibility.RingMemory
