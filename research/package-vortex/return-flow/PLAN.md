# The return direction: does science give tools back to the commons?

*D84 · 15 December 2026 · plan pushed before any code or calculation in this folder*

## Why

D83 measured one direction of the coupling: research papers using Python tools. The author asked for the other one: "Ok - lets do the return direction". If the R of progress belongs to the commons coupled to the world outside it (D81), the loop needs both arrows: science uses the commons, and science adds to it. This plan tests the second arrow in two ways, one from each side.

## Test A. Papers that present a Python tool (PubMed Central)

**Source.** NCBI E-utilities, `esearch`, `db=pmc`, as in D83. The using-paper counts are taken from D83's saved file (`literature/data/counts.json`, the "any" item), not fetched again.

**Return paper.** A paper whose title or abstract presents a Python tool:
`("python package"[tiab] OR "python library"[tiab] OR "python toolkit"[tiab] OR "python module"[tiab] OR "python tool"[tiab] OR "python framework"[tiab] OR "python software"[tiab] OR "implemented in python"[tiab] OR "open-source python"[tiab])`.
Counted by year of publication, for all of PMC and for D83's six fields (same title/abstract filters).

**Ratio.** $q(y,d)$ = return papers / using papers, in year $y$ and field $d$.

**Years.** 2014–2025. Earlier years have too few return papers for a log ratio.

| | Holds if | Counts against |
|---|---|---|
| A1. The return grows | slope of ln(return papers, all fields) on year, 2014–2025, has a 95% interval above 0 | interval below 0 |
| A2. The return keeps pace with use | slope of ln $q(y,\text{all})$ on year, 2014–2025, has a 95% interval inside (−0.05, +0.05) per year: the loop is closed in proportion | — |
| A3. The return speeds up | the same slope has its 95% interval above 0 | — |
| A4. Science mostly takes | the same slope has its 95% interval below 0 | — |

A2, A3 and A4 are rival readings; at most one can hold, and none may. Field-level slopes of ln $q$ are reported as secondary, with years where a field has zero return papers left out and counted. An exploratory count, not tested: the share of all papers with `github.com[body]`, by field and year (code released or used; the two cannot be told apart).

## Test B. Packages born from science (conda-forge and PyPI)

**Population.** Packages in the conda-forge index already used in D74 to D82 (downloaded 2026-12-15 13:16:17 UTC), loaded with `analyse.load` and `analyse.build` (30-day dependency rule, base packages excluded), that:
- first appear in 2018–2024 (not stock);
- are not R packages (`r-` prefix);
- have a PyPI source in `channeldata.json` (`source_url` on `files.pythonhosted.org` or `pypi.io`/`pypi.org`), which gives their PyPI name.

**Sample.** 300 per cohort year at random (seed 0), or all if fewer: about 2,100 packages. For each, PyPI's JSON (`pypi.org/pypi/<name>/json`) is fetched once, paced at no more than five requests a second, and saved with its hash. Only `info.description`, `info.summary` and `info.project_urls` are kept.

**Science-born (primary flag).** The description, summary or project URLs contain a link or identifier for a paper: `doi.org/`, `doi:10.`, `arxiv.org/abs` or `arxiv.org/pdf`, `biorxiv.org`, `medrxiv.org`, `joss.theoj.org`, or a bare `10.NNNN/` DOI. **Strict flag (sensitivity):** the primary flag, and the text also contains `cite`, `citation`, `citing` or `please reference`.

**Dependents.** Later packages in the channel that list it as a parent within two years of its first build (unit count, from `build`'s parent lists). Two years keeps the 2024 cohort inside the download.

| | Holds if | Counts against |
|---|---|---|
| B1. More of the new packages come from science | logistic regression of the primary flag on cohort year: slope's 95% interval above 0 | interval below 0 |
| B2. What science gives back feeds the commons | OLS of ln(1 + dependents within two years) on the primary flag, with cohort-year dummies and ln(1 + own parents): the flag's coefficient has a 95% interval (HC1) above 0 | interval below 0 |

Otherwise unresolved. B1 and B2 are repeated with the strict flag; a verdict that changes is reported.

## Check of the flag

After the analysis, 40 flagged packages are drawn at random (seed 1). For each, the text around the first match is read and classed as (a) the package's own paper, (b) another paper, such as a method it implements or a dependency, or (c) not a paper. The share in (a) is reported with the results. This is the assistant's own reading and is marked as such; an outside reader should repeat it.

## Limits known now

- PyPI descriptions are the latest version's, not the text at first release, so a paper published after the package can still raise the flag.
- A DOI in a description is a proxy for "came out of science"; tools written for science without a paper are missed, and links to other papers are counted.
- Only packages with a PyPI source; compiled packages built from GitHub archives are left out.
- PMC covers mostly the life and health sciences; title and abstract phrases miss tools presented in other words.
- Correlation throughout. "Feeds the commons" means being depended on, which also follows popularity, field and age.
