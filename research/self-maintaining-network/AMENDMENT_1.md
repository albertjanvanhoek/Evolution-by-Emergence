# Amendment 1: does paying for itself change what the network can reach?

**Status:** frozen before any run of the amendment (13 December 2026). The first run (`DESIGN.md`, `RESULTS.md`) is unchanged and keeps its verdicts.

**Who:** the assistant that wrote the brief and reviewed the first run carried out this amendment, because the first modeller could not continue. So it is not an independent test (working agreement 7). A reader from another model family should check it.

## Why

A review of the first run found three problems. Each was checked with `simulate.py` unchanged.

1. **Paying never bit.** At the energy supplies used for questions 2 to 4 (9 on the small grids, 30 and 40 on the large grid), the balance sits at its cap and the surplus is thrown away. A run with wear but free rebuilding (`u = 0`) gave identical loops and reach on S1, L1 and L2 (seed 0). The first run's "free structure" arm switched off wear and cost together, so it could not show this. That arm came from the brief.
2. **Pruning came from the growth exponent.** The run used growth ∝ |Q|^(4/3), which favours concentration (a concave material cost, γ_C = 1/2). The literature it cites says this gives trees under one steady flow. With growth ∝ |Q|^1 or |Q|^0.8, the same fixed-job network on L1 kept 25 or 41 loops and 70% or 100% of held-out pairs connected.
3. **The payoff measure.** "Upkeep to viability" stops counting when the viability test is passed. That test charges upkeep on every link, including unused links that decay at no cost. So a fresh network fails it until its unused links have faded. Counted over the whole 40 time units instead, the retained network spent more upkeep than the fresh one (L1: 520 against 358; L2 seed 0: 148 against 136; S1: 182 against 67). It ended with the same capped balance, and on L1 with higher resistance on the new pair (3.78 against 2.70).

The question this amendment answers: **where paying for itself does bite, does it change what the network keeps and what it can reach?**

## What changes

Everything not listed here is as in `DESIGN.md`: equations, graphs S1, S2, S3 and L1, pairs, wear rate δ = 0.5, cost u = 2, time step, thresholds. L2 is left out of this amendment.

### A. Energy supply near the survival threshold

For each graph let E* = 2d√(uδ) be the survival threshold of its fixed job (d = path length): S1 6, S2 8, S3 4, L1 20. Run at E = m·E* with m ∈ {1.05, 1.15, 1.3, 1.6, 2.0}. Training lasts **120** time units (not 60), because near the threshold the network changes slowly. Demand switches every τ = 1.0 in the changing world, as in the first run's main table.

### B. Two arms that differ only in who pays

- **Paid:** Arm 1 as in `DESIGN.md`.
- **Free rebuilding:** the same model, wear on (δ = 0.5), upkeep cost u = 0. The balance still drives the shared signal φ(B), so the two arms differ only in whether rebuilding is charged.

### C. Three growth exponents

Growth ∝ |Q|^k with k ∈ {4/3, 1, 0.8} (cost exponent γ_C = 2/k − 1 = 0.5, 1, 1.5). Every combination of A, B and C is run for the fixed job and the changing world. Seeds: 5 on S1, S2, S3; 3 on L1. Initial jitter and job order as in `simulate.py`.

### D. Payoff counted over the whole window

For each graph, at m ∈ {1.15, 1.6, 2.0}, for k = 4/3 and k = 1, in the paid arm: after training in the changing world, move demand to the graph's first shift pair (as in `DESIGN.md`) for 40 time units, with the starting balance of `DESIGN.md`. Compare three starts:
- **retained:** the trained network;
- **fresh:** every link at 0.5 (as in the first run);
- **fresh, same material:** the retained network's total conductance spread evenly over all links.

Primary payoff measure: **net energy over the 40 time units**, the sum of earnings minus upkeep, counted before the cap. Also reported: survival, energy thrown away at the cap, mean and final resistance on the new pair.

## Measures

For each run: survival at the end, loops (threshold 10⁻²), held-out connected fraction and mean conductance G (as in `simulate.py`), G against the active-link control (`ctrl_a_act`), and the share of time the balance sits at its cap and at zero (from time 10 on, to skip the start).

"Differ" means: the mean difference between arms exceeds twice the larger standard deviation across seeds, **and** exceeds 0.01 in G or 0.5 in loops.

## Predictions (written before running)

1. **Binding.** At m ≤ 1.15 the paid balance sits below its cap more than half the time. At m ≥ 1.6 it sits at its cap more than 90% of the time.
2. **Paying matters only where it binds.** At m ≥ 1.6, paid and free do not differ. At m ≤ 1.15 the paid network keeps fewer loops or less held-out reach than the free one, most clearly for k ≤ 1, where the free network keeps loops.
3. **The exponent.** In the free arm under one fixed job, k = 4/3 prunes to no loops, and k ≤ 1 keeps loops.
4. **Payoff.** With k = 4/3 the retained network does not beat both fresh starts in net energy at any m.

## What would count against

Written before running; the results will be reported against each.
- **F1, paying never changes reach:** at no m and no k do paid and free differ in loops or held-out G. Then, in this model, reach is set by the growth rule alone, not by having to pay for oneself.
- **F2, kept structure never pays:** at no m and no k does the retained network have higher net energy over the window than both fresh starts.
- **F3, pruning regardless of the exponent:** if the free arm prunes to no loops under one fixed job for all three k, the review's exponent check was wrong.
- **F4, only the small graphs:** an effect found on S1 to S3 is absent on L1.

## Not changed

The first run's verdicts stand as reported. This amendment adds runs and does not rerun or replace the first study.
