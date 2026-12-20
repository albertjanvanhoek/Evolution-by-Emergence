# Pilot, version 2: do rhythm fault lines survive slipping schedules and several places?

**Status:** pre-registration, written and committed before any run of version 2 (5 December 2026). See D59.

**Why.** The literature check ([LITERATURE.md](LITERATURE.md)) shows that the first pilot's core is known. What was not found is how robust an unintended fault line is when real schedules slip. That decides whether the idea matters for real populations.

## Model

As in [PLAN.md](PLAN.md), with two changes:

- **Slips.** After each visit, with probability s the next visit comes one day early or one day late (equal chance) instead of exactly L_i days later. Slip rates s ∈ {0, 0.01, 0.05, 0.2}.
- **Places.** P ∈ {1, 3} places. Each agent has a home place, chosen at random. On each visit, with probability ρ it goes to another place, chosen at random, instead. Cross-place rates ρ ∈ {0, 0.1}. Agents meet only if present at the same place on the same day.

Regimes: composite {6, 8, 12} and prime {5, 7, 11, 13}, as before. N = 200, H = 2 000 days, 20 seeds per condition. Measure: days until 90% know (when reached), share of runs reaching 90%, and final share reached.

## Predictions and what would count against

- **V1 (check).** With s = 0, P = 1, the results of the first pilot are reproduced: composite never reaches 90%; prime always does.
- **V2 (fault lines dissolve with slips).** With P = 1, composite reaches 90% in every run once s ≥ 0.05. *If it does not, fault lines are robust to realistic slipping.*
- **V3 (how fast they dissolve: the decisive test of relevance).** With P = 1, define the ratio R(s) = median days to 90% for composite divided by that for prime.
  - *Fault lines matter in practice* if R(0.05) ≥ 2.
  - *Fault lines are fragile* if R(0.05) < 1.5.
  - Between 1.5 and 2: inconclusive.
  The assistant expects fragile (R(0.05) < 1.5), because one slip shifts the day parity, which is exactly the fault line of the composite regime.
- **V4 (places).** With P = 3 and ρ = 0, neither regime reaches 90%, because places themselves split the population. With ρ = 0.1, both reach 90%, and the composite-to-prime ratio at s = 0 is above 1. *If places with ρ = 0.1 erase the difference at s = 0 (ratio < 1.2), cross-place movement dissolves rhythm fault lines as slips do.*

## Limits, stated in advance

- Slips are symmetric and independent. Real slips may be correlated (holidays, illness).
- The slip rates are guesses at a realistic range; no data were used to set them.
- Not independent: the assistant designs, runs and reports.
