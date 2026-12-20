# Is upkeep aimed at what others depend on? Results

*D79 · 15 December 2026 · pre-registered test on the #179 data, open for independent review*

**Status.** The [plan](PLAN.md) was pushed to GitHub before any code, and [test_dependents.py](test_dependents.py) before the run (19:50 UTC). The check in [explore.py](explore.py) was written after the run and is exploratory. A rerun from a clean copy gave identical files. No human reader has checked this.

**In one paragraph.** Among 27,530 conda-forge packages that existed two years before the download, those that more other packages depended on received more builds and more new versions over the next two years, even at equal age and equal past activity. Both pre-registered tests held, and every sensitivity agreed. The effect is moderate: a doubling of (1 + dependents) goes with about 10% more builds and 8% more new versions, against roughly 25% and 18% before past activity is taken into account. So the rival account, that maintainers simply keep tending what they already tended, explains more than half of the raw pattern, but not all of it. Within the limits of correlational data from one channel, this commons does aim part of its upkeep, and part of its improvement, at what others rely on.

![Builds, new versions and the share kept alive, by number of dependents](upkeep.png)

*Figure.* Non-base packages first built before 15 December 2024 (27,530), grouped by how many packages born before that date depended on them; package counts under each group in **b**. **a**, mean builds, mean new version strings and mean past builds per year, December 2024 to December 2026. **b**, share with at least one build in that window. Raw means without adjustment; the regression below adjusts for age, past activity, R packages and `noarch`.

## The two predictions

Coefficient $\beta_{\rm dep}$ on $\ln(1+\text{dependents})$, with age, past activity, R packages and `noarch` controlled; heteroskedasticity-robust 95% intervals.

| | Outcome in the window | $\beta_{\rm dep}$ | 95% interval | Verdict |
|---|---|---|---|---|
| T1 | Builds (upkeep) | 0.134 | 0.120 to 0.147 | **Held** |
| T2 | New versions (improvement) | 0.106 | 0.092 to 0.120 | **Held** |

Without the past-activity control the coefficients are 0.323 and 0.241. Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json); 224 packages without any timestamp were excluded.

## Sensitivities (all agree in sign)

| | T1 builds | T2 new versions |
|---|---|---|
| S-a, only packages with a build in the window (20,549) | 0.049 (0.037 to 0.061) | 0.065 (0.050 to 0.079) |
| S-b, fractional dependents | 0.179 (0.154 to 0.203) | 0.168 (0.143 to 0.193) |
| S-c, without the top 1% (more than 45 dependents) | 0.143 (0.128 to 0.159) | 0.108 (0.092 to 0.123) |
| S-d, dependents over all builds before the window | 0.135 (0.122 to 0.147) | 0.113 (0.100 to 0.125) |

S-a is the most telling. Among packages that are still alive, the effect is a third of the full one for builds. Much of the link runs through whether a package is kept alive at all: 71% of packages with no dependents had a build in the window, against 93% of those with 20 or more ([results/bins.csv](results/bins.csv)).

## Exploratory: automated rebuilds

conda-forge rebuilds a package when a dependency it uses changes. If packages with many dependents also had many dependencies of their own, they would be swept up in more rebuilds, and the link would need no aim. Adding the number of a package's own non-base dependencies as a further control leaves both coefficients almost unchanged: 0.132 (0.119 to 0.146) for builds and 0.107 (0.094 to 0.121) for new versions ([results/explore.json](results/explore.json)). This kind of automated rebuild does not explain the link.

## What this says

1. **"Keep alive what keeps you alive" has a measurable trace here.** Packages that others depend on are more often kept alive and get more upkeep, beyond their own past activity.
2. **"Improve it for the next generation" has a weaker but real trace.** New versions follow dependents too, at about 8% per doubling.
3. **Most of the raw pattern is habit.** Past activity explains more than half of it. The part attributable to being depended on is real but moderate.
4. **Together with D78.** Most of the commons' work is upkeep (D78), and that upkeep leans towards what others rely on (D79). This is the shape of a commons that keeps alive what keeps it alive. It is not yet evidence that it does so *because* of that dependence.

## Where I'm unsure or disagree

- **Correlation, not cause.** A package can attract dependents because its maintainers are active, and stay active for the same reason. Past activity is controlled, but not the maintainers' character or funding.
- **Automated rebuilds, in part.** Controlling a package's own dependencies (exploratory, above) leaves the link intact. Other automated work, such as rebuilding everything for a new Python version, is not separated.
- **A new version is not always an improvement**, and a rebuild can carry real fixes.
- **The rival account is thin.** Without maintainer identities, "tend your own" is represented only by past activity.
- **One channel, one assistant.** Working agreement 7 asks for an outside check.

## Reproduce

From `research/package-vortex`, with the two index files in `DIR`:

```sh
python3 upkeep/test_dependents.py --check
EBE_DOWNLOAD_TS=1797340577 python3 upkeep/test_dependents.py --data DIR
EBE_DOWNLOAD_TS=1797340577 python3 upkeep/explore.py --data DIR   # exploratory
python3 upkeep/figure.py upkeep/upkeep.png    # needs matplotlib
```
