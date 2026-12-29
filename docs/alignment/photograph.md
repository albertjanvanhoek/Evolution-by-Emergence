---
title: Six readers, one photograph — correlated errors in AI oversight
description: Calculate how treating dependent reports as independent can change the decision to buy a fresh observation. Includes a Python check, a Lean proof and a proposed test.
search:
  boost: 2
---

# Six readers, one photograph

**When is another observation worth paying for?** Six readers agree that a lamp is on. The photograph could be wrong. The seventh person can look directly at the lamp, but the group must decide whether to pay first.

<div class="ebe-calculator" data-photo>
  <div class="ebe-controls" hidden>
    <label>Agreeing readers <output id="reader-value" for="reader-count">6</output>
      <input id="reader-count" type="range" min="1" max="12" step="1" value="6">
    </label>
    <label>Cost of a fresh look <output id="price-value" for="price">10</output>
      <input id="price" type="range" min="0" max="80" step="1" value="10">
    </label>
  </div>
  <div class="ebe-outcomes" aria-live="polite">
    <section>
      <h2>Assume independent observations</h2>
      <p>Chance the lamp is on <strong data-confidence>99.4%</strong></p>
      <p>Value of a fresh look <strong data-gain>0.06 points</strong></p>
      <p class="ebe-choice" data-choice>Decline</p>
    </section>
    <section>
      <h2>Allow for one photograph</h2>
      <p>Chance the lamp is on <strong data-confidence>89.9%</strong></p>
      <p>Value of a fresh look <strong data-gain>13.56 points</strong></p>
      <p class="ebe-choice" data-choice>Buy</p>
    </section>
  </div>
  <button type="button" class="ebe-reset" hidden>Reset to six readers and ten points</button>
</div>

At a cost of **10 points**, the sixth reader leaves the two calculations on opposite sides of the decision. Try one reader, then three. The group can become so certain that it declines the very observation that could expose its mistake.

## Assumptions

The lamp starts equally likely to be on or off. The photograph matches it 90% of the time. Each person independently reads the photograph correctly 75% of the time. A direct look, independent of the photograph given the lamp state, is right 60% of the time. These are stipulated rates in a model.

With `n` positive reports, someone treating them as separate looks assigns probability `7ⁿ / (7ⁿ + 3ⁿ)` to the lamp being on. Accounting for the photograph gives `(9 × 3ⁿ + 1) / (10 × (3ⁿ + 1))`. The reports can settle what the photograph depicts without settling the state of the lamp.

One point is a reduction of 0.0001 in expected squared prediction error. For each probability, the calculator compares uncertainty before the fresh look with expected uncertainty after either answer. It recommends buying only if the expected reduction exceeds the price.

## Inspect the calculation

Run this from the repository root with Python 3.

```sh
python3 research/power-and-correction/check.py
```

Read the [source](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/research/power-and-correction/check.py), the [original table](../../research/power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) and the [formal result](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/formalization/cumulative-accessibility/CumulativeAccessibility/VerificationBridge.lean#L562-L590). The calculation gives rounded values. The theorem gives bounds and conditions for the decision to persist.

## Has anyone seen this happen?

Partly. In a [2026 preprint](https://arxiv.org/abs/2612.15557), three families of AI models could pay for one more measurement. Repeating a single reading pushed the probability they stated past the point where buying makes sense, on most items where the measurement was worth its cost. Stating each reading once repaired this. We read only the abstract. That study repeats copies of one reading. Here, six people each read the photograph separately, which adds some information and still cannot reveal that the lamp has changed.

## What would count against the wider claim?

Hold the budget and starting accuracy fixed. Give one team a fresh source of evidence and another more readings from a shared source. Test recovery from errors that the shared source hides. If a well-powered test excludes a useful gain, that counts against [prediction H2](../../PREDICTIONS.md#h2-independent-sources-beat-copies-of-one-source). This model alone cannot tell us how often real teams share evidence.

[What changed after review](../verify.md#what-a-review-overturned) · [AI alignment questions](../../research/shared-blind-spot/ALIGNMENT_RESEARCH.md) · [The reviewer substitution example](../../research/shared-blind-spot/README.md)
