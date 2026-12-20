# The vortex: results

*D82 · 15 December 2026 · pre-registered study on the #179 data, open for independent review*

**Status.** The [plan](PLAN.md) was pushed to GitHub before any code, and [study.py](study.py) before the run (20:49 UTC). A rerun from a clean copy gave identical files. No human reader has checked this.

**In one paragraph.** The author defined the vortex as a growing commons that makes building faster, more efficient, more possible and better. Of the four faces tested on conda-forge, one held, two failed and one was unresolved. New packages did not come to stand on more of the commons once format and platform were controlled, while their own size grew (E against). The share of new packages that combine two parents never used together before stayed high, about 70%, but fell slightly (P against). Uptake of new layers did not become clearly faster (F unresolved). Later cohorts were more often still built in their third year (B held), which is the one face that moved the vortex's way, and it has a strong rival explanation: automated rebuilding, which (from memory, unchecked) grew over the same years. At the level of packages in one channel, the vortex as defined is not visible.

![Leverage, new combinations, uptake and lasting by cohort](vortex.png)

*Figure.* Non-base packages first built in 2019–2026, with repackaging and infrastructure filtered as in D80. **a**, median number of packages a new package stands on (circles, left axis) and median size of its own first builds (squares, right axis). **b**, share of new packages with two or more parents whose parents include a pair never used together before; all such packages, and those with two or three parents. **c**, share reaching ten dependents within three years. **d**, share still built in their third year. Panels c and d use cohorts 2019–2023, the ones with three full years observed. These are raw cohort values; the tests in the table use the regressions and comparisons fixed in the plan.

## The four faces

| | Face | Result | Verdict |
|---|---|---|---|
| E | **More efficient**: stand on more, add less | stands on: slope −0.009 per year (−0.026 to 0.007); own size: +0.112 per year in log bytes (0.093 to 0.132), with format, platform and R controlled | **Against** (own size grows; no rise in leverage) |
| P | **More possible**: novelty holds up as the commons grows | share with a never-seen pair: 72.8% (2019–2021) against 71.0% (2024–2026); difference −1.9 points (−3.4 to −0.3) | **Against** (a slight fall) |
| F | **Faster**: later layers are taken up faster | Spearman ρ(birth year, years to tenth dependent) = −0.10, one-sided p = 0.085, 192 packages | **Unresolved** |
| B | **Better, as lasting**: later cohorts last longer at equal age | +3.7 percentage points per birth year (3.2 to 4.3), controlling platform, R, own dependencies and early dependents | **Held** |

Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json), cohort values in [results/cohorts.csv](results/cohorts.csv).

## Details

- **Leverage.** The raw cohort medians of packages stood on rose from 11 (2019) to 23 (2023) but jump about from year to year (11 in 2024, 23 in 2025, 19 in 2026). The controlled slope is flat. Own size, controlled for the switch to the `.conda` format, grew about 12% a year.
- **Novelty.** Across all years, about seven in ten new packages with two or more parents combine a pair never used together before, and among those with two or three parents about half do. Novel pairs make up 43–69% of all parent pairs in a year. The space of combinations is far from exhausted, but it is not growing faster than it is used.
- **Uptake.** Only about 1–2% of each cohort reaches ten dependents within three years: 2.1% in 2019, then 0.8–1.1% in 2020–2023.
- **Lasting.** The share still built in the third year rose from 53% (2019) to 69% (2022) and was 57% for 2023.

## What this says

1. **The vortex, as defined, does not show at package level in this channel.** New packages do not stand on more while adding less, novel combinations do not become more common, and uptake does not clearly speed up.
2. **The one face that moved, lasting, has a rival account.** conda-forge uses bots that rebuild many packages for new compilers and Python versions; that this automation grew over these years is from the assistant's memory, not checked. An automated rebuild counts as "still built". D78's rising share of upkeep points the same way.
3. **The commons is far from saturated.** Seven in ten new packages still try a combination nobody tried before. That fits an open landscape, but not an accelerating one.
4. **Where the vortex might still be.** If it exists, it may sit in what a package can do (capability), not in how much it stands on or how big it is; or in the coupled system the author described, where people, problems and tools outside the channel meet it (D81). Neither is visible in the indexes.

## Where I'm unsure or disagree

- **The measures are proxies.** Archive size is a rough measure of what a package adds; a transitive dependency count is a rough measure of what it stands on; a never-seen pair of parents is a rough measure of a new opportunity.
- **E's verdict rests on own size.** The leverage slope alone was flat, not negative. The plan counted significant growth in own size as the signature of bloat, and that is what decided E.
- **B's rival was named in advance only in part.** The plan controlled dependents, not automation. Separating bot rebuilds from human releases needs data the indexes do not hold.
- **F rests on 192 packages.**
- **One channel, one assistant**, no outside reader yet.

## Reproduce

From `research/package-vortex`, with the two index files in `DIR`:

```sh
python3 vortex/study.py --check
EBE_DOWNLOAD_TS=1797340577 python3 vortex/study.py --data DIR
python3 vortex/figure.py vortex/vortex.png   # needs matplotlib
```
