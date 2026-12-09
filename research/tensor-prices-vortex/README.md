# Tensor prices and the vortex model

**Status: partial execution (8 December 2026). Task 3 is a negative gate; task 5
(the bridge and the gap) is done in a declared cost model.**

The vortex model treats its costs as free parameters. A new preprint assigns
geometric prices to placed tensors. The restricted examples here have exact
prices under its stated theorem, but **a zero price increment need not mean a
free operation**. Copying a label to a midpoint gives a concrete counterexample
to treating the increment as actual reference cost. The broader use of these
prices as lower bounds remains possible.

- [BRIEF.md](BRIEF.md): the task, in its updated version (from PR #166, merged
  into this branch): H3 marked as failing, H6 and task 5 added after this result.
- [TRANSLATION.md](TRANSLATION.md): every proposed counterpart, missing structure,
  and arbitrary modelling choice.
- [NOTE.md](NOTE.md): exact toy prices, the rank counterexample, a paid witness,
  the limits of the repetition threshold and the stop decision.
- [BRIDGE.md](BRIDGE.md): task 5. In a wire-buying model, the first site that
  combines two fields costs at least the distance between them by any route;
  after it, nearby combinations are cheap. Prices are only lower bounds.
  Section 7: in this model leaving a belief costs nothing, so a price of
  crossing (and denial) must come from lost ties.
- [CROSSING.md](CROSSING.md): task 8. In a declared accounting model, if the
  ties lost by crossing are worth more than the part of being wrong a person
  carries, not crossing is cheaper at every horizon; ties through a shared way
  of checking claims survive crossing.
- [DYNAMICS.md](DYNAMICS.md): task 6. The derived costs in a small vortex loop:
  cheap steps, a saved-up leap, a burst; waits grow with distance between
  fields; keeping the bridge passes the transfer test at low upkeep and fails
  at high upkeep. The leap needs stored slack and a long enough horizon, not a
  particular buying order; an online retention rule keeps sources only while
  they have reuse ahead. Section 6: bridges can pay for later bridges; the
  chain accelerates, levels off or slows with the spacing, and stops only
  without positive stored slack or with too short a horizon. Section 7: a
  stepping stone does not make the leap cheaper in total, but splits it into
  steps that can each be afforded and that each earn. Section 8: crossing in
  motion; without enough shared method, lock-in stops growth before the first
  bridge; late facts leave holdouts; crossing spreads once some cross.
- [SYNTHESIS.md](SYNTHESIS.md): what all of this adds to the vortex, link by
  link, with the status of each claim (proved, assumed, simulated, pilot, open)
  and the next steps in order.
- [PLAIN_VERBS.md](PLAIN_VERBS.md): every named method used here as a plain
  verb (what it changes, what stays the same), and the vortex's own verbs sorted
  by what carries them: node, edge, group or whole network.
- [OPTIMAL.md](OPTIMAL.md): the best strategy in a compact vortex, found exactly
  and written in plain verbs; where it differs from the simple rules; and a band
  where the node's own best choice and the collective best choice disagree.
- [SOURCES.md](SOURCES.md): pinned primary sources and reading limits.
- [WORK_LOG.md](WORK_LOG.md): progress, checks and where to resume on
  [PR #167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167).
- Check scripts and saved output: [check_tensor_prices.py](scripts/check_tensor_prices.py)
  ([output](results/checks.json)) and [check_bridge.py](scripts/check_bridge.py)
  ([output](results/bridge_checks.json)), and [check_crossing.py](scripts/check_crossing.py)
  ([output](results/crossing_checks.json)), and [simulate_vortex.py](scripts/simulate_vortex.py)
  ([output](results/vortex_dynamics.json)), and [simulate_cascade.py](scripts/simulate_cascade.py)
  ([output](results/cascade.json)), and [simulate_stepping_stone.py](scripts/simulate_stepping_stone.py)
  ([output](results/stepping_stone.json)), and [simulate_lockin.py](scripts/simulate_lockin.py)
  ([output](results/lockin.json)), and [optimal_strategy.py](scripts/optimal_strategy.py)
  ([output](results/optimal_strategy.json)).

From the repository root:

```bash
python research/tensor-prices-vortex/scripts/check_tensor_prices.py
python research/tensor-prices-vortex/scripts/check_bridge.py
python research/tensor-prices-vortex/scripts/check_crossing.py
python research/tensor-prices-vortex/scripts/simulate_vortex.py
python research/tensor-prices-vortex/scripts/simulate_cascade.py
python research/tensor-prices-vortex/scripts/simulate_stepping_stone.py
python research/tensor-prices-vortex/scripts/simulate_lockin.py
python research/tensor-prices-vortex/scripts/optimal_strategy.py
```

No dynamics or diversity-benefit model has been run. No Lean result is added.
The price evaluations assume the preprint's theorem; the rank obstruction is
proved directly. This is a result about the proposed bridge, not an audit of the
whole preprint or a refutation of every possible tensor-based vortex model.

Why it was written, and the author's and the assistant's views: D62 in [DIALOGUE.md](../../DIALOGUE.md).

## Where this meets informing and learning (PR #168)

[PR #168](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/168) (`research/informing-and-learning/`) compares an essay on passing information on well with the repository's account of learning: learning is about the nodes, informing about the edges. This folder models the edges. The links, each in its own model: NOTE.md's rank argument is a checked counterpart of that note's point that a relaying node cannot add information without a new input; BRIDGE.md prices targeting (a wire to whoever needs it costs its distance) and shows that targeting across fields starts with a forced leap; and CROSSING.md sets a limit on informing, since past a threshold stronger evidence does not change a choice that ties decide, while a shared way of checking claims does. Section 9 of that note has the details. Once both are merged, the link can become a relative one.

## Where this meets the predictive-vortex pilot (PR #169)

The simulations in DYNAMICS.md give every new combination a value per period by hand. [PR #169](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/169) (`research/predictive-vortex/`) replaces that with income earned by predicting hidden outcomes, in a frozen pilot. Its results, as corrected after an adversarial review: keeping the source rules makes untrained tasks solvable under a tight budget only when they share structure with them; the benefit is stored computation and disappears at high upkeep; earned income funds further computation for any learner that can compute, including one that keeps nothing; and rules learned later were almost never reused (1 of 93 solutions). So the pilot supports part of DYNAMICS.md (keeping pays with reuse and while recomputing is dear), but does **not** yet show the "bridges pay for bridges" chain of section 6 on earned income.

