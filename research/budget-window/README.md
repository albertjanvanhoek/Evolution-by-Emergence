# Is there a budget where newly kept rules pay? A map for PR #170

**D67 · Exploratory re-analysis · 13 December 2026**

[PR #170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170) tested whether a rule learned and kept by a learner makes a later task solvable. Its verdict was "not demonstrated". Its results said the budgets "mostly missed" the narrow window in which kept rules could beat both a fixed library and a learner that computes from scratch. This folder asks: does that window exist, where is it, and would any budget in it have passed?

The frozen study, its code and its verdict are unchanged.

## Short answer

The window exists, but no budget in it passes #170's criterion. In this world the limit comes from the world itself, not from the budgets chosen.

| Question | Finding | Limit |
|---|---|---|
| Where is the window? | Between 88 and 192 work units per task. At 196 the strong solver can afford elimination and solves 7.98 of 8 reuse tasks. Above that, kept rules never beat it. | One world (8-bit parity rules) with its declared costs. |
| How large is the effect inside it? | At most 0.77 extra reuse tasks per seed, all through rules learned after the sources. | Averaged over 48 seeds. Most seeds gain nothing. |
| Is the effect caused by the kept rule? | In 312 of 339 window cases (92%), the task fails when that rule is removed. | Removal test as in #170's plan, one task at a time. |
| Is it reuse, or noise? | The same count peaks at 0.21 in the unrelated world, 0.17 on fresh tasks and 0.21 with high upkeep (h = 2). | Controls are those of #170. |
| Would any budget pass? | No. The criterion needs a lead of 2 reuse tasks in 75% of seeds (36 of 48). The best is 9 of 48 against both other learners, and 17 of 48 against the fixed library alone. On #170's own seeds: 3 of 24 and 7 of 24. | Budgets from 8 to 600 in steps of 4. |

![Budget window](budget_window.png)

(a) Reuse tasks solved by each learner. (b) Tasks per seed solved only by the growing library, through a rule learned after the sources, with three controls. (c) Code length per reuse task: rule bits plus forecast bits (64 bits is a coin flip). (d) Seeds in which the growing library leads by 2 or more tasks, against the 36 of 48 the criterion requires. The shaded band marks budgets with any case solved only by the growing library. The dashed line is B = 196, the first budget at which elimination is affordable (declared bound 179 plus 15 for forecasting). 48 design seeds, composed world, upkeep h = 0.1 unless stated.

## What this means

#170 did not fail only because of its budget choices. Its frozen budget of 128 lay in the lower part of the window, and even the best budget falls well short. Kept rules can only matter below the cost of computing from scratch, and there they buy less than one task in eight.

A follow-up would need a world where computing from scratch costs much more than combining kept rules, for example more inputs, fewer labelled records or noisy labels. That is a hypothesis. It has not been tested here.

## A view in terms of epiplexity

[Finzi et al. (2026)](https://arxiv.org/abs/2601.03220) define epiplexity as the length of the program that best compresses data within a time bound, and time-bounded entropy as the remaining code length of the data. Panel (c) is a learner-relative analogue: the time bound is the budget, and the program is the rule each learner finds. For the strong solver a reuse task looks like noise (64 bits) until B = 196 and then drops to 15.1 bits. At B = 188 the growing library shortens it from 55.3 bits (fixed library) to 52.6, about 3 bits out of 64. This is an analogy, not the paper's estimator: each learner searches a fixed family of rules, not all programs.

## A bug found in #170's code

`make_world(217, "unrelated")` never returns. In seed 217 one reuse task has the mask of all eight inputs. The unrelated world replaces it with an unused mask of the same weight, and only one mask has weight 8, so the loop never ends. Seeds 100 to 123 are not affected, so #170's results stand. This analysis leaves seed 217 out and uses seeds 200 to 248. A fix belongs in #170 and is the author's call.

## How it was done

- `window_map.py` runs #170's `cumulative.py` (commit [`d0483ca`](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/d0483ca195ce3c227ec6cdc3358e709f26277814/research/cumulative-compression/scripts/cumulative.py)), unchanged, for the growing library, the fixed library and the strong solver.
- **Budgets:** 8 to 600 in steps of 4.
- **Seeds:** 48 new design seeds (200 to 248, without 217), so the frozen seeds choose nothing. The frozen seeds 100 to 123 are run as a replicate.
- **Conditions:** the composed and unrelated worlds, upkeep h = 0.1 and 2.
- **Check:** the same code reproduces #170's `study.json` exactly at B = 128, 256 and 512, for example 1.0417, 0.9583 and 0 reuse tasks solved at B = 128 for growing, fixed and strong.
- **Run:** `python3 window_map.py /path/to/cumulative.py --figure` takes about 5 minutes and rewrites the four tables and the figure. It needs pandas, numpy and matplotlib.

## Files

- `window_by_budget_reuse.csv`: for each seed set, world, upkeep and budget, the mean reuse tasks solved per learner, the cases solved only by the growing library, and the seeds meeting each margin.
- `window_by_budget_fresh.csv`: the same for fresh tasks.
- `code_length_by_budget_reuse.csv`: mean code length per reuse task, split into rule bits and forecast bits.
- `window_cases_removal_test.csv`: every window case, and whether it fails without the rule learned after the sources.

## Where I'm unsure or disagree

- **This is one world.** It shows that the window is narrow in #170's world. It does not show that kept methods never pay. The point of a follow-up would be a world where they could.
- **The criterion was not designed for a budget sweep.** Scanning 149 budgets and taking the best is generous to the growing library. Even so, no budget passes, so the generosity does not change the conclusion. A positive result found this way would need a fresh, frozen test.
- **The epiplexity link is an analogy.** I read the paper's definition and estimators through a page-fetch tool, not in full. The mapping from budget to time bound and from rule to program is mine, not the paper's.
- **The suggested next world is untested.** Making computation from scratch costlier should widen the window. That follows from the costs, but it has not been run.
