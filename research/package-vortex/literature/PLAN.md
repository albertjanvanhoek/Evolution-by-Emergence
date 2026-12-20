# The vortex in the coupled system: Python tools in the research literature

*D83 · 15 December 2026 · plan pushed before any code or calculation in this folder*

## Why

D82 found no vortex at package level inside conda-forge. The author's reading (D81) is that "the "R of progress" is more abstract than one function or package - the progress comes from the growing commons", coupled to the world outside the channel. He suggested measuring "papers in different domains citing python packages over the years", and, when OpenAlex could not be reached from code, asked: "just find a different way instead of openalex".

**Source.** PubMed Central (PMC), counted through NCBI's E-utilities (`esearch`, `db=pmc`), which code can reach. PMC holds full texts in biology, medicine and neighbouring fields, so "domains" here are fields within the life and health sciences. Physics, economics and the social sciences are not covered. Feasibility checks before this plan (syntax and timing only) showed that a count query takes about 0.3 seconds and that a `[body]` search returns hits.

## Definitions

- **Mention.** A package name in the body of a full text (`term[body]`), in a year of publication (`YYYY[pdat]`).
- **Packages** (query term; PyPI name for the first upload date): numpy; scipy; matplotlib; scikit-learn (`"scikit-learn"[body] OR sklearn[body]`); pandas (`pandas[body] AND python[body]`, since "pandas" is also an animal); seaborn; statsmodels; networkx; biopython; tensorflow; keras; pytorch (PyPI `torch`); xarray; dask; plotly; scanpy; napari; snakemake. JAX and polars are left out because their names are common words.
- **Release.** The year of the package's first upload to PyPI, fetched from `pypi.org/pypi/<name>/json`. For older packages this can be later than their real first release.
- **Domains** (title and abstract terms): neuroscience `(neuron*[tiab] OR brain[tiab] OR cortex[tiab] OR neural[tiab])`; genomics `(genom*[tiab] OR sequencing[tiab] OR transcriptom*[tiab])`; ecology and evolution `(ecolog*[tiab] OR biodiversity[tiab] OR species[tiab] OR evolution*[tiab])`; epidemiology and public health `(epidemiolog*[tiab] OR prevalence[tiab] OR cohort[tiab] OR "public health"[tiab])`; clinical `(patient*[tiab] OR clinical[tiab] OR hospital*[tiab])`; imaging `(imaging[tiab] OR microscopy[tiab] OR MRI[tiab])`. Domains overlap.
- **Share.** $s_p(y,d)$ = mentions of package $p$ in year $y$ and domain $d$, divided by all PMC records of that year and domain. "All" means no domain filter.
- **Any tool.** The OR of all package terms.
- **Years.** 2005–2025 for all-field counts; 2010–2025 for domain counts. 2026 is incomplete and left out.
- **Threshold.** $T$ = 1 mention per 10,000 records.

Requests are sent one at a time, at most about two and a half per second (NCBI's limit without a key is three), with the raw counts saved to a file and hashed.

## Predictions

| | Face | Holds if | Counts against |
|---|---|---|---|
| C1 | **Faster.** Later packages reach the threshold sooner after release | Spearman ρ(release year, years from release to first year with $s_p(y,\text{all})\ge T$) < 0, one-sided p < 0.05, for packages first uploaded 2006–2020 | ρ > 0 with one-sided p < 0.05 |
| C2 | **Wider.** Later packages reach more domains within five years of release | Spearman ρ(release year, number of domains with $s_p\ge T$ in release year to release + 5) > 0, one-sided p < 0.05, packages first uploaded 2010–2020 | ρ < 0 with one-sided p < 0.05 |
| C3 | **Coupling.** The share of papers using any of these tools rises in every domain | slope of ln $s_{\text{any}}(y,d)$ on year, 2012–2025, has a 95% interval above 0 in all six domains | the interval lies below 0 in any domain |
| C4 | **More combined.** Papers that use these tools use more of them together | Spearman ρ(year, $\sum_p$ mentions / any-tool mentions), 2012–2025, > 0 with one-sided p < 0.05 | ρ < 0 with one-sided p < 0.05 |

Otherwise unresolved. A package that never reaches the threshold by 2025 is given the years from release to 2025 plus one (censored at the end, which works against C1). C1 and C2 rest on fewer than twenty packages and have little power.

## Limits known now

- One literature (PMC), mostly life and health sciences; open-access full texts dominate what `[body]` can search, and PMC's share of full texts changes over time, which the share partly but not fully corrects.
- A mention is not use, and a name can appear for other reasons.
- PyPI first upload is a proxy for release.
- Domain terms are a rule of thumb, and domains overlap.
- Correlation throughout.
