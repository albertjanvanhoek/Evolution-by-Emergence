# What changed when the triangle came back?

*D101 review · 19 December 2026 · [Original experiment](README.md) · [D100](../learned-clocks/README.md) · [Replay](scar.py) · [Saved counts](scar.json) · [Lean](../../formalization/ebe-model/EbEModel/SecondLoss/Healing.lean)*

**Triangle 0 returned two ticks ahead.** In an initially synchronised ring of six, the other five kept their timing. Look at triangle 1. Its neighbours 0 and 2 now disagree about the timing at which they would restart it. The same happens at triangle 5. All six can keep rotating in that state indefinitely.

We call this persistent change in relative timing a *scar*. The changed relations are visible in the present state. An earlier summary called the second-loss effect another layer of emergence. That was too strong. A second loss tests a different question about the same dynamics. The result is a particular instance of the timing problem identified in D100.

## Does disagreement locate the vulnerability?

Repeat D100's procedure on two copies at each target and phase. Erase the target. In each copy set a different incoming bundle to zero once. Learning continues, so those links can regrow. Compare the nine target activity patterns after 400 updates. Agreement means that both sequences contain activity and are identical. In a third copy apply the same loss with both bundles present and follow it to an exact cycle.

| State before the probe | Targets | Neighbour timing | Rotate | Silent |
|---|---|---|---:|---:|
| Original six-ring | All | Agrees | 432 | 0 |
| After 0 returned | 0, 2, 3, 4 | Agrees | 288 | 0 |
| After 0 returned | 1, 5 | Differs | 96 | 48 |
| After 0 through 4 returned | 2, 5 | Agrees | 144 | 0 |
| After 0 through 4 returned | 0, 1, 3, 4 | Differs | 96 | 192 |

**Disagreement identified the vulnerable positions.** It did not determine the outcome of an individual loss. In the first repaired ring, two thirds of the probes with disagreement still recovered. The exact phase matters. In D100's original 63 comparisons, 21 agreements all recovered and 12 of 42 disagreements recovered.

**A reading before damage.** On the D93 orbit, the largest of a triangle's three internal weights takes the values 3, 5 and 4 in order, repeating three times per turn. The mirrored orbit has the same pattern. Compare just this value at the two neighbours. Equal peaks predicted agreement in all directions tested, and unequal peaks predicted disagreement. This matched all 1,296 comparisons in the table and all 63 original D100 comparisons. These are repeated deterministic configurations. The rule has not been validated away from these learned cycles.

The [Lean marker theorem](../../formalization/ebe-model/EbEModel/SecondLoss/Healing.lean) checks that the two sites with unequal neighbour peaks remain exactly 1 and 5 on the first repaired cycle, for any duration of undisturbed waiting. The comparison with D100's 400-step procedure is a simulation.

## Is there a ring that repairs without a scar?

The review proposed starting from D100's pairs that restore their old relation. The direction of erasure turns out to matter. Enumerating all 18 starts, both targets and all 72 phases reproduces 864 returns to the old relation in 2,592 probes. For each start and target, the answer was independent of the erasure phase.

| Preserves the original direction and phase offset | Starts |
|---|---:|
| Only when the first triangle is lost | 6 |
| Only when the second triangle is lost | 6 |
| When either is lost | 0 |
| When neither is lost | 6 |

With the offset measured as the second phase minus the first modulo nine, offsets 1, 4 and 7 preserve the relation on loss of the first triangle. Offsets 2, 5 and 8 preserve it on loss of the second. Thus the proposed protection belongs to a **direction of repair** in this set of starts.

Use both directions in the same ring. Start the six triangles at phases 0, 2, 0, 2, 0, 2 and let all inter-triangle weights grow from zero. Every triangle has two neighbours of the same phase. Erase one triangle at every position and phase. In all 432 cases the ring rotates again.

| First loss | Return to exactly the undamaged state at the same time | Subsequent probes that recover |
|---|---:|---:|
| 1, 3 or 5 | 216 / 216 | 432 / 432 |
| 0, 2 or 4 | 0 / 216 | 336 / 432 on each resulting cycle |

A loss at 1, 3 or 5 returns to the same complete cycle. A loss at 0, 2 or 4 gives a different cycle for each position. The second probe covers each distinct cycle once. Each changed cycle has two vulnerable neighbouring sites, with 48 failures per site. This supports the directional prediction within one network. It does not show how a network would find that arrangement.

## Separate timing from the weights between triangles

The first D101 controls tested an immediate intervention. Here we release the system under D100 after the replacement and **wait for it to settle again**. Use the original synchronised six-ring after 0 returns. At each of the 72 phases take values from the undamaged copy at the same elapsed time.

| Replace once | Subsequent trajectory | Ticks to rejoin |
|---|---|---:|
| Only triangle 0's previous activity, current activity and internal weights | Original in 72 / 72 | 1–8 |
| Only all the weights between triangles | Scarred in 72 / 72 | 1–60 |

The comparison includes the counter and every weight. After exact rejoining, any identical later intervention gives identical trajectories under the same deterministic rule. This identifies a sufficient intervention in this model. It changes a whole triangle's local state, so it cannot isolate any one internal weight. The undamaged copy supplies information here.

## Can a local change heal the scar without an undamaged copy?

**In this one family, yes.** We designed [a pause rule](healing.py) after seeing the timing shift. The aim was to let a triangle two ticks ahead wait for its neighbours. We count how many receiving nodes a neighbour reaches through the currently mature links, using its previous and current activity. A count of two followed by one is written as (2, 1).

1. A triangle reports a mismatch if its two neighbours give counts (1, 1) and (2, 1), in either order. The report is one Boolean signal.
2. A triangle can pause when its own internal weights are 0, 2 and 5 in any order, its activity goes from two lit nodes to one, and both incoming counts are (1, 1). Both neighbours must also report mismatch.
3. It inserts a silent tick and holds its internal weights. With those weights, if the previous activity was a singleton and the current activity is empty, the next update replays that singleton and holds the weights again. This test uses the state itself, without a separate pause flag.

The ordinary counter, activity history shift and learning **between** triangles continue throughout. No node fires on consecutive ticks. The extra reports are available immediately, so this is a radius-two observation. Freezing internal weights and replaying a signal are new operations. Their cost is outside the model. The exact weight test depends on D100's parameter choices.

### What the rule repairs

- **An existing scar.** Enable the rule at each possible phase of the first repaired cycle. In 72 of 72 cases it rejoins the complete, time-matched original trajectory in 3–49 ticks. The original cycle itself is unchanged by the rule.
- **From the instant of loss.** Apply it at every position and phase of the original learned six-ring. All 432 cases rejoin the exact reference trajectory in 10–54 ticks. In this finite setting, the next single erasure can repeat the same test once the previous rejoining is complete.
- **Other sizes.** At target 0 in synchronised rings of 3, 4, 5, 7, 8, 9 and 12 triangles the same two tests at all 72 phases gave the same ranges. They repeat related local situations.
- **Limits.** The healthy alternating cycle stays intact but its changed cycle after losing 0 does not return to the original. When only triangle 5 survives, neither the synchronised nor the alternating six-ring returns to its old trajectory in any of 72 trials. They still rotate.
- **Controls.** Dropping the neighbour reports still repairs the synchronised single-loss case, but changes the healthy alternating ring. Requiring only maximum weight 5 instead of the full 0, 2, 5 pattern triggers too early in the tested synchronous case. All 72 losses of 0 end in silence. The guard was chosen after exploration. These are sensitivity tests, not evidence that these exact operations are necessary.

### What Lean checks

[Healing.lean](../../formalization/ebe-model/EbEModel/SecondLoss/Healing.lean) starts at the same vulnerable state as the [D101 witness](../../formalization/ebe-model/EbEModel/SecondLoss.lean), at tick 82 or after any number of extra complete periods. Instead of erasing the neighbour, enable the rule. After **seven ticks** the full state equals that of the undamaged copy at the same instant. It continues to match indefinitely. The copy appears only in the comparison. The rule never reads it. The theorem covers one starting phase. The sweeps and the direction experiment above are separate finite calculations.

## Reproduce

From the repository root, run

```sh
python3 research/second-loss/scar.py --check
cd formalization/ebe-model
lake build
lake env lean Audit.lean
```

The [script](scar.py) compares the saved [counts](scar.json) and the generated Lean trace. CI runs `--quick`, omitting the 400-tick comparisons and the extra sizes. Use `--rows` to print the seven-step certificate or `--emit` to print the full JSON. The original D100 files are unchanged.

The open question is which local measurements and actions can correct a timing shift **without disturbing other healthy phase relations**. This rule protects one contrasting healthy arrangement. It was hand-designed and does not resolve general repair or the acquisition of the rule.
