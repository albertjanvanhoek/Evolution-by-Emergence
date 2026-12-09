# Cumulative compression: does a newly learned method open a new task?

**Status: run once as frozen (with Amendment 1, committed before the run). Verdict on the decisive criterion: not demonstrated.** See [RESULTS.md](RESULTS.md).

The [predictive-vortex pilot](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/169) showed that kept source rules pay under a tight budget, but not that rules learned later make further tasks solvable (1 of 93 solutions used one). This folder plans the test of that missing step: whether a newly retained compression makes another, previously inaccessible task solvable after all costs are paid.

- [PLAN.md](PLAN.md): world, actions and costs, learners, endpoints, the decisive failure criterion, the resource loop, the job of the tensor mathematics, and scope.
- [AMENDMENT_1.md](AMENDMENT_1.md): an exploratory budget and a simplified benchmark, committed before the run.
- [RESULTS.md](RESULTS.md): the decisive criterion first, then what did happen.
- [WORK_LOG.md](WORK_LOG.md): progress, implementation choices, continuation.
- [scripts/cumulative.py](scripts/cumulative.py), [scripts/check_cumulative.py](scripts/check_cumulative.py), [results/study.json](results/study.json).

Decisive failure criterion (the author's words): "If the fixed initial dictionary performs just as well, we have not demonstrated cumulative expansion through newly retained compressions."
