# Results, version 2: slipping schedules and several places

**Pilot, 5 December 2026.** Run by the assistant after [PLAN_V2.md](PLAN_V2.md) was committed. Not independent. Code: [rhythms_v2.py](rhythms_v2.py) (about 4 seconds); output: `rhythms_v2.json`.

## Short version

- **Rhythm fault lines are fragile when schedules slip.** If one visit in a hundred comes a day early or late, the composite population, which never mixed with exact schedules, mixes fully in every run, at about 1.6 times the time of the prime population. With one slip in twenty visits, the difference is almost gone (1.1 times).
- **Moving between places does not cross a rhythm fault line.** With three places and one visit in ten to another place, prime rhythms mixed in every run; composite rhythms never did. A fault line in time is crossed only by a change in time.
- **So divisor fault lines matter where schedules are rigid**, such as automated systems, strict rosters and strictly kept cohorts, and fade where attendance is irregular. That is consistent with how the two literatures use the idea: sensor protocols rely on exact timing, and schedule cohorts in epidemiology work as long as they are kept strict.

## Against the predictions

**Slips, one place:**

| Slip rate s | Composite: runs reaching 90% | Composite: median days | Prime: runs reaching 90% | Prime: median days | Ratio R(s) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 of 20 | — | 20 of 20 | 20.5 | — |
| 0.01 | 20 of 20 | 35 | 20 of 20 | 21.5 | 1.63 |
| 0.05 | 20 of 20 | 22 | 20 of 20 | 20 | 1.10 |
| 0.2 | 20 of 20 | 19.5 | 20 of 20 | 17 | 1.15 |

- **V1 (check): held.** The first pilot is reproduced at s = 0.
- **V2: held.** Composite reaches 90% in every run once s ≥ 0.05, and already at s = 0.01.
- **V3: fragile.** R(0.05) = 1.10, below the threshold of 1.5 set in advance. This is what the assistant expected. A single slip changes an agent's day parity, which is exactly the composite regime's fault line.

**Three places:**

| Condition | Composite: runs reaching 90% | Composite: median final share | Prime: runs reaching 90% | Prime: median days |
| --- | --- | --- | --- | --- |
| ρ = 0, s = 0 | 0 | 0.17 | 0 | — (final share 0.33) |
| ρ = 0, s = 0.05 | 0 | 0.33 | 0 | — (final share 0.33) |
| ρ = 0.1, s = 0 | 0 | 0.50 | 20 | 28.5 |
| ρ = 0.1, s = 0.05 | 20 | 35 days (median) | 20 | 28.5 |

- **V4: partly failed.** Without movement between places (ρ = 0) neither regime reaches 90%, as predicted: places split the population on their own. But with ρ = 0.1 and exact schedules, the plan predicted that both regimes would reach 90%. Composite did not, in any run: moving between places joins the places but leaves the day-parity fault line intact. The alternative in the plan ("cross-place movement dissolves rhythm fault lines as slips do") is therefore rejected. Only with slips as well (s = 0.05) did composite reach 90%, at 1.23 times the prime time.

## What this means

- **For the rhythms idea:** a shared divisor is an exact fault line only while timing is exact. It dissolves quickly with small irregularities in timing, and it is not dissolved by mixing across places. Fault lines in time are crossed by changes in time.
- **For real populations:** unintended divisor fault lines will rarely matter where attendance is irregular. They can matter in rigid systems. Deliberate cohorting by schedule, as used in epidemiology, needs strict timing to work, which is consistent with that literature (see [LITERATURE.md](LITERATURE.md)).
- **For Evolution by Emergence:** the relation between rhythms is real but weak against noise. Small irregularities act as connectors across time. One reading, offered for the author's view: some noise in timing is what keeps a population from splitting along its own rhythms.

## Limits

- Slips are symmetric and independent; real slips are often correlated (holidays, illness, weekends).
- The slip rates were chosen as a plausible range, not from data.
- Not independent; no further literature check beyond [LITERATURE.md](LITERATURE.md).
