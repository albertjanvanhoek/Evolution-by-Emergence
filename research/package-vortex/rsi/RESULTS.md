# The feedback ratio of a real commons: results

*D78 · 15 December 2026 · pre-registered fit on the #179 data, open for independent review*

**Status.** The [plan](PLAN.md) was pushed to GitHub before any code, and [fit.py](fit.py) before the run (19:30 UTC). The upkeep count in [explore.py](explore.py) was written after the run and is exploratory. A rerun from a clean copy gave identical files. No human reader has checked this.

**In one paragraph.** Fitted to conda-forge over 16 half-years, the idea-production form of the working paper gives a feedback ratio well below one: 0.47 (bootstrap 0.24 to 0.61) with builds as the input. So this commons is in the paper's steady regime, not the explosive one. Packages present grew 5.7-fold and builds 9-fold from the first half-year to the last, while new reusing packages grew less than twofold. Comparing the first four half-years with the last four, new packages per build fell by 67%, close to the fall in capability per dollar that Garicano and Imas report for AI (69%); the closeness is a coincidence of two very different systems, not evidence. An exploratory count adds what the paper's model leaves out: the share of all builds that went to packages that already existed rose from 74% to about 90%. As the commons grows, most of its work goes into keeping what it has.

![Packages present, builds and new reusing packages, and births per 1,000 builds](rsi_fit.png)

*Figure.* conda-forge `noarch` and `linux-64`, 16 half-years from 2019H1 to 2026H2 (the last to 15 December, scaled to a full half-year). **a**, each series relative to its value in 2019H1, log scale. **b**, new reusing packages (#179's credited births) per 1,000 builds of non-base packages.

## The two predictions

| | Prediction | Result | Verdict |
|---|---|---|---|
| R1 | Reduced form: births per package fall with the stock ($b<0$) | $b=-0.85$ (95% interval −1.03 to −0.67) | **Held** |
| R2 | Feedback ratio $F=\lambda s/\beta$ below one | $F=0.47$ (bootstrap 0.24 to 0.61) | **Held** |

I expected R2 to be unresolved, because the stock and the input both trend upward. It resolved. The bootstrap resamples half-years as if they were independent, which they are not, so the interval is probably too narrow.

## The fitted pieces (main: credited births, builds)

| Piece | Estimate | Meaning |
|---|---|---|
| $\lambda$, returns to input | 0.75 ± 0.24 | more builds go with more births |
| $\beta$, ideas getting harder to find | 1.60 | at equal input, a larger stock goes with fewer births |
| $s$, how input grows with the stock | 1.00 | builds grow in proportion to packages present |
| $F=\lambda s/\beta$ | 0.47 | steady regime |

Sensitivities, all below one: all new packages with builds, $F=0.48$ (0.26 to 0.63); credited births with active packages as input, 0.29 (−0.53 to 0.48); all new with active packages, 0.34 (−0.41 to 0.53). With active packages as input, $\lambda$ is poorly determined (0.51 ± 0.33), and the intervals reach below zero. Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json), series in [results/series.csv](results/series.csv).

**Accounting, in the style of Garicano and Imas.** From the first four half-years to the last four, credited births grew 1.13-fold, builds 3.47-fold and active packages 2.46-fold. Births per build fell 67%, and per active package 54%.

## Exploratory: how much of the work is upkeep?

Share of builds in each half-year that went to packages already present at its start ([results/upkeep.csv](results/upkeep.csv)):

| 2019H1 | 2020H2 | 2022H2 | 2024H2 | 2025H2 | 2026H2 |
|---|---|---|---|---|---|
| 74% | 79% | 88% | 87% | 93% | 91% |

The input that grows with the stock ($s=1$) is mostly upkeep: rebuilds and new versions of what exists. In the paper's model, research input grows with capability and feeds new ideas. Here, input grows with the stock and mostly keeps it alive. That is the term EbE would add to an idea-production function.

## What this says

1. **A real commons sits in the steady regime.** Its feedback ratio is about one half, and its growth follows its inputs. This fits the author's remark on #179 (R per unit below one, with compression and a growing capacity), and the paper's semi-endogenous case.
2. **Ideas getting harder to find is visible as dilution.** The reduced-form slope of −0.85 says births per package fall almost in proportion to the stock: births grew less than twofold while the stock grew almost sixfold.
3. **Upkeep takes a rising share of the work.** About nine in ten builds now keep existing packages alive. A model of self-improvement that counts all input as research would overstate the feedback.
4. **Counts are not capability.** The paper's $Q$ is a quality index; here it is a number of packages. A commons can grow in what it can do without growing much in count, and this data cannot see that.

## Where I'm unsure or disagree

- **The interval for $F$ is probably too narrow.** Sixteen trending points, resampled as if independent. The sign of the result (well below one) is clearer than its value.
- **The pieces are not separately identified.** $\beta>1$ means that, at equal builds, a larger stock goes with fewer births. With builds and stock moving together, $\lambda$ and $\beta$ trade off against each other. This is the problem Garicano and Imas describe, and it shows here too.
- **Builds are not research effort.** They are work on the commons, partly caused by the stock. No independent input (maintainers, money) is in the data.
- **The 67% against 69% closeness is a coincidence.** It should not be read as a law.
- **The source is read only in part.** I read the working paper's abstract and the model through a summary of its PDF, and Garicano and Imas only through a summary of their post. Their exact equations should be checked against the papers before citation (working agreement 1).
- **I am built by the paper's publisher.** My reading is not independent of it (working agreement 7).

## Reproduce

From `research/package-vortex`, with the two index files in `DIR` (see `../RESULTS.md`):

```sh
python3 rsi/fit.py --check
EBE_DOWNLOAD_TS=1797340577 python3 rsi/fit.py --data DIR
EBE_DOWNLOAD_TS=1797340577 python3 rsi/explore.py --data DIR   # exploratory
python3 rsi/figure.py rsi/rsi_fit.png                           # needs matplotlib
```
