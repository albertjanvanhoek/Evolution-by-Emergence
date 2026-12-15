# Reach as a network property: results

*D86 · 16 December 2026 · pre-registered study, open for independent review*

**Status.** The [plan](PLAN.md) was pushed before any code (`25a2a1a`), and [study.py](study.py) before the run (`a220972`). The first run stopped in the live-node sensitivity, because dated builds in the index start in late 2017 (one before 2018, 25,522 before 2019). The live-node sensitivity was then limited to the 12 dates from 2021 on, and the change was pushed (`1863028`) before the second run. The main analysis is as planned. No human reader has checked this.

**In one paragraph.** The delta the author was looking for shows up as a network property. From 2018 to 2026 the conda-forge dependency network grew from about 4,200 to 33,000 packages, about 28% a year. Its links grew faster: as nodes to the power 1.24 (N1 held), so links per package rose from 2.6 to 4.2. What a typical package can use, directly or through others, its reach, grew from about 13 packages to about 52, roughly 19% a year. Each doubling of the network multiplied mean reach by about 1.65 (N2 held). Everything also got closer for most of the period: network efficiency rose from 0.17 to about 0.21, then levelled off after 2024 (N3 held for all packages; unresolved for live packages). So no package reproduces above one, but each one can use more of the whole every year. Densification and growing reach are common in growing networks, so this shows the delta exists here without singling out EbE as its explanation.

![Links against nodes, reach and efficiency of the conda-forge network, 2018–2026](reach.png)

*Figure.* conda-forge dependency network at 18 half-yearly dates; base packages left out. **a**, dependency links against packages, log scales; the dotted line is growth in proportion to the first date. **b**, mean number of packages a package can use directly or through others. **c**, network efficiency: mean of 1/(shortest path length), with links taken as undirected. Reach and efficiency are estimated from 2,000 packages drawn at random per date. Blue: all packages; grey: live packages (a build in the two previous years), from 2021.

## The predictions

| | Face | Result (all packages) | Live packages, 2021–2026 | Verdict |
|---|---|---|---|---|
| N1 | Links outgrow nodes | α = 1.24 (1.23 to 1.25) | 1.22 (1.15 to 1.29) | **Held** |
| N2 | Reach grows with the commons | ε = 0.73 (0.67 to 0.78) | 0.73 (0.55 to 0.91) | **Held** |
| N3 | Everything gets closer | +0.0049 a year (0.0037 to 0.0061) | +0.0011 (−0.0012 to 0.0034) | **Held** for all packages, **unresolved** for live packages |

The intervals are too narrow, because the dates follow one another (see the plan).

**The delta, per year** (all packages): packages +28%, links per package +5.9%, mean reach +19%. Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json), per date in [results/snapshots_all_nodes.csv](results/snapshots_all_nodes.csv) and [results/snapshots_live_nodes.csv](results/snapshots_live_nodes.csv).

## What this says

1. **The delta lives in the connections, not in the counts.** Per package, R is below one (D74). But each newcomer brings more links than the one before, and the reach of a typical package grows by about a fifth each year. This is a measurable form of the author's "shared capacity": what one part can use grows faster than any part reproduces.
2. **Reach grows, but slower than the commons.** ε is about 0.73, below one. A typical package can use more packages each year, but a smaller share of the whole: about 0.31% of the network in 2018 and 0.16% in 2026. Reach is local and deepening, not spreading over everything.
3. **Closeness has stopped improving.** Efficiency rose until about 2024 and then flattened or fell slightly, most clearly for live packages. The network still densifies, but its newest parts no longer bring everything closer. This may be the compression the author expected: growth that keeps reach rising without the network becoming ever more tightly knit.

## Where I'm unsure or disagree

- **Generic growth predicts this too.** Many growing networks densify, and in any growing network of dependencies chains get longer, so reach rises. Without a comparison network grown by a rule without the commons' feedback (same number of links per newcomer, targets chosen at random among older packages), I cannot say how much of the delta comes from the commons' own dynamics.
- **The early network is seen through a filter.** Before about 2019 the index holds the old stock without dates. So the first snapshots join all of it at once, and their links are those of builds made later. The live-node series avoids this and agrees on N1 and N2.
- **Reach is what a package can use, not what it does use.** A dependency is a line a packager wrote; installing a package brings its whole reach, whether or not the code calls it.
- **Efficiency treats links as two-way.** This measures how close packages are in the network, not how easily one can use another.
- **One assistant, no outside reader.** Working agreement 7 applies.

## Reproduce

From `research/package-vortex`:

```sh
python3 reach/study.py --check
python3 reach/study.py --data DIR        # DIR holds the two D74 index files; about 3 minutes
python3 reach/figure.py reach/reach.png  # needs matplotlib
```
