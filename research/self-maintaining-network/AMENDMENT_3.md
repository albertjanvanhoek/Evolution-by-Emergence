# Amendment 3: reality and counterfactuals

**Status:** frozen before any code or run (15 December 2026). Amendments 1 and 2 keep their verdicts.

**Who:** the assistant that ran Amendments 1 and 2. Not independent (working agreement 7).

## Why

The author asked:

> "Simulate reality, and create a counterfactual."

Amendment 2 left two gaps:
- **No memory.** A link was kept only if it paid at that moment, so a network let every link decay in a lean season while holding large savings.
- **A processing-order artefact.** The network processed first each step tended to win, so who got rich, and the defector and policing tests, could not be read.

The assistant's reading of the request:
- **"reality"** is the fullest version of the model, with both gaps closed;
- **a counterfactual** is the same world with exactly one thing changed;
- **both are run on the same history**: the same jobs, at the same places and times, and the same lean seasons. A difference in outcome is then caused by the one change, not by luck. With survival a lottery, this matters: Amendment 2 could only compare different worlds.

## What changes from Amendment 2

Everything not listed is as in `AMENDMENT_2.md` and `emergence.py`, including the serving-volume rule.

1. **Memory ("keep alive what keeps you alive").** Each link remembers the value it has carried. Its memory m_e follows the saving it brings, Q_e²/C_e², averaged over the last τ = 30 time units (twice a lean season), as a moving average. A link is rebuilt according to the larger of its value now and its remembered value:

   rebuild rate = C_e · max(0, δ + β (max(Q_e²/C_e², m_e) − uδ)).

   So a link that paid before is kept through a lean time, from savings, while its memory lasts. A link that stops paying for longer than its memory fades and goes. Rebuilding is still paid from the balance and throttled when the balance runs out. New links start with no memory.
2. **Random processing order.** Every step the networks are taken in a random order: when they claim free links, and in every other loop over networks.
3. **A random seat for the free rider.** In each seed, one of the four networks is chosen at random as the defector (or as the "would-be defector", in arms without one, for paired comparison).
4. **One world history per seed.** Jobs and lean seasons are drawn from their own random stream, which no decision of any network touches. Every arm with the same seed sees exactly the same jobs and seasons. Exploration and processing order use a separate stream. The code checks that the job history is identical across arms.
5. **20 seeds** per arm (5 before).

## Reality and counterfactuals

**One network** (π = 3 and π = 4, 20 seeds each):
- **Reality:** memory (τ = 30).
- **Counterfactual "no memory":** τ = 0, the Amendment 2 rule.
- **Durability test** (as A2 in Amendment 2): grow to time 200, stop exploring, forced lean season from 210 to 240, no random seasons, π = 3. Reality against "no memory".

**Four networks** (π = 3, 20 seeds):
- **Reality:** memory, open routing at cost plus 10%, one free rider at a random seat, policing (a network shuts out a partner that owes it more than 5).
- **Counterfactuals**, each changing one thing:
  - **no memory**;
  - **no policing**: the free rider is never shut out;
  - **no free rider**: everyone pays;
  - **no collaboration**: solo, each network uses only its own links.

## Measures

- **Survival:** networks alive at time 400 (alive means holding links, or money enough for one new link).
- **Through lean seasons** (one network, random seasons): for each season, the lowest total conductance during it as a share of the level just before it, and the time after it ends until conductance is back to 90% of that level.
- **Durability test:** total conductance at 209, at 240 and at 400.
- **Work and wealth:** jobs served and total savings, mean over time 200 to 400.
- **Concentration:** the richest network's share of all four networks' savings at 400, in runs where some savings remain.
- **The free rider's gain:** its savings at 400 minus the savings of the network in the same seat, same seed, in the "no free rider" arm. Ratio of its savings to the mean of the other three.
- **Paired differences:** every comparison between reality and a counterfactual is made seed by seed, on the same world history. It is reported as the median difference and the number of seeds in which reality comes out ahead.

## Predictions (written before running)

1. **Memory keeps structure through lean seasons.** In the durability test, reality keeps more conductance at 240 than "no memory" in most seeds. With random seasons, the lowest conductance in a season as a share of the level before it is higher with memory.
2. **Memory has a price early on.** Keeping links that do not pay at the moment costs upkeep, so early survival may be lower with memory. No direction is predicted for survival.
3. **Concentration is real, not an artefact.** With random order, the richest network still holds more than half of the savings in most four-network runs with savings left.
4. **Collaboration pays:** reality serves more jobs and keeps more total savings than "no collaboration", in most seeds.
5. **Policing works partly:** the free rider gains (against the same seat without a free rider) less in reality than in "no policing".
6. **The free rider costs the others:** total savings are lower in reality than in "no free rider".

## What would count against

- **F1, memory does not help through seasons:** in the durability test, reality keeps no more conductance at 240 than "no memory" in most seeds.
- **F2, concentration was the artefact:** with random order, the richest network holds less than half of the savings in most runs.
- **F3, collaboration does not pay** once the order artefact is gone.
- **F4, policing makes no difference** to the free rider's gain.
- **F5, the world histories are not identical across arms.** Then the counterfactual design has failed, and nothing else should be read.

## Limits known before running

- One grid, one wear rate, one cost, one memory length (τ = 30).
- "Reality" is still a toy: blind exploration, no prediction, no contracts beyond cost plus 10%, no new networks being born.
- The assistant chose the measures, predictions and the reading of the author's request.

## Addendum after the run: the memory rule was mis-specified; variant 3b (15 December 2026)

**What the frozen run showed.** With memory as written above, every network died: 0 of 40 single networks and 0 of 80 networks in the four-network worlds. Without memory, on the same world histories, 9 of 40 and 56 of 80 survived. The durability test could not be read, because no network with memory reached time 200.

**Why.** The rule rebuilt a link according to the larger of its value now and its remembered value, *in the growth term*. So a link whose flow had fallen kept **growing** as if it still paid, while its memory lagged 30 time units behind. Example (one network, π = 3, seed 1): with income steady, total conductance rose from 78 to 905 between time 75 and 85, the savings of 3,816 ran out, and the network collapsed by time 119. This is not "keep alive what keeps you alive". It is "keep investing in what used to pay". The frozen result stands as the result for that rule.

**Variant 3b, frozen before it runs.** Memory **keeps without growing**. A link whose remembered value exceeds its upkeep (m_e > uδ) is rebuilt at least enough to replace its wear (δ·C_e), paid from savings. Growth still follows only the value it brings now:

  rebuild rate = max( C_e · max(0, δ + β (Q_e²/C_e² − uδ)),  δ·C_e if m_e > uδ else 0 ).

Everything else is as in this plan: the same arms, worlds, seeds, measures, predictions and failure criteria. The memory average uses the exact form (1 − e^(−dt/τ)), as in the code of the first run. Results go to `emergence3b_results.json`.
