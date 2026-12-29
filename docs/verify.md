---
title: Proofs, negative results and open tests
description: Check the six-reader calculation, inspect the limits of Lean proofs and follow a claim to a comparison that failed.
---

# Proofs and tests

Start with a single claim. In a model with a shared photograph, reviewers who mistake common evidence for independent observations can decline a fresh observation that is worth more than its price. **Does that matter in an actual review team?** The proof and a test with real reviewers answer different questions. For AI models that receive copies of one reading, [a 2026 preprint](https://arxiv.org/abs/2612.15557) has measured part of the answer.

## Reproduce the two cases

From a checkout of the [repository](https://github.com/albertjanvanhoek/Evolution-by-Emergence), run these from its root using Python 3 and the standard library.

```sh
python3 research/power-and-correction/check.py
python3 research/shared-blind-spot/check.py
```

| Constructed case | Check the output | What it leaves open |
| --- | --- | --- |
| [One photograph](alignment/photograph.md) | The six-reader row ends in 0.06 and 13.56. | How often is a common source overlooked? |
| [One outside reviewer](../research/shared-blind-spot/README.md) | Estimated coverage rises from 93.6% to 97.4%. Actual coverage falls from 82.4% to 78.0%. | When do real reviewers share a blind spot? |

## Inspect the formal assumptions

The [six-reader result](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/formalization/cumulative-accessibility/CumulativeAccessibility/VerificationBridge.lean#L562-L590) belongs to an extension. The [core proof map](../CORE.md#where-each-step-is-proved) separately connects the theory to 96 results in Lean 4. A proof establishes what follows from its hypotheses. Read the [limits](../CORE.md#what-this-page-does-and-does-not-claim) alongside the statement.

[Build instructions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/formalization/README.md#reproduce-the-checks) · [Reviews and checks of individual papers](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/main/verification)

## What a review overturned

In a different experiment, agents adjusted their estimates using a shared reference. The initial explanation credited those adjustments for the better group estimate. The adjustments cancel exactly in the average. [The corrected comparison](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/research/cooperative-correction/README.md#2-what-review-a-changed) attributes the gain to weighting the sources of errors. A separate [compression experiment](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/research/cumulative-compression/RESULTS.md) missed its stated criterion.

## Challenge the explanation

[H1](../PREDICTIONS.md#h1-correction-integrity-predicts-recovery-beyond-competence) asks whether distinguishing valid from misleading objections predicts later recovery. [H2](../PREDICTIONS.md#h2-independent-sources-beat-copies-of-one-source) asks whether independent evidence helps when the budget and starting accuracy are matched. A gain could have other explanations, including ordinary differences in task difficulty.

[Open the research agenda](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/main/RESEARCH_AGENDA.md) · [Report a failed replay, counterexample or broken link](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/new?template=research-feedback.md)
