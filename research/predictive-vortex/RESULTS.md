# Predictive compression and paid transfer: results of the frozen pilot

9 December 2026. **Status: results of a small synthetic pilot, run as frozen in [PLAN.md](PLAN.md), corrected after an adversarial review.**
- **Code.** Committed before the first run ([scripts/pilot.py](scripts/pilot.py), commit `517d85d`).
- **Two runs.**
  - The first run is preserved in [results/study_run1.json](results/study_run1.json).
  - This text reports the second run, [results/study.json](results/study.json), which fixes two gaps in the work ledger found by the review. CI reproduces it.
  - The fixes change no endpoint, but they change some costs and the feedback figures for the rebuilt learner.
- **Exploratory controls.** Controls added after the review are reported in section 7 and labelled exploratory.
- **Open choices.** Implementation choices the plan left open are listed in [WORK_LOG.md](WORK_LOG.md).
- **Scope.** No claim about nature, science or novelty follows.

## Short answer

- **The primary test is positive.** At a budget of 128 work units per task:
  - the learner that keeps rules solves about 4 of 9 untrained tasks;
  - the learners without a dictionary, or that rebuild from the same history, solve about 0.3;
  - the required margin holds in **24 of 24** seeds (18 needed), with lower log loss.
- **What carries the benefit is keeping the three source rules, not a chain of new ones.**
  - With no new rules allowed into the dictionary, every positive result still holds: 4.0 tasks solved, 24 of 24 seeds.
  - In the primary condition, only **1 of 93** solved untrained tasks used a rule learned after the sources.
  - So the pilot does **not** show successive kept compressions each enabling the next (section 7).
- **The advantage is stored computation under a tight budget.**
  - With 4 times the budget, an efficient solver that keeps nothing solves almost all 9 tasks (8.9) and beats the retained learner (7.3).
  - At 128 it cannot afford its own elimination and solves none.
- **Keeping rules helps only where tasks share structure with them.**
  - In the world where later tasks are unrelated to the sources, keeping rules does not help.
  - On random labels nobody gains.
- **Retention fails when upkeep is high.** At 20 times the upkeep, the margin holds in 0 of 24 seeds.
- **Earned income pays for further computation, for any learner that can afford to compute. That is not specific to keeping rules.**
  - When each bit of predictive gain is credited at 4 work units, the algebraic learner goes from 1.0 to 17.7 of 18 solved tasks, in the shared **and** in the unrelated world.
  - The retained learner goes from 1.2 to 8.7, but only in the shared world, and goes bankrupt in 6 of 24 seeds.
- **The tensor prices are a valid audit with no causal role here.**

## 1. Primary test (shared world, budget 128, upkeep h = 0.1)

| Learner | Untrained tasks solved (mean of 9) | Mean log loss per task (bits, fair = 128) | Code length incl. dictionary (bits) | Episodes with budget exhausted (of 432) |
|---|---:|---:|---:|---:|
| Retained | 3.88 | 78.0 | 1549 | 247 |
| Erased | 0.33 | 124.3 | 2240 | 415 |
| Rebuilt | 0.33 | 124.3 | 2240 | 415 |
| Algebraic | 0.00 | 128.0 | 2304 | 432 |

- **The primary test.** The plan requires the retained learner to solve at least 2 more than the erased one and at least 1 more than the rebuilt one, in at least 18 of 24 seeds, with lower mean log loss. This is **met in 24 of 24 seeds**, with lower log loss.
- **Net compression (separate gate).** The code length including the dictionary is lower for the retained learner: 1549 against 2240 bits. That gate is also positive.
- **Why rebuilt equals erased here.** One rebuild by elimination costs about 190 units (declared bound 263), more than the whole budget. The rebuilt learner has the same evidence, so the retained learner's advantage is the stored result of earlier computation.

## 2. All fixed-budget conditions (mean untrained tasks solved, of 9)

| Condition | World | Retained | Erased | Rebuilt | Algebraic | Margin as in the primary test |
|---|---|---:|---:|---:|---:|---|
| B = 64, h = 0.1 | shared | 1.00 | 0.08 | 0.08 | 0.00 | 0 of 24 |
| B = 128, h = 0.1 | shared | 3.88 | 0.33 | 0.33 | 0.00 | 24 of 24 (primary) |
| B = 512, h = 0.1 | shared | 7.25 | 0.83 | 2.63 | 8.92 | 24 of 24 |
| B = 128, h = 2 | shared | 1.00 | 0.33 | 0.33 | 0.00 | 0 of 24 |
| B = 64 / 128 / 512 | unrelated | 0.04 / 0.08 / 0.92 | 0.08 / 0.38 / 0.88 | 0.08 / 0.38 / 0.13 | 0 / 0 / 8.92 | |
| B = 128, h = 2 | unrelated | 0.04 | 0.38 | 0.38 | 0.00 | |
| any | random labels | 0 | 0 | 0 | 0 | |

The margins outside the primary condition are secondary reporting, added after the first run; they are not endpoints.

**Controls:**
- **Unrelated world.** Keeping rules does not help, and at low budgets slightly hurts, because searching the dictionary costs budget.
- **Random labels.** No learner gains.
  - The retained learner accepted one wrong rule at B = 128 and one at 512. Its code length was above the fair code because of its dictionary.
  - The algebraic learner at 512 accepted 8 wrong rules, with log loss 130.7, worse than fair.
- **Repeated tasks (second pass).** The retained learner solves about as many as in the first pass: 3.83 against 3.88 at 128.

## 3. The efficient solver

At 512 the algebraic learner solves 8.92 of 9 and has by far the shortest code: 443 bits, against 833 for the retained learner. At 128 it cannot afford the elimination and solves nothing. So the retained learner's advantage holds where computing a fresh answer costs more than the budget, and disappears where it is affordable.

## 4. Feedback: can earned income pay for further learning?

The loop runs like this:
1. Common source learning.
2. A fund of 256 work units; at most 256 spent per task; no later grant; 18 tasks (both passes).
3. After each prediction is scored, each bit of predictive gain over fair coin-flipping is credited at the conversion rate, and losses are debited.

| | Retained | Erased | Rebuilt | Algebraic |
|---|---:|---:|---:|---:|
| Shared world: solved of 18, conversion 4 | 8.71 | 0.13 | 0.13 | 17.71 |
| Shared world: solved of 18, conversion 0 | 1.21 | 0.13 | 0.13 | 1.00 |
| Unrelated world: solved of 18, conversion 4 | 0.04 | 0.13 | 0.13 | 17.71 |
| Unrelated world: solved of 18, conversion 0 | 0.04 | 0.13 | 0.13 | 1.00 |
| Shared world, conversion 4: seeds bankrupt (fund < 1) | 6 of 24 | 0 | 0 | 0 |
| Shared world, conversion 4: seeds where credit repaid source learning (661 units) plus work | 18 of 24 | 0 | 0 | 24 of 24 |

- **Credit funds further computation in general.** The algebraic learner gains from credit in the unrelated world as much as in the shared one, because it infers each task afresh and only needs the budget to do so. **The first version of this file said that no learner gained from credit in the unrelated world. That was wrong** (review finding 1).
- **The retention-specific part is narrower.** The retained learner gains from credit only in the shared world, where its kept source rules apply. In 18 of 24 seeds its credit repays its source learning and its work.
- **It is fragile.** In 6 of 24 seeds it goes bankrupt: when an early task lies outside the dictionary's reach, the raw search spends nearly the whole fund and earns nothing.

## 5. Where the tensor mathematics enters

- **Exact witness (checked).** For 1 to 5 sites, applying the local map H = [[1, 1], [1, −1]] at every site to the shared-label diagonal gives twice the even-parity tensor: the relation tensor of "output = parity of inputs". Because H can be undone over the rationals, the two have equal prices. So, conditional on the preprint's theorem, a learned parity rule on inputs S with output z has price W(S ∪ {z}).
- **Audit.** For all 219 learned rules in the primary condition, the price never exceeds the cost of a tree of wires that builds the same tensor (mean 7.53 against 9.09).
- **Dependency test.** Removing the audit leaves every prediction and ledger identical. The prices are an interpretable bound here and play no causal role. This pilot does not test whether the new tensor framework constrains or explains the vortex dynamics.

## 6. What this does and does not show

**Shows, in this pilot:**
- Keeping a few rules learned from source tasks makes later, untrained tasks solvable under a tight budget, when and only when those tasks share structure with what was learned.
- The benefit is stored computation, not extra evidence, and it disappears at high upkeep.
- Income earned by scored prediction can pay for further computation. That holds for any learner that can afford to compute, so it is not evidence for retention as such.
- The main failure mode of a loop with no stopping rule: one early miss can bankrupt it.

**Does not show:**
- **Successive compressions building on each other.** That is the "bridges pay for bridges" loop. With new dictionary entries disabled, all positive results hold. Later-acquired rules were used in 1 of 93 solutions (section 7).
- **That keeping is the best strategy in general.** A solver that keeps nothing wins whenever its cost fits the budget.
- **Anything about nature or science.** The world, the language, the cost machine, the confidence, the code and the conversion rate are chosen. Shared structure is built into the positive world.
- **That the new tensor theorem is needed.** Here it is not.

## 7. Review and corrections (9 December 2026)

An adversarial review on the PR found three problems. Its author helped write the plan, so it is not an independent review either.

1. **A misreported control. Confirmed and corrected.** The unrelated-world feedback result was misstated (section 4).
2. **The compression cycle is not isolated. Confirmed.** Two exploratory controls were added after the review. They are not endpoints, and they are in `exploratory_after_review` in the output:
   - **No new dictionary entries** (source rules kept, promotion off). The primary margin still holds in 24 of 24 seeds, with 4.00 tasks solved against 3.88. With feedback, the retained learner solves 9.13 of 18 against 8.71, and repays in 18 of 24 seeds.
   - **Use of later-acquired rules.** Of 93 untrained tasks solved by the retained learner in the primary condition, 1 used a rule learned after the sources.
   - So in this pilot, new compressions do not pay for the next. Keeping them costs upkeep and search, and they are almost never reused. The positive results come from reusing the source rules and from funding further inference.
3. **Gaps in the work ledger. Confirmed and fixed.** Both were implementation bugs, fixed with a written log, and the study was rerun.
   - The rebuilt learner decided whether it could afford a rebuild by running an uncharged full elimination first. It now uses a declared bound known without solving: 263 units for 16 records. A new check confirms the bound holds.
   - Source checking was charged only one comparison. It now also pays for reading the active columns and labels, and for the XORs. Mean source learning rises from 640.6 to 660.6 units.
   - Effect: no endpoint changes. In the feedback loop the rebuilt learner now solves 0.13 tasks instead of 0.21, and never goes bankrupt.

## 8. How this relates to PR #167

- **What this pilot checks.** The simulations in PR #167 give every new combination a value per period by hand. This pilot earns income by prediction instead.
- **What it supports.** Earned income can finance further work, and keeping what was learned pays when the world reuses it and when recomputing costs more than the budget.
- **What it does not yet support.** It does not show the chain of #167's DYNAMICS.md section 6, where each new bridge enables the next. That needs a world in which later-acquired compressions are actually reused, and a test that they are.

## Where I'm unsure or disagree

Both the session that designed the pilot and the session that ran it are of the same model family, as is the reviewer. The cost machine decides the crossover between keeping and recomputing. The finding I would now rely on most is the narrowest one: kept source rules give a stored-computation advantage, only where later tasks share their structure. The broader story of compressions building on compressions is still untested, not refuted. The plan's world, with its nine tasks, gave later rules little to build on.
