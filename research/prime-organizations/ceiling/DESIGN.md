# A shared ceiling and the cost of a shared choice

*D75 · 15 December 2026 · design recorded before any calculation in this folder*

This extends the [population model](../population/DESIGN.md) of PR #178. That model gives every complete daughter a fresh, independent resource patch, so a lineage either dies out or grows without limit. Two questions from the author's side of the conversation motivate the change.

1. **A ceiling.** On the package data of [#179](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/179) the author said: "The R per package should be below 1 - as otherwise you get an exponential growing number of packages = but there ought to be a compression factor - limiting the off spring - but with a growing overall capacity." With a shared ceiling the question is no longer survival against extinction, but how many networks a fixed flow of resources can carry, and in what mix.
2. **The price of a choice.** A reading note the author shared (not in the repository) applies a rule from an external preprint: if every producer in a set $S$ must record one choice among $m$ equally valued alternatives in a common index, the extra geometric price is $W(S)\log_2 m$, with $W(S)$ half the perimeter of the convex hull of $S$. This rule has not been checked against its source from this environment. Here it is used only as a modelling choice, converted to work by an unknown factor $\lambda$ that is varied.

## What stays as in PR #178

Odd sizes 7 to 29. Unit-side regular rings; the same diameter scale; the same loss of three consecutive sites; the same proposal law (keep 0.85, redraw at the same size 0.05, size −2 and +2 each 0.05, invalid moves keep the layout, uniform choice among the target size's options); the same bills per daughter (bodies, perimeter, squared delivery distance with $a=1$); at most two daughters; harvest $U$ times a maximum, $U$ uniform on $[0,1]$. All code is reused from `population/model.py`.

## Catalogues (arms)

- **R** — regular rings only.
- **A** — rings plus layout A at 15 sites (mask 1057, three reversed edges).
- **B** — rings plus layout B at 15 sites (mask 4681, five reversed edges).
- **AB** — rings plus both A and B at 15 sites; A and B now compete inside one population.
- **X** — all 51 exact layouts.

## The ceiling

**Primary (P): one pool, shared in proportion to harvesting capacity.** Each generation the whole population can harvest at most $\Phi$. A network of size $n$ has capacity $c_n=\min(n-3,K)$. When total demand $H\sum_i x_i c_i$ exceeds $\Phi$, every network's maximum harvest is scaled by the same factor $s=\Phi/(H\sum_i x_i c_i)$.

Because every bill and every proposal is unchanged and only $sH$ enters the offspring matrix, the population settles where the mean offspring matrix has spectral radius one. Call the harvest at which that happens the **critical harvest** $H_c$; then $sH=H_c$ at equilibrium for any $H>H_c$. The equilibrium mix is the left Perron vector $\pi$ of the offspring matrix at $H_c$, and the number of networks carried is

$$N^*=\frac{\Phi}{H_c\sum_i \pi_i c_i}.$$

This is a large-population (expected-count) treatment. It ignores fluctuations and the chance that a small population dies out by accident. Report $N^*$ relative to arm R.

**Sensitivity (E): equal shares per network.** Each network's maximum harvest is $\min(Hc_n,\varphi)$ with one common $\varphi$, so crowding hits large networks first. Use $H=12$ (changed to $H=15$, Addendum 1). Find $\varphi^*$ where the spectral radius is one, then $N^*=\Phi/\sum_i\pi_i\min(Hc_i,\varphi^*)$.

## The charge for a choice

Let $m_j$ be the number of layouts at the daughter's size in the arm's catalogue. A charge, when due, is paid **once per parent and cycle** from its harvest, before any daughter: with fixed charge $f$ and bill $C$, the chance of at least one daughter is $(1-(f+C)/R)_+$ and of two $(1-(f+2C)/R)_+$, where $R$ is the maximum harvest.

- **F, fresh choice, all producers.** Due when the proposed layout differs from the parent's. $f=\lambda\,W(\text{surviving sites})\log_2 m_j$.
- **F3, fresh choice, three producers.** As F, with $S$ the three surviving sites that follow the lost block in boundary order.
- **U, a standing index.** Due every cycle, also when the layout is copied: $f=\lambda\,W(\text{surviving sites})\log_2 m_j$. This prices keeping the alternatives available, not just switching.

$\lambda\in\{0, 0.25, 0.5, 1, 2, 4\}$. A size with one layout pays nothing ($\log_2 1=0$). For scale: at 15 sites with two options, $W$ of the twelve survivors is close to 7, against a bill of about 36 per daughter.

## Predictions

Frozen before computing. Primary setting: ceiling P, cap $K=9$ (the setting of PR #178's survival counterfactual).

| | Prediction | Counts against |
|---|---|---|
| C1 | **The knife-edge becomes a small difference.** At $\lambda=0$, $\lvert N^*_B-N^*_A\rvert/N^*_R<1\%$ | a difference of 1% or more |
| C2 | **Competition at 15 sites.** In AB at $\lambda=0$, B holds a larger share of the 15-site networks than A | A's share at least B's |
| C3a | **Free alternatives help.** At $\lambda=0$, $N^*_X\ge N^*_R$ | $N^*_X<N^*_R$ |
| C3b | **A standing choice costs capacity.** Under U, $N^*_X/N^*_R$ and X's share at composite sizes both fall strictly as $\lambda$ rises through the sweep | either is not strictly falling |

**Robustness.** Each prediction is also computed for every cap $K=8,\dots,26$ and under ceiling E at $K=9$. A prediction is called robust only if it holds at the primary setting, in at least 15 of the 19 caps, and under E.

**Checks, not predictions** (they follow from the definitions): F3 never charges more than F, and F never more than U; at $\lambda=0$ the three regimes agree; at $K=9$ and harvest 12.25 the spectral radii of R and A are below one and that of B above one, as PR #178's certificate says; a direct iteration of the ceiling dynamics from one founder settles at $sH=H_c$.

## Reporting

For each arm, regime, $\lambda$ and cap: $H_c$, $N^*/N^*_R$, the mix by size, the composite share and, for AB, the shares of A and B among 15-site networks. A figure: $N^*_X/N^*_R$ against $\lambda$ for F, F3 and U, and the AB shares. Anything prompted by the results is marked exploratory.

## Limits known now

- $\lambda$ has no measured value, and the choice-price rule is taken from a note, not checked at source.
- The pool rule is one of many. E is one alternative; competition for space, correlated shocks or a growing $\Phi$ are not modelled.
- Recipes are still supplied in advance. Discovering an alternative is not priced; only recording or holding a choice is.
- Expected counts only; no finite-population noise.

## Addendum 1 (before any result was read)

The first full run stopped in sensitivity E. At cap 9 a harvest of 12 is below the critical harvest of rings (about 12.27, seen in the code check), so without crowding the population already dies out and E has no equilibrium. E now uses $H=15$, the higher harvest PR #178 also used as a sensitivity. The run before had also stopped once on a summary that divided by an empty 15-site class (a charge can leave no 15-site networks); such shares are now reported as undefined. No prediction, threshold or other setting is changed.
