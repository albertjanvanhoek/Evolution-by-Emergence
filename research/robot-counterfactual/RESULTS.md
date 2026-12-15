# Results: the robot, its counterfactual, and what weighing possible futures adds

**Corrected on 15 December 2026** after an external review ([verification/audits/2026-12-15-pr176](../../verification/audits/2026-12-15-pr176/RESPONSE.md)). The first version of this file made three errors:
- it called the post's freeze example a confounded intervention, when it was the clean one;
- it said weighing possible futures beats any fixed rule;
- it gave the wrong counts for "twins".

The git history keeps the first version.

All numbers are exact. They come from `python robot_counterfactual.py` and `python anticipate.py --check`, and they describe this constructed world only. The weather is 20 equally weighted orders of three G, one R and one F days per five-cycle season.

**Checked by:** the assistant, which also wrote `anticipate.py`, and by an external reviewer who reproduced all of it independently.

## The post's claims

- **The numbers in its table reproduce exactly:**

  | | store | rebuild B |
  |---|---|---|
  | survival at 6 cycles | 30% | 35% |
  | at 11 cycles | 6.75% | 2% |
  | at 11 cycles, battery 3 | 9% | 25% |

- **The freeze example is a clean intervention.** `GGRGF` and `FGRGG` have the same harvest every day (5, 5, 8, 5, 5); only the day without scrap moves, from cycle 6 to cycle 2. Rebuild survives the first and store survives the second, so the outcome reverses. (The first version of this file proposed `FGGRG` instead. That also moves the rich day, so it was not the clean test.)
- **The headline describes examples, not the average.** A rebuild-only win happens in 4 of the 20 first seasons. At 11 cycles storing wins: 27 of 400 histories against 8.
- **The ranking depends on the rule after cycle 1.** Survivors at 11 cycles (of 400), store / rebuild:

  | change | store / rebuild |
  |---|---|
  | baseline | 27 / 8 |
  | B saves 2 instead of 3 | 0 / 0 |
  | charge the battery before B from cycle 2 | 0 / 0 |
  | B saves 4 | 56 / 74 |
  | battery 3 | 36 / 100 |

  From cycle 2 the common rule builds B before charging. After an ordinary day the A+B robot then holds nothing (5 − 3 − 2 = 0), and one frozen day kills it.
- **The helper often does not last.** All 7 rebuild-arm survivors at cycle 6 have lost B. The endpoint is A's lineage, not the partnership.

## Twins: three meanings

1. **Same outcome** (both survive): 3 of 20 histories at 6 cycles, 2 of 400 at 11 cycles. Equal outcomes can hide different reserves.
2. **Same state, therefore the same future.** If the day after the intervention is rich, both robots enter cycle 3 with A, B and 2 units. Nothing later reads the opening choice, so from then on they are the same robot. This happens in **80 of 400** histories. Both joint survivors at 11 cycles come from these 80.
3. **Same chance of surviving:** no. The two opening choices have different survival probabilities at both horizons.

A model in which two paths converge shows that twins exist within its own rules. It cannot show a second history of the physical world.

## Weighing possible futures

The future-weighing robot knows the rules and what is left in the season, but not the order. Survival to the horizon:

| battery | cycles | fixed rule after storing | fixed rule after rebuilding | weighs futures after storing | **weighs futures after rebuilding** | clairvoyant |
|---|---|---|---|---|---|---|
| 2 | 6 | 30% | 35% | 45% | **50%** | 70% |
| 2 | 11 | 6.75% | 2% | 12.25% | **14.5%** | 31% |
| 3 | 6 | 30% | 50% | 55% | **65%** | 85% |
| 3 | 11 | 9% | 25% | 21.75% | **41.5%** | 75.25% |

- **The best first move is to rebuild B** for both batteries and both horizons.
- **The strongest result is an interaction.** At battery 2 and 11 cycles, rebuilding first costs 4.75 points under the fixed rule, and gains 2.25 points when later choices weigh the futures. Which first move is better depends on how the robot chooses afterwards.
- **Against the two fixed rules tested, weighing futures does better:** 2.15 times the better one at battery 2, 11 cycles; 1.66 times at battery 3.
- **It does not beat every fixed rule.** "Rebuild B, then charge the battery first every day" also reaches 10 of 20 at 6 cycles, tying it. With battery 3, a rule with one bit of memory ("charge first until this season's freeze has passed, then build B first") ties it at 6 cycles. At 11 cycles that rule reaches 125 of 400, against 100 for the better baseline and 166 for weighing futures (reviewer's figures). Most of the advantage can be captured by a simple rule that remembers whether the freeze has come.
- **Weighing futures is free here.** The model charges nothing for the computation or the memory, so it does not show that anticipation would be selected when it has a cost.

## Lasting for a while against lasting

The reviewer extended the seasons indefinitely (reviewer's analysis, not rechecked here):
- **With a battery of 2 or 3, extinction is certain in the long run,** even for the clairvoyant robot. With battery 2, a season that starts with freeze, ordinary, ordinary is always fatal.
- **The smallest battery from which a robot can guarantee survival in every future is 6.** It needs A+B with at least 3 stored, or A alone with 6. A robot can reach such a state from either opening choice in some histories, but neither choice guarantees it.

This matches the theory's distinction between lasting a while and persisting without end (working agreement 6).

## What this shows, and what it does not

- **Inside this world:**
  - a structure (the helper) carries future possibilities, as stored energy carries future work;
  - two different choices can lead to exactly the same state;
  - which first move is better depends on the rule used afterwards.
- **It does not show** that anticipation would be selected when it has a cost, how anticipation arises, or that any of this holds in reality. The advantage of weighing futures relies on a known seasonal make-up (exactly one freeze per season), and was not tested without it.
