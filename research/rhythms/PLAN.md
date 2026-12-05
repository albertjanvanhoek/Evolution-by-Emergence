# Pilot: when do rhythms let a population mix?

**Status:** pre-registration, written and committed before any run (5 December 2026). See D59.

**Who:** the assistant proposed this direction and builds and runs the pilot itself, after the author said: "Follow your heart - and lets look into rhythms". It is not an independent test (D47, D51).

## Why rhythms

The cohesive-sizes pilot (D58) found that properties of single sizes shrank under testing, while properties of relations held. Coprimality is a relation: two numbers share no divisor. This pilot moves the prime story from the size of one network to the relation between two cycles.

## Background fixed by arithmetic

Agent i visits a shared place every L_i days, on days t ≡ φ_i (mod L_i). Two agents meet on days when both are present. By the Chinese remainder theorem:
- agents i and j ever meet if and only if φ_i ≡ φ_j (mod gcd(L_i, L_j)); with random phases this happens with probability 1/gcd(L_i, L_j);
- when they meet, they meet every lcm(L_i, L_j) days.

So coprime rhythms always meet, but rarely; rhythms that share a divisor either never meet, or meet more often. If every rhythm in a population shares a divisor g, agents present on days in different classes mod g never meet: the population splits into g groups. For two random whole numbers, the chance of being coprime is 1/ζ(2) ≈ 0.608, and the mean of 1/gcd is ζ(3)/ζ(2) ≈ 0.731 (classical; to be checked numerically in the run).

## Model

- N = 200 agents. Each gets a period L_i drawn uniformly from a regime's set, and a phase φ_i uniform in 0 … L_i − 1.
- Horizon H = 2 000 days. Every agent present on a day meets every other agent present that day.
- **Meeting graph:** agents linked if they meet at least once within H.
- **Spread:** one random agent knows something on day 0. On each day, everyone present learns it if anyone present knows it. Record the day by which 90% know it (or "not reached").
- **Contacts:** the mean number of others an agent meets per day it is present, to compare regimes at similar effort.
- 20 seeds per condition.

**Regimes** (mean presence per day in brackets):
- same 7: every L = 7 (0.143);
- same 8: every L = 8 (0.125);
- composite: L ∈ {6, 8, 12} (0.125);
- prime: L ∈ {5, 7, 11, 13} (0.128);
- mixed: L ∈ {5, …, 13} (0.122).

## Predictions and what would count against

- **R1 (arithmetic check).** Same 7 splits into 7 groups, same 8 into 8, composite into 2 (all its periods are even, so day parity never changes), prime and mixed into 1. *If not, the model or the code is wrong.*
- **R2 (mixing).** Prime and mixed reach 90% within the horizon in every seed; composite never exceeds about half, same 7 and same 8 never exceed about one in seven or eight; while mean contacts per present day differ by less than 15% between composite and prime. *If prime does not reach 90% in every seed, or contacts differ by more than 15% (so effort, not arithmetic, explains the difference), R2 fails.*
- **R3 (the relation predicts better than the rate).** Over 200 random period sets (3 to 5 distinct periods from 4 … 20):
  - the number of groups equals the gcd of all periods in the set in at least 95% of sets;
  - among sets with gcd 1, adding the mean pairwise 1/gcd (over agents) to a regression of log(days to 90%) on mean presence raises R² by at least 0.05.
  *If the second part fails, the relation adds nothing beyond how often agents show up.*
- **R4 (connectors).** In the composite regime, adding m agents with period 5 (odd, coprime to 2) joins the two groups for m = 1, and the days to 90% fall as m grows over {1, 2, 5, 10}. *If one connector does not join the groups, the model is wrong; if speed does not improve with m, R4 fails.*

## Limits, stated in advance

- One shared place, exact periods, no noise in attendance. Real schedules slip.
- R1 and the connectivity part of R4 follow from the Chinese remainder theorem; they check the code more than the idea. R2's speed comparison, R3 and R4's speed are the informative parts.
- No literature check has been done on meeting schedules of periodic agents, which may well be studied (scheduling, temporal networks, periodical cicadas). It is needed before calling anything new (D47).
