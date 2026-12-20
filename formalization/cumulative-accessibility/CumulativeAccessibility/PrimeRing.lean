namespace CumulativeAccessibility
namespace PrimeRing

/-!
# A quality of the whole that no node can see: prime rings

Entry D97 of `DIALOGUE.md`. The author's definition of emergence: items that
lack a capacity on their own have it when brought together. His example: a
network of a prime number of nodes has qualities that the networks of one node
fewer and one node more lack, and from each node's perspective these qualities
appear from nowhere.

Setting. `n` nodes sit in a ring, numbered `0, …, n-1`. A rhythm `k` lets every
node pass to the node `k` places ahead. A gift that starts at node 0 is at node
`(k * t) % n` after `t` passes.

Results, each a finite computation checked by `decide`:
* `ring7_every_rhythm_reaches_all`: in a ring of 7, every rhythm `1, …, 6`
  brings a gift from node 0 to every node.
* `ring6_rhythm2_misses_node1`, `ring8_rhythm2_misses_node1`: in rings of 6 and
  8, rhythm 2 never brings it to node 1, so the ring splits into separate
  circles (`ring6_not_every_rhythm`, `ring8_not_every_rhythm`).
* `same_local_view`: in rings of 6, 7 and 8, under every rhythm `1, …, n-1`,
  every node receives from exactly one node. Locally the three rings look the
  same; whether a node's giving reaches everyone depends on the size of the
  whole.
* `prime_ring_witness`: these together.

How much this says. These are three checked sizes, not the general theorem that
a ring of prime size has this property for every rhythm and a ring of composite
size does not. D98 proves this for all sizes at least two in
`RingMemory.every_rhythm_iff`, using these definitions. The quality
is structural: it shows up in a dynamics only if the rule passes things on in a
fixed rhythm. The module illustrates the definition in `EmergentCapacity`
informally; it does not instantiate that module's definitions.
-/

/-- Where a gift from node 0 is after `t` passes of rhythm `k` in a ring of `n`. -/
def position (n k t : Nat) : Nat := (k * t) % n

/-- Rhythm `k` brings a gift from node 0 to node `j` within `n` passes. -/
def reaches (n k j : Nat) : Bool :=
  (List.range n).any fun t => position n k t == j

/-- Rhythm `k` brings a gift from node 0 to every node. -/
def reachesAll (n k : Nat) : Bool :=
  (List.range n).all fun j => reaches n k j

/-- Every rhythm `1, …, n-1` brings a gift from node 0 to every node. -/
def everyRhythmReachesAll (n : Nat) : Bool :=
  (List.range n).all fun k => k == 0 || reachesAll n k

/-- The node that node `i` passes to under rhythm `k`. -/
def next (n k i : Nat) : Nat := (i + k) % n

/-- How many nodes pass to node `i` under rhythm `k`. -/
def senders (n k i : Nat) : Nat :=
  ((List.range n).filter fun j => next n k j == i).length

/-- Under every rhythm `1, …, n-1`, every node receives from exactly one node. -/
def oneSenderEach (n : Nat) : Bool :=
  (List.range n).all fun k => k == 0 || (List.range n).all fun i => senders n k i == 1

theorem ring7_every_rhythm_reaches_all : everyRhythmReachesAll 7 = true := by decide

theorem ring6_rhythm2_misses_node1 : reaches 6 2 1 = false := by decide

theorem ring8_rhythm2_misses_node1 : reaches 8 2 1 = false := by decide

theorem ring6_not_every_rhythm : everyRhythmReachesAll 6 = false := by decide

theorem ring8_not_every_rhythm : everyRhythmReachesAll 8 = false := by decide

theorem same_local_view :
    oneSenderEach 6 = true ∧ oneSenderEach 7 = true ∧ oneSenderEach 8 = true := by
  decide

/-- Witness: the ring of 7 has the quality, its neighbours 6 and 8 do not, and
all three look the same from every node. -/
theorem prime_ring_witness :
    everyRhythmReachesAll 7 = true ∧ everyRhythmReachesAll 6 = false ∧
    everyRhythmReachesAll 8 = false ∧ oneSenderEach 6 = true ∧
    oneSenderEach 7 = true ∧ oneSenderEach 8 = true := by
  decide

end PrimeRing
end CumulativeAccessibility
