# Results of Amendment 2: can slack, innovation and collaboration emerge?

**Plan:** [AMENDMENT_2.md](AMENDMENT_2.md), committed before the code. It has one change after a smoke test (serving volume), recorded and committed before the study run. **Code:** [emergence.py](emergence.py), committed before the run. The sanity check in the plan's section "Why" is `python sanity_cap.py`. **Tables:** `python emergence_report.py` regenerates every number below from `emergence_results.json` and writes `emergence_summary.csv`.

**Run:** one run, 75 runs of 400 time units, 151 seconds. Physics and energy-book checks passed: flow is conserved, resistance equals dissipation, and every unit of energy is accounted for in solo, open and policed modes.

**Not independent.** The assistant that wrote the brief designed, predicted, ran and reported this. A reader from another model family should check it.

## In short

- **Emergence happens, but as a lottery.** From a seed of four links, some networks grow to cover the whole world and build up large savings. Others lose all their links early, between time 13 and 80, and then run out of money. A richer world (higher pay) raises the odds: 0 of 5 at π = 2.2, 2 of 5 at π = 3, 3 of 5 at π = 4.
- **Slack emerges only with a rule that does not waste.** With the first run's growth rule no network survived. With the efficient rule, survivors kept about two thirds of their revenue as surplus.
- **Innovation has a threshold.** Exploring with 5% of excess savings per unit of time was too little: every network died. With 20% or 50%, 2 of 5 survived and grew.
- **Savings did not keep the network alive through a lean season.** The efficient rule rebuilds only what pays now. In a lean season the network let every link decay while it held 15,000 to 20,000 in savings. Networks that kept exploring regrew afterwards from their savings. So in this model slack buys **recovery**, not **endurance**.
- **Growth made slack; slack did not speed up growth.** Within single runs, a higher balance went with slower later growth in reach.
- **Collaboration paid in total:** open routing served about twice as many jobs and kept nearly three times the savings of solo. But **one network took most of the wealth** in every open run that survived. Which network won was largely set by an artefact of the code (processing order), so the defector and policing results cannot be read.

## Sanity checks

**A1, efficiency makes slack.** One network, π = 3, 5 seeds.

| rule | survived | surplus share of revenue (whole run) | mean balance, time 200 to 400 |
|---|---|---|---|
| efficient | 2 of 5 | 0.30 (survivors 0.63 and 0.67) | 6,945 |
| first run's rule | 0 of 5 | 0.33 | 0.07 |

The planned comparison of surplus share over time 200 to 400 could not be made, because no network with the first run's rule was alive then. The whole-run share is not comparable either: it averages over networks that died. What the check shows: only the efficient rule produced a lasting surplus. **Prediction 1: held in substance, not testable as planned.**

**A2, slack makes it durable.** Grow to time 200, stop exploring, forced lean season from 210 to 240.

| arm | alive (by balance) at 400 | total conductance at 209 | at 240 | at 400 |
|---|---|---|---|---|
| store savings | 4 of 5 | 30.3 | 0.0 | 0.0 |
| keep only the reserve | 4 of 5 | 30.3 | 0.0 | 0.0 |

In both arms every network that reached the season lost all its links during it. Example (seed 1, storing): conductance 50.3 at the start of the season, 0.01 by time 228. Its savings went from 20,253 to 16,945 over the same time. It counts as "alive" only because it still has money. The cause is the rule: a link is rebuilt only if the flow it carries now is worth its upkeep. When payments drop, flows drop, links shrink, resistance rises, flows drop further. **Prediction 2: failed.** Storing slack made no difference, because nothing in the network spends savings on keeping structure.

**A3, slack buys reach.** One network, π = 3.

| share of excess spent exploring (η) | survived | sites reached at the end | jobs served, time 200 to 400 | return on exploration |
|---|---|---|---|---|
| 0 | 0 of 5 | 0 | 0 | — |
| 0.05 | 0 of 5 | 0 | 0 | 0.0 |
| 0.2 | 2 of 5 | 57.6 (144 in the survivors) | 10.0 | 50.7 |
| 0.5 | 2 of 5 | 57.6 | 9.5 | 28.8 |

**Prediction 3: partly failed.** Reach did not rise from η = 0 to 0.05; both died. Exploration paid back many times over at η = 0.2, but not at 0.05. There is a threshold: exploring too little is as fatal as not exploring.

## B, emergence

One network, 5 seeds per payment level.

| pay per step π | survived | peak sites reached (of 144) | time to fill the grid (survivors) | jobs served, 200 to 400 | balance at 400 |
|---|---|---|---|---|---|
| 2.2 | 0 of 5 | 38 | — | 0 | 0 |
| 3.0 | 2 of 5 | 81 | 64 | 10.0 | 8,280 |
| 4.0 | 3 of 5 | 101 | 38 | 13.8 | 16,279 |

Every network that survived went on to cover the whole grid; the others had lost all their links by time 80. None stopped half-way. In lean seasons the survivors shrank sharply and regrew from their savings by exploring. Example (π = 3, seed 1): conductance 61.9 before a season, 7.6 at its lowest, 44.9 ten time units after.

**Vortex test** (Spearman correlation between the balance now and the growth in sites reached over the next 20 time units, while the grid is not yet full):

| π | time points | pooled | within single runs |
|---|---|---|---|
| 2.2 | 429 | −0.74 | −0.85, −0.81, −0.74, −0.78, −0.66 |
| 3.0 | 370 | 0.13 | −0.78, 0.21, −0.71, −0.78, 0.70 |
| 4.0 | 352 | 0.34 | −0.61, −0.59, 0.04, −0.78, 0.06 |

The pooled correlation is positive at π = 3 and 4 because the networks that survived are both richer and growing. Within single runs it is mostly negative: networks grow first, and their savings build up afterwards. The within-run analysis was not in the plan. **Prediction 4: the growth part held; the vortex part did not.** Growth made slack; slack did not make faster growth.

## C, collaboration

Four networks, π = 3, 5 seeds.

| way of living together | networks alive at 400 (of 4) | jobs served, 200 to 400 | total balance, 200 to 400 | network 1's balance at 400 | mean of the others | unpaid debts |
|---|---|---|---|---|---|---|
| solo | 0.8 | 9.5 | 4,511 | 0 | 1,847 | 0 |
| open | 3.0 | 20.9 | 12,685 | 14,157 | 442 | 0 |
| open, network 1 defects | 1.2 | 14.1 | 8,056 | 9,054 | 153 | 1,538 |
| policed | 2.0 | 12.5 | 6,667 | 6,081 | 329 | 9 |

- **Open against solo:** about twice the jobs served and nearly three times the total balance. More networks survived (3.0 against 0.8 of 4).
- **Concentration:** in every open run that survived, one network ended with 80 to 98% of all savings. The others carried flow for it at cost plus 10% and stayed small. Wealth concentrated even though every carrier was paid its full cost.
- **An artefact.** Network 1 won every surviving open run, but never won in solo. A diagnostic after the run (not in the plan) placed the same four networks with a different processing order. In 2 of 3 seeds the richest network was again the one processed first, wherever it sat. The code lets networks claim free links in a fixed order each step, which probably gives the first network the contested links; the exact mechanism was not traced. The defector is network 1. **The defector and policing results, and who becomes rich, cannot be read from this run.** The open-against-solo totals are less affected, but not free of it.

**Prediction 5: open beat solo, held. Defector and policing: not readable.**

## Against the failure criteria

- **F0, a sanity check fails: triggered.** A2 failed: stored slack did not make the network durable, because the rule never spends savings on keeping links. A1 held in substance; A3 showed a threshold. Read B and C with this in mind.
- **F1, no emergence: not triggered.** At π = 3 and 4, networks grew from a seed to fill the world.
- **F2, no vortex: by the planned pooled test, not triggered (0.13 and 0.34); within single runs, the relation is negative.** Growth produced slack, not the other way round.
- **F3, collaboration does not pay: not triggered.**
- **F4, defection does not pay the defector: not readable** (processing-order artefact).

## Plain reading

1. **A network can grow from almost nothing.** It needs a world rich enough, a rule that does not waste, and enough exploration. Then slack emerges, and the network spreads until its world is full. Whether it makes it through the first stretch is luck.
2. **Efficiency alone does not give stability.** A network that keeps only what pays at this moment abandons everything in a bad season, even with large savings. What saved the surviving networks was exploring again afterwards: they rebuilt from scratch. A network that "keeps alive what keeps it alive", in your words, would need a rule that remembers what paid before and spends savings to keep it through a lean time. This rule has no memory. That is the clearest gap, and the next thing to build.
3. **Growth came first, slack second.** In this model the loop does not yet close by itself: savings did not make growth faster. With a memory rule, they might, because savings would then keep links that would otherwise be rebuilt from nothing.
4. **Collaboration raised the total, and wealth concentrated.** Sharing routes doubled what the four networks could do together. But the gains went mostly to one of them, even under fair cost-plus pricing. Whether that is capture in the sense of D35 or an artefact of who sells needs the order fixed first.

## What to change next (not done)

- **Randomise the processing order** every step, and choose the defector at random. Then rerun C.
- **Add a maintenance rule with memory.** A link is kept, from savings, according to the value it carried over a recent window, not only now. Then rerun A2, B and the vortex test. This is the test of "keep alive what keeps you alive".
- **More seeds.** With survival a lottery, 5 seeds give wide uncertainty.
- **A larger world**, so that growth does not stop when the grid is full.
