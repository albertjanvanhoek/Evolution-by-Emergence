# Results of Amendment 3: reality and counterfactuals

**Plan:** [AMENDMENT_3.md](AMENDMENT_3.md), committed before the code. After the frozen run it has an addendum, committed before variant 3b ran. **Code:** [emergence3.py](emergence3.py), committed before each run. **Tables:** `python emergence3_report.py` (frozen run) and `python emergence3_report.py --keep` (variant 3b) regenerate every number below and write `emergence3_summary.csv` and `emergence3b_summary.csv`.

**Runs:**
- **Frozen run:** 220 runs, 278 seconds.
- **Variant 3b:** 220 runs, 815 seconds.

The energy books close in all five four-network arms, to the 4-decimal rounding of the saved totals. **Every arm with the same seed saw exactly the same jobs and lean seasons**: checked by a fingerprint of the job history, which matched within every test, world and seed in both runs. So every comparison below is paired: same world, one thing changed.

**Not independent.** The assistant designed, predicted, ran and reported this, including the reading of "reality". A reader from another model family should check it.

## In short

- **"Keep investing in what used to pay" kills.** In the frozen run, memory entered the growth rule. A link whose flow had dropped kept growing on its remembered value, and every network died: 0 of 40 single networks and 0 of 80 in the four-network worlds, against 9 of 40 and 56 of 80 without memory on the same histories.
- **"Keep what paid, without growing it" helps a little and costs nothing.** In variant 3b, memory replaces the wear of links that paid in the last 30 time units, but does not grow them. Survival was identical to no memory in all 40 single-network pairs. Networks kept more structure through lean seasons (in 9 of 9 comparable pairs) and ended with more savings more often than less. In a long lean season with exploration stopped, memory slowed the collapse but did not stop it.
- **Wealth concentrates, and that is not the artefact.** With the processing order random, the richest of four networks still held more than half of all savings in 58 of 84 runs with savings left.
- **A free rider gains when unpoliced, and loses when policed.** Compared with the same seat on the same world without a free rider, the free rider gained a median of 1,738 without policing (more in 16 of 20 seeds). It lost a median of 452 with policing (less in 12 of 20).
- **Policing keeps more networks alive but costs output.** Against no policing, policing kept more networks alive (more in 6 seeds, fewer in none), but served fewer jobs (fewer in 15 of 20) and kept less total savings (less in 14 of 20).
- **Collaboration keeps many alive; going it alone leaves one winner.** With collaboration, 60 of 80 networks were alive at the end, against 21 of 80 alone. Total output was similar. With the free rider present, it was slightly lower in most seeds (14 of 20).

## The frozen run: memory in the growth term

| | memory as frozen (reality) | no memory |
|---|---|---|
| one network, π = 3: alive at 400 | 0 of 20 | 4 of 20 |
| one network, π = 4: alive at 400 | 0 of 20 | 5 of 20 |
| durability test: alive at 400 | 0 of 20 | 3 of 20 |
| four networks (reality arm): networks alive | 0 of 80 | 56 of 80 |

Every arm with memory died, including all four-network counterfactuals that kept memory (no policing, no free rider, no collaboration: 0 of 80 each).

**How memory killed** (one network, π = 3, seed 1): up to time 30 memory changed nothing, because every link still paid. Later, with income steady, total conductance rose from 78 to 905 between time 75 and 85. Savings of 3,816 ran out, and the network was gone by time 119.

**The reason is in the rule as frozen:** memory sat in the growth term, so idle links kept growing for as long as their memory lasted. **Against the predictions:**
- prediction 2 ("memory has a price early on") held in the extreme;
- predictions 1 and 3 to 6 could not be tested.

## Variant 3b: memory keeps without growing

### One network

| | π = 3, reality | π = 3, no memory | π = 4, reality | π = 4, no memory |
|---|---|---|---|---|
| alive at 400 | 4 of 20 | 4 of 20 | 5 of 20 | 5 of 20 |
| lowest conductance in a lean season, as a share of the level before it (median over surviving runs) | 0.19 | 0.11 | 0.34 | 0.12 |
| time to regain 90% after a season (median) | 8.8 | 8.5 | 4.6 | 4.8 |

Paired, seed by seed:
- **Survival:** identical in 20 of 20 pairs at each π. Memory that only keeps does not change whether a young network makes it, because in the early stretch every link still pays.
- **Through lean seasons:** memory kept more structure in **every** pair that had seasons to measure (4 of 4 at π = 3, 5 of 5 at π = 4).
- **Recovery after seasons:** mixed. Memory was slower in 2 of 3 pairs at π = 3, and faster in 3 of 5 at π = 4.
- **Savings (mean, time 200 to 400):** memory ahead in 4 seeds and behind in 0 at π = 3; ahead in 6 and behind in 1 at π = 4. The rest are pairs in which both died.

### Durability test

Grow to 200, stop exploring, lean season from 210 to 240.

Only 3 seeds of 20 had a network alive at 200 in both arms. In all 3, memory entered the season with more structure and kept a little more at its end. Total conductance at 209 → 240:

| seed | memory | no memory |
|---|---|---|
| 1 | 60.2 → 0.3 | 29.4 → 0.0 |
| 4 | 64.0 → 2.0 | 52.1 → 0.0 |
| 10 | 62.3 → 2.1 | 48.7 → 0.0 |

By 400 both had nothing left. A memory of 30 time units cannot carry a network through a 30-unit season with no new links: it slows the collapse but does not prevent it.

### Four networks, π = 3

| arm (one change from reality) | networks alive (of 80) | jobs served, 200 to 400 (median) | total savings, 200 to 400 (median) | richest share > ½ | free rider's savings over the others' mean (median) | unpaid debts (median) |
|---|---|---|---|---|---|---|
| **reality** (memory, policing, free rider) | 60 | 21.1 | 11,744 | 13 of 18 | 0.39 | 11 |
| no memory | 56 | 21.3 | 10,082 | 11 of 17 | 0.32 | 12 |
| no policing | 50 | 22.9 | 13,001 | 10 of 17 | 0.94 | 3,929 |
| no free rider | 62 | 22.9 | 12,929 | 9 of 17 | 1.03 (seat only) | 0 |
| no collaboration (solo) | 21 | 22.4 | 12,090 | 15 of 15 | — | 0 |

Paired against reality, seed by seed (20 seeds):

| counterfactual | jobs served | total savings | networks alive |
|---|---|---|---|
| no memory | reality ahead 7, behind 10 | reality ahead **16**, behind 2 (median +769) | reality ahead 2, behind 0 |
| no policing | reality ahead 1, behind **15** | reality ahead 3, behind **14** (median −1,648) | reality ahead **6**, behind 0 |
| no free rider | reality ahead 1, behind **15** | reality ahead 3, behind **15** (median −1,591) | reality ahead 2, behind 4 |
| no collaboration | reality ahead 3, behind **14** | reality ahead 6, behind **13** (median −1,182) | reality ahead **16**, behind 0 (median +2) |

**The free rider's gain** (its savings at 400 minus the same seat's savings in the "no free rider" world, same seed):
- with policing (reality): median −452; it gained in 6 seeds and lost in 12;
- without policing: median +1,738; it gained in 16 seeds and lost in 2.

## Against the predictions and failure criteria (variant 3b)

| | verdict |
|---|---|
| **1. Memory keeps structure through lean seasons** | **Held** for random seasons (9 of 9 pairs). The durability test held in all 3 testable seeds, but memory only slowed the collapse. **F1 not triggered.** |
| **2. Memory has a price early on** | **Not in 3b:** survival identical in 40 of 40 pairs. (In the frozen rule the price was total.) |
| **3. Concentration is real** | **Held:** richest > ½ in 58 of 84 runs with savings left. **F2 not triggered.** In solo, concentration is trivial, because usually only one network survives. |
| **4. Collaboration pays** | **Failed on output:** reality served fewer jobs and kept less savings than solo in most seeds. But it kept far more networks alive (60 against 21 of 80). Without the free rider, open and solo produced about the same totals. **F3 triggered for totals**, not for survival. |
| **5. Policing works partly** | **Held:** policing turned the free rider's gain (+1,738) into a loss (−452). **F4 not triggered.** |
| **6. The free rider costs the others** | **Held:** total savings were lower in reality than without a free rider in 15 of 20 seeds. |
| **F5, world histories differ** | **Not triggered:** identical in every seed. |

## Plain reading

1. **How you remember matters more than whether you remember.** A network that keeps investing in what used to pay dies. A network that keeps what paid, replaces its wear and does not grow it, loses nothing and holds more through bad times. In this model "keep alive what keeps you alive" works only in the second, more modest sense: maintain, do not expand on memory.
2. **Memory softens lean seasons but does not replace exploring.** A long enough bad time still wipes out structure. What brought networks back was new exploration paid from savings.
3. **Concentration emerges by itself.** It was not the artefact. Even with fair cost-plus pricing and random order, one network usually ends up with most of the wealth. In this model, positive feedback (whoever sells more, explores more and holds more starting points) is enough.
4. **Policing protects fairness and participants, at a price.** It makes free riding a losing strategy and keeps more networks alive, but cutting off the free rider also cuts routes, so the world as a whole produces and saves less. Distributed regulation here trades total output for a fairer and broader distribution.
5. **Collaboration's main gift is coexistence.** Alone, one network usually takes the world and the others die. Together, most survive, with about the same total. Whether that counts as "paying" depends on what one values: total output, or how many participants keep going.

## Limits

- 20 seeds per arm. With survival a lottery, the single-network comparisons rest on 4 or 5 surviving pairs.
- The durability test rests on 3 seeds.
- One memory length (30), equal to the forced season. A longer memory might carry a network through; not tested.
- The frozen memory rule was mis-specified for the concept it was meant to test. The corrected variant was designed after seeing the frozen result, though it was frozen before it ran.
- "Reality" is the assistant's reading of the author's request.
- The free rider never repays. Policing is permanent exclusion.
- The world is a 12 × 12 grid that fills up.
