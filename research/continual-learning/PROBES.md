# Why compare with the robot in #182?

D85 · Exploratory follow-up after the two parallel studies appeared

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
