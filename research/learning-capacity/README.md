# Can a robot learn a test that helps it learn the next test?

**Yes, twice in some histories of this small machine. Its initial advantage fades as a second machine catches up.** At the chosen prices, a learned test helped acquire a second one that remained useful after the first was removed. Keeping that first test yielded at most **0.321 extra distinct methods on average**, even when we allowed arbitrarily many further rounds under the same rules.

D76 · 15 December 2026 · model study, open for independent review

![Single-round coverage and the paired advantage over the next 32 rounds. In this world the mean advantage peaks in round 12.](results.svg)

*Left.* A probe tests two terminals together. Two touching probes share one terminal. The bars use one example of each arrangement with the specified controller. The ticks allow the best decision tree for each arrangement. *Right.* Both machines may learn and replace probes. Only the first machine keeps the probe it earned before the comparison. The line comes from an exact calculation after the run. The points come from the planned simulation. The vertical bars show sampling precision within the model.

## An answer becomes a question

A robot faces a plate with two hidden contacts among twelve terminals. It can pulse one terminal at a time. Each pulse returns a yes or a no. Once the robot knows both contacts, it can pay to copy the plate and turn it around. In the next generation it can pulse those two terminals together and ask whether **either** touches the next plate. This extra experiment can eliminate several possibilities at once. It can also waste a pulse.

Every generation gets 43 units of work. The collector, feed, controller and copier expire and cost 12 to replace. The robot can keep up to two probes at one unit apiece. A pulse costs four. Issuing a correctly identified plate costs one. Even with both probes, the machine can afford seven pulses. Leftover work expires. The old machine and its entire working memory vanish. A missed calibration leaves the paid successor alive. Only failure to replace the core kills the lineage.

Here is one [complete history with the work ledger](data/traces.json). Every comparison uses the same hidden wiring and deadline. At each removal the machine saves the next copying fee. Every discovery starts with all 66 possible wirings.

| New plate | What the robot can use | Outcome |
|---|---|---|
| A = {0, 1} | Single switches | Learns A in two pulses. |
| B = {2, 7} | A | One negative pulse rules out both 0 and 1. Learns B on pulse seven. |
| Same B | Erase A | Five possibilities remain after seven pulses. |
| C = {0, 7} | A and B | Learns C in four pulses. |
| Same C | Erase B, retain A | Six possibilities remain. |
| Same C | Erase A, retain B | Learns C in three pulses. B works without its predecessor. |
| Same C | Erase both | Five possibilities remain. |

What was handed on? The answer to yesterday's problem was embodied in an operation on today's problem. The machine was given the principle that a plate can be reversed. It learned which two terminals to connect. Its rule for selecting a question stayed fixed.

## The three predictions

The [design](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/8fbfbe1eaaf6740a01cab5f7a402fe93a5d9da6a/research/learning-capacity/PLAN.md) and [implementation](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/1ca3137b8e4db8a62c177d284e31115f0160c87d/research/learning-capacity) were committed in that order before the study run. The 11 development checks used small cases. The full run came next. The [exact bound and reachability analysis](EXACT.md), figure and further checks followed the results.

| Question at the primary prices | Finding | Decision |
|---|---|---|
| P1. Are both transfers positive on balance, with strict chains that survive removal of A? | 175 out of 274,560 starting triples (0.064%). All three comparisons have positive net gains. | **Yes, sensitive to price.** |
| P2. Does keeping one acquired A add more than one distinct useful method in 12 rounds? | 0.297 in the simulation. The exact mean is 0.321. | **No.** |
| P3. Does learning solve more jobs than both fixed alternatives in 12 rounds? | Ahead of single switches by 0.969 jobs. Behind two manufactured probes by 0.652. | **No.** |

### P1. Count the losses as well as the successes

In the [exhaustive comparison](data/report.json), A was acquired for 21 of 66 starts. For each of those starts we tried all 65 different B plates. Each of the 105 B wins then faced all 64 distinct C plates. Outcomes in the next two rows of the table after the first are conditional on that B win. The overall denominator of 274,560 includes every failed start.

| Test on a fresh plate | Eligible | Only with the test | Only without it | Net change |
|---|---:|---:|---:|---:|
| A helps identify B | 1,365 | 105 | 15 | +6.59 percentage points |
| B helps identify C while A is kept | 6,720 | 645 | 10 | +9.45 points |
| B helps identify C after A is gone | 6,720 | 525 | 105 | +6.25 points |

The 175 strict chains are the intersection of both C wins on the **same** history. A reverse example is A = {0, 1} followed by {0, 6}. The grouped pulse is positive. The controller spends another pulse finding out which terminal responded and runs out of time. Single switches finish in seven.

**How much credit belongs to the identity of A?** Replacing A by the first lexicographically disjoint manufactured probe gives 63 wins for A and 57 losses across those 1,365 comparisons. Much of the gain comes from having a joint switch available. Labels and the order for breaking ties matter.

**Could another strategy have succeeded?** The [best possible decision trees](data/decision_trees.csv) identify 21 of the 66 plates with singles, 26 with one probe, 26 with two touching probes and 31 with two disjoint probes. All 105 B wins add a disjoint probe. The corresponding optimal counts therefore increase twice, 21 → 26 → 31. Any particular plate could be found quickly by a lucky order of single tests. The gain concerns how many possibilities one strategy can cover before the deadline.

**Prices matter.** P1 passes at 14 of 57 integer harvests for a copy fee of one. At harvest 43, raising the fee from one to two changes the affordable pulse counts for zero, one and two probes from (7, 7, 7) to (7, 6, 6). Then there are zero B wins and 52 losses. Across all [342 price and harvest settings](data/frontier.csv), P1 passes exactly when all three pulse counts are equal and between four and ten inclusive. The [substitution argument](EXACT.md#when-upkeep-eats-the-saving) explains why a lost pulse matters.

### P2. Let the deprived robot catch up

Each branch sees the same sequence of new plates, drawn independently with replacement. It can acquire new probes, lose old ones and rediscover A. A useful probe must increase coverage on the other 65 plates when carried alone. [All 66 probes](data/probes.csv) pass this test at the primary prices. We count each new wiring issued once, excluding A. Count of methods ever issued and count carried today answer different questions.

In 1,288 of 4,096 histories the first robot acquired A. Among these pairs, keeping A produced 5,760 distinct later methods summed across histories, against 5,378 after erasure. The paired mean difference is **0.297** (Monte Carlo interval 0.257 to 0.337). Across all 4,096 starts it is 0.093. The other 2,808 pairs started the comparison in identical states. The [post-run calculation](EXACT.md) averages over all histories under the specified uniform law.

| Rounds after the fork | Extra distinct methods issued, simulation | Extra useful probes held now, including A | Extra distinct methods issued, exact |
|---:|---:|---:|---:|
| 1 | 0.073 | 1.054 | 0.065 |
| 2 | 0.127 | 0.950 | 0.127 |
| 4 | 0.220 | 0.634 | 0.222 |
| 8 | 0.296 | 0.194 | 0.306 |
| 12 | 0.297 | 0.047 | 0.321 |
| 24 | 0.270 | 0.000 | 0.296 |

The two-slot limit caps the stock held today. Cumulative issues can exceed two. The exact calculation bounds the *increment attributable to keeping A* in this model. It says nothing about a universal reproduction number for learning.

### P3. Compare with a machine built for the job

Over the first twelve rounds after the fork, including all 4,096 starts, the learner identified **4.766** plates on average. Erasing A once and then learning gave 4.671. Permanent singles gave 3.798. A machine supplied with probes {0, 1} and {2, 3} gave **5.419**. It paid for both copies every round. All arms paid to issue a successful plate. The two fixed controls discarded their output. The designer gets a useful initial structure without paying to find it.

The paired differences against singles and the designer were +0.969 (0.935 to 1.002) and −0.652 (−0.690 to −0.615). Each interval is the mean ± 1.96 paired standard errors. The model's work prices and the environment are fixed throughout.

| Mean work per history over 12 rounds, all starts | Keep A | Erase A once |
|---|---:|---:|
| Rebuild the core | 144.000 | 144.000 |
| Copy existing probes | 17.155 | 15.264 |
| Run experiments | 305.654 | 306.080 |
| Issue verified probes | 4.766 | 4.671 |
| Unused | 44.425 | 45.985 |
| **External flow** | **516** | **516** |

The work saved in experiments does not cover the additional copying bill. Extra calibrations draw on otherwise unused work. There is no revenue from discoveries. The result establishes a paid transfer under fixed inflow. Self-financing through an increased harvest remains an open question.

The [paired tables](data/histories.csv) contain integer totals, squared differences, wins and losses at every checkpoint. The [report](data/report.json) records the founder costs separately. All retained probes and the controller are rebuilt. These are declared work prices for a finite decision circuit, with no attempt to measure a physical implementation.

## What this tells us about EbE

[#171](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/171) proposed two successive removals. [#176](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/176) raised the distinction between arriving earlier and becoming able to do more. [#177](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/177) asked about the reproduction of learning capacity. The current model makes one concrete connection. A machine can gain an operation on an unknown, pass the gain to a second operation, then lose the first. A deprived copy can still catch up. The identity of the next problem and what operations are cheap to replace decide how much that first discovery matters.

The exact graph also shows a limit of the measure. Across different histories the evolving machine can eventually identify 36 different wirings, versus 30 for the fixed designer. The designer solves more jobs per round. Simply varying the order of tied single tests could make all 66 possible over time. **Any claim of wider reach needs to specify which alternatives to the learner are allowed.**

The next discriminating comparison would let both branches design new switches and charge them for the search. Give the same budget to a controller that can vary its tie order. Then test whether learning still adds transferable capacity when inexpensive substitutes are available.

## In a drifting world

[A follow-up](drift/README.md) (D77) lets the plates come from a hidden region that moves now and then. Erasing once still stops mattering. But a copy that stops updating identifies more plates than one that keeps learning, because learning keeps the probes where the plates are, while the fixed search rule gains more from probes that answer "no".

## Prior work and scope

The overlap rule is noiseless [group testing](https://arxiv.org/abs/1902.06002). The controller uses [generalized binary search](https://arxiv.org/abs/0910.4397). [DreamCoder](https://arxiv.org/abs/2006.08381) provides a broader precedent for learning abstractions used in later search. These are neighbours. We claim no priority. In the repository, [DynamicVortex](../../formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean) connects a budget and future search under hypotheses. This study tests a specific mechanism with two removals. It adds no core theorem.

The machine receives its input stream, physical overlap law, reversible hardware and selection rule. Learning changes the available tests within that rule. A single investigator wrote the plan, code, analysis and checks. Independent assessment of the physical assumptions, the choice of score and the exact calculation is open.

## Reproduce

From `research/learning-capacity` with Python 3.11 or later, standard library only. The commands below rebuild everything into a fresh directory. All arithmetic behind the exact bound is integer arithmetic. The plotted decimals are for display.

```sh
out=$(mktemp -d)
python3 -B run.py "$out"
python3 -B exact.py "$out"
python3 -B figure.py "$out" > "$out.svg"
diff -ru data "$out"
diff -u results.svg "$out.svg"
python3 -B -m unittest -v
```

[Plan](PLAN.md) · [Controller](machine.py) · [Two interventions](forks.py) · [Histories](histories.py) · [Exact calculation](exact.py) · [Development checks](test_machine.py) · [Post-run checks](test_results.py)
