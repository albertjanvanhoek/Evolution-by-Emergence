# The planned comparisons

D77 · 15 December 2026 · [Protocol](PLAN.md) · [Cumulative returns](data/finite.csv) · [Stationary rates and prices](data/limits.csv)

The [plan](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/31318949f6ae68ca7e8a267a9ec25afc731c18aa) and [program](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/ab17faec89a41da1b830dbde7d6d93239ca4ba46) preceded these tables. All expectations use fractions, with rounding for display. One investigator designed and ran the study. There are no independent data or estimates of uncertainty about the assumptions.

## How long does each loss matter?

Each cell is an expected **cumulative** difference in net return, in units of one correct action. The checks and repairs made in the last round still cost work.

| Rounds | Keep − erase once | Keep − freeze | Keep − replay | Replay − erase once | Repair − abandon |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.9100 | −0.1000 | 1.0000 | −0.0900 | 0.0000 |
| 3 | 2.2973 | 0.1141 | 1.5078 | 0.7895 | −0.0852 |
| 12 | 5.2858 | 4.7875 | 1.5078 | 3.7780 | −0.2881 |
| 60 | 6.3535 | 20.2383 | 1.5078 | 4.8457 | 2.2186 |
| 240 | 6.3544 | 75.6286 | 1.5078 | 4.8466 | 13.5284 |

All four primary predictions in the plan hold under its assumptions.

1. **Erase once.** Each round with an empty record gives a 1/20 chance of a new location. Both branches eventually earn 0.307721 per round. The cost of the delay stays in the cumulative account. Its cost per round tends to zero.
2. **Freeze.** Without further checks, the initial record guides at most three actions. Its limiting return per round is zero. It wins in round one by saving an observation fee in expectation.
3. **Replay.** Give the erased learner the keeper's exact sequence of paid observations. At 60 rounds the loss shrinks from 6.3535 to 1.5078. The difference of 4.8457 measures the value of changing which observations arrive, including the fees for them, under this intervention. At equal active and inactive probabilities with full feedback, replay and free erasure have identical expected returns.
4. **Repair.** With damage in both branches, repair loses 0.2881 over the first 12 rounds and gains 2.2186 by round 60. Each round a broken checker tries again. It is broken one third of the time in the limit. The repair policy breaks even at 57783/131770 ≈ 0.43851 per attempt. It gains 0.06284 per round at the chosen price of 0.25.

## What changes the sign?

All entries except the last column are long-run net returns **per round**. Without damage the keep, erase and replay arms agree in the limit. Freeze and permanent failure without repair each give zero in the limit. The final column is the price **per attempt** that makes repair tie permanent failure. A negative threshold means that even free repair loses at this fixed use policy.

| World | Window | Undamaged | Free repair | Repair at 0.25 | Repair at 2 | Break-even price |
|---|---:|---:|---:|---:|---:|---:|
| Primary | 3 | 0.30772 | 0.14617 | 0.06284 | −0.52050 | 0.43851 |
| Only absence learned at a vacated site | 3 | 0.17011 | 0.10000 | 0.01667 | −0.56666 | 0.30001 |
| Both observation probabilities 1/20 | 3 | 0.09960 | 0.06683 | −0.01650 | −0.59983 | 0.20050 |
| Fast moves | 3 | 0.07794 | 0.02152 | −0.06181 | −0.64514 | 0.06457 |
| Primary | 12 | 0.67645 | 0.38241 | 0.29907 | −0.28426 | 1.14722 |
| Only absence learned at a vacated site | 12 | 0.20349 | 0.11895 | 0.03561 | −0.54772 | 0.35684 |
| Both observation probabilities 1/20 | 12 | 0.05846 | 0.03377 | −0.04956 | −0.63290 | 0.10131 |
| Fast moves | 12 | 0.04301 | −0.19836 | −0.28169 | −0.86502 | −0.59507 |

In the last row the repaired system spends 31.44% of its time acting correctly and 45.89% acting on a stale record. Restoring this checking process at zero repair cost still exposes the learner to more losses than gains. It also pays observation fees. An agent free to change its policy could stop acting earlier or decline repair. This result is about a specified policy.

## An additional comparison prompted by these results

The equal-access control lowers the active observation probability from 1/2 to 1/20. That also changes the number of paid observations. The tables above leave open how much **scheduling** alone matters. In a separate exploratory analysis, compare a uniform chance of observation whenever equipment works against the original policy, with the same long-run observation count, damage, repair attempts and prices. Use full location feedback to give each observation the same meaning. The uniform policy gets the location only by paying for a check and still uses its record to act. It is given the comparison rate, which could be physically unavailable to a moving animal.
