# Predictive compression and the vortex

Status: a small synthetic pilot, run as planned and corrected after an adversarial review. Results in [RESULTS.md](RESULTS.md): the primary test is positive (24 of 24 seeds); the benefit comes from keeping the source rules, not from new compressions building on each other (not shown); earned income funds further computation for any learner that can compute; an efficient solver that keeps nothing wins when it can afford to compute.

The question is whether a learned, retained compression improves prediction and
makes a later, previously untrained problem cheaper to solve after learning and
maintenance costs are counted. Income must be earned by prediction, not assigned
to every newly constructed combination.

- [PLAN.md](PLAN.md): frozen design, controls and failure criteria.
- [RESULTS.md](RESULTS.md): results, controls, limits, and the review's corrections (section 7).
- [WORK_LOG.md](WORK_LOG.md): progress, implementation choices and continuation instructions.
- [scripts/pilot.py](scripts/pilot.py), [scripts/check_pilot.py](scripts/check_pilot.py), [results/study.json](results/study.json).

This is a separate companion to [PR #167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167).
It connects the [world-model compression hypothesis](../world-model/WORLD_MODEL.md#15-next-and-an-open-hypothesis)
to [paid transfer in the vortex](../network-vortex-theory/README.md).

## Where I'm unsure or disagree

The pilot's world, language, coding scheme and cost machine are assumptions.
The new tensor theorem supplies a conditional resource bound; it does not supply
the learning rule or a criterion of truth. No general or novel result is claimed.
