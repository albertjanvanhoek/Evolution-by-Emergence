# Can a fixed set of tools become more useful?

D86 · 15 December 2026 · [Program](search_order.py) · [Full results](data/search_order.txt) · [Robot comparison](PROBES.md)

**A yearly update saved 8.82% of checks compared with the order based on 2019 counts. It also saved 0.87% compared with the best single order chosen in hindsight.** This is an exploratory replay of data from [EbE #179](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/179). I selected the question and comparisons after reading that study. The smaller gain changes sign for some shorter windows.

## What the data make possible

A learner has 18 tools. It has to find a particular one by checking them in order at one unit of cost per check. It can remember how often each tool was needed last year. **Does that memory help enough to pay for revising the order?**

I used the [saved PubMed Central search counts](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e714cae4548dbc850cb74fc0058b1b020160576f/research/package-vortex/literature/data/counts.json) to supply the changing mix of targets. I chose 2019 as the first full calendar year after all 18 packages had a recorded PyPI upload. Each pair of a paper and a package mentioned in it counts as one target. A paper naming three packages supplies three targets. Repetitions of one name within a paper add nothing.

The history is observed. The search task and its cost are imposed. The same 18 tools are available to each policy. The counts come from a later snapshot of the literature, so a preceding year's total may include records indexed subsequently. Scientists may already know a tool, reach it by direct lookup, or use several tools together. This experiment cannot estimate their hours saved or the number of new capabilities they acquired.

## One menu, four ways of ordering it

For each year from 2020 through 2025, let $c_{it}$ count papers matching tool $i$. Searching an order with ranks $r_{it}$ costs $\sum_i c_{it}r_{it}$. Ties receive their mean rank. Across the six years there were 215,729 paper–tool pairs.

| Order | What determines it | Total checks | Mean checks |
|---|---|---:|---:|
| Frozen | Frequency in 2019 | 1,182,359 | 5.4808 |
| Updated each year | Frequency in the preceding year | 1,078,109 | 4.9975 |
| Best single order in hindsight | Pooled frequencies in 2020–2025 | 1,087,541 | 5.0412 |
| Best order for each year in hindsight | That year's frequencies | 1,067,622 | 4.9489 |

Each hindsight order is optimal for its information set. If a more frequent target comes after a less frequent one, swapping them reduces the cost. The two hindsight orders use future information and serve as benchmarks.

The updating rule saves **104,250 checks (8.82%)** against the 2019 order and **9,432 checks (0.87%)** against even the best single order chosen after seeing all six years. Most of the apparent gain over 2019 can thus also be achieved by a well-chosen fixed order. Only the smaller difference establishes an advantage over *every* fixed order for this task and window.

The rank improvement also appears within each of the six field filters when the orders are estimated separately. The filters overlap, so they cannot be treated as independent replications.

| Field filter | Number of pairs | Frozen mean | Updated mean | Best fixed mean | Saving vs best fixed |
|---|---:|---:|---:|---:|---:|
| Clinical | 70,244 | 5.022 | 4.628 | 4.709 | 1.70% |
| Ecology | 21,723 | 5.817 | 5.497 | 5.517 | 0.35% |
| Epidemiology | 21,492 | 5.195 | 4.656 | 4.686 | 0.65% |
| Genomics | 36,952 | 6.536 | 5.548 | 5.558 | 0.18% |
| Imaging | 29,751 | 4.981 | 4.418 | 4.480 | 1.38% |
| Neuroscience | 60,954 | 4.338 | 4.140 | 4.189 | 1.15% |

## An exact price for adapting

Call the best fixed cost $S$, the best year-specific cost $O$, and last year's order applied to this year's targets $L$. Let $K$ cover the additional cost of observing, remembering, computing and implementing the updates, in units of one check. Write $G=S-O$ for the opportunity to benefit from change and $E=L-O$ for the loss due to lag. Updating beats every fixed order when $G>E+K$. Here the advantage is

$$
S-L-K=(S-O)-(L-O)-K=19{,}919-10{,}487-K.
$$

Changing demand creates an opportunity worth 19,919 checks to a perfect predictor. Following last year's demand loses 10,487 of them. Updating pays here exactly when its extra cost is less than **9,432 checks**, or **0.0437 checks per target**. This assumes a pooled budget with no deadline. The actual cost of updating was not measured.

There is a useful pairwise interpretation. Each target costs one check for itself and one for each tool earlier in the list. For tools $i,j$, the contribution to $S-O$ is

$$
\min\left(\sum_t c_{it},\sum_t c_{jt}\right)-\sum_t\min(c_{it},c_{jt}).
$$

It is positive only if the two frequencies exchange order. The contribution to $L-O$ is the absolute gap in their counts whenever last year's ordering is wrong, with half the gap on a previous tie. Among the 153 pairs the net contribution was positive for 14, negative for 13 and zero for 126. A small number of consequential reversals carries the aggregate result.

**Example.** TensorFlow was mentioned more often than NumPy through 2023 in the comparison years. NumPy moved ahead by 369 in 2024 and 2,104 in 2025. The best single order for these six years still puts TensorFlow first. The lagged rule misses the switch in 2024, then puts NumPy first in 2025. This pair alone contributes 2,104 checks to the saving against the best fixed order.

## How fragile is the result?

- **Change the window.** Against a new hindsight optimum for each window ending in 2025, annual updating saves 0.87% starting in 2020, 0.43% starting in 2021 and 0.03% starting in 2022. It costs 0.44% extra starting in 2023 and 0.69% extra starting in 2024. The gain depends on the history over which the fixed design has to perform.
- **Omit individual packages.** Removing any one package and reranking gives savings of 0.39% to 1.08% against the best fixed order over 2020–2025. Omitting PyTorch reduces the advantage over the 2019 order from 8.82% to 4.53%.
- **Change the sequence.** Keep 2019 first, then try all 720 permutations of the six target years. In each ordering the learner sees only the preceding year's counts. The observed chronology uniquely minimises this cost. The median ordering costs 1,136,087 checks. This describes temporal structure in the data. A secular trend can produce it. It cannot establish causation, and the diagnostic was chosen after seeing the results.

## How I would read the main claims in #179

The [synthesis](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e714cae4548dbc850cb74fc0058b1b020160576f/research/package-vortex/SYNTHESIS.md) puts several different quantities in one table. They answer different questions.

- **Reuse and maintenance.** The package analysis gives fractional reuse credit of 0.20–0.39 over three years. Giving every parent full credit instead puts three of the five cohort means above one. The maintenance study finds more subsequent builds and versions among packages with more dependents after adjustment. This is evidence that maintenance tracks dependency. The records do not show whether that effort improved the next search.
- **The feedback ratio and hub growth.** A fitted input–output ratio near 0.47 and an early share of attention around twice a size-based expectation have different denominators. Their thresholds cannot be interpreted as the same count of descendants.
- **Science as a second route.** Using the [package rows](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e714cae4548dbc850cb74fc0058b1b020160576f/research/package-vortex/coupled-r/results/k_by_package.csv) and the PR’s [exploratory exclusions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/e714cae4548dbc850cb74fc0058b1b020160576f/research/package-vortex/coupled-r/word_names.txt), 108 of 213 citation-flagged package entries had a PMC hit within four publication years. **70 of the 108 had zero recorded new dependents within two years.** Under the planned distinctive-name rule, 37 of 63 with hits had zero such dependents. The windows differ and names can mislead. A package graph alone misses a substantial share of the signals visible in the literature.
- **The coupled R remains unidentified.** I reproduced the point estimates 2.906 with all names, 1.401 with the planned name filter and 0.263 after the 22 exclusions. The product combines four years of mentions with an aggregate ratio from the starting year. The tool-presenting papers in its numerator are not linked to the papers in its denominator or to the sampled parent tools.

Even with perfect names, credit allocation matters. In 2025 there were 36,962 papers naming at least one of the selected tools and 66,803 paper–tool pairs. Applying the same ratio of 572 candidate tool papers per 36,962 papers to every pair would allocate about 1,034 credits for those 572 candidates. This same-year example illustrates how giving each tool full credit can count a paper repeatedly. The four-year estimate has different inputs. It shows why the product alone cannot establish that the loop is above or below replacement.

For an attribution study, identify the software released by each returning paper, date the release, identify verified upstream tools used to build it and split at most one unit per distinct new tool across its parents. Keep unassigned credit visible. A causal estimate would additionally need a comparison for which new tools would still have appeared without the parent.

## The next question for the robot

[PR #183](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/183) supplied a new tie order each round. In this replay a fixed rule uses previous observations to choose a ranking. Neither establishes that the learner has acquired a better rule for learning.

A sharper experiment would let #182's robot pay to keep a record of which tests reduced uncertainty in previous rounds. Keep the menu, plate histories and pulse budget matched for a first comparison. Compare learned priorities with a fixed order, a fresh random order, and the same learning rule fed shuffled histories. Charge for recording and computing priorities. Then allow future probe acquisition to depend on the results and repeat. If the gain survives only in the second comparison, investigate which newly acquired probes made it possible.

## Reproduction

Run the [program](search_order.py) from this directory. It uses four pinned inputs in [revision e714cae](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/e714cae4548dbc850cb74fc0058b1b020160576f/research/package-vortex). It verifies the hashes, computes the rank costs in two equivalent ways, checks the data sensitivities and reproduces the three coupled point estimates. The workflow checks out the pinned data separately and compares the output with [the saved report](data/search_order.txt). This replay does not query PMC, reconstruct the raw conda-forge graph, or refit the regressions. Use either a checkout of the pinned revision or the optional download command.

```sh
python3 search_order.py /path/to/research/package-vortex
# Or fetch only the four saved inputs from the pinned public revision
python3 search_order.py --download
```
