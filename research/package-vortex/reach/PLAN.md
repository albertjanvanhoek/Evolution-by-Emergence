# Reach as a network property: do links outgrow nodes?

*D86 · 16 December 2026 · plan pushed before any code or calculation in this folder*

## Why

Every study so far counted things: packages, papers, dependents. The author thinks the R of progress lies elsewhere: "it is in the shared capacity - the efficiency", something that "has a growht rate, it has a delta", and proposed: "Perhaps we ought to giv eot a network metric". The assistant proposed calling it *reach*: what a part can do for a given effort, using what is shared. The number of parts can grow with R ≤ 1 while the network's connectedness grows faster than its size. That faster growth would be the delta.

## Data

The conda-forge index used in D74 to D85 (noarch and linux-64, downloaded 2026-12-15 13:16:17 UTC), read with `analyse.load`. No new downloads.

## The network at a date

Snapshots on 1 January and 1 July of each year from 2018 to 2026: 18 dates.

- **Nodes:** packages with at least one build at or before the date, or with builds that have no timestamp (the oldest stock). Base packages (`analyse.is_base`) are left out.
- **Links:** from a package to each package named in the dependencies of its latest build at or before the date. For a package whose builds have no timestamp, the union of the dependencies of those builds. Only links to nodes present at the date are kept.

**Sensitivity:** only *live* nodes, those with a build in the two years before the date, and links among them.

## Measures

- $N$ and $L$: nodes and links at each date.
- **Reach of a node:** the number of other nodes it can use, directly or through others (following links forward).
- **Efficiency:** the mean of 1/(shortest path length) over all ordered pairs of distinct nodes, with links taken as undirected and 1/∞ = 0.

Reach and efficiency are estimated from 2,000 nodes per date drawn at random (seed 0). Efficiency uses each drawn node as a source against all nodes.

## Predictions

| | Face | Holds if | Counts against |
|---|---|---|---|
| N1 | **Links outgrow nodes.** | OLS slope α of ln $L$ on ln $N$ over the 18 dates has a 95% interval above 1 | the interval lies below 1 |
| N2 | **Reach grows with the commons.** | OLS slope ε of ln(mean reach) on ln $N$ has a 95% interval above 0 | the interval lies below 0 |
| N3 | **Everything gets closer.** | OLS slope of efficiency on year has a 95% interval above 0 | the interval lies below 0 |

Otherwise unresolved. Each is repeated on live nodes; a verdict that changes is reported. Reported alongside: the delta, as the yearly growth of mean reach and of links per node.

## Limits known now

- The 18 dates follow one another, so their errors are not independent. Intervals from OLS are too narrow.
- Densification and rising reach are common in growing networks of many kinds. A result here does not single out EbE; a result against it would count.
- A dependency is a link a packager wrote down, not use. Reach counts what a package can use, not what it does use.
- The oldest stock has no timestamps, so before 2018 the network is seen only as it stood then.
- Correlation throughout.
