# Two clocks: can a rotating triangle be restarted by a partner? (D99)

*19 December 2026 · builds on [#191 (D93)](../three-node-vortex/README.md) · simulations and core Lean · not yet reviewed*

## The question

#187 found that if you permanently suppress a whole role, the process dies. In D93 the three-node rotation renews every one of its links, but one real hit ends it. Erase a link, weaken one, or silence a node, and the rotation stops for good.

So: can anything bring a lost rotation back? This note tries three answers. One works.

## The model

Everything starts from #188's rule with D93's settings: gain 5, fade 1, threshold 1. Two pulses put three nodes on the nine-step rotation AC, B, A, BC, A, C, AB, C, B.

Two changes are tested, and nothing else changes:

- **The rest rule.** A node that is active now cannot be active at the next step. Real neurons have this (a refractory period). The D93 rotation already obeys it, so it changes nothing there.
- **Two triangles.** Each node of one triangle sends a fixed strength to one node of the other. These links do not change with use. Inside each triangle, links follow #188 as before.

## What was found

All counts come from [two_clocks.py](two_clocks.py) and are stored in [results.json](results.json).

### 1. One triangle does not repair itself

At every phase of the rotation, I erased or weakened one link, silenced an active node, or switched on a quiet one.

| Damage | Outcome |
|---|---|
| erase a link (15 cases) | silent, all 15 |
| weaken a link by 1 to 5 (45 cases) | silent, all 45 |
| silence an active node (12 cases) | silent, all 12 |
| switch on a quiet node (15 cases) | all nodes on for ever, all 15 |
| strengthen a link by 1 to 5 (135 cases) | all on in 114, back to the rotation in 21 |

Of all 5,832 states with weights 0 to 8, 60 lead to the rotation and 60 to its mirror image. The rotation renews its links, but it cannot restore itself.

### 2. The rest rule makes rotations more common and more robust

I tried 288 settings of gain (1 to 12), fade (1 to 4) and threshold (1 to 6), each from 600 random starts.

| | without rest rule | with rest rule |
|---|---|---|
| settings with a renewing rotation | 17 | 23 |
| best share of random starts that reach one | 4.8% | 23.2% |
| best share of single hits it survives | 50.8% | 60.2% |
| periods seen | 9 | 9, 15, 16, 21, 28, 30, 51 |
| at gain 5, fade 1, threshold 1: starts / hits survived | 4.8% / 13.2% | 12.8% / 36.4% |

### 3. Two triangles that inhibit each other never both keep going

Two triangles, where all 15 links may form and each active node of one triangle holds back every node of the other.

- With every link following #188, the triangles merge and lock on, or fall silent. Over 12 settings of inhibition and rest, none of the 216 starts keeps both rotating.
- With links between triangles that grow when one fires just before the other, 354 of 576 runs end with one triangle rotating and the other silent. In none do both rotate.
- Slower forgetting, to let a quiet triangle keep its links while it waits its turn, makes things worse. With fade only every 2, 4, 8 or 16 steps, every run either runs away (306 of 432) or falls silent (126 of 432).

The likely reason is that one fade rule does two jobs. It must clear each link so the rotation renews, and it would have to spare the links of a triangle that is waiting. It cannot do both. In the literature, two neurons that inhibit each other take turns only when each also tires, through a separate, slower variable (Matsuoka 1985, see below). This model has no such variable.

### 4. The triangle as the internal clock of #196's renewal network

This needs #196's code; [pulse_bridge.py](pulse_bridge.py) says how to run it, and [pulse_results.json](pulse_results.json) holds the output. The renewal source of #196 fires whenever nodes A and B of the triangle are both active.

- **Forward, the clock keeps the record.** Erase one or two of the three renewal slots at any phase: repaired in 54 of 54 cases. Erase all three: lost in 18 of 27. In the other 9, a renewal episode was probably already under way; I did not check this case by case.
- **Backward, the record cannot keep the clock.** Any real damage to a triangle link kills the triangle (15 of 15 for erasing, 15 of 15 for weakening by 1), and so the record too. Silencing the triangle kills both (27 of 27).
- **Repair by restoring strength fails.** If each rewritten slot raises its triangle link to at least 1, 2, 3 or 5, the rotation stops even without damage. Without the rest rule it locks on, and with it it dies.

A rhythm cannot be repaired by putting strength back. What is missing is the right activity at the right time.

### 5. Two clocks can restart each other

Two D93 triangles, joined by fixed one-way links of strength 1, 2 or 3 between single nodes. I tried every wiring (6 × 6), every starting offset (9), both directions of the second triangle, and the rest rule on and off: 3,888 couplings.

- **Both keep rotating in 144 couplings, all with the rest rule.** Without it, none does.
- **Then I damaged one triangle at every phase of the joint cycle.**

| Damage to one triangle | Both rotate again | Locked on |
|---|---|---|
| weaken one link by 1 | 540 of 4,320 (12.5%) | 3,780 |
| erase one link | 540 of 4,320 (12.5%) | 3,780 |
| silence it | 648 of 2,592 (25.0%) | 1,944 |
| silence it and erase all its links | 972 of 2,592 (37.5%) | 1,620 |

No outcome leaves just one triangle rotating, and none leaves both silent. In 54 couplings, total death of either triangle is undone at every phase. No coupling recovers from every hit. The best recover from 62.5%, the median from 3.1%.

**Total death is easier to undo than partial damage.** A blank triangle has nothing that conflicts with its partner's rhythm. A damaged one keeps part of its old pattern, and the pair usually locks on.

### 6. What Lean checks

[TwoClocks.lean](../../formalization/ebe-model/EbEModel/TwoClocks.lean) takes one of the best couplings: strength 3, rest rule on. Triangle one's nodes A, B, C feed triangle two's C, B, A, and triangle two's A, B, C feed triangle one's A, C, B. Each triangle steps by `EbEModel.step` through D93's `next`, with the other triangle as outside input. The checks are by evaluation (`decide`) over all nine phases. The script checks the same nine claims in Python.

- Two joint cycles of period nine. Triangle one runs D93's orbit and triangle two its mirror image, 7 phases ahead in one cycle and 2 in the other. Both triangles renew in both cycles (`cycle_seven`, `cycle_two`, `all_renew`).
- Erase one triangle completely at any phase of either cycle. Six steps later the pair is back on a joint cycle, and it stays there (`one_dies_at_seven`, `two_dies_at_seven`, `two_dies_at_two`, `one_dies_at_two`, `revived_for_ever`). Five steps are not enough at every phase (`five_steps_not_enough`).
- The survivor runs on unchanged. The restored triangle comes back at the offset the wiring sets: 7 when triangle one was lost, 2 when triangle two was lost. So the rhythm and its direction come back, but not always the old timing between the two.
- With both dead, nothing starts again (`dead_stays_dead`).

## What this says, and what it does not

- **Redundancy turns "cannot be restarted" into "can be restarted by a partner".** A single closed loop cannot restart a part that has stopped, because the partner it needs is the part that stopped. Two loops can, because each runs while the other is down. This holds only while one of them is alive: losing both at once is final.
- **What is passed on is the rhythm, not the history.** The partner writes its own timing into the blank triangle. It does not restore the old relation between the two.
- **One parameter setting, one family of couplings, a deterministic model.** I chose the damage tests. The Lean result covers one coupling, chosen by a search; it shows that the conditions can hold, not that they are common (12.5% to 37.5% of tests recover, and no coupling recovers from everything).
- **The links between the triangles are given, not learned.** When they are allowed to change with use (section 3), the triangles do not survive together. Where such links could come from is open.
- **The rest rule is an added rule.** Without it, no pair of clocks works in this search.

## Relation to existing work

- **In this repository.** I searched the Lean files and notes on `main` for revival, restarting and mutual renewal, and found no result of this kind. It links to the open pull requests [#187](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/187) (suppressing a whole role ends the process), [#189](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/189) (what has to come back), [#185](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/185) (mutual renewal, which I have not read closely), [#193](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/193) (two independent triangles, uncoupled) and [#196](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/196) (section 4).
- **Mutual inhibition needs fatigue.** Matsuoka (1985, *Biological Cybernetics* 52:367–376) shows that sustained oscillations from mutually inhibiting neurons depend on adaptation. I read the publisher's abstract, not the full paper. This fits section 3.
- **Inactive parts in a network of oscillators.** Work on the "aging transition" (Daido and Nakanishi, *Physical Review Letters* 93, 104101, 2004) asks when a network of oscillators keeps oscillating as some of them become inactive. I know it only from later papers that cite it, so this is unverified. It is the nearest literature I found, and it should be read before anything here is called new.
- A literature audit is still needed (working agreement 7).

## Reproduce

```
python3 two_clocks.py --rows     # the nine Lean claims, under a second
python3 two_clocks.py --check    # every count above, about a minute
```

Standard library only. The CI workflow for the network model runs `--rows`.
