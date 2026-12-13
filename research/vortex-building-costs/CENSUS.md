# Three dates on every five-vertex starting tree

**Outcome of [the original plan](PLAN.md).** The primary test found a range of opening funds where joint operation helped on all 125 starts, but the stricter criterion for two successive decisions passed on **none**. There is no common reserve guaranteed to work across all starts. The ranges are computed separately. No independent sampling or statistical inference is involved.

[Plan before search](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/afc6a11af14e75ceae20f49a67fdc5aa34a1ac94) · [Code before search](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/09d8872c8189f0e412546b7d5944a3077b85465d) · [First results](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/c130ddfa80ec9eb7fe01982fcc2d6c399019c607)

## Method

The initial service contract is specific to each tree. It exactly covers the initial resistance for service 04. Each schedule has three decisions, each adding a missing unit link or waiting. One wait-only schedule, 18 single-build schedules, 90 two-build schedules and 120 three-build schedules give 229 per tree. Select those attaining the minimum possible worst pair resistance under unlimited funding first. Then minimize starting capital over these schedules separately in each arm. Capital must cover the largest prefix of cumulative purchases less preceding net income. See [the work law](NETWORK.md).

For the first test, the minimum opening capital in the full model must be strictly less than the best among three controls. These charge the original stand-alone prices, deny use of positive margins or impose both. For the second test, the minimum capital among schedules with three strictly rising net margins must fall below those controls **and** four one-step interventions. Each intervention suppresses one preceding action's price or margin benefit at decision two or three. Positive margins count only for the two intervals that have already happened. The final rate is evaluated to check a rise, never used to pay for the last purchase.

[All starts](starts.csv) map to 15 classes under relabeling that preserves the service pair as a set. Every labelled start was evaluated. Results were checked within each class before printing one representative. These classes do not contribute equal numbers of labelled trees.

| Test | Duration | Upkeep | Joint, of 125 | Stricter, of 125 | Stricter, of 15 classes |
|---|---:|---:|---:|---:|---:|
| Primary | 1 | 0.1 | 125 | **0** | **0** |
| Shortest | 0.25 | 0.1 | 75 | 0 | 0 |
| Short | 0.5 | 0.1 | 125 | 0 | 0 |
| Long | 2 | 0.1 | 50 | 2 | 1 |
| Longest | 4 | 0.1 | 56 | 18 | 2 |
| Free upkeep | 1 | 0 | 125 | 83 | 10 |
| High upkeep | 1 | 0.5 | 69 | 0 | 0 |
| Old network for entire build | 1 | 0.1 | 125 | 0 | 0 |

See the [generated summary](summary.csv). Duration scales the service work and contract, with upkeep per interval held fixed. This differs from upkeep per unit time in the subsequent continuous model.

## Why the first positive sensitivity case needed another test

In the star 01 02 03 04 the best route adds 14, 24 and 34 in any order. Service resistance goes from 1 to 2/3 to 1/2 to 2/5. At duration 1 the last drop is exactly cancelled by 0.1 of extra upkeep. Strict growth fails. At duration 2 the net margins are 17/30, 4/5 and 9/10. The full rising route needs opening capital 2/15 + ln(20), while the closest intervention needs 2/15 + ln(64/3).

However, the binding shortfall can occur one decision after the intervention. And opening funds can pay for part of the second and third purchases. The [whole-link analysis](WHOLE.md) therefore changed the task to one where the grant is exhausted on purchase one and a continuing service must remain viable. That was a separate, selected construction.

## Reading the evidence

In [thresholds.csv](thresholds.csv), each pair of digits denotes an undirected edge. A dash means wait. The columns `full` through `cash3` are exact minimum opening reserves. The `_path` columns give one minimizing order, with `route` for full. `ties` counts all minimizing full schedules. `rising_floor` is blank when no strictly rising schedule reaches the goal. `joint_ceiling` and `two_ceiling` are the least reserves required by the relevant competitors. The qualifying interval includes its lower bound and excludes its upper bound. [census.py](census.py) and [network.py](network.py) decide without rounding. The latter also compares resistance by minors with a grounded voltage solve on all 728 connected graphs and checks 31,400 single-edge updates.

This census optimizes construction in a known world. It gives the planner free foresight and costs neither discovery nor verification. No inference about the frequency of good strategies, acquisition of methods or biological learning follows.
