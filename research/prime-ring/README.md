# A quality of the whole that no node can see

*D97 · 19 December 2026 · A small example of emergence, with a Lean module that checks three cases.*

**The idea (the author's).** Emergence is when items that lack a capacity on their own have it when brought together. A network with a prime number of nodes has qualities that the networks of one node fewer and one node more lack. From each node's perspective these qualities appear from nowhere.

**One precise version.** Put `n` nodes in a ring. A rhythm `k` lets every node pass something to the node `k` places ahead. Follow one gift from node 0.

- In a ring of 7, every rhythm (1 to 6) brings the gift to every node before it returns.
- In rings of 6 and 8, rhythm 2 never reaches node 1: the ring splits into separate circles (three and three, or four and four).
- In all three rings, every node receives from exactly one node and passes to exactly one node. The local picture is the same.

So the quality "whatever rhythm I join, my giving reaches everyone" belongs to the whole ring. No node has it on its own, no node can see it, and it appears and disappears as one node is added.

**Checked.** [PrimeRing.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PrimeRing.lean) checks the three examples by computation (`prime_ring_witness`). [check.py](check.py) enumerates sizes 2 through 50.

**General proof in D98.** [RingMemory.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/RingMemory.lean) proves `every_rhythm_iff`. For every size $n \ge 2$, all nonzero rhythms modulo $n$ reach every site exactly when $n$ has no positive proper divisor except 1. This is the divisor definition of primality. The earlier theorem `reaches_iff_gcd` gives the reachable sites for any one rhythm. See [the proof guide](../ring-memory/MATHEMATICS.md).

**Limits.**
- The quality is structural. It shows up in a dynamics only if the rule passes things on in a fixed rhythm. In the all-to-all network of #188 there is no ring, and no prime pattern has been found there.
- Composite sizes have a quality of their own: they can be split into equal groups that each run their own circle.
- This is an illustration of the definition in `EmergentCapacity`, not an instance of that module's definitions.
