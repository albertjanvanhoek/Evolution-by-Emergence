# Plan: does a real reuse ecosystem show the vortex's R?

**Status:** frozen before any outcome was computed (15 December 2026). D74 in [DIALOGUE.md](../../DIALOGUE.md).

**Who:** the assistant. Not independent (working agreement 7). This is the first contact of step 5's vortex with data, not a test by an outside party.

**What was seen before freezing:** only the structure of the data. That covers the fields, record counts, the share of records with a timestamp, and records per calendar year. No count of new packages, dependents, reuse or maintenance was computed.

## Why

CORE.md, step 5, rests on a premise: "that kept changes keep producing turns". It also says it does not claim "that any particular system satisfies the premises". #177 (D71) and Amendment 5 of #176 (D73) gave the premise a measurable form. A loop of kept things goes on only if each kept thing leads to more than one further kept thing, `R = v·θ·φ > 1`:
- `v`: needs it creates;
- `θ`: the share met before they fade;
- `φ`: the share of met needs that open something new.

Growth also stalls when new needs fall on what is already kept (dilution). The author asked to measure this "R" in a real record and to "do the full research".

## Data

**conda-forge**, the community package channel for Python, R, C/C++ and other software, as its full channel index on 15 December 2026, 13:16 UTC:
- `noarch/repodata.json.bz2`, 404,617 builds of 24,367 packages;
- `linux-64/repodata.json.bz2`, 836,582 builds of 14,450 packages.

Each build has a name, version, timestamp (96 to 99.6% of builds; from 2018 on) and its runtime dependencies (`depends`). CRAN, PyPI bulk data, npm bulk data and GitHub mirrors were not reachable from this environment.

Files are stored only as their SHA-256 hashes in `results/data_manifest.json`. They are large (95 MB) and can be fetched again from the URLs above, but the channel changes daily. **A rerun on a later download will differ slightly.**

## Definitions (main analysis)

- **Package:** a name in `noarch` or `linux-64`.
- **First appearance `t0`:** the earliest build timestamp. A package with any build lacking a timestamp, or with `t0` before 1 January 2018, belongs to the **initial stock**: its true start is unknown. Initial-stock packages can be parents but never enter a cohort.
- **Dependencies at birth `D(P)`:** the names in `depends` over all builds of `P` within 30 days of `t0`. Version pins are dropped, as are virtual packages (names starting `__`) and names outside the universe.
- **Base (outside supply), never counted as parents:**
  - names starting with `_`;
  - `python`, `python_abi`, `pypy`, `pypy3.*`, `r-base`, `perl`, `nodejs`, `openjdk`, `ruby`, `julia`, `lua`, `go`, `rust`, `tk`, `tzdata`, `ca-certificates`;
  - `pip`, `setuptools`, `wheel`;
  - `libgcc`, `libgcc-ng`, `libstdcxx`, `libstdcxx-ng`, `libgfortran`, `libgfortran-ng`, `libgfortran5`, `libgomp`, `libzlib`, `ucrt`, `vc`, `vs2015_runtime`, `vc14_runtime`.

  These are language runtimes and toolchain libraries, the equivalent of Amendment 5's home market.
- **Parents of `C`:** the non-base names in `D(C)` that first appeared before `C` (initial stock included). `k(C)` is their number.
- **Immigrant:** a new package with `k = 0`. It builds only on the base.
- **Child credit:** each new package with `k ≥ 1` gives `1/k` to each parent, so births are counted once.
- **`R_W(P)`:** the credit `P` receives from children born within `W` years after `t0(P)`. Main `W` = 3.
- **Cohort `R`:** the mean `R_3` over packages first appearing in a calendar year. The main cohorts are **2019 to 2023**, the years whose three-year window is complete. 2018 is reported apart: the first timestamped year may include older packages seen for the first time.
- **Per-capita offspring rate, half-year `h`:** credited births in `h` divided by the number of packages (initial stock included) that existed at the start of `h`. Half-years 2019H1 to 2026H2; the last is partial to 15 December, and the rate is scaled to a full half-year.
- **Generation depth:** immigrants and initial stock have depth 1; a child has 1 + the largest depth among its parents.
- **Maintained:** at least one build in the 24 months before the download (since 15 December 2024).

## Predictions

| | Prediction (from) | Counts against |
|---|---|---|
| V1 | **The vortex premise (step 5).** In at least 3 of the 5 main cohorts the 95% bootstrap interval of cohort `R_3` reaches 1 or more (`R` ≥ 1 is not excluded) | the whole 95% interval lies below 1 in at least 3 of 5 cohorts. Anything else: inconclusive |
| V2 | **Dilution (#177; Amendment 5).** The per-capita offspring rate falls as the stock grows: Spearman ρ < 0 across the 16 half-years, one-sided p < 0.05 | ρ ≥ 0, or not significant |
| V3 | **Kept products become parents (step 5's "second-order click").** Within cohorts, `R_3` does not fall with generation depth: Spearman ρ(depth, `R_3`) ≥ 0 in at least 3 of 5 cohorts | ρ < 0 with p < 0.05 in at least 3 of 5 cohorts |
| V4 | **Kept when reuse pays (P9).** Among packages from the main cohorts, those with at least one child by 3 years are maintained more often than those with none, in every cohort | not higher in at least 3 of 5 cohorts |

Descriptive outcomes, not tests:
- the share of new packages that are immigrants, by year;
- the concentration of credit (the share taken by the top 1% of parents);
- the `R_3` distribution (median, share with `R_3` = 0).

## Sensitivity (reported, not decisive)

- **S1:** no base exclusion (everything counts as a parent).
- **S2:** unit credit, 1 per parent instead of `1/k`.
- **S3:** `W` = 5 for cohorts 2019 to 2021.
- **S4:** `noarch` only, and `linux-64` only.
- **S5:** packages whose name starts with `r-` (the CRAN part) apart from the rest.
- **S6:** dependencies from all builds of the first version instead of the first 30 days.

## What this cannot show

- **conda-forge is a packaging ecosystem.** A "new package" is a new recipe. It often packages software that existed elsewhere earlier, so births here are packaging births, and a dependency is a runtime need declared in packaging, not a measure of use.
- **Timestamps start in 2018.** Older packages have unknown start dates, and the early cohorts may be contaminated.
- **Correlation only.** V4 cannot separate reuse causing maintenance from maintenance attracting reuse.
- **One ecosystem.** A result here says nothing about science, society or brains (step 8: the mapping must be shown in each domain).
- **The base list is a choice.** S1 shows what it does.

## Order of work

1. This plan is committed before any outcome is computed.
2. The analysis code (`analyse.py`) is committed before it is run on the full data.
3. Results are reported against this table, including any prediction that fails.
