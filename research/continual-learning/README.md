# What must a learner keep rebuilding?

**In this model, forgetting one answer costs a finite amount. Losing the ability to check answers can cost something every round. Rebuilding that ability pays only under some conditions.**

D86 · 15 December 2026 · A mathematical example motivated by [FlySim](FLYSIM.md) and [the robot in EbE #181](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/181)

Imagine a hungry animal that remembers where sugar was. It walks back. The sugar may have moved. A visit might reveal the new location, reveal only an empty patch, or yield no evidence. Yesterday's answer affects where the animal looks today. That changes its chances of learning tomorrow's answer.

In #181, a second machine could catch up after losing a test. Here the world keeps changing. We ask what the machine needs to keep doing after it catches up. **Continual learning** here means using new evidence to revise a retained answer that guides later action. The rules for checking and repairing are supplied. Learning better rules would be a further result.

![Left, the effect of deleting one record levels off while the loss from disabling checks keeps growing. Right, equal-cost checking schedules exchange rank as the world changes faster.](results.svg)

*Left.* Keep a record versus erasing it once, keep checking versus freezing updates, and repair versus leaving a broken checker broken. Only the last comparison includes equipment damage. *Right.* Both schedules buy the same long-run number of observations. The dots show movement probabilities of 1/8 and 3/4. The dashed line shows what changes if a learner can continue searching while declining to act on an old answer.

## A counterfactual with three different losses

A fresh record can guide three actions. The target moves with probability 1/8 after each action. A working checker finds the current location with probability 1/2 when following a record and 1/20 when searching without one. A correct action earns one unit, a wrong action loses one and a check costs 0.20. Scores never tell the learner whether it is right.

| What changes in the other history? | Cost over 60 rounds | Limiting cost per round |
|---|---:|---:|
| Erase the initial record once, then allow rediscovery | 6.354 | 0 |
| Keep the initial record, disable new checks and refund their fees | 20.238 | 0.30772 |
| Expose both to damage, disable repair in one and refund its fees | 2.219 | 0.06284 |

These are separate expected differences. They do not add up to a total. A broken checker gets a 1/4 chance of recovery per attempt costing 0.25. A working one fails with probability 1/8 per round in the damage comparison.

**What did remembering buy?** Give the erased learner every observation obtained by the keeper at exactly the same time and price. The 60-round cost of erasing the record falls from 6.354 to 1.508. The remaining 4.846 units in the original comparison came through changing access to evidence, including the price of those observations. This decomposition depends on which history supplies the replay.

**Would rebuilding always pay?** With the primary settings the break-even price is about 0.439 per attempt. It falls to 0.300 when a check at a vacated site reveals only absence. In a fast-changing world with a twelve-round action window, even free repair loses under the specified policy. The learner spends more time acting on wrong records than on correct ones.

[Plan](PLAN.md) · [All planned comparisons](RESULTS.md) · [Derivations and calculation by cycles](MATH.md)

## A harder comparison at the same price

This analysis came **after** the planned results. A memory that directs search clusters checks soon after a discovery. Could a machine with the same average bill do better by checking with a constant probability instead?

Both machines retain records. Neither has equipment damage in this table. One checks with probabilities 1/2 and 1/20 as above. The other checks with probability 4/17 in every round. Both obtain exactly 4/17 observations per round on average, with full location feedback and a three-round window.

| Chance of a move per round | Memory-guided return per round | Uniform return per round |
|---|---:|---:|
| 12.5% | 0.30772 | **0.39628** |
| 75% | **0.07794** | −0.02212 |

Uniform checking leaves fewer gaps, which helps when older records are still useful. When the target moves quickly, the same extra actions are often mistakes. For these parameters the schedules tie at a movement probability of **36.98%**. The [calculation](MATH.md) proves a single crossing for the specified class of schedules and checks it against [the exact rates](data/schedule.csv).

**The crossing depends on having to act.** Suppose a learner can seek evidence on the same schedule while declining the costly action. Then it can use the age of the record to decide when to abstain. Uniform checking now does at least as well throughout. In the 75% world both earn 0.18824 per round. Equal average costs alone do not ensure equal value. What matters here is when evidence arrives and which actions it obliges the learner to take.

## What changed when we tried this on the robot?

[PR #182](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/182) asks whether to keep replacing the robot's probes. Its frozen robot can still ask questions using its old probes. Our frozen location record receives no new observations. The two comparisons isolate different losses.

I reproduced #182's primary late-round result exactly. The updating robot solved **0.025 fewer plates per round** than its frozen partner. I then changed just the order in which the robot chooses between equally ranked tests. Draw a new terminal order every round and it solves **0.049 more** than its frozen partner. Draw one random order and reuse it throughout each history and updating still loses.

Even rescoring the original probes on the original plates, averaged over all tie orders, reverses the sign. [The counterfactual and its checks](PROBES.md) isolate a dependence on how the robot uses what it has learned. We supplied the priority changes for free. Learning how to choose that order remains an open problem.

## Can past observations improve the next search?

[The replay of #179](SEARCH_ORDER.md) holds 18 Python packages fixed and uses the changing frequency of their mentions in PubMed Central to specify a search task. Across 215,729 paper–tool pairs in 2020–2025, ordering the tools by the previous year's counts saved **8.82%** of checks against a frozen 2019 order and **0.87%** against the best fixed order chosen in hindsight. The latter advantage was 9,432 checks before paying for updates. It reversed over 2023–2025.

These are costs in a linear search model. They do not measure how scientists actually search. The [full results](data/search_order.txt) also include all 720 year orders and a check of the coupled R in #179. A paper that mentions several packages makes it important to define how any resulting tool is credited to its parents.

## What this tells us about FlySim and the robot

- **FlySim.** The [source checks](FLYSIM.md) isolate a separate place memory and the rule that lets it guide action. A memory can lose the contest for movement while it is still stored. In one dim-light fixture the code uses the full scene to mark sugar missing even though the visible cues match. This motivates an observation control before attributing correction to the neural circuit. No whole-brain simulation was run.
- **The robot.** The model charges for corrections and repair attempts. The operating budget and the repair recipe come from outside. This calculation concerns average return. A self-rebuilding machine can die on the first round it cannot pay, before a long-run benefit materialises. No claim about its survival, improved learning ability or a universal threshold follows.

A concrete next test is to separate the cost of visiting an old site from the cost of committing to it. Run both schedules with the same amount of work available **each round**, expose the agent only to permitted observations, charge for the checker and its repair machinery, and count failures from the start. If investigation cannot be separated from commitment, the optional-action comparison above will not describe that machine.

## Reproduce

From this directory with Python 3.12 or 3.13, the default checks need only the standard library. The location model uses exact fractions. The robot replay uses integer solve counts and exact averages over tie orders for its rescore. The timing example, paired interval endpoints and drawing use floating point.

```sh
python3 -B -m unittest -v
python3 -B report.py data
python3 -B schedule.py > data/schedule.csv
python3 -B probe_control.py > data/probes.csv
python3 -B probe_replay.py > data/priority.csv
python3 -B figure.py > results.svg
python3 -B flysim_check.py > data/timing.txt
```

For the [search-order analysis](SEARCH_ORDER.md), the workflow uses four hash-verified input files from the pinned revision of #179. Its reproduction commands are in the linked note.

An optional FlySim source check also needs NumPy (tested with 2.3.5) and the [pinned FlySim files](https://github.com/pskeough/flysim/tree/47b7efd5ff0ac8bd4e33ce858467e7e327112cd9/flysim). Supply the directory containing `flysim/memory.py`, `flysim/cognition.py` and `flysim/world.py`. The script verifies their hashes before executing selected definitions. It does not start the simulator. The offline workflow reproduces the mathematical tables, timing example and figure. The [source transcript](data/source-check.txt) is checked locally with the separate command below.

```sh
python3 -B flysim_check.py /path/to/flysim | diff -u data/source-check.txt -
```
