# The coupled R: one loop, one unit

*D85 · 15 December 2026 · plan pushed before any code or calculation in this folder*

## Why

D83 measured science using the commons, and D84 measured science giving tools back. Each arrow was measured in its own unit, so together they gave no R. D84's synthesis proposed to "follow the packages that cite a paper and count the papers that later use them". The author: "so please do and add an overall syntesis".

## The loop, in one unit

Count tools per generation:

1. a new tool is used in $k$ papers in the years after it appears;
2. each paper that uses Python tools yields $q$ new tools, measured as papers presenting a Python tool per paper using one (D84, Test A).

So one tool leads, a generation later, to $R_c = k \times q$ new tools. If $R_c > 1$, science and the commons together amplify themselves. If $R_c < 1$, the loop runs on input from outside it.

## Data

**Tools.** D84's random sample of new conda-forge packages with a PyPI record, restricted to cohorts 2018–2022 so that each has four publication years up to 2025 (about 1,490 packages). The D84 primary flag (PyPI text cites a paper) marks the science-born ones. No new PyPI requests are made.

**k, papers that use a tool.** For each package, one NCBI E-utilities count in PubMed Central:
`"<PyPI name>"[body] AND python[body] AND <first-build year>:<first-build year + 3>[pdat]`.
These are papers that name the tool and Python in their full text within four years of the tool's first conda-forge build. Requests are paced at no more than about two and a half a second, and saved with a hash.

**q, new tools per using paper.** From D84's saved counts: PMC papers presenting a Python tool, divided by PMC papers naming any of D83's 18 packages, in the cohort's first-build year.

**Distinct names (sensitivity).** Package names are often ordinary words ("album", "aggregate"), which inflate $k$. The sensitivity keeps only names that contain a hyphen, underscore or digit, contain "py", or are at least 9 characters long.

## Predictions

| | Test | Holds if | Counts against |
|---|---|---|---|
| C1 | Science-born tools are used more by papers | OLS of ln(1 + $k$) on the D84 primary flag, with cohort dummies: the flag's 95% interval (HC1) lies above 0 | the interval lies below 0 |
| C2 | The coupled loop amplifies itself | $R_c$ = (mean $k$ of science-born tools) × $q$, pooled over cohorts 2018–2022 with each cohort's own $q$: the bootstrap 95% interval (2,000 resamples of packages within cohorts) lies above 1 | the interval lies below 1 |

Otherwise unresolved. Both are repeated on distinct names. $R_c$ is also reported for all sampled tools, not only science-born ones, and for each cohort.

## Then: an overall synthesis

After the results, `SYNTHESIS.md` is rewritten as one account of the whole series (D74, D78–D85, and the models in #178, #180, #181 and #182), with each claim scoped and its evidence named. Earlier versions stay in the git history.

## Limits known now

- $k$ counts mentions within four years only. A tool's lifetime use is larger, so $R_c$ is biased down. This matters most if $R_c$ comes out just below 1.
- A mention of a name with "python" is not use. Common-word names inflate $k$. The distinct-name sensitivity is the guard.
- $q$ rests on title and abstract phrases and on 18 packages as a proxy for Python use. Both are rough, and their errors can go either way.
- PMC is mostly the life and health sciences; the tools come from all fields.
- Correlation throughout, and one loop of many: tools are also used outside papers.
