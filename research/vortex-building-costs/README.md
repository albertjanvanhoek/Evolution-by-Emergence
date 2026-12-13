# Reinvestment under a deadline in a five-site network

**In this designed example the selected deadline requires eight earning stages when link 04 is fixed, one when it can gain a unit of conductance, and zero when it can gain 1.25 units.** The same grant, prices and upkeep apply in all three cases. This sensitivity to the available upgrades changes the interpretation of [the original claim](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/51f494ea946500453ac9a54e5c0f05dd6a92c3f0/research/vortex-building-costs).

**This network never has to build its own successor.** Its base links persist for free, fees leave the hardware intact, and a planner with advance knowledge chooses investments. A shortfall ends feasibility in the calculation. It does not erase the machine. The study answers a financing question. The [robot in the original essay](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/Individual_essays/The%20artihmetic%20of%20staying%20alive.tex) has to replace every working part from this cycle's harvest or disappear. The [separate research brief](../self-rebuilding-network/BRIEF.md) makes that distinction testable. A [two-site calculation](../self-rebuilding-network/README.md) shows how a larger total surplus can coincide with less capacity to do work at the site where it is needed.

The [initial census](CENSUS.md) found **0 of 125** starting trees meeting its stricter primary criterion. Everything about the payment cut below is a selected follow-up. The [review response](REVIEW.md) gives the counterexamples, checks the reviewer's cost table and derives a narrower conclusion about serving other loads.

## What changes when the paid link can be strengthened?

The network is paid to carry a fixed load from 0 to 4. It has an opening grant. It can keep operating savings to pay for upgrades. Payment falls from 1 to 0.45 at service time 4.20. An earning stage is a new highest net rate actually used to finance the transition.

| Extra conductance allowed on 04 | Minimum earning stages | A route that works |
|---|---:|---|
| 0 | 8 | Strengthen three indirect paths in steps. Eight earning stages fit before 4.1947. Seven require more than 4.2023. |
| 0.5 | 1 | Strengthen 04, earn for less than 2.679 and finish the indirect paths. |
| 1 | 1 | Strengthen 04, earn for 0.33501 or less, then add a single spoke on 34. This leaves 12 unchanged. |
| 1.25 | 0 | The grant covers direct reinforcement. All three other pairs can remain unchanged. |

[Why one stage is enough and necessary in the middle rows](REVIEW.md) · [Why the fixed-link case takes eight](FRACTIONAL.md)

![Fixed 04 only. The three green spokes are strengthened together. The dashed link is a counterfactual construction test. Seven stages miss the selected deadline.](timing.svg)

## Two different questions about the other links

**Can it build a particular configuration more cheaply?** The [chosen construction rule](NETWORK.md) prices delivery of construction work by effective resistance. More conductance can only reduce or preserve that part of the bill. For fixed 04 the [construction test](TRANSFER.md) uses existing upgrades as scaffolding and then removes them for free. Under its selected fees and budget, a previously unaffordable end graph becomes affordable. [Repeated gains](REPEATED.md) distinguish finer strengths of the same link as the deadline tightens. This measures a cost reduction within an existing set of operations. It cannot establish acquisition of a new method or function.

**Can the retained network serve other loads more cheaply?** A [separate post-review calculation](REVIEW.md#5-a-different-test-that-needs-no-construction-law) keeps all links in place. If 04 can gain at most one unit, any network meeting the price can serve at least two of the three leaf pairs separately for less than 1.95 each after upkeep, compared with 2 initially. Limited direct capacity forces some use of indirect paths. This conclusion needs no rule for construction, financing or timing. It also holds for a static design. Sufficient direct capacity removes the guarantee.

For [EbE](../../CORE.md), this separates two possible explanations. The pressure to reinvest frequently comes from the time available to compound savings. The benefit to other loads comes from which paths have to be shared. Either question can be studied without assuming learning or open-ended innovation.

## How we got here

1. [A tensor price for one destination](TARGET.md) gives an exact cost in a model of copying shared labels. It also exposes a boundary. A change in the value of an item for a future use creates no cash. [Reading notes and earlier work](SOURCES.md) separate this starting point from the transport model.
2. [The plan committed before enumeration](PLAN.md) and [the census](CENSUS.md) cover all 125 labelled five-node starting trees and 229 schedules per tree. The stricter primary criterion for two successive decisions passed on **0 of 125**. A longer service interval singled out one star shape.
3. [The whole-link follow-up](WHOLE.md) changes the goal to indefinite solvency. Half a link defeats the original necessity claim if partial links are allowed. The later analysis permits arbitrary fractions and uses an earlier deadline.
4. [The timing theorem](THEOREM.md), [the graph proof](FRACTIONAL.md) and [the transfer proof](TRANSFER.md) address the new question. [The work log](WORK_LOG.md) records the order, unsuccessful attempts and parameter choices. The first test retains its original verdict. The follow-ups are designed examples.

## Reproduce the checks

From the repository root with Python 3.10 or later and the standard library, run

```sh
cd research/vortex-building-costs
python3 census.py
python3 persistence.py
python3 fractional.py
python3 crosscheck.py
python3 target.py
python3 transfer.py
python3 review.py
```

The [review checks](review.py) cover the direct-link examples, upkeep thresholds and the operating comparison. The [workflow](../../.github/workflows/vortex-building-costs-check.yml) runs the same checks. The census, persistence, fractional and transfer scripts compare the generated tables byte for byte with their committed copies. Use `--write` with those four only when deliberately regenerating them. The [second timing calculation](crosscheck.py) uses a different grid, logarithm evaluation and minimum calculation. Both timing calculations rely on the same reduction from all physical strategies to a bound on earnings. The small [destination check](target.py) uses floating point. The network decision bounds use rational arithmetic.

## Where I'm unsure or disagree

- The original example froze the most direct improvement. Allowing it changes the answers. In another system the cap would need an independent physical justification.
- The positive follow-up used upkeep 0.0025 per service unit. The primary census used 0.1 per interval, forty times as large for its one-unit interval. At 0.1 the new lower payment cannot sustain any permitted fixed-04 design. [The distinct thresholds](REVIEW.md#3-which-upkeep-threshold) separate solvency, affordability and relative cost.
- The deadline, trial size and trial budget were selected. The construction law makes discounts possible by design. A fixed rule with free planning and arbitrarily precise changes suffices. Once solvent, the network can stop changing.
- The same investigator designed and ran the study. The plan records chronology. The forwarded review disclaimed independence. The [literature check](SOURCES.md) identifies a stronger prior result for the timing asymptotics. No claim of priority, independent verification or general necessity follows.
