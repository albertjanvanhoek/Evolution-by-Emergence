# Can success make us harder to correct?

> **Note, D125.** This text was supplied by the author on 28 December 2026. It was written by an assistant from another model family ([D130](../../DIALOGUE.md)). It is kept as written below this note. It describes the package it came with, which has 72 new theorems. The [module in this repository](../../formalization/cumulative-accessibility/CumulativeAccessibility/CollectiveCapacity.lean) keeps those and adds nine. The [README](README.md#part-ii-can-success-make-us-harder-to-correct) says what was added and how to read this text. Two of its numerical checks are in [check.py](check.py).

> We build something neither of us could build alone. Who can take it away from whom once we depend on it?

Imagine two people aligning a pair of devices. Each sees only the setting of their own device. If the settings differ, they must switch one of them. If the settings agree, they should leave them alone. Neither person can always choose correctly from what they see. Together they can. When it is safe, each signals a 1 and stays silent for a 0.

A correct decision creates two useful services. Both people benefit from them. Some services are protected against unilateral withdrawal. Others give A or B the right to deny the other person access for a round. Threatening to withhold one service for a round adds one unit to the cost of speaking up. A threat leaves the installed capacity intact.

### Two partnerships after three successes

| Rights after three projects | A controls | B controls | Protected | Total |
|---|---|---|---|---|
| Shared additions | 1 | 0 | 6 | 7 |
| Alternating control | 3 | 4 | 0 | 7 |

Both partnerships began with one service under A’s control. Both now have seven. Suppose each person values reporting a local 1 at four units and remains silent at a tie. In the first partnership, no threat can silence either person. In the second, B can now silence A.

To see what is lost, suppose B reports a setting of 1. Under a threat of four, A sends the same silent signal for 0 and 1. The decision maker sees the same reports in two situations that demand opposite actions. Even an unlimited record of earlier successes cannot tell which setting A sees now.

### The question the proof answers

Can one decision rule guarantee that the partnership will complete arbitrarily many projects, across every sequence of fresh tasks and feasible threats? This is a question about continued access to information. A system can lose that guarantee while continuing to perform well for years.

## When power changes hands

Each time a project succeeds, the party with fewer exclusive rights can claim zero, one or both of the new units. The chooser starts with two private points and pays one per right. The remaining units receive secure access for both people. Taking a strict lead earns a private prize of $v$ points. Both parties already share the productive benefit.

### The choice when one unit behind

| Rights claimed | Private payoff | Outcome |
|---|---|---|
| 0 | 2 | Both units protected |
| 1 | 1 | Draw level, one unit protected |
| 2 | v | Take the lead |

If the prize is below two, the chooser protects both units. Above two, the chooser takes both and becomes the new leader. **At exactly two, either choice is optimal.** The same starting rights and private payoffs support two futures with identical productive capacity at every completed stage.

### A lead of one can hide a growing threat

| Completed | A controls | B controls | Total | Can solve every next case? |
|---|---|---|---|---|
| 0 | 1 | 0 | 1 | Yes |
| 1 | 1 | 2 | 3 | Yes |
| 2 | 3 | 2 | 5 | Yes |
| 3 | 3 | 4 | 7 | No |

Every reversal adds one unit to the maximum threat. The lead stays at one. With reporting value four, the third reversal removes the guarantee for the fourth project. Simply tracking the gap between the parties would miss the change.

In `Contest.actual_stall` both devices read 1 and both parties always attempt a threat of four. The ordinary comparison rule succeeds three times and then fails on every retry. With no threats that same rule can keep succeeding indefinitely under the same ownership arrangement.

The actors maximize their current payoff conditional on completion. The model assumes a value for taking the lead. It predicts the resulting allocation of rights, while leaving the decision to exercise those rights open.

## How much must be protected?

Let $A$ and $B$ count the services each can withdraw, $S$ the number protected from either, and $C=A+B+S$ the productive capacity. Let $H_A$ and $H_B$ be the values of speaking up. A speaker reports a local 1 only if its value exceeds the cost. Both speakers would report faithfully at zero cost.

### An exact condition for continued progress

$$
A < H_B\quad\text{and}\quad B < H_A
$$

Each side’s power must be compared with the other side’s willingness to speak. If the inequalities hold at every stage, comparing the reports solves every task. Conversely, if they fail at even one stage, then for every deterministic policy there is a sequence of cases that prevents it from passing that stage.

This converse includes policies that remember every past report, choice and verdict. At the blocked stage, two new cases look identical and require different actions. Given the policy and the past, one can select the case it will get wrong. A retry can bring another fresh case. This construction establishes a worst-case limit.

### An exact cost of repair

If rights can be reassigned, the smallest protected stock that permits some reliable allocation is

$$
S_{\min} = \max(0, C - (H_A - 1) - (H_B - 1))
$$

At reporting value four on both sides, at most six units can remain under unilateral control. Out of 100 units, at least 94 must be protected. With fixed reporting values, the protected fraction therefore approaches one as capacity grows.

Where control cannot be transferred, protect the excess on each side separately. With six services held by A and none by B, three need protection. A split of three and three already works. The total alone cannot diagnose the problem.

`Contest.rising_stakes` gives a counterexample to an unconditional claim. If the value of reporting rises one unit above the maximum threat at every stage, the race can continue without any protected stock. This is a different incentive assumption.

## Can protection be used twice?

Suppose the facts stay fixed long enough to hear the two people separately. Protect A while listening to A, then redeploy the same protection for B. Each protected observation supplies one reliable fact. No one needs to infer the truth from the other person’s unprotected silence.

If A needs three units of protection and B needs four, a simultaneous decision requires **seven**. Two successive interviews require **four**. Lean proves both minimum costs, even allowing the listener to adapt every later test to all earlier replies.

### One new unit of protection per completed project

| Completed | One interview | Two interviews | Available at a time |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 2 | 0 | 0 | 2 |
| 3 | 1 | 1 | 3 |
| 4 | 3 | 2 | 4 |
| 5 | 5 | 3 | 5 |
| 6 | 7 | 4 | 6 |
| 7 | 9 | 5 | 7 |
| 8 | 11 | 6 | 8 |
| 9 | 13 | 7 | 9 |
| 10 | 15 | 8 | 10 |

Keep the alternating rights from the earlier example and a reporting value of four. After six successes A controls seven units and B controls six. The budget of six falls short of the seven needed at once. It covers the larger individual need of four.

The gap then widens. In `Timing.cumulative_learning`, a protected sequence of two interviews succeeds at every stage. Lean checks the entire record of learned pairs against the actual private facts. Each correct entry finances the next step.

The budget measures protection available at one time. The second interview takes time. Facts must remain stable, the safeguard must be reusable and later retaliation must be excluded. `Timing.drift_example` shows how combining individually accurate answers from different moments can produce a wrong decision.

## Who opens up first?

An opportunity to speak leaves a second question. Will either person use it? Consider a separate game where sharing costs two points even if the other party withholds. Each earns four points only if both contribute.

| Payoffs to A and B | B shares | B withholds |
|---|---|---|
| A shares | (2, 2) | (−2, 0) |
| A withholds | (0, −2) | (0, 0) |

Mutual sharing and mutual withholding are both strict equilibria. If I expect you to share, I gain by sharing. If I expect you to withhold, I lose by sharing.

Now make the first contribution visible and irrevocable. The second person gains by responding to a contribution and loses by responding to silence. Knowing this, the first person contributes. `Participation.visible_first_move` proves the unique outcome under these rules. Either party can move first.

### How much do I need to reveal?

Suppose each local setting is itself the result of comparing two private fields. Sharing whether the fields differ is sufficient for the joint task. No decoder can reconstruct either raw field from that summary in all cases. With an assumed disclosure cost of five for the full record, sharing it loses points even if the other person cooperates.

> The design question is whether each person can safely reveal what the other needs to learn.

### What has been established

These are conditional results about two parties, deterministic reports and a specified allocation rule. The proofs leave open how often pressure is exercised, how real people value control, and how the costs change in larger networks. An empirical test could hold joint output fixed, vary withdrawal rights, and measure how often known errors are corrected.

Verified in Lean 4.33.0. The source package includes 72 new theorems, the earlier 78, worked examples and independent numerical checks. The accompanying README explains how to replay the proofs.
