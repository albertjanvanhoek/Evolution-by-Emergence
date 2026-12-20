# Loop hysteresis: is a new layer of complexity a point of hysteresis?

**Status:** two notes and one brief, nothing built yet (December 2026). See [DIALOGUE.md](../../DIALOGUE.md), D57.

## Where this comes from

On 5 December 2026, after the chapter on primes and reciprocity (D56), the author proposed linking that work to the vortex model of growing complexity:

> "achieving a new minimum is like achieving a new layer in complexity - a point of hysteresis."

Another agent then found two things: `PaidReuseHierarchy.lean`, which proves when keeping a reusable module lowers total cost, and a published network model in which loops appear as separate local minima through a saddle-node bifurcation. It noted that hysteresis would still need an explicit adaptation rule, and that a new layer would need to show reusable capacity.

## The idea, in plain words

- A loop in a supply network is a second route: a return path. It costs upkeep but keeps the network working when something fails.
- In published models, loops appear suddenly, as a new low-cost state, while the old tree remains a low-cost state too. Two such states side by side make hysteresis possible: a network that only adapts locally stays where it is until it is pushed past the edge of its state.
- `PaidReuseHierarchy.lean` gives the test for a real new layer: keeping a module pays only if it is reused often enough, that is (n − 1)·c > n·r + h.

## Hypotheses (conjecture)

1. Under local adaptation, loop formation in supply networks shows hysteresis.
2. The capacity the loops add is reused across many disturbances, enough to pay for building and keeping it.

If both hold, the reading for Evolution by Emergence is that a new layer of complexity is a new low-cost state that, once reached, is kept even when conditions slip back, and that pays for itself by reuse. That reading would still need its own argument; the experiment only tests the two hypotheses.

## What is known and what is not

- Known (abstracts read, full texts not yet): loops appear abruptly through a saddle-node bifurcation, and the tree stays a local minimum (Kaiser, Ronellenfitsch and Witthaut 2020); under rapid, large fluctuations the Hu–Cai model is bistable between tree-like and cyclic networks (Klemm and Martens 2024).
- Not known to the assistant: whether hysteresis under local adaptation has already been shown. The brief asks the modeller to check this first.
- Not involved: prime numbers. This thread stands on its own.

## A second note: hysteresis from building costs (December 2026)

The other agent then wrote [NOTE_EFFICIENCY_RETENTION_HYSTERESIS.md](NOTE_EFFICIENCY_RETENTION_HYSTERESIS.md). Its core is a small model. A module costs K to build and m per period to keep, and lowers the cost per use from c to r. Under a one-period decision rule:
- build when n·(c − r) > m + K;
- keep when n·(c − r) ≥ m.

Because building costs more than keeping, there is a band of workloads (between m/(c − r) and (m + K)/(c − r)) where the same conditions support either state, depending on history. The assistant checked the arithmetic and that every file the note links exists.

**The assistant's response:**
- **It agrees with the note,** including its central caution: a new minimum is not yet a new layer. A layer has to be shown by ablation: remove the retained module and a later capability disappears or costs more.
- **This hysteresis is well known in economics** as switching-cost or sunk-cost hysteresis (for example Dixit's work on entry and exit; from the assistant's knowledge, not checked). What would be new is only its place in the vortex: building cost as the brake that makes a retained layer stick.
- **It depends on short horizons.** With a long, known horizon H, building pays when H·[n(c − r) − m] > K, so the band shrinks as H grows. History dependence here comes from local, short-sighted adaptation, which is how evolving systems adapt. That is worth saying, not hiding.
- **It links to the cumulative reproduction theory** in `scap-seed/docs/THEORY.md`: Law 6 (a transient shock destroys a repertoire, and restoring the budget does not restore it) and Law 7 (two layers that each die out alone can grow together when their mutual coupling is strong enough: (1 − k₁₁)(1 − k₂₂) < k₁₂k₂₁). Law 7 is a spectral threshold on reciprocal coupling between layers, the same kind of object as the stability condition in the primes chapter (D56), seen from the growth side. As the note says, the Lean files certify the discrete parts, not the continuous hysteresis or the spectral law.

**Order of work.** The note recommends starting with a small network of reusable computations or production steps, because it is closest to the Lean threshold and avoids calling a loop a layer just because it appeared. The assistant agrees. The transport-network brief stays as the second, physical test.

## Files

- [BRIEF.md](BRIEF.md): the brief for the transport-network test (second track). A modeller should read only that file until the design is frozen.
- [NOTE_EFFICIENCY_RETENTION_HYSTERESIS.md](NOTE_EFFICIENCY_RETENTION_HYSTERESIS.md): the other agent's note, kept as written.
