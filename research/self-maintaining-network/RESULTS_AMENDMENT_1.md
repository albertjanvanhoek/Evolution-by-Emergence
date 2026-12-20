# Results of Amendment 1: does paying for itself change what the network can reach?

**Plan:** [AMENDMENT_1.md](AMENDMENT_1.md), committed before the run. **Code:** [amendment.py](amendment.py), committed before the run. It reuses `simulate.py` unchanged. Its runner reproduces `simulate.run_dynamics` exactly when given the original settings: checked on S1 and L1, fixed and changing, before the study (`python amendment.py --check`).

**Run:** one run, 1,080 training runs and 298 payoff runs, 118 seconds. Raw output: `amendment_results.json`; one row per graph, energy, exponent, job and arm: `amendment_summary.csv`.

**Not independent.** The assistant that wrote the brief and reviewed the first run designed, ran and reported this amendment, including its predictions. A reader from another model family should check it.

## In short

- **Paying for itself decides whether the network lives.** Near the edge it makes the network thinner. It hardly changes which links the network keeps.
- **Which links it keeps, and so its reach, is set by the growth rule.** A rule that favours busy links prunes to a tree under one job. A rule that grows links in proportion to flow, or less, keeps loops and reach, whether or not upkeep is paid.
- **A changing world is dearer to live in.** The same self-paying network needs more energy to survive switching demand than one fixed job.
- **Kept structure paid for itself in one case only:** the large grid with growth in proportion to flow, by 1 to 3%. With the original rule it never did, and it was often a liability.

## Against the predictions

**Prediction 1, binding. Partly held.** Share of time the paid balance sits at its cap, among networks that survive (after time 10):

| m (energy / threshold) | 1.05 | 1.15 | 1.3 | 1.6 | 2.0 |
|---|---|---|---|---|---|
| all graphs | 12% | 47% | 76% | 86% | 90% |
| L1 | 7% | 7% | 65% | 40% | 81% |

Below its cap more than half the time at m ≤ 1.15: held. At its cap more than 90% of the time at m ≥ 1.6: failed at 1.6 (86%; L1 40%), held at 2.0 (90%).

**Prediction 2, paying matters only where it binds. Held, but mostly through survival.** Cells (graph × exponent × job) in which paid and free differ by the frozen rule:

| m | 1.05 | 1.15 | 1.3 | 1.6 | 2.0 |
|---|---|---|---|---|---|
| differing cells, of 24 | 13 | 10 | 8 | 4 | 0 |

In every differing cell the paid network had less held-out reach (35 of 35) and, where loops differed, fewer loops (25 of 25). But the free arm never dies, because rebuilding costs nothing. Most differences are a paid network that died. Among the 435 of 540 seed runs in which both arms survived:
- loops were almost the same: on average 0.01 fewer for paid at m = 1.05, and none fewer at 1.3;
- the median ratio of held-out conductance, paid over free, was 0.82 at m = 1.05, 0.97 at 1.15, and 1.00 from 1.3 on;
- the clearest loss of loops among survivors: L1, growth ∝ |Q|^0.8, changing world, m = 1.6, 68 loops against 74.

**Prediction 3, the exponent. Held, with one exception.** Loops under one fixed job, free arm (the same at m = 1.05 and m = 2.0):

| growth ∝ \|Q\|^k | S1 | S2 | S3 | L1 |
|---|---|---|---|---|
| k = 4/3 (first run) | 0 | 0 | 0 | 0 |
| k = 1 | 2 | 3 | 0 | 25 |
| k = 0.8 | 2 | 3 | 6 | 41 |

S3 at k = 1 pruned, against the prediction. With enough energy (m = 2.0) the paid arm gives the same loops.

**Prediction 4, payoff with the original rule. Held.** At k = 4/3 the retained network beat both fresh starts in net energy in 0 of 12 cells (graph × energy). It often could not serve the new pair at all, while the fresh starts always could. Survival on the new pair, retained:
- S2: 0 of 5 seeds at every energy;
- S1: 3 of 5;
- L1: 2 of 3 at m = 1.6 and 2.0.

## Against the failure criteria

- **F1, paying never changes reach: not triggered.** Paying changes reach near the threshold, mostly by ending the network and otherwise by thinning it. It barely changes its shape.
- **F2, kept structure never pays: not triggered, narrowly.** In 2 of 24 cells (L1, k = 1, m = 1.6 and 2.0) the retained network had more net energy than both fresh starts, in all 3 seeds each. The margin was 9 to 22 units out of about 750 to 1,090 (1 to 3%). On S1 and S2 at k = 1 the retained network did worse than fresh by about 15 units.
- **F3, pruning regardless of the exponent: not triggered.** The review's exponent check stands.
- **F4, only the small graphs: not triggered.** L1 shows the same pattern: death near the threshold, thinning, and some loss of loops at k = 0.8.

## Also seen (not predicted)

**The changing world is dearer to live in.** Survival of the paid arm:

| | m = 1.05 | 1.15 | 1.3 | 1.6 | 2.0 |
|---|---|---|---|---|---|
| S3, fixed job | 33% | 67% | 100% | 100% | 100% |
| S3, changing | 0% | 0% | 0% | 0% | 100% |
| L1, fixed job | 67% | 100% | 100% | 100% | 100% |
| L1, changing | 0% | 0% | 0% | 100% | 100% |

On L1, part of this is distance: some trained pairs are 14 steps apart against 10 for the fixed job, which puts their threshold at 1.4 times the fixed job's. On S3 every trained pair is 2 steps apart through the centre, like the fixed job. So there the extra cost comes from the switching itself: links built for one pair wear while another is served. S1 and S2 survived the changing world at every energy.

## Plain reading

In this model, having to remake yourself from your own earnings is a matter of life and death, not of shape. Near the edge it kills or thins the network. Away from the edge the network looks the same as one whose rebuilding is free. What decides how much the network can reach beyond its job is the growth rule: whether busy links get disproportionately stronger. A world that keeps changing costs a self-paying network more energy. Structure kept from a changing world paid for itself only once, modestly, on the large grid with the gentler rule.

For the questions of the brief:
1. **Closure:** yes, above a threshold. Near it, survival is chancy.
2. **Reach under one fixed job:** lost or kept depending on the growth rule, not on paying.
3. **Reach under a changing world:** kept loops cost survival near the threshold; above it, paid and free networks keep the same.
4. **Feedback:** weak. A small net gain in one case; a liability under the concentrating rule.

## Limits

- One wear rate (δ = 0.5) and one cost (u = 2). The cap on the balance and the discarding of surplus energy are kept from `DESIGN.md`; with them, even a network well above the threshold throws most of its earnings away.
- L2 is left out. Payoff uses each graph's first shift pair only.
- The free arm cannot die, so a survival difference between the arms is partly built in. The comparison among survivors is the fairer one.
- The predictions and thresholds for "differ" were chosen by the same assistant that ran the study.
