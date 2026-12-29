# Who can still correct us?

*Independent research on human–human, human–AI and AI–AI cooperation · 29 December 2026*

[Three-page PDF](EbE-Alignment-Guide.pdf) · [Fourteen questions for alignment research](ALIGNMENT_RESEARCH.md) · [The shared blind spot](README.md)

I make a mistake. You notice it. What has to be true about the way we work together for your discovery to change what I do?

In [Infectieradar](https://doi.org/10.1371/journal.pone.0303230), a Dutch surveillance programme, participants report even when they have no symptoms. A missing report leaves us unable to distinguish a healthy week from an unreported illness. The same distinction matters whenever a group reads silence as agreement.

[Evolution by Emergence](../../README.md) (EbE) asks how the organisation of a system changes what it can do next. Two teams can make equally good decisions today and differ sharply in their ability to find and correct a mistake tomorrow.

## Three ways a correction can disappear

**Between people.** A colleague spots an error in a joint project. If a successful complaint ends the partnership, the colleague also loses the next job. Even a perfect review can fail if nobody can afford to trigger it. [Who pays for speaking up?](../power-and-correction/README.md#who-pays-for-speaking-up)

**Between a person and an AI.** A human lead and an AI reviewer initially support a plan. The reviewer withdraws support. The lead can still proceed. Can a summary say “We both support the plan”? The [proposed rule](../power-and-correction/A_CONSTITUTION_FOR_COOPERATION.md#when-one-of-us-invokes-the-constitution) separates authority to act from authority to speak for both.

**Between AI agents.** Six agents reach the same conclusion from one source. Their agreement makes a fresh observation look unnecessary. A team can become less willing to buy the very evidence that could reveal its shared mistake. [The value of another source](../power-and-correction/README.md#part-iv-inside-the-world)

## What would count against the idea?

**Test the handover.** Keep the decision fixed. In one case the reviewer requests a check. In another they withdraw support. Can readers of an AI summary tell who still backs the plan? Compare free text with a record of each position. [Related work](https://aclanthology.org/2026.findings-emnlp.422/)

**Test the wider claim.** Match teams on task, resources and initial accuracy. Mix valid and misleading corrections, then change the task conditions. Does accepting sound challenges and resisting bad ones predict recovery? If this adds nothing beyond initial accuracy in well-powered tests, the [prediction](../../PREDICTIONS.md#h1-correction-integrity-predicts-recovery-beyond-competence) loses support.

A team can correct mistakes in pursuit of a harmful goal. This leaves other alignment questions open. Whose interests count? Who may decide? What actions are permissible?

If you read one file, start with **[Power and correction](../power-and-correction/README.md)**. Its five short sections connect the cost of speaking up, the value of independent evidence and a proposed constitution for cooperation.

This independent project uses AI assistance in writing, formalisation, programming and critique. The author takes responsibility for the work. The views expressed are independent of any institution.

## When is it worth checking?

In one model, a better review can make people less willing to speak. In the other, unanimous agreement makes checking the facts look like a waste of money.

### 1. Would you raise the concern?

Suppose a partner knows that an agreed safeguard was bypassed. Silence lets the next joint project go ahead. A report triggers a review. If the review confirms the breach, both parties forgo the next project. Let **W** be its value to the reporter and **q** the chance of confirmation.

The expected loss from speaking is **q × W**. If the immediate net benefit of raising the concern is 1 and the next project is worth 2, raising the chance of confirmation from 40% to 70% changes the expected gain from +0.2 to −0.4. Someone maximising that payoff now prefers silence.

This assumes a fixed immediate benefit. With a scheduled review, even silence carries a risk of losing the project. That changes the incentive to speak.

**A possible experiment.** Let one group lose the next task if a complaint is upheld. Give another group the same risk of losing it by lottery, independent of the complaint. Count justified reports and false alarms separately.

[Game and assumptions](../power-and-correction/README.md#who-pays-for-speaking-up) · [Lean proof of the reporting threshold](../../formalization/cumulative-accessibility/CumulativeAccessibility/Cooperation.lean#L785-L800) · Related experiment on [human–AI delegation](https://doi.org/10.1073/pnas.2536668123)

### 2. Would you pay for one more observation?

A lamp is equally likely to be on or off. An old photo matches its state 90% of the time. Six readers interpret the photo independently with 75% accuracy. All report “on”. A fresh, independent look at the lamp is 60% accurate. Assume symmetric errors.

What is that direct look worth? One point is a reduction of 0.0001 in expected squared prediction error. The price is 10 points. Both rows use the same six reports. Each reader alone is right about the lamp 70% of the time (0.90 × 0.75 + 0.10 × 0.25).

| How the six reports are treated | Chance lamp is on | Value of check | Decision |
| --- | --- | --- | --- |
| As independent observations | 99.4% | 0.06 points | Decline |
| As readings of one photograph | 89.9% | 13.56 points | Buy |

The readers can become very sure of what the photograph shows. Nothing in that photograph can tell them whether the lamp has since gone out. A weaker observer with different access can be worth more than further scrutiny of the same image.

These are illustrative probabilities for one sequence of answers. To test the idea, keep the reports and price fixed, vary whether the shared source is visible, and count valuable checks declined. If the team only has to choose “on” or “off”, the extra observation may have no value.

[Numerical example](../power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) · [Lean proof](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationBridge.lean#L562-L590) · Related work on [correlation neglect](https://doi.org/10.1093/restud/rdx081) and [shared evidence in AI teams](https://arxiv.org/abs/2609.01873)

## Where to start in the repository

The [companion essay](ALIGNMENT_RESEARCH.md) connects fourteen research questions to the work below. This edition links to the files in this branch. The PDF preserves the links to the snapshot used for the examples.

| Research interest | Question and direct entry point |
| --- | --- |
| Voice and power | If nobody speaks up, how can people learn that it is safe again? [Fear and silence](../power-and-correction/README.md#part-i-the-argument) and [the price of speaking](../power-and-correction/README.md#who-pays-for-speaking-up) |
| AI oversight and consent | If the decision maker controls the record, could a reviewer tell whether anyone objected? [Decision records](../power-and-correction/README.md#part-v-a-constitution-for-cooperation) and [a hidden objection in Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/Cooperation.lean#L140-L204) |
| Feedback and repair | When does explaining past harm make the next harmful act easier to justify? [Coupled learners](../../papers/coupled-learners/README.md) explores this in three draft models. |
| Multi-agent cooperation | Can [growing interdependence](../power-and-correction/README.md#part-ii-can-success-make-us-harder-to-correct) or [sanctions for false reports](../power-and-correction/README.md#how-many-separate-voices-are-enough) discourage accurate warnings? |
| Collective inference | What does another model add if it relies on the same evidence? [Independent checks](../power-and-correction/README.md#part-iv-inside-the-world) and [source dependence](../power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) |
| Formal alignment | When does a change erase the last way to detect an error in a claim the system still relies on? [Anchor-Safety](../anchored-correctability/ANCHOR_SAFETY.md) |
| The wider theory | Why does retained organisation matter for future learning? [Core argument](../../CORE.md), [predictions](../../PREDICTIONS.md) and [research agenda](../../RESEARCH_AGENDA.md) |

### What the evidence can support

The [constitution](../power-and-correction/A_CONSTITUTION_FOR_COOPERATION.md#when-one-of-us-invokes-the-constitution) proposes how to act. Lean checks the consequences of specific assumptions. For example, the model takes withdrawal of endorsement as an input. Whether an AI system can recognise it in conversation is an empirical question.

**A mistake in an early simulation.** The first version credited a shared reference with improving the group estimate. On review, the individual adjustments cancelled in the mean. The gain came from how the sources were weighted. The repository keeps [the error, review and revision](../cooperative-correction/README.md#2-what-review-a-changed) together.

**A question to take further.** What happens if a team loses its only effective checker? It may keep performing well on familiar tasks. Compare its recovery after an unexpected change with a team that kept a genuinely independent check. [Prediction H2](../../PREDICTIONS.md#h2-independent-sources-beat-copies-of-one-source)

### Reproduce a small example

From the repository root, run the following command with Python 3. It uses only the standard library. The worked example uses commit `dfe0cd3f04a2`.

```sh
python3 research/power-and-correction/check.py
```

The row for six readers ends in **0.06** and **13.56**. The [script](../power-and-correction/check.py) tests finite cases. For proofs and reuse, see the [Lean instructions](../../README.md#verify), [licences](../../DUAL-LICENSING.md) and [citation file](../../CITATION.cff).
