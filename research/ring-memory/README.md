# Can a network recreate the conditions that let it learn?

*D98 · 19 December 2026 · A mathematical model with a fixed clock, pulse source and two possible connections.*

A seven-site ring can leave a trace inside an eight-site ring. The interesting question is what that trace can **do**. Here it lets a site that did not exist during the first episode form a second connection. With a fresh pulse and enough time, either connection can then restore the other.

[Proof guide](MATHEMATICS.md) · [Lean model](../../formalization/cumulative-accessibility/CumulativeAccessibility/RingMemory.lean) · [Reproduction script](check.py) · [Exact results](results.json)

**[What if every weight expires after every pulse?](RENEWAL.md)** Holding ten sites fixed, one writable position loses the record, two can pass it back and forth, and three can regenerate the entire set from one trace. This minimum applies when an empty state stays empty and no lone weight can renew itself. A pulse supplies each full-strength rewrite. Of 125 tested layouts, 86 repair any single loss and just one does so with no solitary renewal. We selected that layout. The network did not learn it. [Prior work](PRIOR-WORK.md) places the result alongside work on Boolean networks, repair and memory.

## Follow site 1

A pulse starts at 0. It follows every outgoing arrow, one arrow per tick, without waiting. Every site also has a local signal on even ticks, starting at zero. If both signals arrive together, the site can switch on a designated connection. It remains on until erased. A pulse episode reads the connections present at its start. All writes take effect together at its end.

Keep site 1 and its neighbours unchanged. Vary the length of the ring on the far side.

| Ring size | Ticks when the pulse visits site 1 | First coincidence |
|---:|---|---|
| 6 | 1, 7, 13, 19, … | Never |
| 7 | 1, 8, 15, 22, … | 8 |
| 8 | 1, 9, 17, 25, … | Never |

At seven, remove **any** transport arrow without closing the gap. Site 1 can no longer receive both signals together. Its first visit is too early and its second requires a full lap. This gives a precise example of emergence relative to deletion of the ring's edges. Reconnecting the ends into a smaller ring is a different intervention.

The clock links this model to [the prime ring](../prime-ring/README.md). Looking at the travelling pulse every $k$ ticks gives the same positions as taking steps of size $k$. A clock of period two detects oddness, so nine works too. Primality matters when we require success at **every** period from 1 to $n-1$. [The general proof](MATHEMATICS.md#the-clock-and-the-ring) covers every size $n\ge 2$.

## Let the record change what happens next

Give site 1 a possible shortcut **A**, from 1 to 3. At tick 14 in the seven-site ring the pulse is back at 0 and the local clocks are back in phase. Insert site 7 between 6 and 0, keeping A. Give site 7 a possible shortcut **B**, from 7 to 1. Both shortcuts skip one relay. The ordinary ring remains intact.

Start a fresh pulse at 0. Compare with a ring built at eight with the same two possible shortcuts, both off. For an equal-time control, prepare both rings for 56 ticks before reading the switches. The pulse and clock then match in both histories.

![With only A, the pulse takes six steps from 0 to 7. With only B, it takes eight steps from 0 to 1, visiting 1 twice.](repair.svg)

The orange arrow is the surviving shortcut. Dark arrows show the rest of a route to the green site. The pulse also follows the grey arrows.

- **A enables B.** The pulse reaches 7 at tick 6. The new site can now form B even though it was absent when A formed.
- **B enables A.** Erase A and clear all activity. A fresh pulse travels the ordinary seven steps to site 7, then takes B to site 1 on tick 8. This restores A.
- **Erase both.** Neither site can write at any future tick. Repeated fresh episodes starting at 0 also fail.

Here a second capacity emerges. The pair withstands the loss of either active weight, given **at least eight ticks** for a fresh pulse after each loss. No single weight withstands loss of its only active member. Seven ticks fail in one direction. Lean checks the exact deadline and any finite sequence of single losses followed by repair. The slots, clock, ordinary arrows and supply of fresh pulses remain available throughout.

**Order matters.** Give the ring six ticks between losses and eight after the second. Erase B first and A restores it in time. Erase A first and B cannot restore it before B too disappears. [The erasure test](RENEWAL.md#does-the-order-of-losses-matter) gives the exact interval and shows how to calculate it on other networks.

## How much information did the second connection add?

Choose with equal probability between preparing at seven and preparing at eight. Test each switch with a separate one-tick pulse at its source, with writing disabled. The two histories initially give different answers at site 1. After copying, site 7 can answer the same question even if we erase A.

| Preparation | A before copying | A and B after copying | B after erasing A | A after repair |
|---|---:|---|---:|---:|
| Eight throughout | 0 | 00 | 0 | 0 |
| Seven, then eight | 1 | 11 | 1 | 1 |

**One bit about the chosen history survives.** The two active weights encode the same distinction. They add a way to recover it after damage. If we erase A *before* copying, the distinction disappears. Other histories could produce the same record, so this is no general test for a past prime size.

The [rotating triangle](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/191) stored a binary choice in the order of activity and weights. [The exchange between networks](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/194) made one association available for another. Here a trace changes which sites can acquire a trace. We can call that structural learning in a narrow sense. Whether a change improves prediction or helps on an independent task needs a separate test.

## Does this require a ring?

Imagine a sheet of 25 sites. A pulse starts at the dark site and spreads to all horizontal and vertical neighbours. Colour the sites like a checkerboard. Each step changes colour. Sites of the other colour always receive the pulse on odd ticks, so they miss every opportunity to write.

![The numbers are earliest even arrival times on a five-by-five grid. A single remote diagonal makes the 12 previously excluded sites eligible.](grid.svg)

Each number gives the first tick with both signals. A dash means they never meet. The added diagonal at bottom right connects two sites of the same colour. It changes what can happen at X while leaving every immediate neighbour of X in place.

Stop the first episode at tick 10. Only X among the two marked sites has received both signals. Remove the diagonal and clear the activity. If X has switched on a shortcut to Y, Y now writes at tick 2 of the next episode. Without the shortcut it never writes. Y can in turn open a link that helps X after an erasure. [Coordinates, controls and proof](MATHEMATICS.md#beyond-the-ring) are given separately.

Of all 260 possible single additions of an undirected edge to this grid, 144 let all 25 sites receive both signals and 116 leave the original 13 eligible. Every addition is classified by the colours of its endpoints. This is a result about signal timing on a grid. Identifying sites with cells would require evidence about actual delays, signals, permitted connections and retention.

## Which assumptions carry the result?

- **Which sites may connect matters.** Among 30 target pairs with the same two sources, six permit repair in both directions given enough time. Only two do so within eight ticks. If every site may skip a relay, an eight-site ring can acquire all eight shortcuts in two episodes from scratch.
- **Waiting matters.** Buffer a signal for one tick and the two sites can write even on the bare eight-site ring.
- **Weight matters.** In a [graded matrix variant](MATHEMATICS.md#graded-weights), each newly written link receives 80% of the signal. Successive writes have strengths 0.8, 0.64, 0.512 and 0.4096. The fourth connection exists but falls below a read threshold of 0.5. A binary diagram hides this loss.
- **Interpretation needs an intervention.** For a language model, one could compare identical probes after clearing the context, restoring earlier parameters, or withholding an external record. A changed reply in one conversation does not locate the change in trained weights. Nothing here establishes this update rule in a language model or a tissue.

## Reproduce

From the repository root with Python 3.10+ and no external packages, run

```sh
python3 research/ring-memory/check.py --check
python3 research/ring-memory/renewal.py --check
python3 research/ring-memory/figures.py --check
```

Omit `--check` from the simulations to print their results or from `figures.py` to regenerate the diagrams. The [proof guide](MATHEMATICS.md#verification) lists the separate Lean checks. These are small, conditional results outside the 96-result core. The choice of available shortcuts and the supply of pulses are open modelling questions.
