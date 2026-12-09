# Does a newly learned compression make another task solvable? Results

9 December 2026. **Status: the frozen plan ([PLAN.md](PLAN.md)), with [AMENDMENT_1.md](AMENDMENT_1.md) committed before the run, run once on seeds 100 to 123.**
- **Code.** Committed before the run (`c8cf031`); output in [results/study.json](results/study.json), which CI reproduces.
- **Choices.** Implementation choices are listed in [WORK_LOG.md](WORK_LOG.md).
- **Scope.** No claim about nature, science or novelty follows.

## The decisive criterion first

> "If the fixed initial dictionary performs just as well, we have not demonstrated cumulative expansion through newly retained compressions."

**It performs just as well. Verdict: not demonstrated.**

| | Seeds where Growing solves at least 2 more reuse tasks than Fixed (18 of 24 needed) | Mean difference (reuse tasks, of 8) | Verdict |
|---|---:|---:|---|
| **Primary: B = 128, h = 0.1** | **0 of 24** | **0.08** | **not demonstrated** |
| Exploratory (Amendment 1): B = 256, h = 0.1 | 3 of 24 | 0.38 | not demonstrated |
| Exploratory (Amendment 1): B = 256, h = 2 | 2 of 24 | 0.08 | not demonstrated |
| Secondary: B = 512, h = 0.1 | 5 of 24 | 0.79 | (would fail) |
| Secondary: B = 512, h = 2 | 5 of 24 | 0.04 | (would fail) |

## What did happen

**1. When a newly learned rule is used, it matters.** In the rare cases where Growing solved a reuse task that Fixed did not, the causal-removal test was run: the later-acquired rule Growing used was taken away, and the task was rerun.

| Condition | Cases | Task fails without the later rule |
|---|---:|---:|
| B = 128, h = 0.1 | 4 | 3 |
| B = 256, h = 0.1 (exploratory) | 21 | 16 |
| B = 256, h = 2 (exploratory) | 16 | 13 |

So the mechanism exists: a new compression can open a task that was out of reach. But it happens too rarely to make Growing beat Fixed. Most of the time a new rule costs search time and upkeep, and opens nothing.

**2. A competent alternative makes it unnecessary.** Elimination on a task's 16 labelled examples costs about 137 work units (declared bound 179).

| Reuse tasks solved, of 8 (composed world) | Growing | Fixed | Reconstruction | Strong solver |
|---|---:|---:|---:|---:|
| B = 128 | 1.04 | 0.96 | 1.33 | 0.00 |
| B = 256 | 2.92 | 2.54 | 1.29 | 7.92 |
| B = 512 | 5.25 | 4.46 | 0.96 | 7.92 |

- At 128, the strong solver cannot afford elimination and solves nothing. Nor can anyone else learn much.
- From 256 on, it solves almost everything without keeping anything, and has the shortest code: 431 bits, against 1224 for Growing at 256.
- **The window in which a learner can learn new rules but cannot simply compute each answer afresh is narrow in this world, and the plan's budgets mostly missed it.** That is the main finding.

**3. Growth costs something everywhere else.**
- **Fresh tasks.** Growing solves fewer fresh tasks than Fixed: 0.75 against 0.88 at 128, and 2.50 against 2.92 at 256. Its larger dictionary costs search and upkeep.
- **Unrelated world.** Growing does worse than Fixed at every budget (3.88 against 4.33 reuse-slot tasks at 512).
- **Post-change tasks.** Growing does about the same as Fixed or worse.
- **No accounting error behind it.** With new entries disabled, Growing reproduces Fixed exactly, as it should.

**4. Wrong promotions: none.** Growing promoted 47, 155 and 294 rules over 24 seeds at budgets 128, 256 and 512. Every one was the true rule of its task: the decoys never passed the forecast test. It released 28, 80 and 145, by disuse or after a failed prediction.

**5. Random labels: no learner gains anything.** Every learner solved 0.

## The resource loop

The fund starts at 256 and each task may spend half of it. Credit is 4 units per bit of predictive gain.

| Solved, of 22 later tasks | Credit on | Credit off |
|---|---:|---:|
| Growing | 0.46 | 0.21 |
| Fixed | 0.46 | 0.25 |
| Strong solver | 0.00 | 0.00 |

- **The loop never takes off.** Half the fund (128 at most) is too little to learn anything new. So almost nothing is earned, and Growing and Fixed run down their funds in all 24 seeds. The strong solver can never afford elimination at that budget, so it spends nothing and earns nothing.
- **The interaction** (whether growth makes earned resources more productive) is positive in 1 of 24 seeds, with a mean of 0.04 tasks.
- This is the poverty trap of the optimal-strategy work in PR #167, in another form: without a surplus to learn from, there is nothing to earn from, and so no surplus.

## Evidence-limited benchmark (exploratory, Amendment 1)

With the simplified posterior over the task grammar, and no budget limit, a reference that uses only the observations solves:
- **composed world:** all 8 reuse, 8 fresh and 4 post-change tasks, with a mean of 8.9 bits per task against 64 for a fair coin;
- **unrelated world:** 7.7 reuse-slot tasks.

So the evidence is enough to solve these tasks. What limits the learners is the cost of using it, not the information available.

## The tensor mathematics

- **Constructions checked.** Growing made 47 constructions from kept rules in the primary condition (pairs, or entry XOR input). For each, the tensor-price lower bound was compared with a simpler bound: some link must reach the new output, so the cost is at least the distance from the new output to the nearest site of the kept rules.
- **Result.** The tensor bound was tighter in **3 of 47** cases (mean 7.8 against 10.4). It is mostly the weaker bound here.
- **Dependency test.** Removing the tensor computations leaves every prediction and ledger identical.
- **Conclusion.** In this world the new mathematics adds almost nothing as a resource bound, as the plan allowed for.

## What this shows and does not show

**Shows, in this world:**
- A newly learned compression can make a task solvable that was not: removing it makes the task fail in most such cases.
- But this happens too rarely, under the budgets tested, to make a growing dictionary beat a fixed one. Keeping new rules costs search and upkeep everywhere else.
- From the budget at which new rules become learnable, a solver that keeps nothing and computes afresh solves almost everything.
- Closing the resource loop does not help when each task's share of the fund is too small to learn from.

**Does not show:**
- **That cumulative compression cannot work.** This world, this search order, this release rule and these budgets leave a narrow window for it. A world where learning a new method is possible but recomputing it each time is not would test it more fairly. The same goes for a learner that does not spend its budget searching combinations before it can infer.
- **Anything about nature or science.**

## What a fairer next test would need

These are proposals only. Any of them would need a new frozen plan.
1. **Make recomputing expensive relative to reusing.** Use larger tasks, where elimination costs far more than reusing a kept rule, while reuse tasks stay cheap to build from kept rules.
2. **Separate the budget for learning from the budget for answering.** Let surplus be saved and spent on learning when there is enough, as in the optimal-strategy work. Learning that is affordable only sometimes is where keeping should pay.
3. **Search order.** Try inference before dictionary combinations when the dictionary is large, so that growth does not crowd out learning.

## Where I'm unsure or disagree

- **The failure is clear, and I would not soften it.** The decisive criterion is met at every budget tested.
- **The diagnosis is my reading.** That the window is narrow is supported by the numbers above, but it was not itself a test.
- **The amendment helped the hypothesis and still did not save it.** It added B = 256, which gave the mechanism its best chance.
- **This is not an independent review.** Everything (plan, implementation, run, report) was done by one model family, with no outside reader.
