# Learned clocks: triangles that wire themselves and restore each other (D100)

*19 December 2026 · builds on [#197 (D99)](../two-clocks/README.md) · simulations and core Lean · not yet reviewed*

## The question

In D99 a living triangle could rebuild a dead partner, but only through fixed links that I chose: 144 of 3,888 wirings worked. When the links between the triangles followed #188's rule, the pair never survived.

The literature on these systems keeps three things apart ([recent work](../two-clocks/README.md#relation-to-existing-work)):
- rhythm stored in links that change with use;
- units that rest after firing;
- revival by a living partner.

This note puts the three together. The question: can the links between the triangles be learned as well, and can such a learned pair, or a ring of them, still restore what dies?

## The model

[model.py](model.py). Inside each triangle nothing changes from D99: #188 with gain 5, fade 1, threshold 1, and the rest rule. Between two neighbouring triangles there are nine possible links each way. A link from node p to node q:
- grows by 1 when p fired one step before q;
- shrinks by 1 when q fired one step before p;
- otherwise fades by 1 once every 8 steps (inside a triangle a link fades every step);
- never exceeds 5;
- sends nothing until it reaches 3 (it is silent until mature).

All links between the triangles start at zero. The triangles start on the D93 rotation at some offset.

## What was found

Every count comes from [learned_clocks.py](learned_clocks.py) and is stored in [results.json](results.json).

### 1. Links that act at once run away; silent, order-sensitive links do not

- **Links that act as soon as they exist** lock on in all 1,152 runs (64 rules × 18 starts). One coincidence makes a link strong enough to fire a node, too many links form at once, and the pair falls into an every-other-step burst.
- **Silent until mature, and weakened when the order reverses.** 22 of 200 such rules wire at least one start. In 8 rules all 18 starts wire: gain 1, weakening 1, forgetting every 8 or 16 steps, cap 2 above the threshold, with any threshold from 2 to 8.

### 2. A pair wires itself one-to-one

With the rule above (threshold 3, cap 5, forgetting every 8 steps), all 18 starts end with both triangles on the D93 rotation. In each, exactly three links mature each way, one-to-one: every node sends to one node of the partner and hears from one. In D99 this wiring had to be chosen by hand.

### 3. Total death is always undone, partial damage spreads

Damage at every phase of all 18 learned cycles:

| Damage to one triangle | Outcome |
|---|---|
| total death (activity and own links), links between kept | both rotate again: 2,592 of 2,592 |
| total death, and its links to the partner erased | the dead one stays dead, the partner runs on: 2,592 of 2,592 |
| erase one link inside | both silent: 2,880 of 4,320; back on the same cycle: 1,440 |
| weaken one link inside by 1 | both silent: 2,880 of 4,320; back on the same cycle: 1,440 |

- **Partial damage is worse than death.** A damaged triangle that stays active sends the wrong timing to its partner, and after 84 to 154 steps (median 150) both are silent. A dead triangle sends nothing and can be rebuilt.
- **Silencing the damaged part saves the pair.** If the damaged triangle is silenced completely within 12 steps, both rotate again in every test (1,080 of 1,080 at 0, 5 and 12 steps, every 4th phase). Later is worse: 648 of 1,080 at 16 steps, 360 of 1,080 at 20 and 30.

### 4. The relationship lasts only while it is used

- **The revival window.** A dead triangle held silent for 8 steps still comes back (324 of 324, every 8th phase). After 16 steps it never does: the unused links have faded below maturity.
- **The rhythm returns, not the history.** Each pair returns to one fixed relation whatever the phase at death (36 of 36 cases). It is the old relation in 864 of 2,592 tests and a new one in 1,728.

### 5. Revival needs one-to-one ties, in a band of forgetting speeds

Total death at every phase, for each cap and forgetting speed (18 starts each):

| forget every | cap = threshold + 0 | + 1 | + 2 | + 3 | + 5 |
|---|---|---|---|---|---|
| 4 steps | 0 of 1,296 | 288 | 432 | 432 | 432 |
| 8 steps | 252 of 2,592 | 2,268 | 2,592 | 2,592 | 2,592 |
| 16 steps | 432 of 5,184 | 1,620 | 1,728 | 1,728 | 1,728 |

At cap + 2, revival depends on the wiring that learning produced:
- **Every 4 steps:** links mature in at most one direction. Only a triangle that receives links is revived (432 tests); without incoming links it stays dead.
- **Every 8 steps:** one-to-one both ways, and every test revives.
- **Every 16 steps:** in a third of the cases six links mature one way. Revival then fails in every test, even when the dead triangle receives one-to-one links (1,728 tests).

So the memory between parts must fade at about the pace of one rotation (nine steps). Faster, and the tie never forms both ways. Slower, and too many links mature.

### 6. Rings: consistent rings rebuild almost everything, inconsistent ones fall apart

Rings of 3, 4, 6, 8 and 12 triangles, each joined to its two neighbours. Starts: 9 with the same offset between all neighbours (0 to 8), and 12 random.

- **Every ring wires itself one-to-one along every edge** (21 of 21 starts for every size).
- **Single deaths split the rings into two kinds.**
  - In rings of 6, 8 and 12, exactly 3 of 21 recover from a single death at any position: those with neighbour offset 0, 3 or 6, a third of the rotation.
  - In rings of 3 and 4, one random ring also does, so 4 of 21.
  - In the others, killing one triangle kills the whole ring at some positions.
- **Why: the two neighbours must agree.** A dead triangle in a ring hears from two neighbours. When each neighbour on its own would rebuild it at the same timing, the ring recovers (21 of 21). When they disagree, the whole ring usually dies (30 of 42). The rebuilt triangle gets conflicting drive, which acts like partial damage and spreads.
- **Consistent rings rebuild from one survivor.** In rings of 6, 8 and 12, any block of dead triangles short of the whole ring is restored (24 of 24 tests per block length). Scattered deaths in rings of 12 are restored too: 72 of 72, up to 11 of 12 dead. Only the death of every triangle is final.
- **Inconsistent rings mostly fall apart.** With 2 to 11 of 12 triangles dead, they end with the whole ring dead or locked on in most tests, and rotating again in 8 to 25 of 72 per size.
- **A consistent ring re-forms with new timing.** The survivors keep their timing. The dead block is rebuilt from both edges: from one side each triangle takes offset +2 from its neighbour, from the other side −2 (written 7). The two fronts meet without conflict, so the ring is whole again but not as it was.

### 7. What Lean checks

[LearnedClocks.lean](../../formalization/ebe-model/EbEModel/LearnedClocks.lean) checks one learned pair: offset 2, the rule above. Each triangle steps by `EbEModel.step` through D93's `next`, with the other triangle's mature links as outside input.

- From no links between the triangles, 145 steps of learning lead to a joint cycle of 72 steps (`learns`, `closes`, `learned_cycle`).
- On that cycle both triangles run the D93 orbit (`both_rotate`), and the mature links are one-to-one both ways (`wired_one_to_one`).
- Erase triangle two completely at any of the 72 phases. Within 6 to 65 steps the pair is back on the identical cycle, and it stays there (`restored`, `restored_for_ever`).
- With both triangles dead and no links, nothing ever starts (`blank_stays_dark`).

The script checks the same tables, and CI runs that check.

## What this says, and what it does not

- **Three timescales, one-to-one ties.** In this model, lasting needs activity, renewal inside a part (every step) and a slower memory between parts (about one rotation). The ties between parts must be one-to-one: too few and a part cannot be restored, too many and the restart locks on.
- **A clean death can be undone; a lingering fault spreads.** When a part can no longer renew itself, the whole survives if that part stops completely and soon, while its ties are still remembered. This is like programmed cell death, but only as an analogy.
- **A whole is robust only if its ties agree.** A ring rebuilds from a single survivor when the timings its ties impose agree all round. When they disagree, one death can end everything.
- **Not shown.** The rule between triangles is not #188's rule: the timing rule, the maturity threshold, slow forgetting and the cap are added. Without the cap, pairs mostly do not form. The triangles start on the D93 rotation, so learning wires existing rotations; it does not build them. One setting inside the triangles (5, 1, 1), a deterministic model, damage tests I chose, some tests sampled every 4th, 8th or 9th phase, and rings only as large as 12.
- **Literature.** Timing rules with fast and slow learning are standard in neuroscience, and partner-based recovery has a precedent (Morino, Tanaka and Aihara 2013, *Physical Review E* 88, 032909, which I have not read in full). I have not found this combination of plastic links, resting units and partner revival in the work I searched, but that is not a literature audit (agreement 7).

## Reproduce

```
python3 learned_clocks.py --rows     # the Lean tables, about a second
python3 learned_clocks.py --check    # every count above, a few minutes
```
