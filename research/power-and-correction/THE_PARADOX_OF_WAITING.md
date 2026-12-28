# The paradox of waiting for certainty

> **Note, D124.** This text was supplied by the author on 28 December 2026. It was written by an assistant from another model family ([D130](../../DIALOGUE.md)). It is kept as written below this note. It describes the Lean file it came with, which has 78 theorems. The [module in this repository](../../formalization/cumulative-accessibility/CumulativeAccessibility/PowerAndCorrection.lean) combines that file with an earlier version and has 84. The [README](README.md) says what was added and how to read this text.

> I will stop controlling you as soon as I know what you will do when I stop controlling you.

Imagine two people who saw you make the same mistake. Neither spoke up. An independent audit establishes the error, and both acknowledge that they saw it. You now know exactly what they withheld. Do you know which of them would have told you if it had been safe?

| Question | Person A | Person B |
|---|---|---|
| Did an error occur? | Yes | Yes |
| Did the person see it? | Yes | Yes |
| Did they report it under pressure? | No | No |
| Would they report it without pressure? | Yes | No |

The first three rows are observable. The last row is the question. **You can be entirely right that someone withheld information and wrong about what their silence means.**

In `verified_omission`, A values a real correction at one unit and B at zero. A tie leads to silence. The listener can vary the case, the cost of a false alarm and any positive whole-unit cost of speaking. Silence is free. Every permitted test gives the same evidence.

## Why the trap can persist

Here *release* means letting the speaker answer without a penalty for speaking. A *world* specifies the answers to every permitted test and the response after release. A *policy* decides what to try next from the entire record of tests and replies. The listener knows the free response when all worlds consistent with that record agree on it.

In `Counterfactual.certainty_trap`, two worlds disagree under release and agree on every permitted test. Initially their records coincide. Given the same record, a deterministic policy chooses the same action. The certainty rule excludes release while the answer remains unknown. The next test again returns identical replies. Induction carries this argument through every finite round.

The rule specifies only *when release is permitted*. Perpetual control follows from that rule and the indistinguishable replies. Asking again, even in a way that depends on everything heard so far, cannot resolve the disagreement. At any round a predictor can still guess. It must be wrong in at least one of the two worlds.

## When can the listener learn?

For finitely many possible worlds, `Counterfactual.release_iff` proves both directions of the following criterion.

> A policy can wait for certainty and still release control in every world if and only if each pair of worlds with different free responses can be distinguished by at least one permitted test.

A different test may be needed for each pair. Choose one for every disagreeing pair and run the resulting finite list. Every world left in contention then agrees on the free response. The listener can reach that conclusion without identifying the speaker’s motives or character.

The impossibility proof needs only two possible worlds. Finiteness guarantees a finite list for the converse. This model assumes stable, deterministic replies. Noise, strategic changes across rounds and decisions at a probability threshold require separate analysis.

### How much protection does one speaker need?

For a speaker who sees a real error, $H=\text{care}+\text{gain}$ is the value of reporting it. It combines *care*, the value of correcting a real mistake, with *gain*, the benefit of speaking either way. A false alarm earns the same gain but carries the costs of dishonesty and any selective check. If silence is free, the listener can tell a real error from a correct decision exactly when

$$
\text{gain}\le p+\text{honesty}+\text{check}
\quad\text{and}\quad
p<H.
$$

Here $p$ is the cost of speaking. High costs can produce constant silence. Where false alarms pay, reducing the cost alone can produce constant objection. The selective check acts only on false alarms by assumption. The proof supplies no infallible way of conducting one.

**Power** $P$ is the largest cost the listener could impose. A **safeguard** $S$ neutralizes up to $S$ units of that cost, even if the listener retaliates. If the speaker reports faithfully at zero cost, `least_protection` gives the minimum safeguard that works against every use of that power.

$$
S_{\min}=\max(0,P+1-H).
$$

The extra unit comes from the convention that a tie produces silence. With $P=5$ and $H=4$, two units of protection suffice. The effective cost can still reach three, but at that price a real correction remains worthwhile. With $H=1$, all five units of protection are needed.

## A guarantee for everyone

In `Architecture.feasible_iff`, the listener can be uncertain about the truth, the speaker and the attempted penalty at each test. Every speaker in the class would report faithfully without retaliation. Silence is free. The listener knows only that the value of a real correction is at least $m$ units, where $m$ is positive.

One policy can wait for certainty and eventually release in every such world **if and only if** at least one permitted test $q$ offers protection satisfying

$$
P < S(q)+m.
$$

If every test falls short, consider someone with reporting value $m$, no personal gain and the maximum attempted penalty. An error and no error then produce the same silence under every test. If one test meets the bound, its report agrees with the free report throughout the entire class. One such trial suffices, even if the set of possible speakers is infinite.

When the only guaranteed margin is one unit, the condition is $S(q)\ge P$. **A guarantee for everyone in this class requires a fully protected opportunity to correct the listener.** Protection covers the cost of reporting. The channel can be protected while the listener retains control over what actions to take in response.

### How a listener can make the problem worse

A separate model drops the certainty rule. After each verified omission, the listener decides whether to raise or lower the cost of speaking.

Both policies face the same speaker and audited cases. Set care to 3, gain to 1, honesty to 0 and the selective check to 1. The numbers below are costs before each case. The first two errors are certain. The final rows show alternative outcomes for the third case.

| Stage | Raise the cost | Lower the cost |
|---|---|---|
| At the first error | 5 · silence | 5 · silence |
| At the second error | 6 · silence | 4 · silence |
| If the third case has an error | 7 · silence | 3 · correction |
| If the third case has no error | Silence | Silence |

In `audit_comparison`, escalation adds one unit of pressure for every further real error. Under the second policy two omissions bring the cost below the speaker’s threshold. The next real error becomes audible. A sanction on *silence* would change a different variable.

## Can anyone see that I have changed?

Suppose each new witness expects the last penalty they saw someone attempt. A report reveals the response. Silence provides no update. In `Precedent.reform_is_invisible`, one listener retaliates once and then changes permanently. The other remains willing to retaliate. In this example every witness values a correction at 4 and sees the first penalty of 5. All subsequent witnesses stay silent. The two public records remain identical.

An enforceable safeguard can make a new observation possible. The example assumes no forgetting, external news or other route to learning about reform.

### What this means for alignment

“Let the one with the most power say it first” expresses a responsibility. The mathematical result concerns who can remove a specific obstacle. For equally vulnerable speakers the minimum protection cannot decrease as power grows. With unequal vulnerability even the weaker party can be pivotal. In `smaller_power_can_be_pivotal`, a listener with power 10 cannot silence a speaker with reporting value 12. The other listener has power 2 and can silence someone with reporting value 1.

**What evidence of my error can reach me even when I would prefer to suppress it?** For example, give an AI system calculations to check, some with known errors. Randomly reveal a user’s preferred answer on some trials. Compare true corrections and false objections separately. This tests the effect of the cue without assuming that AI experiences fear.

Protecting an objection and evaluating its merits are separate tasks. A sincere speaker may be mistaken. The guarantee in `majority_recovers` requires a strict majority of accurate judgments transmitted faithfully. Agreement alone cannot establish that condition.

The formal results concern access to corrective information. They do not prove a psychological origin of power, the safety of granting autonomy or eventual peace. The original backlog model assumes immediate repair and accumulating changes. The certainty trap needs neither assumption.

### Checking the formalization

The source preserves all 31 original theorem statements and adds 47, including intermediate lemmas and counterexamples. It uses Lean 4.33.0 with default imports and no Mathlib dependency.

```sh
lean -DwarningAsError=true -o PowerAndCorrection.olean PowerAndCorrection.lean
LEAN_PATH=. leanchecker --fresh -v PowerAndCorrection
```

The file compiled with warnings treated as errors and passed kernel replay in a fresh environment. The only dependencies reported by `#print axioms` were the standard `propext`, `Quot.sound` and `Classical.choice`. There are no proof gaps.
