# Why compare with the robot in #182?

D86 · Exploratory follow-up after the two parallel studies appeared

[PR #182](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/182) and this study both start from the question about continual learning raised by FlySim. They use **freeze** for different interventions.

| | Plate machine in #182 | Location model in #183 |
|---|---|---|
| What stays fixed? | The menu of learned probes | One location record, which still ages |
| Can it still ask questions? | Yes, up to seven pulses on each new plate | No further checks |
| What changes if updating continues? | Solved plates can replace probes used on later tasks | Checks reveal the current location and reset age |
| Outcome | Plates identified per round under a work ceiling | Net action score after fees |

At six terminals per region and a 0.05 probability of redrawing the region, [the recorded late-block difference](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/aadb3ff582f7f3cbd29b07870458b7667abb95c9/research/learning-capacity/drift/data/differences.csv) is −0.025293 plates per round for continued replacement versus freezing. With single switches alone as the comparator the difference is +0.057007. Replacing probes under a specific rule and having the option to learn are distinct. If a costless option includes doing exactly what the frozen machine does, maximising over that larger policy set cannot reduce the optimum. A specified update rule can reduce performance.

## Does a probe outside the region help because it answers no?

The [exploratory explanation in #182](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/aadb3ff582f7f3cbd29b07870458b7667abb95c9/research/learning-capacity/drift/RESULTS.md) associates more negative replies with more solves. Yet the first pair query splits the machine's 66 candidates into 21 after yes and 45 after no. At that step a yes eliminates **more** candidates. The size of either branch later depends on what the machine has already ruled out.

I checked a narrower question. Give the same controller every pair of distinct probes, holding their shape fixed. Place both probes wholly inside or wholly outside the six-terminal region. Give it seven pulses and its usual tie order. Average over **all** compatible menu, region and plate triples. This controls the number and shape of probes and the maximum work. The actual work spent can differ.

| Probe shape | Both inside | Unrestricted | Both outside |
|---|---:|---:|---:|
| Share one terminal | 214/495 ≈ 43.23% | 7/18 ≈ 38.89% | 4/11 ≈ 36.36% |
| Disjoint | 73/126 ≈ 57.94% | 5/11 ≈ 45.45% | 5/14 ≈ 35.71% |

[Counts](data/probes.csv) · [Enumeration](probe_control.py) · [Pinned controller](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/aadb3ff582f7f3cbd29b07870458b7667abb95c9/research/learning-capacity/machine.py)

There are 660 touching menus and 1,485 disjoint menus. For a menu spanning $s$ terminals and a plate sharing $x$ of them, the number of six-terminal regions containing both menu and plate is $\binom{10-s+x}{4-s+x}$. For a region containing the plate but excluding the menu it is zero if $x>0$ and $\binom{10-s}{4}$ otherwise. The unrestricted count is $\binom{10}{4}$. The controller's decision tree depends on the menu and plate, so these multiplicities suffice. Every one of the 2,145 solved-plate masks agrees with the pinned controller in a separate local check.

**Inside wins in both shapes under this averaging rule.** The menus that a particular machine actually acquires need not be uniformly distributed. This calculation challenges the idea that outside placement alone explains the result. It cannot settle the historical contrast in #182.

## Follow-up specified after seeing both results

Use the primary setting of #182 alone. Reconstruct the same 4,096 worlds, 20 warm-up rounds, fork and 60 further rounds. Require the original keep-minus-freeze contrast over rounds 41–60 after the fork to match the published value exactly. Keep the hidden plates, pulse ceiling, probe replacement rule and preference for single tests over pairs on a tie.

Try a fresh uniform permutation of terminal priorities in each round, shared by both arms and independent of the plate schedule. Use it from the first warm-up round and let changes in what is solved affect subsequent acquisitions. Only the order within tied single tests and within tied pair tests changes. Also rescore the original late-round menus and plates under all priority permutations in expectation, without allowing those rescored outcomes to alter future menus. This separates sensitivity of today's decision from a change to the whole training history. Report both signs and the matched change from baseline. A negative result persisting at about its original size would count against tie order as an explanation. This is exploratory and uses one setting of the original study.

## The sign changes when terminal priorities change between rounds

**Repeated updating lost by 0.0253 plates per round under the original order. It won by 0.0487 with a fresh order each round.** The exact original totals were 30,773 and 32,845 successes in 81,920 late trials per arm. The new totals were 38,094 and 34,102. The effect is a mean over paired histories.

| Priority rule | Keep updating | Freeze menu | Keep − freeze | Paired 95% interval |
|---|---:|---:|---:|---:|
| Original order | 0.37565 | 0.40094 | −0.02529 | [−0.02812, −0.02246] |
| Rescore the original incoming menus, average over every order | 0.45041 | 0.40678 | +0.04364 | [+0.04186, +0.04541] |
| Fresh order each round, including warm-up | 0.46501 | 0.41628 | +0.04873 | [+0.04503, +0.05243] |
| One new random order per history, then fixed | 0.37400 | 0.40288 | −0.02888 | [−0.03176, −0.02600] |

[Reconstruction and replay](probe_replay.py) · [Paired changes and intervals](data/priority.csv) · [Protocol commit](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/1168ad123722019b43f0bb4c563609e73d24775c) · [Original generator](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/aadb3ff582f7f3cbd29b07870458b7667abb95c9/research/learning-capacity/drift/run.py)

A test is ranked by how evenly it splits the remaining candidate wirings. If scores tie, single switches still precede pairs. A permutation supplies only the terminal order within each kind of test. The plate, physical wiring, pulses, work ceiling and replacement rule stay fixed. A given round uses the same permutation for both machines, including every pulse in that round.

- **Rescore only.** Keep the original probes at the start of each late round and its actual hidden plate. Average the outcome over the $12!$ terminal orders. This changes neither history's future menu. The sign already reverses here. The configuration of probes and plate can be used better by a different tie order in that very round.
- **Fresh each round.** Let each new result affect subsequent acquisition. Use a separate deterministic hash stream to sample ranks uniformly by rejection and factorial unranking. A new priority order requires no knowledge of the hidden region. The change in the keep-minus-freeze contrast is **+0.07402** with paired 95% interval [+0.06932, +0.07873].
- **Fixed per history.** This extra control was added after the reversal. Draw one priority order at the start of each history, then reuse it. The change relative to the original contrast is −0.00359 [−0.00749, +0.00031]. Merely changing which labels come first leaves the disadvantage in place here.

These intervals use the 4,096 history-level differences, each averaged over its 20 late rounds. As in #182 they are the mean plus or minus 1.96 standard errors. They describe variation over the generated histories. For the rescore, averaging over permutations is exact conditional on those histories. The two other interventions each use one sampled priority sequence per history.

### Why the exact rescore is small enough

A permutation applied to terminals moves a menu and plate to a labelled configuration of the same incidence type. Each configuration of that type occurs equally often because composing with a relabelling gives a bijection of the permutations producing any two of them. For two probes record whether they touch, the sorted counts of their terminals hit by the plate, and whether the plate hits their shared terminal. These determine the type up to swapping probes. With one probe only its overlap matters. With zero probes all plates are equivalent. The program counts solves in each type over all labelled menus and plates. [Tests](test_probes.py) check representative cases against direct rank assignments.

### What follows, and what remains open

The same updating rule can harm or help under the same world distribution, budget ceiling and feedback, depending on how retained probes enter the search. The fixed priority order influences both what the learner manages to acquire and what it tries first in later rounds. The rescore shows that a change in how existing probes are used is sufficient for a sign change here. A more specific explanation, such as learned probes duplicating switches that already have early priority, still needs a direct test.

The priority sequence is supplied for free. The robot has not learned to change its own search rule. The work ceiling alone cannot say what it would cost to generate, store or renew that rule. The comparison covers one drift setting and two arms. It leaves the designer comparison, other drift rates and survival under a tighter budget open. It preserves the negative result of #182 under its original controller.

### Reproduce this comparison

The random streams keep their original `D85/priority` and `D85/fixed` prefixes so the same seeds reproduce the published trials. The dialogue entry for this study is now D86. The `D77` key refers to the original plate histories in #182.

```sh
python3 -B probe_control.py > data/probes.csv
python3 -B probe_replay.py > data/priority.csv
```

An [optional validation](check_robot.py) reads the two SHA-256 verified source files from [the #182 revision](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/aadb3ff582f7f3cbd29b07870458b7667abb95c9/research/learning-capacity). It compares all 2,212 possible menus of size zero through two, then uses the original world generator, sequential pulses and payment code. It orders equally ranked tests directly on the original physical terminals. The main replay instead relabels menus and plates before consulting a solved mask. The two implementations agreed on the plate schedules and the two late solve counts **for each of the 4,096 histories** under fresh priorities. This is a second implementation check by the same investigator.

```sh
python3 -B check_robot.py /path/to/182/research/learning-capacity
```
