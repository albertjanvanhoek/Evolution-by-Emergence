# Which changes make learning necessary?

D117 · 23 December 2026 · Working note for [#230](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/230) · [Lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/LearningNecessity.lean) · [Exhaustive check](check.py)

**Change by itself does not make learning necessary, and neither does uncertainty.** In the example below a fixed rule, or feedback without memory, is often enough. Retaining what feedback reported becomes necessary in one window: covering every need does not pay, a mistake costs more than three successes earn, and one mistake can still be afforded. The reason is that **success is silent**. The report of a mistake disappears once the mistake is corrected, so a rule that keeps nothing of it makes the same mistake again.

## The process, fixed before any rule

| Item | Choice |
| --- | --- |
| Continuing process | A stock, starting at `R ≥ 0`. The process continues while the stock is at least 0. |
| Minimum activity | One of two needs, A or B, has to be served in every episode. Upkeep is already inside the numbers below. |
| Resource limit | Serving the right need adds `f`. Serving the wrong one removes `δ > 0`. Covering both changes the stock by `g`. |
| Allowed histories | The need is A for ever, or B for ever. Nothing says which before the first action. |
| Feedback | An unmet need is reported in the next episode. A met need is silent. |
| Survival to a deadline | The stock is at least 0 at episode `T`. |
| Survival across every history | The stock is at least 0 at every episode, on both histories, under the same rule. |

The two histories look the same until the first choice between A and B. They call for different actions, and either action can be afforded on its own.

## The answer

All conditions are exact, for `R ≥ 0` and `δ > 0`. "Continues" means for ever, on both histories.

| Rule | What it uses | Continues exactly when | A rule that does it |
| --- | --- | --- | --- |
| Fixed | a clock; no reports | `g ≥ 0`, or `δ ≤ f` and `δ ≤ R` | cover both, or alternate A and B |
| Feedback, no state | the latest report | the same as fixed | cover both, or serve what was reported and otherwise A |
| Feedback and a clock | the latest report and the time | `g ≥ 0`, or `δ ≤ 3f` and `δ ≤ R` | test A, use the report, test B, use the report |
| Feedback that is retained | all reports so far | `g ≥ 0`, or `f ≥ 0` and `δ ≤ R` | keep serving the same need until told otherwise |

Lean: `blind_viable_iff`, `noState_viable_iff`, `forgetful_viable_iff`, `viable_iff`.

**The weakest condition in this example** (`learning_window_iff`). Let reports and memory together cost `m ≥ 0` per episode. A rule that pays for its memory continues, while no rule without retention does even free of that cost, exactly when

> `g < 0` and `m ≤ f` and `3f < δ` and `δ + m ≤ R`.

In words: covering everything does not pay; being right pays for the memory; a mistake costs more than three successes earn; and the reserve covers one mistake.

**What is charged.** Only the rule that retains pays for its information. The others get the clock and the reports free. That favours them, so the window is a cautious claim that retention is needed. Charging them as well could only shrink the cases in which they continue; those separate costs are not worked out here.

One retained bit is enough. It can be the present setting itself: leave it as it is until something reports a need. Retention does not require a separate store.

### With numbers

A reserve of 6, a gain of 1 when right, and −1 for covering both. Does any rule of the class continue?

| Loss from a mistake | Fixed | Feedback, no state | Feedback and a clock | Retained |
| ---: | :---: | :---: | :---: | :---: |
| 1 | yes | yes | yes | yes |
| 2–3 | no | no | yes | yes |
| 4–6 | no | no | no | yes |
| 7 | no | no | no | no |

`learning_necessity_witness` proves the cases 1, 3, 4 (with a memory cost of 1) and 7.

## What the issue asked to have narrowed

- **Where a fixed rule wins.** For this family it is *cover both* when `g ≥ 0`, and *alternate* when `δ ≤ f` and `δ ≤ R`.
- **Where feedback is enough.** For `f < δ ≤ 3f`, with `g < 0` and `δ ≤ R`, feedback and a clock are sufficient. There the claim should be about feedback, not learning.
- **Feedback alone adds nothing here.** Without a clock or any state it continues in exactly the same cases as a fixed rule.

## Weaken one premise and the necessity goes

| Premise weakened | What happens | Lean |
| --- | --- | --- |
| The need is known in advance | A constant rule is enough when `f ≥ 0` | `known_need_needs_no_feedback` |
| Covering both pays, `g ≥ 0` | A fixed rule is enough | `coverBoth_viable` |
| Success is reported too | Feedback with no state is enough when `f ≥ 0` and `δ ≤ R` | `audible_noState_viable` |
| One mistake is not affordable, `δ > R`, with `g < 0` | No rule continues, whatever it retains | `first_mistake_must_be_affordable` |
| The need may change in every episode, with `g < 0` | Every rule fails on some history, whatever it retains | `open_world_defeats_all` |

The first and last rows bound the claim from two sides. A world that is known needs no learning. A world that can change in every episode, and answers only afterwards, defeats it. Learning helps where the world is not known in advance **and** holds still long enough for a lesson to be used.

## A deadline proves little

If the reserve covers a mistake in every episode, `T·δ ≤ R`, any rule reaches `T` on any history, provided `f` and `g` are each at least `−δ` (`deadline_needs_no_learning`). In the window above, a rule that retains nothing has failed on one of the two histories by episode `4R + 1` (from `forgetful_fails_by`). Watching for fewer episodes than that need not show the difference.

## What it does and does not say

- **"Learning" here means retaining what feedback reported.** The learner's rule is itself fixed in advance. For any family of histories declared beforehand, a rule that uses everything reported so far is still a fixed rule. This example therefore does not show that a system must be able to revise its own rules, and no example of this form can.
- **The 1 and the 3 belong to this example.** They follow from two needs and from reports that arrive one episode later. The general point is the order of the classes and the reason for it.
- **Close to arithmetic.** The upper bounds are counting arguments. The content is in the setting.
- **Not covered:** random choice, noisy or delayed reports, a cap on the stock, more than two needs, and needs that change now and then.
- **No real system has been shown to meet these premises.**

### Beside the core

[CORE.md](../../CORE.md), step 4, says that a configuration which follows reliable feedback stays in step. There the evidence arrives in time for the action. Here it arrives afterwards, which is why retention matters and why `open_world_defeats_all` does not contradict that step. The core is unchanged.

[Prediction E1](../../PREDICTIONS.md) says that a sealed arrangement can last while the world holds still. This example adds a separate case: a fixed rule can also last without knowing which world it is in, if covering everything pays or if mistakes are cheap.

## Earlier lemmas

| Lemma | Use |
| --- | --- |
| `ExistenceLemmas.buffer` | The stock is defined with it |
| `ExistenceLemmas.late_response_cannot_save` | Used in `no_gain_fails` and `open_world_defeats_all` |
| `ExistenceLemmas.same_observations_same_action`, `no_policy_safe_for_both` | The same idea for one moment; not imported. Here a wrong first action is allowed and paid for |
| `ModelsForActing.suffices_iff` | Which distinctions a decision needs, without time or a stock; not imported |
| `ListeningCost.listening_pays_iff` | When given feedback is worth its cost; not imported. It counts misfits and does not ask what causes them |
| `AdaptivePersistence.sealed_configuration_does_not_persist` | A fixed fit fails in some future of a world that can move anywhere and stay there; not imported |

## Nearest prior work

The ingredients are known. The learner's rule is win-stay, lose-shift, which later papers trace to Robbins (1952). Choosing between two options with limited memory was studied by [Cover and Hellman (1970)](https://isl.stanford.edu/~cover/papers/transIT/0185cove.pdf) and, before them, [Smith and Pyke (1965)](https://doi.org/10.1214/aoms/1177699897). Acting on the present observation alone when the state is hidden was studied by [Singh, Jaakkola and Jordan (1994)](https://web.eecs.umich.edu/~baveja/Papers/ML94.pdf). Those pages were seen only as abstracts or opening passages, and Robbins only through later citations. No literature audit was done. Treat this as a small worked case and not as a new result.

## Check it

```bash
python3 research/learning-necessity/check.py --check
```

The script does not use the proofs. For 3,920 combinations of rule class and parameters it searches all rules of the class up to episode `4R + 2` and compares the outcome with the conditions above. There are no mismatches. A finite search cannot show that a process continues for ever; the Lean file does that part.

## What the linked questions can use

- **[#231](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/231), costs across scales:** the process that has to renew itself, its horizon, and the four numbers `R`, `f`, `δ`, `g`, plus the cost of memory `m`.
- **[#240](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/240), other domains:** a prediction to test. Look for retention where success is silent, covering everything is too costly, and a repeated mistake is expensive but survivable.
- **Next:** needs that change now and then. How long must a need hold still for a lesson to pay for itself?
