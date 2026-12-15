# Package vortex, follow-up: is upkeep aimed at what others depend on?

*D79 · 15 December 2026 · plan pushed before any code or calculation in this folder*

## Why

D78 found that about nine in ten builds on conda-forge now go to packages that already exist. The author read this as support for "Keep alive what keeps you alive - and improve it for the next generation". The assistant answered that the data were consistent with the first half and had not tested the second, and that almost any software ecosystem with maintenance costs would show the same totals. The author asked to run two sharper tests ("yes please run these test").

**Rival account.** Maintainers tend their own packages in proportion to how active those packages already were, whatever depends on them. **EbE reading.** Upkeep and improvement are drawn to what others depend on, beyond what age and past activity predict.

## Data and definitions

The same conda-forge indexes, download time and definitions as #179 (`../PLAN.md`): non-base packages, base set excluded both as packages and as dependents.

- **Window.** $W$ is the two years before the download (from 15 December 2024 13:16:17 UTC).
- **Packages studied.** Non-base packages whose first build is before the start of $W$. Packages with no timestamp at all are excluded and counted.
- **Dependents.** The number of non-base packages born before the start of $W$ whose first-30-days dependencies include the package (the unit-credit children of #179). Measured before $W$, so it cannot be caused by what happens in $W$.
- **Upkeep.** Number of builds of the package in $W$.
- **Improvement.** Number of distinct version strings of the package first built in $W$ (new versions). A build of a version first seen before $W$ counts as upkeep but not improvement.
- **Controls.** Age at the start of $W$ (years since first build); past activity (builds before $W$ divided by years alive, with years alive at least 0.25); a flag for R packages (`r-` prefix); a flag for packages built only in `noarch`.

## Tests

Ordinary least squares with heteroskedasticity-robust (HC1) standard errors:

$$\ln(1+y) = a + \beta_{\rm dep}\ln(1+\text{dependents}) + c_1\ln(\text{age}) + c_2\ln(1+\text{past rate}) + c_3\,\text{R} + c_4\,\text{noarch} + e$$

| | Outcome $y$ | Holds if | Counts against |
|---|---|---|---|
| T1 | **Upkeep is aimed at what others depend on.** Builds in $W$ | 95% interval of $\beta_{\rm dep}$ above 0 | interval below 0, or containing 0 with $\beta_{\rm dep}\le 0$ |
| T2 | **Improvement is aimed at what others depend on.** New versions in $W$ | 95% interval of $\beta_{\rm dep}$ above 0 | same |

Otherwise unresolved. Without the past-activity control the coefficient would almost surely be positive, so the control is what makes these tests able to fail: it carries the rival account.

**Pre-registered descriptives.** Mean builds and new versions in $W$ by dependents bin (0, 1, 2–4, 5–19, 20 or more), with counts; the share of packages with any build in $W$ by bin; $\beta_{\rm dep}$ without the past-activity control, for comparison.

**Sensitivities (reported, no predictions).**
- S-a: only packages with at least one build in $W$ (intensity among the living).
- S-b: dependents as fractional credit (#179's main measure) instead of a count.
- S-c: without the top 1% of packages by dependents.
- S-d: dependents counted over all of a dependent's builds before $W$, not just its first 30 days.

## Limits known now

- Correlation. Dependents are measured before the window and past activity is controlled, but a package can attract dependents because its maintainers are active, and stay active for the same reason.
- A new version string is not always an improvement, and a rebuild can carry real fixes (for example a new compiler or a security patch).
- Builds in conda-forge are partly automated (migrations), which rebuild many packages at once; that would add upkeep without intent.
- One channel; the indexes hold no maintainer identities, so the rival account is represented only through past activity.
