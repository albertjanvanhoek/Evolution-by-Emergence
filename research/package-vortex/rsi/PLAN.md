# Package vortex, follow-up: the feedback ratio of a real commons

*D78 · 15 December 2026 · plan pushed before any code or calculation in this folder*

## Why

The Anthropic Institute's working paper *Recursive self-improvement and the pace of AI progress* (No. 2026-04) models progress with an idea-production function, $\dot Q/Q = q\,R^{\lambda}Q^{-\beta}$, where $Q$ is capability and $R$ research input, and with research input that grows with capability itself. Its feedback ratio $\lambda s_K\theta/\beta$ decides between an explosion (above 1) and steady, input-driven growth (below 1). Garicano and Imas reply that capability gains per unit of input have fallen, and that accounting alone cannot tell congestion from ideas getting harder to find.

This is the same question as the needs loop of #177 (R = v·θ·φ > 1) and as the author's remark on #179: "The R per package should be below 1 - as otherwise you get an exponential growing number of packages = but there ought to be a compression factor  - limiting the off spring - but with a growing overall capacity." The author asked to go ahead with a fit of the paper's form to the conda-forge data ("Ok go ahead").

## Data

The same two conda-forge indexes as #179 (noarch and linux-64, downloaded 15 December 2026 13:16:17 UTC; hashes in `../results/data_manifest.json`), the same definitions of birth, base set, initial stock and credited birth (`../PLAN.md`), and the same 16 half-years 2019H1–2026H2 (the last partial and scaled to a full half-year).

For half-year $t$:
- $Q_t$: packages present at its start (non-base, initial stock included), as in #179's V2.
- $\dot Q_t$: credited births in $t$ (main); all new non-base packages, newcomers included (sensitivity).
- $R_t$: research input, proxied by **work done on the commons**: the number of builds uploaded in $t$ for non-base packages (main); the number of distinct non-base packages with at least one build in $t$ (sensitivity). A partial last half-year is scaled like the births.

No maintainer counts are in the indexes, so there is no input independent of the commons. This is the main limit.

## Fits

All in natural logs, ordinary least squares over the 16 half-years.

1. **Reduced form.** $\ln(\dot Q_t/Q_t)=a+b\ln Q_t$. If input grows like $Q^{s}$, then $b=\lambda s-\beta$; an explosion needs $b>0$.
2. **Idea production.** $\ln \dot Q_t = a+\lambda\ln R_t+\gamma\ln Q_t$, with $\beta = 1-\gamma$.
3. **Feedback of the commons on its own input.** $\ln R_t = c+s\ln Q_t$.
4. **Feedback ratio** $F=\lambda s/\beta$ (the paper's ratio with $\theta=1$; no weak-link split is possible here).

Uncertainty: for $b$, the usual OLS 95% interval; for $F$, a bootstrap that resamples the 16 half-years with replacement (2,000 resamples, seed 0), percentile 2.5–97.5%. A resample whose $\beta\le0$ makes $F$ undefined; report how many.

Also, in the style of Garicano and Imas: compare growth from the first four half-years (2019H1–2020H2) to the last four (2025H1–2026H2) in births, input and births per unit of input.

## Predictions

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| R1 | **Steady, not explosive, in reduced form.** $b<0$ | the 95% interval lies below 0 | the interval lies above 0 |
| R2 | **The feedback ratio is below one.** $F<1$ | the bootstrap upper bound is below 1 | the bootstrap lower bound is above 1 |

Otherwise unresolved. **I expect R2 to be unresolved**: the stock and the input both trend upward over 16 points, so $\lambda$ and $\beta$ are hard to separate. That is the identification problem Garicano and Imas describe, and seeing it in a real commons is part of the point.

## Limits known now

- Builds are work on the commons, not research effort from outside it; they are partly caused by the stock, which is what makes them a feedback input and also what makes them hard to separate from it.
- A package birth is a credit, not a cause (as in #179).
- One channel, 16 points, strong trends. Nothing here estimates anything about AI research.
- The paper's ratio is for capability, a quality measure; here $Q$ is a count. That mismatch is itself one of the things the comparison shows.
