# The vortex in the coupled system: results

*D83 · 15 December 2026 · pre-registered study, open for independent review*

**Status.** The [plan](PLAN.md) was pushed to GitHub before any code, and [study.py](study.py) before the fetch (21:07 UTC). The 2,340 counts were fetched from NCBI's E-utilities for PubMed Central between 21:07 and 21:36 UTC and saved with their hash ([data/counts.json](data/counts.json), [data/counts.sha256](data/counts.sha256)). PMC is a live database, so a later fetch will give somewhat different counts; the analysis rerun from the saved counts gives identical files. No human reader has checked this.

**In one paragraph.** Outside the channel, two faces of the vortex show. The share of PubMed Central papers whose text names at least one of 18 Python packages rose in every field we looked at, by 27% to 51% a year from 2012 to 2025. In neuroscience it went from about 0.2% to 10% of papers, and in clinical work from under 0.02% to 2.7% (C3 held). Papers that use these tools name more of them together: 1.41 packages per using paper in 2012, 1.81 in 2025 (C4 held). The other two faces did not show. Later packages did not reach a set share of papers sooner after release (C1 unresolved), and they did not spread to more fields within five years, partly because most packages reached all six fields anyway (C2 unresolved). So the commons is coupled to science more and more strongly, and it is combined more, but new tools do not spread faster.

![Share of PMC papers naming the packages, by field, and packages per using paper](literature.png)

*Figure.* PubMed Central, counted through NCBI E-utilities on 15 December 2026. **a**, papers whose body text names at least one of 18 Python packages, as a share of all PMC papers in the field and year, 2010–2025, log scale. Fields are defined by title and abstract terms and overlap. **b**, the sum of per-package counts divided by the number of papers naming any of them, all fields, 2012–2025.

## The four predictions

| | Face | Result | Verdict |
|---|---|---|---|
| C1 | **Faster.** Later packages reach 1 in 10,000 papers sooner after release | Spearman ρ(release year, years to threshold) = 0.03, 18 packages | **Unresolved** |
| C2 | **Wider.** Later packages reach more fields within five years | ρ = −0.11, 13 packages; 8 of them reached all six fields | **Unresolved** |
| C3 | **Coupling.** The share of papers using these tools rises in every field | slopes of the log share 0.24 to 0.41 per year, every interval above 0 | **Held** |
| C4 | **More combined.** Using papers name more of the tools | 1.41 (2012) to 1.81 (2025), ρ = 0.96, one-sided p = 5 × 10⁻⁸ | **Held** |

Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json), yearly shares in [results/shares_all.csv](results/shares_all.csv).

## Details

**Share of papers naming any of the packages, 2012 and 2025:** neuroscience 0.19% and 10.3%; genomics 0.32% and 7.1%; imaging 0.11% and 5.9%; ecology 0.21% and 4.5%; clinical 0.017% and 2.7%; epidemiology 0.031% and 2.5%.

**Years from first PyPI upload to 1 in 10,000 papers:** 0 for scipy, biopython and pytorch; 1–3 for tensorflow, keras, numpy, scanpy, matplotlib and scikit-learn; 4–6 for seaborn, plotly, statsmodels, networkx, napari, snakemake and pandas. xarray and dask, tools mostly used outside the life sciences, did not reach the threshold here. The order shows no trend with release year.

## What this says

1. **The coupled system shows growth that the channel alone does not.** Inside conda-forge, R per package is below one and the vortex is not visible (D74, D82). Seen from the literature, the same commons is taken up by a fast-growing share of research in every life-science field. This fits the author's reading in D81: the R of progress belongs to the commons coupled to the world outside it.
2. **Combination grows.** A paper that uses these tools uses more of them together over time. That is the "more efficient" face in a form the indexes could not show: the commons is used as a combined toolkit.
3. **Speed and breadth of spread do not grow.** New tools are not taken up faster than older ones were, and most reach every field within five years whenever they arrive. The coupling deepens, but its pace for a single tool does not accelerate.

## Where I'm unsure or disagree

- **The neuroscience field catches machine learning.** Its terms include "neural", so papers on neural networks count as neuroscience. That likely inflates its share, and probably its growth.
- **C4 is partly built in.** More of the 18 packages exist in later years (pytorch, scanpy, napari), so later papers have more to combine. The rise fits the vortex's "more possible", but a fixed list of tools that all existed in 2012 would be a cleaner test; the any-tool count for such a list was not fetched.
- **A mention is not use**, and "pandas" was required to appear with "python" to avoid the animal; some mentions remain ambiguous.
- **PMC is one literature.** It covers the life and health sciences, mostly through open-access full texts, and its holdings change over time; the share corrects for the number of papers, not for how their full texts became searchable.
- **The counts are from a live database** and were fetched once.
- **One assistant, no outside reader.** Working agreement 7 applies.

## Reproduce

From `research/package-vortex`:

```sh
python3 literature/study.py --check
(cd literature/data && sha256sum -c counts.sha256)   # the saved counts
python3 literature/study.py --analyse            # from the saved counts
python3 literature/study.py --fetch              # a new fetch, about 30 minutes; counts will differ somewhat
python3 literature/figure.py literature/literature.png   # needs matplotlib
```
