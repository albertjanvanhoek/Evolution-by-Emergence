# Predictive compression and paid transfer: results of the frozen pilot

8 December 2026. **Status: results of a small synthetic pilot, run once as frozen in [PLAN.md](PLAN.md).** Code committed before the run ([scripts/pilot.py](scripts/pilot.py), commit `517d85d`); all numbers from [results/study.json](results/study.json), which CI reproduces. Implementation choices the plan left open are listed in [WORK_LOG.md](WORK_LOG.md). No claim about nature, science or novelty follows.

## Short answer

- **The primary test is positive.** At a budget of 128 work units per task, the learner that keeps learned rules solves about 4 of 9 untrained tasks; the learner without a dictionary and the one that rebuilds from the same history solve about 0.3. The margin the plan requires holds in **24 of 24** seeds (18 needed), with lower log loss.
- **The advantage is stored computation under a tight budget, not better learning.** With 4 times the budget, the efficient algebraic solver, which keeps nothing, solves almost all 9 tasks (8.9) and beats the retained learner (7.3). At 128 it cannot afford its own elimination and solves none.
- **The benefit is tied to shared structure.** In the world where later tasks are unrelated to the sources, keeping rules does not help (0.08 against 0.38 solved). On random labels nobody gains.
- **Retention fails when upkeep is high.** At an upkeep 20 times higher, the retained learner falls to 1 of 9 and the required margin holds in 0 of 24 seeds.
- **Earned income can pay for further learning.** When each bit of predictive gain is credited at 4 work units, the retained learner solves 8.7 of 18 tasks instead of 1.2 without credit, and repays its source learning and work in 18 of 24 seeds. But it goes bankrupt in 6 of 24, and the algebraic solver does better (17.7 of 18, never bankrupt).
- **The tensor prices are a valid audit but play no causal role here.** Every learned rule's price stays below its wire construction bound, and removing the audit changes nothing, as the plan expected.

## 1. Primary test (shared world, budget 128, upkeep h = 0.1)

| Learner | Untrained tasks solved (mean of 9) | Mean log loss per task (bits, fair = 128) | Code length incl. dictionary (bits) | Episodes with budget exhausted (of 432) |
|---|---:|---:|---:|---:|
| Retained | 3.88 | 78.0 | 1549 | 247 |
| Erased | 0.33 | 124.3 | 2240 | 415 |
| Rebuilt | 0.33 | 124.3 | 2240 | 415 |
| Algebraic | 0.00 | 128.0 | 2304 | 432 |

- Required: retained solves at least 2 more than erased and at least 1 more than rebuilt in at least 18 of 24 seeds, with lower mean log loss. **Met in 24 of 24 seeds** (retained solved 3 to 5 per seed), with lower log loss. **Primary retained-transfer test: positive.**
- **Net compression (separate gate):** the dictionary-inclusive code length is lower for the retained learner (1549 against 2240 bits). Positive here.
- The rebuilt learner equals the erased one at this budget because one rebuild by elimination costs about 196 units, more than the whole budget. So the retained learner's advantage is the stored result of earlier computation, not extra evidence: the rebuilt learner has the same evidence.

## 2. All fixed-budget conditions (mean untrained tasks solved, of 9)

| Condition | World | Retained | Erased | Rebuilt | Algebraic | Margin as in the primary test |
|---|---|---:|---:|---:|---:|---|
| B = 64, h = 0.1 | shared | 1.00 | 0.08 | 0.08 | 0.00 | 0 of 24 |
| B = 128, h = 0.1 | shared | 3.88 | 0.33 | 0.33 | 0.00 | 24 of 24 (primary) |
| B = 512, h = 0.1 | shared | 7.25 | 0.83 | 2.62 | 8.92 | 24 of 24 |
| B = 128, h = 2 | shared | 1.00 | 0.33 | 0.33 | 0.00 | 0 of 24 |
| B = 64 / 128 / 512 | unrelated | 0.04 / 0.08 / 0.92 | 0.08 / 0.38 / 0.88 | 0.08 / 0.38 / 0.12 | 0 / 0 / 8.92 | |
| B = 128, h = 2 | unrelated | 0.04 | 0.38 | 0.38 | 0.00 | |
| any | random labels | 0 | 0 | 0 | 0 | |

The margins outside the primary condition were added to the output after the run, as secondary reporting (WORK_LOG.md); they are not endpoints.

**Controls:**
- **Unrelated world:** keeping rules does not help, and at low budgets slightly hurts, because searching the dictionary costs budget. The benefit in the shared world is not mere retention.
- **Random labels:** no learner gains. The retained learner accepted one wrong rule at B = 128 and one at 512, and its code length was higher than the fair code because of its dictionary. The algebraic learner at 512 accepted 8 wrong rules on random labels, with log loss 130.7, worse than fair. No fictitious predictive gain.
- **Repeated tasks (second pass):** the retained learner solves about as many as in the first pass (3.83 against 3.88 at 128; 7.50 against 7.25 at 512). Promoted rules make some repeats cheap, but a larger dictionary also costs more to search and keep.

## 3. The efficient solver

At 512 the algebraic learner solves 8.92 of 9 and has by far the shortest code (443 bits against 833 for the retained learner). At 128 it cannot afford the elimination (about 196 units plus prediction) and solves nothing. So the retained learner's advantage holds where computing a fresh answer is too expensive for the budget, and disappears where it is affordable. As the plan says, matching or losing to an efficient solver limits the claim to the declared search procedure.

## 4. Feedback: can earned income pay for further learning?

Common source learning, then a fund of 256 work units, at most 256 spent per task, no later grant, 18 tasks (both passes). After each prediction is scored, each bit of predictive gain over fair coin-flipping is credited at the conversion rate; losses are debited.

| Shared world | Retained | Erased | Rebuilt | Algebraic |
|---|---:|---:|---:|---:|
| Tasks solved of 18, conversion 4 | 8.71 | 0.13 | 0.21 | 17.71 |
| Tasks solved of 18, conversion 0 | 1.21 | 0.13 | 0.21 | 1.00 |
| Seeds bankrupt (fund < 1), conversion 4 | 6 of 24 | 0 | 2 | 0 |
| Seeds where credit repaid source learning plus work, conversion 4 | 18 of 24 | 0 | 0 | 24 of 24 |
| Mean final fund, conversion 4 | 2054 | 1.8 | 2.6 | 4695 |

- **The feedback gate is positive for the retained learner:** with credit it solves 8.7 tasks instead of 1.2, and in 18 of 24 seeds its earned credit repays both its source learning (about 641 units) and its work.
- **But it is fragile.** In 6 of 24 seeds it goes bankrupt: when an early task lies outside the dictionary's reach, the raw search spends nearly the whole fund and earns nothing, and there is no later grant. This failure was seen in the smoke test and kept, as the plan has no stopping rule.
- **The algebraic learner does better here,** because 256 units is enough for its elimination: it solves 17.7 of 18 and never goes bankrupt.
- In the unrelated and random worlds no learner's credit makes extra tasks solvable (0.04 or fewer for the retained learner).

## 5. Where the tensor mathematics enters

- **Exact witness (checked):** applying the local map H = [[1, 1], [1, −1]] at every site to the shared-label diagonal gives twice the even-parity tensor, which is the relation tensor of "output = parity of inputs", for 1 to 5 sites. Since H is invertible over the rationals, prices of the two are equal, so, conditional on the preprint's theorem, a learned parity rule on inputs S with output z has price W(S ∪ {z}).
- **Audit (219 learned rules, primary condition):** the price never exceeds the cost of a tree of wires that builds the same tensor (mean 7.53 against 9.09).
- **Dependency test:** removing the price audit leaves every prediction and every ledger identical. As the plan expected, the prices are an interpretable bound here and play no causal role. A genuinely necessary role for the new theorem would need a richer example.

## 6. What this does and does not show

**Shows, in this pilot:** a learned compression, kept at a cost, makes untrained tasks solvable under a tight budget when, and only when, the tasks share structure with what was learned; the benefit comes from stored computation, not extra evidence; it disappears when upkeep is high; and income earned by scored prediction can pay for further learning, sometimes. It also shows the main failure mode of a loop with no stopping rule: one early miss can bankrupt it.

**Does not show:**
- that keeping compressions is the best strategy in general: an efficient solver that keeps nothing wins whenever its cost fits the budget;
- anything about nature or science: the world, the language (parity rules), the cost machine, the confidence, the code and the conversion rate are all chosen, and shared structure is built into the positive world;
- that the new tensor theorem is needed: here it is not.

## 7. How this relates to PR #167

The simulations in PR #167 gave every new combination a value per period by hand. This pilot replaces that with income earned by prediction against hidden outcomes, and finds that the "bridges pay for bridges" loop can run on earned income, with the same conditions as there: enough stored resource, positive net return, and a budget that does not run out on an early miss. It adds a condition #167 did not have: the advantage of keeping depends on what fresh computation costs.

## Where I'm unsure or disagree

This pilot was designed by one assistant and run by another of the same family, so it is not an independent review. The parity world is favourable to exact analysis. The cost machine decides who wins, and the decisive numbers (elimination at about 196 units against budgets of 128 and 512) follow from the declared operation counts. A different, equally reasonable cost machine could move the crossover between the retained and algebraic learners. The result I would rely on most is the pattern across controls: no benefit in the unrelated or random worlds, and a benefit that depends on shared structure and on what recomputation costs.
