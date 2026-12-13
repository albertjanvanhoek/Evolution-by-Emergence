# Can a retained result pay for the next discovery?

**D66 · Open research question · 13 December 2026**

A first success can consume a resource, leave a method available for reuse, or do both. The distinction matters for [step 5 of EbE](../../CORE.md). A turn of the vortex needs both more resources after upkeep and a wider range of affordable future work.

Read the [research note and derivations](EbE-retention-and-reinvestment.md) for the assumptions, examples, counterexamples and proposed experiment. The [source map](evidence/Riemann-abc-source-map.html) traces the mathematics behind the proposal. Download the HTML and open it locally, or inspect the [proof paths](evidence/paths.csv) and [shared imports](evidence/shared.csv) on GitHub.

## How much does it cost to stop learning?

The [D67 follow-up](persistence/README.md) compares four ways to provide the same service. In one two-channel example, surviving on 2.5 units per round requires combining old and new information on at least half the rounds in the long run. A single bit and a fixed rule suffice. A free public record removes the advantage of internal memory for this device. The [derivations](persistence/DERIVATIONS.md) separate a continuing need to update from a need to develop new methods. The proof-library proposal in D66 remains a separate question.

## Claims and limits

| Question | Finding in the stated model | Limit |
|---|---|---|
| Can two equally frequent patterns of use need different reserves? | With the same costs and two uses every ten rounds, the two example schedules require reserves of 7 and 11. | The general bound assumes a minimum number of uses per block. A long-run average cannot guarantee it. |
| Can equal ranks across every cut hide a difference in future cost? | In the ten-copy example one state needs at most 20 new wires. The other needs at least 26, even with the two specified errors. | Another target costs both states the same. The wire model leaves search for local maps free. |
| Can the first delivery consume the capacity to make another? | In the one-copy example the initial stock and two new wires per round allow one independent delivery. Two deliveries exceed the available resources. | A theorem can be read repeatedly. A delivered tensor leaves the system. |
| Did the shared proof method cause later discoveries? | The archived proof paths show actual references to a common theorem. | Chronology, costs and alternative proofs remain unknown. The proposed experiment has yet to run. |

## Run the checks

From the repository root with Python 3.10 or later, the following commands use only the standard library and local files. The final two commands rebuild the report and compare it with the committed files.

```sh
cd research/retention-and-reinvestment
python3 check_ebe_tensor.py
python3 -B persistence/check.py
python3 -B persistence/witnesses.py
cd evidence
python3 check_examples.py
python3 -B check_evidence.py
python3 -B make_report.py
git diff --exit-code -- paths.csv Riemann-abc-source-map.html
```

The timing check enumerates 7,615 small periodic cases with positive margins. The tensor checks cover the finite constructions and numerical bounds. The evidence check reconstructs import counts from the saved graph and checks all twelve paths against their named endpoints. See the [reproduction instructions](evidence/README.md) to regenerate the inputs from the pinned source and the three large exports. No check here compiles Lean.

## Where I'm unsure or disagree

The proposal builds on [#167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167), [#169](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/169) and [#170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170). The earlier failure to demonstrate cumulative acquisition of new methods stands. D67 tests dependence between successive estimates with a fixed method. Methods acquired during the proposed study would have to beat a fixed starting library and competent recomputation after all costs. The key test is whether removing a newly acquired method hurts the next stage twice in succession, while reinvestment expands the range of tasks the learner can solve. Independent review of the derivations and the test design remains open.
