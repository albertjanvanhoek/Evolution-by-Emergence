# The vortex: does a growing commons make building faster, more efficient, more possible and better?

*D82 · 15 December 2026 · plan pushed before any code or calculation in this folder*

## Why

The earlier studies counted things: offspring per package (D74), births per build (D78), builds per package (D79), attraction of new layers (D80). The author wrote that this is "all non-vortex formulation", and defined the vortex: "the growth of the commons allow for more, and more diverse opportunities for new packages to arrive. So within the full landscape of packages efficiency is increasing - more things can be done faster", adding "(faster, more efficient, better, etc)". He asked for the study ("Yes please").

On this definition, R per package below one is no evidence against the vortex: a commons can add fewer packages per unit of work while each new package does more. Each of the four faces below has a non-vortex alternative that predicts the opposite, so each test can fail.

## Data and shared definitions

The same conda-forge indexes, download time and definitions as #179 (`../PLAN.md`); the artifact filter of D80 (`../emergence/PLAN.md`). A package's *first dependencies* are the non-base dependencies of its builds in the first 30 days. Its *first builds* are those builds. Birth cohorts are calendar years of first build.

The indexes record an archive size for every build, in two formats (`.tar.bz2`, and `.conda` from about 2022), which compress differently. Every size measure therefore carries a format control.

## 1. More efficient: leverage

For each new non-base, non-artifact package born 2019–2026:
- **stands on**: the number of non-base packages in the transitive closure of its first dependencies (following each package's own first dependencies);
- **adds itself**: the median archive size of its first builds (log bytes).

Ordinary least squares with robust (HC1) errors, controls: `noarch`, R package, `.conda` format of the first build.

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| E | New packages stand on more without growing themselves | slope of ln(1 + stands on) on birth year has a 95% interval above 0, **and** the slope of ln(own size) does not have an interval above 0 | the first slope's interval is below 0, **or** own size grows significantly (the signature of plain dependency bloat) |

## 2. More possible: new combinations

For each new package with at least two non-base parents (as in #179), its parent pairs. A pair is *novel* if no earlier package (initial stock included, using its first dependencies) had both parents among its first dependencies. Share of such packages with at least one novel pair, per birth year 2019–2026.

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| P | The space of combinations grows faster than it is used up | the share in 2024–2026 minus the share in 2019–2021 has a 95% interval above 0 | that interval lies below 0 (novelty falls as the space is explored) |

Otherwise unresolved. **Reported alongside:** the share of all parent pairs that are novel, per year (a package with more parents has more chances of a novel pair); the same share among packages with exactly two or three parents.

## 3. Faster: uptake of new layers

Non-artifact packages first built 2019–2023 that reach ten dependents within three years of their first build. Time to the tenth dependent, in years.

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| F | Later arrivals are taken up faster | Spearman ρ(birth year, time to tenth dependent) < 0, one-sided p < 0.05 | ρ > 0 with one-sided p < 0.05 in that direction |

Otherwise unresolved. **Reported alongside:** the share of each cohort's non-artifact packages that reach ten dependents within three years.

## 4. Better, measured as lasting

For non-artifact packages born 2019–2023 whose third year has fully passed: kept alive in year three (any build between two and three years after the first). Linear probability model, robust errors, controls: `noarch`, R package, ln(1 + number of first dependencies), ln(1 + dependents gained in the first two years) — the last so that lasting is not just being held up by dependents (D80's lock-in).

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| B | Later cohorts last better at equal age | slope on birth year has a 95% interval above 0 | interval below 0 |

Otherwise unresolved. "Better" here means "lasting longer at equal age", not quality in a user's sense; the indexes hold no measure of quality.

## Limits known now

- Standing on more is not automatically efficiency: deep stacks also bring fragility and upkeep (D78). E tests leverage against bloat, not against fragility.
- Archive size is a rough measure of what a package adds; formats and platforms differ, and are controlled only by flags.
- Novel combinations of dependencies are a proxy for new opportunities, not the opportunities themselves.
- All correlation, one channel, arrival is not invention (D80).
