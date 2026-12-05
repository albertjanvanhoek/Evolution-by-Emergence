# Loop hysteresis: is a new layer of complexity a point of hysteresis?

**Status:** brief written, not yet built (December 2026). See [DIALOGUE.md](../../DIALOGUE.md), D57.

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

## Files

- [BRIEF.md](BRIEF.md): the brief for the modeller. A modeller should read only that file until the design is frozen.
