# Package vortex, follow-up: emergence, absorption and lock-in

*D80 · 15 December 2026 · plan pushed before any code or calculation in this folder*

## Why

After D79 the author asked: "is there something like "emergence" in this database. Or how should we think about emergence?", recalling how ggplot, tidyr and piping changed R, and added: "as ggplot - could be a hysteresis moment - lots of energy went into it - but it became fixated by a lot of use". An exploratory look (not pre-registered) showed packages that arrived on conda-forge after 2018 and became hubs (pydantic, rich, typer, httpx), a burst (napari), and a backport whose intake fell after its feature entered Python itself (importlib-metadata). The author asked for a study ("Yes please").

Three questions, each with a test that can fail:
1. **New layers.** Do new hubs attract more new dependents than their size predicts at first, and does that excess fade as they age? Linear preferential attachment ("the rich get richer") predicts attraction in proportion to size at every age.
2. **Absorption.** When Python takes a backported feature into its standard library, does the backport's intake fall more than that of comparable packages?
3. **Lock-in.** Among packages whose own activity was fading, are those with more dependents more often kept alive?

## Data and shared definitions

The same conda-forge indexes, download time and definitions as #179 (`../PLAN.md`). A *link* is a credited birth's dependency on a non-base parent (first 30 days, unit count). Calendar years 2018–2026; 2026 runs to 15 December and its counts are scaled to a full year.

**Artifact filter** (applied before choosing layers; fixed now):
- *infrastructure*: names starting with `lib`, `sysroot`, `cuda`, `clang`, `gcc`, `gxx`, `gfortran`, `llvm`, `binutils` or `kernel-headers`, or containing `_linux-`, `_osx-` or `_win-`;
- *splits and renames*: lower-case the name, replace `_` by `-`, and strip one trailing `-base`, `-core`, `-cpu` or `-gpu`. If the result equals the same normalisation of another package that first appeared earlier, the later one is a split or rename (for example `matplotlib-base`).

## 1. New layers

**Layers.** Packages first built on conda-forge in 2018–2022 (not initial stock), not filtered as artifacts, with at least 50 dependents by the download.

**Attraction index.** For package $p$ and year $y$, with $D_p(y)$ its dependents before $y$, $T(y)$ all links before $y$, $n_p(y)$ its new dependents in $y$ and $L(y)$ all new links in $y$:

$$A_p(y)=\frac{n_p(y)/L(y)}{D_p(y)/T(y)},$$

computed only when $D_p(y)\ge 10$. Linear preferential attachment predicts $A\approx 1$ at every age. Age $a$ = years since the first year with $D_p\ge10$.

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| L1 | **Emergence**: at age 0, layers attract more than their size predicts | median $A$ at age 0 above 1, and above 1 in at least 60% of layers | median at or below 1 |
| L2 | **Saturation**: the excess fades with age | pooled Spearman $\rho(a, A)<0$ with one-sided $p<0.05$, and a negative within-layer slope in more than half of the layers | $\rho\ge 0$ |

Otherwise unresolved. **Descriptive:** the same index for the 20 largest hubs of the initial stock, by year.

## 2. Absorption

Backports whose feature entered Python's standard library, with release dates checked in the official "What's New" pages on 15 December 2026: Python 3.7 (27 June 2018: `dataclasses`, `contextvars`), 3.8 (14 October 2019: `importlib.metadata`), 3.9 (5 October 2020: `zoneinfo`, `graphlib`), 3.11 (24 October 2022: `tomllib`, `ExceptionGroup`, `asyncio.timeout`). Candidate package names, used where they exist on conda-forge (others are dropped and listed): `dataclasses`, `contextvars`, `importlib-metadata`, `importlib_metadata`, `backports.zoneinfo`, `graphlib-backport`, `tomli`, `exceptiongroup`, `async-timeout`, `async_timeout`. The names were written from the assistant's memory; the code reports which were found.

**Decline ratio.** Mean yearly intake in 2024–2025 divided by the highest yearly intake in any year.

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| B1 | **Absorption shows**: backports decline more than other packages | median decline ratio of backports lower than that of all other non-artifact packages with at least 20 dependents whose peak year is the same or earlier; one-sided Mann–Whitney $p<0.05$ | backport median at least as high |

Otherwise unresolved. Few backports exist, so B1 has little power; a pass would be suggestive, not conclusive. Old Python versions stay supported for years, so absorption should show with a lag.

## 3. Lock-in

Packages existing two years before the download (as in D79), split by their own activity: *fading* means builds in the two years before the window are fewer than half of their builds in the two years before that, with at least four builds in that earlier period. Outcome: any build in the window (kept alive). Linear probability model, heteroskedasticity-robust (HC1) standard errors, controls: $\ln(\text{age})$, $\ln(1+\text{recent builds})$, R package, `noarch`.

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| K1 | **Lock-in**: among fading packages, more dependents go with being kept alive | coefficient on $\ln(1+\text{dependents})$ has a 95% interval above 0 | interval below 0, or containing 0 with a coefficient at or below 0 |

Otherwise unresolved. **Descriptive:** the same model among non-fading packages, to compare.

## Limits known now

- *Arrival is not invention.* A package's first build on conda-forge can come years after it was written (pydantic existed before 2019). L1 and L2 measure emergence within this channel.
- L2 separates saturation from linear preferential attachment, not from attachment models with ageing or fitness, which predict the same fade.
- The tidyverse is in the initial stock here, so its own rise is not visible; only its lock-in can be.
- Correlation throughout; one channel; the artifact filter is a rule of thumb.
