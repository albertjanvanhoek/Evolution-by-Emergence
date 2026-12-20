# Package vortex: results

**Status.** Pre-registered analysis, run once on 15 December 2026. The plan and predictions ([PLAN.md](PLAN.md)) and the code ([analyse.py](analyse.py)) were committed before any outcome was computed. Exploratory follow-ups ([explore.py](explore.py)) were written after the run and are labelled as such. A rerun from a clean copy gave identical outputs. No human reader has checked this yet. Dialogue entry: D74 in [DIALOGUE.md](../../DIALOGUE.md).

**In one paragraph.** In conda-forge, packages born in 2019 to 2023 gained on average 0.20 to 0.39 reuse offspring each within three years, under the main measure (each new package splits one unit of credit over its parents). Every cohort's 95% interval lies below 1, so prediction V1 failed. The per-capita offspring rate fell from about 0.17–0.21 to about 0.04–0.05 per half-year as the stock grew nearly sixfold (V2 held). The ecosystem still grew, by a steady stream of about 1,000–2,000 credited births per half-year plus 13–22% newcomers with no parent inside the channel. This is a measure of reuse attribution in one packaging channel, not of what causes a package to exist; V1's failure says that package births here do not amplify themselves, not that the vortex of [#177](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/177) is false for learning in general.

![Cohort R_3 and the per-capita offspring rate](figure_package_vortex.png)

*Figure.* **a**, mean reuse offspring per package within 3 years (R₃) for each cohort, with bootstrap 95% intervals (2,000 resamples). Filled: the five main cohorts; open circle: 2018, reported apart; open diamonds: sensitivity S2 (unit credit, each child counts fully for every parent). Cohort sizes 1,535 (2018) to 3,845 (2022). **b**, credited births in each half-year from 2019H1 (left) to 2026H2 (open marker, partial to 15 December and scaled to a full half-year), divided by the packages present at the start of that half-year. Spearman correlation over 16 half-years.

## Data

conda-forge `noarch` and `linux-64` indexes, downloaded 15 December 2026, 13:16:17 UTC; input hashes in [results/data_manifest.json](results/data_manifest.json).

| | packages |
|---|---|
| all names in the two indexes | 35,057 |
| base set (outside supply, PLAN.md) | 69 |
| initial stock (first build before 2018, or no timestamp) | 4,247 |
| born since 1 January 2018 | 30,741 |

## The four predictions

| | Prediction (PLAN.md) | Result | Verdict |
|---|---|---|---|
| V1 | In at least 3 of 5 main cohorts the 95% interval of mean R₃ reaches 1 | All 5 intervals wholly below 1 (highest upper bound 0.475, cohort 2019) | **Failed** |
| V2 | Per-capita offspring rate falls as the stock grows (Spearman ρ < 0, one-sided p < 0.05, 16 half-years) | ρ = −0.95, p = 6 × 10⁻⁹ | **Held** |
| V3 | ρ(generation depth, R₃) ≥ 0 in at least 3 of 5 cohorts | ρ ≥ 0 in 2 cohorts (2021: 0.007; 2023: 0.001); significantly negative in 2 (2020: −0.17; 2022: −0.07); 2019: −0.015, not significant | **Inconclusive** |
| V4 | Packages with a child within 3 years are maintained more often than those without, in every cohort | Higher in all 5 cohorts (e.g. 2023: 87% against 75%) | **Held** (correlation only) |

### Cohort R₃ (main measure, fractional credit)

| Cohort | n | mean R₃ | 95% interval | median | share with none | max |
|---|---|---|---|---|---|---|
| 2018 (apart) | 1,535 | 0.39 | 0.32–0.47 | 0.003 | 50% | 34.0 |
| 2019 | 3,066 | 0.39 | 0.32–0.48 | 0 | 52% | 83.9 |
| 2020 | 3,516 | 0.36 | 0.30–0.43 | 0 | 55% | 68.2 |
| 2021 | 3,780 | 0.21 | 0.18–0.24 | 0 | 62% | 39.6 |
| 2022 | 3,845 | 0.20 | 0.17–0.22 | 0 | 65% | 14.7 |
| 2023 | 3,392 | 0.28 | 0.22–0.36 | 0 | 60% | 110.5 |

Source: [results/cohort_R.csv](results/cohort_R.csv). Most packages are never reused within three years; the mean is carried by a few.

### V4 in detail

| Cohort | maintained, with a child | maintained, without | Fisher p |
|---|---|---|---|
| 2019 | 66.0% (1,480) | 61.7% (1,586) | 0.015 |
| 2020 | 63.5% (1,587) | 60.8% (1,929) | 0.10 |
| 2021 | 80.4% (1,442) | 69.3% (2,338) | 4 × 10⁻¹⁴ |
| 2022 | 76.3% (1,348) | 66.2% (2,497) | 4 × 10⁻¹¹ |
| 2023 | 87.2% (1,353) | 75.4% (2,039) | 7 × 10⁻¹⁸ |

"Maintained" means at least one build in the 24 months before the download. The data cannot tell whether being reused keeps a package maintained or being maintained attracts reuse.

## Descriptives (pre-registered)

- **Half-years.** The stock grew from 5,782 (start of 2019) to 32,959 (start of 2026H2). Credited births per half-year stayed between 966 and 2,071. The rate fell from 0.17 (2019H1) and 0.21 (2019H2) to 0.036 (2025H2) and 0.054 (2026H2, scaled). Source: [results/halfyear.csv](results/halfyear.csv).
- **Newcomers.** New packages with no parent inside the channel were 13% to 22% of each year's births (lowest 2023, highest 2018).
- **Concentration.** 14,353 packages received some credit, 23,814 units in all. The top 1% of them received 47%. The largest single share went to numpy (1,641 units), then scipy (494), pandas (428) and requests (420).

## Sensitivities (pre-registered)

Mean R₃ by cohort; V2's ρ in the last column.

| | 2019 | 2020 | 2021 | 2022 | 2023 | V2 ρ |
|---|---|---|---|---|---|---|
| main | 0.39 | 0.36 | 0.21 | 0.20 | 0.28 | −0.95 |
| S1 no base exclusion | 0.27 | 0.29 | 0.15 | 0.14 | 0.21 | −0.96 |
| S2 unit credit | **1.78** | **1.34** | 0.93 | 0.81 | **1.11** | −0.95 |
| S3 window 5 years | 0.57 | 0.59 | 0.29 | | | |
| S4 noarch only | 0.45 | 0.71 | 0.28 | 0.24 | 0.27 | −0.94 |
| S4 linux-64 only | 0.36 | 0.24 | 0.18 | 0.27 | 0.30 | −0.82 |
| S5 R packages (`r-`) | 0.16 | 0.10 | 0.13 | 0.08 | 0.05 | |
| S5 other packages | 0.43 | 0.40 | 0.22 | 0.21 | 0.30 | |
| S6 first-version dependencies | 0.39 | 0.36 | 0.21 | 0.20 | 0.29 | −0.95 |

All sensitivities but one keep every cohort's mean below 1. The exception is S2: with unit credit three of five cohorts are above 1. Unit credit counts a child with *k* parents *k* times, so the population total exceeds the number of births; the plan made fractional credit the main measure so that each birth is counted once. The sensitivity tables give means only, without intervals. V2 holds in every variant.

## Exploratory, after the run

Not pre-registered; source [results/exploratory.json](results/exploratory.json).

- **E1. Where the credit goes.** The initial stock (4,247 packages) received 87% of the credit given in 2018, 62% in 2020, 50% in 2023 and 43% in 2026. The old core is slowly losing its share but still takes close to half.
- **E2. A no-preference benchmark.** If each credited birth spread its credit evenly over all packages present at the time, the main cohorts would have had mean R₃ of 0.74, 0.60, 0.49, 0.41 and 0.34 (2019 to 2023). The observed values are about half of that for 2019–2022 and 0.28 against 0.34 for 2023. So V1 would have failed even without preference for old hubs: in three years the channel produces fewer credited births (about 8,900 to 9,500) than there are packages to share them.

## What this says, and what it does not

**For the vortex of #177 and D73.** The needs loop says a network grows by itself only while each kept thing yields more than one kept thing (R = v·θ·φ > 1), and that dilution is part of the picture. In this channel, at the level of packages:

1. **R is well below 1 and falls with size.** Dilution (V2) is strong. Births did not grow with the stock; they stayed roughly flat while the stock grew nearly sixfold.
2. **The channel still persists and grows.** It does so linearly, carried by a steady flow of births and newcomers, and by a few hubs that take a large share of reuse.
3. **So this commons is not a self-amplifying vortex at the package level.** It looks like a sub-critical process kept going by steady input from outside the channel: upstream software, and the people who package and maintain it.

Read with #177, the honest conclusion is that the package is probably the wrong carrier for R. The learning, and the choosing to package, happens in people and upstream projects that this data does not see. Whether R exceeds 1 for those carriers is not measured here.

**What it does not say.**
- A dependency is a credit, not a cause. A package is not born because its parents exist; most conda-forge packages repackage code written elsewhere.
- One channel, one platform pair, one window. Other ecosystems (PyPI, CRAN, npm) may differ; their indexes were not reachable from this environment.
- V4 is a correlation.

## Where I'm unsure or disagree

- **V1 was nearly decided by the design, and I did not see it before freezing.** Fractional credit sums to the number of credited births. A cohort's mean R₃ can reach 1 only if, over three years, the cohort captures at least as many credits as it has members. With births roughly constant and a growing stock, that is close to asking whether births grow exponentially. E2 shows it would have failed even with credit spread evenly. The test is still informative, since it says package births here are not self-amplifying, but it is weaker than a test of the vortex itself. V2 has the same flavour: a flat birth flow and a growing stock give a falling rate.
- **The verdict depends on the credit rule.** Unit credit (S2) puts three cohorts above 1. I think fractional credit is the right main measure, because it counts each birth once, but a reader could defend the other.
- **V3 was not well posed.** Depth grows with time in the channel, so later and deeper packages also have fewer potential parents above them in their own window. I would not draw anything from it.
- **This is one assistant's reading.** Working agreement 7 asks for third views: a human reader who knows packaging ecosystems, and an outside model, should look at the definitions (base set, 30-day dependency window, fractional credit) before anything here is cited.

## Files

| File | What |
|---|---|
| [PLAN.md](PLAN.md) | frozen plan and predictions |
| [analyse.py](analyse.py) | pre-registered analysis; `--check` runs the toy-channel tests |
| [explore.py](explore.py) | exploratory follow-ups E1–E2 |
| [figure.py](figure.py) | the figure, plain matplotlib |
| [results/](results/) | `results.json`, `cohort_R.csv`, `halfyear.csv`, `report.txt`, `exploratory.json`, `data_manifest.json` |

To reproduce: download `https://conda.anaconda.org/conda-forge/{noarch,linux-64}/repodata.json.bz2` into a folder `DIR`, then `EBE_DOWNLOAD_TS=<download time, Unix seconds> python3 analyse.py --data DIR`. A later download holds more packages, so results will drift; the input hashes for this run are in the manifest.
