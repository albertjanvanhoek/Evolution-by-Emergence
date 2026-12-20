# Can persistence require cumulative learning?

**D67 · 13 December 2026 · A conditional result in a two-channel model**

A device has to serve the right channel each round. It can pay to find out which channel is needed, or pay less to learn whether the answer changed. To use the second reading, it needs a point of reference.

**In the worked case, survival requires combining past learning with new evidence on at least half the rounds in the long run. One bit of memory and a fixed rule suffice.** What has to continue is the update of information. The construction gives no reason for the number of stored capabilities or the sophistication of the learning rule to grow.

[Design committed before execution](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/629e7ef46d6c4692d68282de25cad6dee856c2d8/research/retention-and-reinvestment/persistence/PLAN.md) · [Derivations and counterexamples](DERIVATIONS.md) · [24-round example](example.csv) · [All prices and differences](prices.csv)

## Which layer is learning?

Here learning means that evidence changes something the system carries into later encounters, with a causal effect on how it can respond. The distinction between independent and cumulative retention is whether the next retained result can depend on earlier memory as well as fresh observations. This is a question about **the content of memory**.

One useful check is to hold today's “changed” signal fixed and switch yesterday's answer. The correct action switches. Hold yesterday's answer fixed and change the signal. The correct action switches again. Keeping the newly inferred answer means tomorrow's learner can build on both inputs, even after the earlier answer is gone.

The update rule itself can be specified in advance. A reader who reserves “learning” for a change in that rule can read the entire result as one about state estimation. This distinction matters for [the learning loop in EbE](../../../CORE.md) and [the stronger conditions for paid transfer](../../network-vortex-theory/WORKING_THEORY.md#10-second-order-evolution-weak-and-strong-forms).

## One job, four permissions

Every binary sequence is possible. There is no initial answer. Costs are extra work units above the common cost of ordinary service. Covering both channels costs 12. An absolute reading costs 8. Looking up whether the channel changed over any one past or current step costs 1. Keeping one bit across a round boundary costs 1. All four policies can be designed optimally. For B through D, any computation on available evidence within a round is free.

A correct delivery earns 2.5. The initial reserve is 5.5. Settlement follows each delivery. A negative balance ends the run. All four policies face the same reliability requirement and receive the same income. The observation prices, restricted memory and absence of an external record are assumptions.

| Policy | What it can do | Minimum sustainable work per delivery | First unaffordable round at these funds |
|---|---|---:|---:|
| A · fixed | Cover both channels without sensing | 12 | 1 |
| B · respond | Sense and act, then forget | 8 | 2 |
| C · retain independently | Keep an anchor, combine it with observations for action, replace it from fresh readings alone | 4.25 | 4 |
| D · build on memory | Also save an answer inferred from the previous memory and new observations | 2 | Never under these assumptions |

**C gets to choose when to start afresh.** Its cheapest repeating pattern costs 8, 2, 3, 4. On the fourth round it still knows the first answer, so it pays one to keep it and three to trace the intervening changes. It recalibrates at rounds 1, 5, 9 and so on. D pays 8 once and then 2 per round by keeping each new answer.

| Round | Income plus opening funds to date | C's minimum total cost | D's minimum total cost | C's remaining reserve | D's remaining reserve |
|---:|---:|---:|---:|---:|---:|
| 1 | 8 | 8 | 8 | 0 | 0 |
| 2 | 10.5 | 10 | 10 | 0.5 | 0.5 |
| 3 | 13 | 13 | 12 | 0 | 1 |
| 4 | 15.5 | 17 | 14 | Fails | 1.5 |

The opposite of learning has several prices. **Losing the ability to react** costs 4 per delivery compared with B. **Losing all between-round memory** costs 6 compared with D. Of those 6 units, 3.75 are saved by independently retained measurements and another 2.25 by letting past learning enter the next retained result. These are long-run differences in the minimum work required for the same service. They are separate from the consequences of running out of funds.

## How much history is necessary?

Three sharper deductions emerged during the analysis. Their [proofs](DERIVATIONS.md#4-how-often-must-a-result-build-on-a-result) use the example prices.

- **At income 2.5, updating every other round is sufficient and asymptotically necessary.** Keep yesterday's anchor for one extra round, then use two change readings to refresh it. After the first calibration the costs alternate between 2 and 3. This policy just survives. Updating every round saves more work.
- **An unbroken chain is optional at 2.5.** A second policy starts afresh every 12 rounds. It makes ten consecutive updates that use prior learning and answers the last request without keeping it. A cap of nine such updates between calibrations cannot support indefinite service. The cheapest policy, the least frequent updating policy and the shortest viable chain answer different questions.
- **At income 2, an unbroken chain eventually becomes necessary.** With an opening reserve of 6 the rolling rule can just persist. Any finite reserve pays for only finitely many departures from the cheapest update. The repertoire remains fixed, the same bit is overwritten, and steady net surplus is zero.

This is a way for updating to be necessary for survival while a stronger claim about continually increasing slack and widening search fails. The model contains one job. There is no test here of a learner inventing new methods or using a surplus to discover another capability.

## What changes the answer?

| Change | Outcome and scope |
|---|---|
| Known, constant channel | A serves it at zero extra cost. Requiring a redundant bit to be kept would waste 23 units in 24 rounds. Optional memory can simply be left empty. |
| Absolute reading costs 1, upkeep costs 7, or a change reading costs 8, separately | Each change erases D's advantage over B at the other example prices. |
| Any number of independently written bits at one unit per bit per boundary | Such a system still needs at least 3 per delivery in the example. This is a lower bound. |
| A trusted external register publishes yesterday's true answer for free | B can match D at an ongoing cost of 1 after the first reading. Memory has moved outside the device. Counting the register and its maintenance changes the accounting. |
| Unrestricted storage at zero cost per bit | C can keep the first calibration and each subsequent raw change separately, recombining them within the round for free. Under this changed interface it can match D. |

In the [192 chosen price settings](prices.csv), D strictly improved on C in 37 and tied in 155. A, B, C and D were all strictly ordered in 20. The grid was selected to exercise boundaries. Its frequencies have no interpretation as prevalence in nature.

| Work costs from greatest to least | Settings |
|---|---:|
| A = B = C = D | 31 |
| A > B = C = D | 124 |
| A = B = C > D | 3 |
| A = B > C > D | 14 |
| A > B > C > D | 20 |

The policies are nested. The best cost cannot rise when an option is added. Only the size of the savings and whether they are strictly positive are in question. A mandatory charge for supporting an unused option would need a different model.

## Reproduce the results

Run from this directory with Python 3.10 or later. No downloads or extra packages are needed.

```sh
python3 -B check.py
python3 -B witnesses.py
```

- [costs.py](costs.py) computes the long-run rates, finite block costs and an optimisation over the age of the last calibration. [check.py](check.py) reproduces the saved tables. Pass `--write` only to regenerate them.
- [truth_tables.py](truth_tables.py) enumerates allowed reading subsets and all permitted one-bit Boolean encodings, up to complement and redundant constant bits. It checks every input history through four rounds without assuming an anchor representation. Its 3,072 prefix comparisons and the age solver's 18,432 comparisons through 24 rounds agree with the formulas. The general claims depend on the derivations.
- [witnesses.py](witnesses.py) replays four specific strategies on all 4,096 twelve-round histories each. These include the every-other-round and periodic reset constructions.
- In `example.csv`, work is the minimum over policies for each horizon without a reserve constraint. Reserves include the constraint at every preceding settlement. A minimum for a longer horizon need not use the optimal plan for a shorter one. In `prices.csv`, `C_block` is the optimal calibration interval. Zero selects covering both channels. Differences are exact fractions.

## Deviations and review

The first startup check incorrectly expected immediate failure for any reserve below the perpetual minimum. At prices $(r,p,q,h)=(4,8,1,0)$ and income 3.5, a reserve of 4.49 can cover both channels for eight rounds. It cannot reach the 4.5 needed to start calibrating. The corrected test checks the first unaffordable round and keeps this regression. No price, comparison or endpoint changed. The update-frequency bound, sharp reset length and concrete strategy replays were developed after the initial sweep. They are additional deductions and checks.

### Where I'm unsure or disagree

Is carrying a corrected estimate a sufficient sense of learning for the question we care about? The model makes it necessary under some conditions. It leaves the method entirely fixed. Generalising to science would require evidence that a learned method reduces the cost of acquiring a later one, after charging for the external record and checking viable alternatives. The [D66 proof-library proposal](../EbE-retention-and-reinvestment.md#5-a-prospective-test-in-a-proof-library) remains unrun. These examples do not reverse [the earlier negative finding in #170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170). Independent review remains open.
