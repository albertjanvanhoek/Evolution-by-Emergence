# Emergence, absorption and lock-in: results

*D80 · 15 December 2026 · pre-registered study on the #179 data, open for independent review*

**Status.** The [plan](PLAN.md) was pushed to GitHub before any code, and [study.py](study.py) before the run (20:26 UTC). A rerun from a clean copy gave identical files. No human reader has checked this.

**In one paragraph.** Three of four predictions held. New layers emerge: 67 packages that arrived on conda-forge in 2018–2022 and became hubs drew, in their first year with ten dependents, about twice the share of new dependents that their size alone would predict, and that excess faded with age (L1, L2). The old core moved the other way: numpy, scipy, pandas and scikit-learn now draw less than their size predicts. Lock-in shows too: among packages whose own activity was fading, those with more dependents were more often kept alive (K1). Absorption into Python did **not** show as a pre-registered result (B1 against): backports as a group did not fade more than other packages. The earliest ones did fade, three or more years after Python took in their feature, but the later ones are still rising, because old Python versions stay in use for years.

![Attraction of new layers by age, and three backports](emergence.png)

*Figure.* **a**, attraction index $A$ of 67 layers by years since each first had ten dependents; grey points are layer-years (open circles: $A$ below 0.1, 41 of 341, of which 27 exactly zero), diamonds are medians; log scale; the dashed line is what size alone predicts. Ages 5, 6 and 7 rest on 24, 12 and 1 layers. **b**, new dependents per year of three backports; vertical lines mark the Python release that added each feature (3.7, 27 June 2018; 3.8, 14 October 2019; 3.11, 24 October 2022). 2026 is scaled to a full year.

## The four predictions

| | Prediction | Result | Verdict |
|---|---|---|---|
| L1 | **Emergence.** At age 0, layers attract more than their size predicts | median $A$ = 1.96; above 1 in 78% of 67 layers | **Held** |
| L2 | **Saturation.** That excess fades with age | Spearman ρ(age, $A$) = −0.27, one-sided $p$ = 2 × 10⁻⁷; negative slope in 76% of 66 layers | **Held** |
| B1 | **Absorption.** Backports decline more than other packages | median decline ratio 0.46 against 0.42 for 696 others; $p$ = 0.23 | **Against** |
| K1 | **Lock-in.** Among fading packages, dependents go with being kept alive | coefficient 0.049 (0.033 to 0.064), 3,158 packages | **Held** |

Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json), layer-years in [results/layers.csv](results/layers.csv), backports in [results/backports.csv](results/backports.csv).

## Details

**Layers by age** (median $A$, number of layers): age 0, 1.97 (67); 1, 1.46 (67); 2, 1.26 (66); 3, 1.31 (60); 4, 1.03 (44); 5, 0.48 (24); 6, 0.93 (12). The layers include pydantic, rich, typer, httpx, fastapi, starlette, polars, jax, transformers, huggingface_hub, openai and the opentelemetry family. **The old core**, in the same terms: numpy's $A$ went from about 1.0–1.2 in 2019–2023 to 0.87–0.93 in 2024–2026, scikit-learn's from 1.1–1.6 to 0.65, pandas's from 1.1–1.3 to 0.86.

**Backports** (decline ratio = mean intake 2024–2025 over the peak year):

| Package | Feature entered Python | Peak year | Decline ratio |
|---|---|---|---|
| dataclasses | 3.7 (2018) | 2021 | 0.03 |
| importlib_metadata | 3.8 (2019) | 2021 | 0.09 |
| importlib-metadata | 3.8 (2019) | 2022 | 0.54 |
| tomli | 3.11 (2022) | 2026 | 0.52, still rising |
| exceptiongroup | 3.11 (2022) | 2025 | 0.73 |

The 3.7 and 3.8 backports fade, with a lag of three or more years; the 3.11 backports had not yet. The other five candidates (contextvars, backports.zoneinfo, graphlib-backport, async-timeout, async_timeout) have between 2 and 18 dependents each. Read after the result, this suggests absorption with a lag set by how long old Python versions stay supported; that reading is not tested here.

**Lock-in.** Among fading packages, a doubling of (1 + dependents) goes with about 3.4 percentage points more chance of being kept alive (66% are kept alive overall). Among packages that were not fading the coefficient is 0.039 (0.033 to 0.044). So the effect is not clearly stronger for fading packages, but it is present where a package's own momentum is failing.

## What this says

1. **Emergence, in this sense, is visible.** A new layer starts by attracting more than its size warrants, then settles towards ordinary attachment. That is the filling phase with R above one, then compression towards one, that the author described for packages and that #177 describes for the needs loop.
2. **Layers replace each other's pull.** The old core's attraction falls below what its size predicts while new layers rise above it. The commons does not only grow; it re-centres.
3. **Lock-in, the author's hysteresis.** What many depend on is kept alive even when its own activity fades: "fixated by a lot of use".
4. **Absorption is not shown.** The idea that proven features move into the foundation fits the earliest backports, but the pre-registered test failed, and a lagged version would need its own test.

## Where I'm unsure or disagree

- **The pattern in L1 and L2 is not unique to EbE.** Attachment models with ageing or fitness predict that new nodes start hot and cool down. L2 rules out plain linear preferential attachment, not those.
- **Arrival is not invention.** Many layers existed before reaching conda-forge.
- **The artifact filter is imperfect.** The layer list still holds some repackaging and infrastructure (`typing_extensions`, `pybind11-abi`, `ros-conda-mutex`, `mpich`, `openmpi`, `qt`). I did not change the list after seeing it.
- **Late ages rest on few layers.** The dip at age 5 (24 layers) and the values at ages 6–7 (12 and 1) are thin.
- **K1 is correlation**, like D79, and partly overlaps D79's finding.
- **One channel, one assistant**; working agreement 7 asks for an outside check.

## Reproduce

From `research/package-vortex`, with the two index files in `DIR`:

```sh
python3 emergence/study.py --check
EBE_DOWNLOAD_TS=1797340577 python3 emergence/study.py --data DIR
python3 emergence/figure.py emergence/emergence.png   # needs matplotlib
```
