# Does full rebuilding favour composite sizes?

*D72 · 15 December 2026 · model calculations, open for independent review*

**No robust preference appeared.** With all exact optima available, the share of networks at odd composite sizes rose by **0.19 percentage points** relative to regular rings. With three construction rules available at every size it fell by **0.72 points**. That reversal fails the [decision rule recorded before these runs](DESIGN.md).

The distinction that survived the comparison is more specific. **Which layout is available can matter even when the number of layouts and the geometric prices are identical.** In an [exploratory counterfactual](SURVIVAL.md) with the same prime-sized founder and identical size proposals, changing one alternative at 15 sites switches the family from certain eventual extinction to a positive chance of persisting indefinitely. This takes a particular resource interval and a continuing supply of independent patches.

## What was measured

A founder is drawn uniformly over the twelve odd sizes 7 through 29, then uniformly over layouts at that size. Five sizes are composite, so their starting share is $5/12$. Each parent loses three consecutive positions. It usually copies its layout and occasionally proposes a change in shape or size. It must pay for **every** new body, boundary link and delivery. A proposal that it cannot afford leaves no descendants. Each complete daughter takes its recipe to its own patch. A parent can make at most two.

The [design](DESIGN.md) fixes the model and the [implementation](model.py) integrates over all proposals, harvests and losses. At generation 100 we divide the expected number of networks at composite sizes by the expected total number of networks. This answers what fraction we would find across many replicate populations in one environment. Counting bodies or averaging the fractions among surviving families would answer different questions.

Compare each variant to its own regular control. Average the nineteen differences equally across integer caps $K=8,\ldots,26$ on simultaneous harvesting. The usual harvest per active producer is $12U$ with one uniform $U$ per parent. Figures in the last two columns are percentage points. Survival is the probability that a single founder has any descendant at generation 100.

| Comparison | Regular share | Variant share | Change in share | Change in survival |
|---|---:|---:|---:|---:|
| All 51 exact layouts | 45.25% | 45.45% | +0.191 | +0.012 |
| Three templates at every size | 45.25% | 44.53% | −0.723 | +0.417 |
| Exact, mean side length one | 40.69% | 41.03% | +0.338 | +0.103 |
| Exact, harvest $9U$ | 45.15% | 45.59% | +0.438 | −0.001 |
| Exact, harvest $15U$ | 45.41% | 45.52% | +0.113 | +0.017 |
| Exact, one regular 17-site founder | 45.18% | 45.37% | +0.196 | +0.012 |
| Exact, proposals biased towards more layouts | 45.25% | 86.98% | +41.725 | +0.238 |
| Exact, free delivery | 43.06% | 43.06% | 0 | 0 |

[Full summaries](data/summary.csv) and [all 304 arm-by-cap results](data/outcomes.csv) give every size share, expected count, its 100th root, survival and the most frequent size. Displayed differences use the unrounded calculations.

- **Resource supply moves the most frequent size.** In the main comparison it moves from 13 at cap 8 to 29 at caps 24–26. It is the same in both arms at every cap. A peak at 29 may reflect the upper boundary.
- **Composition and survival can move in opposite directions.** All exact layouts raise the composite share in 16 of 19 environments, with changes from −0.027 to +1.011 points. The three templates lower it in all 19, yet raise mean survival.
- **A large fraction can describe a vanishing population.** At cap 8 the main comparison gives its largest increase. Survival is only $3.35\times10^{-8}$ with rings and $3.90\times10^{-8}$ with the exact catalogue. At cap 26 both survival probabilities are near 49%.

## Why counting shapes can mislead

There are 23 exact layouts at 27 sites and one at 29. The primary proposal chooses a size first, then a layout within that size. Writing $g_n$ for the number of layouts, the stationary probability per layout under neutral one-daughter reproduction is $1/(12g_n)$. Indeed, a specific move from size $n$ to a neighbouring layout at size $m$ has probability $0.05/g_m$, and the weighted flow is the same in reverse.

Now accept each size change with an additional factor $\min(1,g_m/g_n)$. Rejections keep the original layout. Between individual layouts in neighbouring sizes, proposal probabilities are now symmetric, $0.05/\max(g_m,g_n)$. Equal weight per layout is stationary. Of 51 layouts, 44 are at composite sizes.

| Exactly one daughter per parent, with no selection | Start | Generation 10 | Generation 100 | Stationary |
|---|---:|---:|---:|---:|
| Size chosen first | 41.67% | 41.67% | 41.67% | 41.67% |
| Acceptance weighted by layout counts | 41.67% | 59.74% | 76.92% | 86.27% |

The [neutral calculation](data/neutral.csv) removes all differential reproductive success. A large excess of composite sizes can therefore arise from the supply of variants alone. The 86.98% in the paid comparison combines that supply rule with resource constraints. The two percentages cannot be subtracted to isolate a causal effect of selection.

Two related questions in the literature are how often phenotypes are generated ([Schaper and Louis](https://doi.org/10.1371/journal.pone.0086635)) and how connectivity changes occupancy among neutral genotypes ([van Nimwegen, Crutchfield and Huynen](https://arxiv.org/abs/adap-org/9903006)). Their systems differ from this one.

## When multiplicity has exactly zero effect

Suppose that, for every parent at size $n$, the total proposal probability to size $m$ is the same $Q_{nm}$. Suppose also that the law of the daughter count given the parent and proposed layout depends only on $(n,m)$. Then one can run two populations with different layout catalogues using identical draws for proposed sizes and daughter counts. Match each daughter to its counterpart and repeat. Starting at the same size, the entire family trees with size labels can be coupled to agree at every generation.

This applies here to the exact catalogue with free delivery. At a given diameter every maximizing $m$-gon has the same perimeter, so every bill at size $m$ is identical. The distribution of harvest depends on the parent size alone. Under the primary proposal, grouping by size therefore gives exactly the regular process. The result holds for every horizon and for extinction. It allows arbitrary numbers of layouts at each size under the two hypotheses. A layout-dependent delivery charge or a change to the size proposal law can break those hypotheses.

## Exploratory checks after the planned comparison

**What if each descendant has equal weight across environments?** Pool the expected counts across caps before computing the fraction. With one founder per cap in expectation, cap 26 supplies about 45% of all descendants. The [pooled comparison](data/pooled.csv) gives 52.621% for rings and 52.602% for exact layouts, a difference of **−0.019 points**. A typical environment and a typical descendant give different answers.

**Which bills matter?** For each parent size, proposed size and loss index, start with the regular bill while retaining the variant's proposal probabilities. Restore the actual bill only when copying the identical blueprint. The mean shift for exact layouts is +0.258 points. Restoring it only when switching blueprints gives −0.068. Changing just the wiring charge gives zero, since exact layouts share a perimeter. In the template comparison, replacing only the wiring charge gives −0.305 and only the delivery charge gives −0.392. The [effects](data/channels.csv) need not add because survival and population composition depend nonlinearly on the bills.

**How exact must an optimum be?** The three templates are a circle, a Reuleaux triangle and a regular Reuleaux pentagon, sampled at equal arclength then scaled to common diameter. A sample can miss a corner. To vary the geometric constraint while holding the three proposal slots fixed, replace each ineligible template by the regular ring at that size. Do this before any rebuilding. Eligibility means the fractional shortfall from the maximum geometric price at that size is at most $\varepsilon$.

| Maximum shortfall allowed, rounded | Last template admitted | Change in composite share |
|---|---|---:|
| 0 | Exact samples only | +0.184 points |
| 1.1835% | 17 sites on the pentagon | +0.004 points |
| 1.4326% | 19 sites on the triangle | −0.089 points |
| 4.7694% | All samples | −0.723 points |

The first reversal in this [finite sequence](data/tolerance.csv) comes when the 19-site triangle becomes admissible. It is a property of these chosen templates, costs and environments. A positive tolerance already permits [infinitely many mathematical shapes](../README.md) at prime sizes. Three templates sample very few of them. They also privilege symmetries of orders three and five. The equal-menu comparison changes both geometry and access to lower-price shapes.

## Calculation and limits

For available work uniform on $[0,R]$ and a bill $C$ per daughter, the probability of at least $\ell$ daughters is $(1-\ell C/R)_+$ for $\ell=1,2$. Average the sum of those two probabilities over losses and multiply by the proposal probability to obtain each mean entry $M_{ij}$. Expected counts advance by $x_{t+1}=x_t M$. Start the survival probabilities at one and use the [separate backward recursion](SURVIVAL.md#why-the-bounds-work) because siblings share the proposed blueprint. The finite tables use floating-point evaluation. There is no random sampling error or significance test.

The model supplies possible blueprints in advance. It shows what happens to their frequencies under a specified way of generating variation. It cannot explain how a rebuilding system first discovers them, or how it pays for memory, coordination and the supply of fresh patches. A physical implementation would also need a measured delivery law. These conditions limit any general claim about prime and composite sizes.

## Reproduce

From `research/prime-organizations`, with the Python standard library, run

```sh
python3 -B -m unittest -v
python3 -B -m population.report /tmp/ebe-population
diff -ru population/data /tmp/ebe-population
python3 -B -m population.certificate
python3 -B -m population.figure > /tmp/ebe-survival.svg
diff -u population/survival.svg /tmp/ebe-survival.svg
```

[report.py](report.py) writes the six tables. [diagnostics.py](diagnostics.py) contains the additional cost and tolerance checks. [certificate.py](certificate.py) verifies the separate long-run bounds. [figure.py](figure.py) draws the matched pair. [test_population.py](test_population.py) checks energy accounting, proposal balance, direct transport calculations, sibling survival, output consistency and the certificates.
