# Can a ring recover and still lose the ability to recover?

*D101 · 19 December 2026 · [D100 model](../learned-clocks/README.md) · [Lean proof](../../formalization/ebe-model/EbEModel/SecondLoss.lean) · [Exact counts](results.json)*

**Yes, in a learned ring of six triangles.** Erase one triangle. All six resume their original nine-step rotations. Wait until the entire ring is on a repeating cycle. Erase a neighbour. At some phases the whole ring now goes silent. At exactly the same time in a copy spared the first loss, that neighbour recovers.

This asks a different question from whether all the parts are running. **Has the ring recovered its ability to cope with the next loss?**

## One history, three outcomes

Number the six triangles 0 through 5 in ring order. Each starts at phase zero of the [D93 rotation](../three-node-vortex/README.md). Between triangles all weights start at zero. Use the unchanged [D100 update](../learned-clocks/model.py) with the rest rule, a maturity threshold of 3, a cap of 5 and a shared forgetting counter of period 8. At step 73 the complete state is on a 72-step cycle.

An erasure clears a triangle's previous activity, current activity and three internal weights. Its sites and the learned connections between triangles remain available. No further input starts it.

| At step 73 | At step 82 | From then on |
|---|---|---|
| Leave the ring alone | Erase 1 | All six rotate on a repeating cycle after 7 ticks |
| Erase 0 | Erase 1 | The first completely silent tick comes 123 ticks later. Silence is permanent |
| Erase 0 | Erase 1 and withhold the drive from 0 to 1 for the first update only | All six rotate on a repeating cycle after 28 ticks |

**Why step 82?** In the second and third histories the full ring has entered its new cycle by step 81. At 82, triangle 0 is two phases ahead of the others. All six are rotating, and the same directed connections are mature as in the control. The shared counter and triangle 1's own state match the control. The second loss can be delayed by *any multiple of 72 ticks* without changing the outcome. Waiting longer does not wash out the first event.

**What did withholding one signal change?** On the first tick of the restart, triangle 1 normally lights two nodes. With the drive from 0 withheld it lights one. All other activity and **all weights after that tick are identical** between these two histories. Learning always reads the original state. The intervention ends at that tick. The two futures then follow the same update law.

## Testing the whole cycle

For each size below start all triangles in phase. Test two first losses, either site 0 or the block from 0 through the penultimate site. Test each at all 72 phases. Within each size and loss, every first phase leads to the same set of 72 complete states, up to a shift. Test the next loss from **each distinct state at every position**, counting each combination once. The control receives just that last loss.

| Ring size | Probes per column | Silent in control | Silent after 0 recovered | Silent after rebuilding from one survivor |
|---:|---:|---:|---:|---:|
| 3 | 216 | 0 | 48 | 48 |
| 4 | 288 | 0 | 48 | 96 |
| 6 | 432 | 0 | 48 | 192 |
| 8 | 576 | 0 | 48 | 288 |
| 12 | 864 | 0 | 48 | 480 |

All other probes return to rotation. Each cycle check requires every internal frame to advance through its correct nine-step orbit, including the weights. The test stops with an error on unclassified outcomes, overflow or timeout. These are counts of deterministic states, with no sampling interpretation.

After the single erasure, **only the two immediate neighbours fail**, each at 24 of 72 phases. The six-triangle ring therefore withstands 432 of 432 single erasures before damage, 384 after repairing one triangle and 240 after rebuilding from one survivor. These tests cover two first-loss patterns and one initial phase convention. They do not prove a size law.

## Where is the effect?

In the ring of six, erase 0 at step 73 and let the ring settle. Erase 1 at each of the 72 phases. The 24 failures occur at phases 1, 4 and 7 of triangle 1's nine-step orbit, across all eight counter settings. Compare with an undamaged copy at the same elapsed time.

| Intervention at the second loss | Rotating again out of 72 |
|---|---:|
| No intervention | 48 |
| Replace all weights between triangles with the undamaged copy's weights | 48 |
| Replace only triangle 0's previous activity, activity and internal weights with the undamaged copy's values | 72 |
| Withhold the drive from 0 to 1 for the first update | 72 |
| Withhold the same drive one tick later | 48 |
| Withhold the drive from 2 to 1 for the first update | 24 |

The replacements are diagnostic interventions. The intact copy is supplied by the experimenter. The counterfactuals separate the restored triangle's timing from small differences in the weights between triangles. Both kinds of state are needed to run the network.

## Can the receiver make this choice for itself?

We tried a [local rule](local.py) **after** seeing the failure. It is an added rule. Switch it on at the second erasure and leave it enabled. A completely blank triangle looks at which of its nodes each neighbour would reach, using the currently mature links and the previous and current source activity. If one input goes from two lit nodes to one and the other from one to two, accept the current signal from the first neighbour only. Otherwise apply D100.

| First loss in the six-triangle ring | D100 recovers | Local rule recovers |
|---|---:|---:|
| Triangle 0 | 384 / 432 | 432 / 432 |
| Triangles 0 through 4 | 240 / 432 | 144 / 432 |

There is a concrete ambiguity. Use **one** six-triangle start with triangle 4 mirrored using D100's option. Both histories below start from the same learned state at step 73. Both second targets have been reset. The counter reads 2 in both. At both targets, through the current mature links, the left signal goes from C to AB and the right goes from BC to A. These are **receiving node labels** inside a triangle.

| History | Accept both | Left only | Right only | Neither |
|---|---|---|---|---|
| Lose 0, wait 9 ticks, lose 1 | Silent | Silent | Rotate | Rotate |
| Lose all except 3, wait 65 ticks, lose 4 | Rotate | Rotate | Silent | Silent |

Each choice lasts **one tick**, with normal learning, then ordinary D100 resumes. No single deterministic choice based only on these two pairs of input masks and the counter can save both histories. They give it the same observation and their successful choices are disjoint. Site identity, raw weights, longer history or a different action space could distinguish them or change the problem. This does not exclude other local rules.

## What was proved and what was simulated?

- [SecondLoss.lean](../../formalization/ebe-model/EbEModel/SecondLoss.lean) proves the first table for the six-triangle start, including arbitrary delays by complete periods. See `recovery_can_lose_repair`, `one_bit` and `matched`. The control and both recoveries advance through the exact D93 frames indefinitely. The ordinary second loss causes permanent silence.
- [Trace.lean](../../formalization/ebe-model/EbEModel/SecondLoss/Trace.lean) uses D100's `learn` and `feed`, D99's `rest` and D93's `next`. Lean checks the initial state, each intervention, every transition and each cycle closure in [the generated table](../../formalization/ebe-model/EbEModel/SecondLoss/Data.lean). [certificate.py](certificate.py) separately compares all five paths with the Python implementation.
- [check.py](check.py) computes the sweeps, replacements, local rule comparison and two ambiguous histories. Those results are finite calculations. Only the first table has a Lean witness.
- No triangle, clock, edge location, learning rule or resource supply is created by the model. The first restart depends on surviving inter-triangle weights. The intervention presumes the sender is known. There is no physical death, independent controller, energy budget or evidence about actual tissue. No claim of priority.

For comparison, [Morino, Tanaka and Aihara (2013)](https://doi.org/10.1103/PhysRevE.88.032909) study recovery of oscillations by adding intact oscillators to a damaged network (abstract). Here all sites are retained and a second matched loss tests whether the capacity to recover also returned.

## Reproduce

From the repository root with Python 3.10+ and Lean 4.33.0, run

```sh
python3 research/second-loss/certificate.py --check
python3 research/second-loss/check.py --check
cd formalization/ebe-model
lake build
lake env lean Audit.lean
```

CI runs the table comparison and `check.py --quick` for the six-triangle experiments. The full command repeats all five sizes. Use `--emit` on either script to print its generated data without changing any files.
