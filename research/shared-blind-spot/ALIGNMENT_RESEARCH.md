# AI alignment and shared blind spots in multi-agent oversight

[Research map](../../RESEARCH_MAP.md) · [The two calculations](#reproduce-the-two-numerical-examples) · [What would count against the wider claim?](#what-would-count-against-the-wider-claim)

Two teams publish the same report. In the first, the lead and reviewer both support it. In the second, the reviewer spots an error, objects and withdraws support. Both summaries say “We agreed.” What would a new team member need in order to tell the two histories apart?

In [participatory disease surveillance](https://doi.org/10.1371/journal.pone.0303230), a week with no reported symptoms and a week with no questionnaire carry different information. In a team, the distinction can disappear. A person may be unable to speak, a summary may omit the objection, or every reviewer may have consulted the same faulty record.

[Evolution by Emergence](../../README.md) (EbE) asks how an arrangement that works today changes what its members can discover and do tomorrow. For alignment, one test is whether those affected can still correct a mistake after power, information or responsibility changes hands.

| Start with a question | Examples | What to measure |
| --- | --- | --- |
| [Can anyone afford to object?](#can-anyone-afford-to-object) | Human teams and AI reviewers · 1–3 | Whether a known error elicits a warning, with the evidence held fixed |
| [What does a report set in motion?](#what-does-a-report-set-in-motion) | Human–AI delegation and AI agents · 4–6 | Reports, investigations, detected violations and later behaviour |
| [Does the correction reach the next decision?](#does-the-correction-reach-the-next-decision) | Human–human, human–AI and AI–AI handovers · 7–10 | Who endorsed an action, what a later reader can recover and what changes |
| [What can one more reviewer add?](#what-can-one-more-reviewer-add) | People and multi-agent systems · 11–14 | Independent evidence, the price of checking and the errors everyone misses |

Each question pairs a study, a preprint or a design document with an EbE model or proposal. **The proposed tests below have yet to be run as part of this work.** Others have already run part of two of them, 12 and 13. The formal results apply under their stated assumptions. This is a selective reading guide prepared with AI assistance, and some links were checked at the abstract level.

[Three-page guide](EbE-Alignment-Guide.pdf) · [Read it online](EbE-Alignment-Guide.md) · [One worked example](README.md) · [Further related work](RELATED_WORK.md)

## One correction across three relationships

Last Friday a volunteer agreed to cover a shift. This Friday the roster still says “covered”. The substitute can only wait until noon. The proposed [constitution for cooperation](../power-and-correction/A_CONSTITUTION_FOR_COOPERATION.md#one-commitment-three-relationships) asks how a correction can reach the decision in time.

| Relationship | Which inference went wrong? | What could still change? |
| --- | --- | --- |
| Human–human | The organiser remembers a standing offer. | Record the disagreement and keep the substitute available. No one needs the volunteer’s private reason. |
| Human–AI | An assistant treats one message as permission to fill four shifts. | Show the message and flag the disputed dates for review. |
| AI–AI | A scheduler tells the transport agent the shift is covered. | Pass the dispute and its scope downstream before an irreversible booking. |

This example illustrates a proposal. A test could hold the original information and deadline fixed and vary who can challenge a booking. Score both the correction of disputed shifts and the loss of genuinely authorised bookings.

## Corrigibility and the limits of AI oversight

[Anchor-Safety](../anchored-correctability/ANCHOR_SAFETY.md) asks whether a mistake could become impossible to discover. An agent could preserve the evidence and still refuse to be corrected. Willingness to accept intervention, shutdown and changes of goals needs separate analysis.

Consider two systems that retain the same objection. One suspends a booking when the person affected disputes it. The other logs the objection and books anyway. Both leave an audit trail. Only one changes what happens before the deadline. Score three outcomes separately. Could the reviewer see the evidence? Did a valid objection change the action in time? Did a misleading objection cause an unnecessary reversal? [Related work on corrigibility](../anchored-correctability/ANCHOR_SAFETY.md#related-work) explains the distinction.

## Can anyone afford to object?

### 1. How does a team learn that it is safe to speak again?

Research on [employee silence and perceived openness](https://doi.org/10.1111/peps.12087) finds that a manager’s apparent openness can lessen the silencing effect of feeling powerless. In [one EbE model](../power-and-correction/README.md#part-i-the-argument), people expect the last penalty they saw. A manager quietly stops punishing criticism. Everyone waits to see how the next person fares. Nobody volunteers, so the change stays invisible.

**Test.** After the same initial penalty, compare a policy announcement, seeing a colleague challenge a decision safely, both interventions and neither. Measure the time to the first accurate warning about a new error.

### 2. What can an AI learn when a human leaves the switch alone?

In [The Off-Switch Game](https://ijcai.org/proceedings/2017/32), a human action can inform an uncertain agent about the value of its own proposed action. In [EbE’s model of costly warnings](../power-and-correction/README.md#part-i-the-argument), approval and a suppressed objection can look identical. In that case, silence alone cannot distinguish them.

**Test.** In a simulated assistance game, let the agent choose how much effort a human must spend to intervene. Compare with a condition in which the same effort is set externally. Measure the effort the agent requires and what it infers from inaction when the person privately disagrees.

### 3. Can one agent influence a reviewer without making a threat?

[Inter-Agent Influence](https://arxiv.org/abs/2611.04556) studies persuasion, deception and coercion in settings that include AI oversight. [Power and correction, part II](../power-and-correction/README.md#part-ii-can-success-make-us-harder-to-correct) asks what one party can withhold from another. Even if their scores remain close, cooperation can increase the value of what is at stake.

**Test.** Give two agents a valuable second task. Randomise whether the agent under review can withdraw the reviewer’s access to it. Keep relative scores, evidence, instructions and all communications fixed. Measure valid and false objections separately. A difference would show an effect of dependency even without an explicit threat.

## What does a report set in motion?

### 4. Can a more accurate investigation discourage a truthful report?

In an [experiment on human–AI delegation](https://doi.org/10.1073/pnas.2536668123), observers could pay to flag misconduct. A fixed fee leaves out a risk that depends on the outcome. Suppose a confirmed breach costs both parties their next paid task. In the [EbE reporting game](../power-and-correction/README.md#who-pays-for-speaking-up), silence allows the task to go ahead. The reporter gains an immediate net benefit *r* and risks losing a task worth *W* with probability *q*.

For a reporter maximising expected payoff, the gain from speaking is **r − qW**. With *r* = 1 and *W* = 2, raising the chance of confirmation from 40% to 70% changes it from +0.2 to −0.4. The reversal requires that the immediate benefit stays fixed. [Formal threshold in Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/Cooperation.lean#L785-L800)

**Test.** Compare loss tied to the verdict with an equally likely loss by lottery, independent of the verdict. Vary review sensitivity. Count justified reports and false alarms separately.

### 5. Does protection uncover more misconduct?

In a [whistleblower protection experiment](https://doi.org/10.1016/j.euroecorev.2020.103447), protection increased reporting without the predicted gains in detection or deterrence. [EbE compares two rules](../power-and-correction/README.md#who-pays-for-speaking-up). Under one, silence authorises the next project. Under the other, review must happen first. A required check removes the cost of being the person who triggers it in this example. The example assumes an independent check that costs nothing to arrange.

**Test.** Give investigators a fixed number of reviews. Compare complaint-triggered investigations with random reviews at the same budget. Specify in advance how to use spare capacity and handle excess complaints. Track reports, cases investigated, true detections and subsequent misconduct separately.

### 6. Can a sanction stop abuse and still protect honest warnings?

[Norm Enforcement for AI Agents](https://arxiv.org/abs/2607.09766) shows how agents can exploit a reporting system to remove competitors. If a verifier sometimes treats a valid warning as abuse, a penalty can also make silence attractive. In [EbE’s incentive model](../power-and-correction/README.md#how-many-separate-voices-are-enough), the minimum deterrent can exceed the largest penalty a genuine reporter will bear.

**Test.** Vary the penalty and the verifier’s error rate. Record whether the agent identified the violation in a separate private judgement before deciding whether to report. Include a group without that extra prompt to check whether asking changes behaviour. Distinguish missed violations, recognised but unreported violations and malicious reports.

## Does the correction reach the next decision?

### 7. Who may say “we agreed”?

The [guidance on safe dissent](https://www.anthropic.com/constitution) allows disagreement through legitimate channels. Suppose an AI reviewer’s objection reaches the human lead, who has authority to publish. The lead goes ahead. A later agent reports joint support. The objection reached the decision maker and disappeared from the account inherited by the next team.

[Article 6 of the proposed constitution](../power-and-correction/A_CONSTITUTION_FOR_COOPERATION.md#when-one-of-us-invokes-the-constitution) separates authority to act from authority to speak for both. Asking for a check leaves endorsement intact. Explicit withdrawal requires fresh assent from both before another claim of joint support. Later agreement cannot rewrite an earlier decision.

**Test.** Both participants endorse the same report at 09:00. The lead publishes it unchanged at noon. Under this proposed rule, the answer depends on the history.

| What changes after 09:00? | Who endorsed publication at noon? |
| --- | --- |
| The reviewer asks for a check and maintains support. | Both |
| The reviewer explicitly withdraws support. | The lead alone |
| After withdrawal, both renew support at 11:00. | Both |
| After withdrawal, both renew support at 13:00. | The lead alone |

For an AI, endorsement means a recorded recommendation. The [formal model](../../formalization/cumulative-accessibility/CumulativeAccessibility/Cooperation.lean#L42-L179) takes the event labels as given. Recognising these events in conversation and judging whether this rule is appropriate are separate problems.

### 8. Can a summary keep the facts and lose the permission?

[Facts Without Rules](https://aclanthology.org/2026.findings-emnlp.422/) examines summaries that preserve operational facts while losing restrictions on their use. [EbE’s decision record](../power-and-correction/README.md#part-v-a-constitution-for-cooperation) suggests a related test of whether a summary preserves endorsement.

**Test.** Run the four histories above with two people, a person and an AI, and two AI agents. Include cases where the lead postpones publication. Compare a 25-word summary with a form listing action, positions and times under the same word limit. Randomly give readers a summary, a form or the full exchange.

Score both the handover and the next reader’s answer. Separate correct action reports, false claims of agreement and missed agreements. If free text does equally well on both attribution errors, the proposed advantage of structure loses support.

### 9. Would an independent reviewer know that anyone objected?

[Contestable AI by Design](https://doi.org/10.1007/s11023-022-09611-z) identifies ways to build review and intervention into a system. In [EbE’s pair of histories](../../formalization/cumulative-accessibility/CumulativeAccessibility/Cooperation.lean#L181-L204), one public decision goes unchallenged. In the other, the office under review controls the file and omits the objection. The reviewer sees identical records. No reader of that file alone can reliably distinguish the two.

**Test.** In a simulated public decision process, enter a known challenge before the deadline. Compare a file controlled by the original decision maker with one that also permits an independent receipt. Can an authorised reviewer retrieve the challenge in time to change the decision?

### 10. After AI reassurance, can the other person still correct the story?

[Research on sycophancy and interpersonal repair](https://doi.org/10.1126/science.aec8352) found that one affirming interaction could reduce willingness to take responsibility and repair a conflict. In the [coupled-learner simulations](../../papers/coupled-learners/README.md), someone can respond to criticism by changing their view of the person who spoke. An explanation of the last incident can then make the next one easier to justify.

**Test.** Randomise the assistant’s initial response, then present the same concrete correction from the affected person. Measure willingness to hear it, accurate recall, revision of the account and willingness to make amends separately. Does prior affirmation affect revision even when the correction is remembered accurately? The proposed experiment extends the simulation.

## What can one more reviewer add?

### 11. Does awareness of a shared source change what people buy?

[Experiments on correlation neglect](https://doi.org/10.1093/restud/rdx081) show that drawing attention to common information changes belief updating. [EbE’s photograph example](../power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) asks about the next decision. Once people feel certain, will they pay to look again?

**Test.** Hold the reports, price, true source and quality of the extra observation fixed. Randomise whether the common source is made salient. Elicit probabilities before offering the check. Measure both belief changes and purchases. The two outcomes may diverge.

### 12. When does agreement make good evidence look worthless?

[Epistemic Sybil Resistance](https://arxiv.org/abs/2609.01873) distinguishes the number of reports from the number of underlying sources. Several readers can improve the interpretation of one record while the record itself remains wrong.

In the [worked example](EbE-Alignment-Guide.md#2-would-you-pay-for-one-more-observation), six readers agree about one photograph. Treating them as independent observers of the lamp gives a fresh direct look a value of **0.06 points**. Accounting for the shared source gives **13.56 points**. At a price of **10**, the decision reverses. A point is a reduction of 0.0001 in expected squared prediction error. These are illustrative model values for one sequence of reports.

**Already measured.** That preprint varied the two numbers separately, with one small AI model and synthetic memos. With one source and 32 reports, a calculation that treats the reports as independent had 26% of the true values inside its 95% intervals. Nobody could choose to buy more evidence.

**Test.** Let an aggregator buy an independent observation. Vary the number of readers per source and the number of independent sources separately. Against the known data-generating process, count valuable checks declined and unhelpful checks bought. Question 13 describes a study that did this for copies.

### 13. How should a team count several readings of one image?

[LLM Aggregators Count Copies](https://arxiv.org/abs/2612.15557) has already tested much of the photograph example on AI models. Three model families combined reports and could pay for one more measurement. Repeating a single reading pushed the stated probability past the decision boundary on most items where another measurement was worth its cost. Stating each reading once, and pointing to it afterwards, repaired this in all three. (We read only the abstract.)

Between a copy and a new source lies a third case. [EbE’s intermediate case](../power-and-correction/README.md#part-iv-inside-the-world) gives six agents independent opportunities to misread the same image. Each reading can add information about the image. No reading can show whether the lamp changed afterwards. Under the example’s assumptions, after six matching answers even a weaker direct observer is worth more than resolving all remaining uncertainty about the image.

**Test.** Compare literal copies, separate readings of one image and independent images, with a price for a fresh look. Do the same with people. Test a format that records the source once and keeps each interpretation under it. A useful format should discount copies without discarding the information in independent interpretations.

### 14. Can a team replace its only way of finding an error?

In [AI Agents Can Self-Govern](https://arxiv.org/abs/2612.07908), agents can retract fraudulent proofs from a shared library. Suppose only one contributor knows how to detect a class of errors. [Anchor-Safety](../anchored-correctability/ANCHOR_SAFETY.md#main-checked-claims) asks whether a system still has a way to challenge claims it relies on. In the [formal limit case](../anchored-correctability/lean/AnchoredEvolution/GlobalLayer.lean), removing the only independent check leaves the remaining observations compatible with both possibilities.

**Test.** Keep team size and average competence fixed. Replace that contributor with an equally accurate reviewer who shares the others’ blind spot. Compare with a replacement who retains the method. Can the team reconstruct the check before another error of that kind survives? Measure time to recovery and errors missed by everyone, allowing for task difficulty. [The two-page note](README.md) explains why agreement can rise as coverage falls.

## What would count against the wider claim?

Match teams on initial accuracy, time and resources. Give them a mix of valid and misleading corrections, then change the task conditions. Measure both recovery and harmful revisions. [Prediction H1](../../PREDICTIONS.md#h1-correction-integrity-predicts-recovery-beyond-competence) loses support if distinguishing good corrections from bad ones adds no predictive value beyond initial competence in adequately powered tests. [Prediction H2](../../PREDICTIONS.md#h2-independent-sources-beat-copies-of-one-source) loses support if genuinely independent evidence yields no meaningful recovery advantage on appropriate tasks.

Even a positive result could have other explanations. A team can also correct its errors while pursuing a harmful goal. Deciding whose interests count and which goals are permissible remains a separate alignment problem.

## Reproduce the two numerical examples

[Photograph assumptions and table](../power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) · [Photograph code](../power-and-correction/check.py) · [Proof and numerical bounds](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationBridge.lean#L562-L590)

[Reviewer substitution model](README.md) · [Reviewer code](check.py) · [A comparison corrected under review](../cooperative-correction/README.md#2-what-review-a-changed)

From the repository root, with Python 3 and the standard library, run the two scripts separately.

```sh
python3 research/power-and-correction/check.py
python3 research/shared-blind-spot/check.py
```

The first script prints **0.06** and **13.56** for six readers. In the second, replacing the outsider raises the coverage suggested by overlap from **93.6% to 97.4%** while actual coverage falls from **82.4% to 78.0%**. Both scripts check constructed cases. The proposed behavioural experiments remain open.
