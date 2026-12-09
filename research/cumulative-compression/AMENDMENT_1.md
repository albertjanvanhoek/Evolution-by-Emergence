# Amendment 1 (committed before any study run)

9 December 2026. Written after a smoke test on seed 999, which is outside the study seeds 100 to 123, and **before any run on the study seeds.** Following PLAN.md section 7, the results affected by this amendment are **exploratory**. The primary endpoint is unchanged and is reported first.

## 1. An added exploratory budget: B = 256

**What the smoke test showed** (seed 999, composed world):
- At the primary budget B = 128, no learner can acquire a new rule.
  - Fresh tasks are not built from the source rules, so the dictionary stage finds nothing.
  - Raw search runs out of budget before reaching most masks.
  - Elimination costs about 137 units, which with prediction and upkeep does not fit.
- So at B = 128 the growing learner has nothing to grow from, and the primary test can fail for a structural reason, not because of the mechanism.
- At B = 256 on that seed:
  - the growing learner solved 3 reuse tasks against 1 for the fixed one, and used rules it had learned later 4 times;
  - the strong solver, which can afford elimination at this budget, solved all 8.

**Amendment.** Run every condition also at B = 256, with h = 0.1 and h = 2. Compute the same margin and the same causal-removal test there.
- These results are exploratory. The verdict at B = 128 remains the primary result and is reported first, whatever it is.
- No other budget is added, and none will be added after seeing study results.

## 2. The benchmark is simplified

PLAN.md promised an exact posterior over every construction consistent with the observations. Exact Bayes over the full task grammar (task types, order constraints, parents) is heavier than the plan assumed. The benchmark instead uses a declared simplification:

- **Earlier tasks.** Each earlier task's rule is taken as known when its 80 observations determine it uniquely; otherwise it is left out.
- **Task types.** The prior on the current task's type is the overall share of each type among later tasks: reuse 8, fresh 8, decoy 2, post-change 4, with post-change allowed only from task 17 on. Order constraints and the identity of earlier tasks' types are ignored.
- **Within each type, enumerated exactly:**
  - reuse: an earlier recovered rule XOR one of 12 modifiers (four base rules, averaged over the 3 possible completions of the hidden pairs, or one input bit);
  - fresh: uniform weight 2 to 5, then a uniform mask;
  - decoy: A of weight 2 or 3, M non-zero, with the fitting inputs in M's kernel;
  - post-change: the four templates, with the new pair unknown.
- **Predictive probabilities** are kept between 2⁻¹⁰ and 1 − 2⁻¹⁰.

The benchmark is therefore an **approximate, evidence-limited reference**, reported as exploratory and not as the exact bound the plan described.

## Nothing else changes

The world, learners, costs, primary endpoint, failure criterion, resource loop and tensor check are as in PLAN.md.
