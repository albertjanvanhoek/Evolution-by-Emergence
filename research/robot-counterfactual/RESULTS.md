# Results: the robot, its counterfactual, and what weighing possible futures adds

All numbers are exact. They come from `python robot_counterfactual.py` and `python anticipate.py --check`, which asserts each one. They describe this constructed world only. The weather is 20 equally weighted orders of three G, one R and one F days per five-cycle season.

**Checked by:** the assistant, which also wrote `anticipate.py`. Not independent (working agreement 7).

## The post's claims, checked

The author shared a post with the model. Its headline: "The robot that saved its energy died. The robot that spent it rebuilding an idle partner survived."

- **The numbers in its table reproduce exactly:**

  | | store | rebuild B |
  |---|---|---|
  | survival at 6 cycles | 30% | 35% |
  | at 11 cycles | 6.75% | 2% |
  | at 11 cycles, battery 3 | 9% | 25% |

  The model's own checks pass.
- **The headline holds for one history** (`GGRGF`), not in general. At 11 cycles, storing wins: 27 of 400 histories against 8.
- **"Move the next freeze from cycle 6 to cycle 2 and the outcome reverses."** The post's example, `GGRGF` → `FGRGG`, also reorders the other days. Moving only the freeze (`FGGRG`) kills **both** robots.
- **The ranking rests on knife-edges.** Survivors at 11 cycles (of 400), store / rebuild:

  | change | store / rebuild |
  |---|---|
  | baseline | 27 / 8 |
  | B saves 2 instead of 3 | 0 / 0 |
  | charge the battery before B from cycle 2 | 0 / 0 |
  | B saves 4 | 56 / 74 |
  | battery 3 | 36 / 100 |

- **Why the rebuilding robot is fragile.** From cycle 2 the common rule builds B before charging the battery. After an ordinary day the A+B robot therefore holds nothing (5 harvested − 3 for A − 2 for B = 0), and one frozen day kills it.

## Weighing possible futures

Survival to the horizon:

| battery | cycles | fixed rule, store | fixed rule, rebuild | fixed rule, cycle-1 choice made knowing the future | **weighs possible futures** | clairvoyant |
|---|---|---|---|---|---|---|
| 2 | 6 | 30% | 35% | 50% | **50%** | 70% |
| 2 | 11 | 6.75% | 2% | 8.25% | **14.5%** | 31% |
| 3 | 6 | 30% | 50% | 65% | **65%** | 85% |
| 3 | 11 | 9% | 25% | 33.75% | **41.5%** | 75.25% |

- **The best first move is always to rebuild B,** for both batteries and both horizons. The reversal at 11 cycles in the post's table comes from the fixed rule after cycle 1, not from the first choice.
- **Most of the gain comes from later choices:** when to keep a reserve and when to rebuild the helper, given what is left in the season. Knowing the whole future for the first choice alone gives 8.25% at 11 cycles. Weighing possible futures at every cycle, without knowing the order, gives 14.5%.
- **Weighing possible futures roughly doubles survival** over the better fixed rule (14.5% against 6.75%; 41.5% against 25%). It reaches between a fifth and a half of what clairvoyance would add.
- **Its first choices, by survival:** A+B 14.5%, A with 2 stored 12.25%, A with 1 stored 5%, A with nothing stored 1.25% (battery 2, 11 cycles).

## What this shows, and what it does not

- **Inside this world it shows two things.** A structure (the helper) carries future possibilities, much as stored energy carries future work. And a robot that weighs the futures still possible survives far more often than one following any fixed rule. Within this world these are exact statements about cause and effect: same histories, one change.
- **It does not show how anticipation arises.** It shows that anticipation pays here, a reason it would be selected for.
- **It may not carry over to a world without patterns.** It pays here partly because the world has a learnable regularity: each season holds exactly one freeze. In a world without such a pattern the advantage may be smaller (not tested).
- **It does not show that any of this holds in reality.** It is a constructed world with chosen costs, weather and rules, and the ranking flips when some of them change.
