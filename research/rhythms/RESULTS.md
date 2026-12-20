# Results: when do rhythms let a population mix?

**Pilot, 5 December 2026.** Run by the assistant after [PLAN.md](PLAN.md) was committed. Not independent. Code: [rhythms.py](rhythms.py) (about 7 seconds); output: `rhythms.json`.

## Short version

- **Shared divisors in rhythms split a population exactly.** If every rhythm shares a divisor g, the population falls into g groups that never meet. Identical calendars split it most: everyone on a weekly rhythm, each on their own weekday, gives 7 groups that never mix.
- **Contacts do not tell you whether a population mixes.** All regimes gave about 25 contacts per visit (within 3% between the composite and prime regimes). Yet the composite rhythms {6, 8, 12} never let news reach more than 57% of the population, while prime rhythms {5, 7, 11, 13} reached 90% in every run, in a median of 21 days.
- **One agent with an off-beat rhythm joins the groups.** A single agent with period 5 in the composite population joined its two groups every time.
- **Whether a population mixes is set by the arithmetic of its rhythms; how fast it mixes, once it does, is set mostly by how often people show up.** Adding the relation between rhythms (mean 1/gcd) to a model of spreading time that already has the presence rate added only 0.03 to R². The prediction was at least 0.05, so this part failed.
- **The zeta function appears twice.** The share of coprime pairs is 1/ζ(2) ≈ 0.608, and the mean chance that two agents with random rhythms and phases ever meet is ζ(3)/ζ(2) ≈ 0.731.

## Against the predictions

**Pair facts** (all pairs up to 2 000): share coprime 0.6083 (1/ζ(2) = 0.6079); mean of 1/gcd 0.7312 (ζ(3)/ζ(2) = 0.7308).

**R1 (arithmetic check): held.** Groups in every seed: same 7 → 7; same 8 → 8; composite → 2; prime → 1; mixed → 1.

**R2 (mixing): held.**

| Regime | Groups | Runs reaching 90% (of 20) | Median days to 90% | Largest share reached | Contacts per present day |
| --- | --- | --- | --- | --- | --- |
| same 7 | 7 | 0 | — | 0.21 | 28.5 |
| same 8 | 8 | 0 | — | 0.17 | 24.9 |
| composite {6, 8, 12} | 2 | 0 | — | 0.57 | 24.8 |
| prime {5, 7, 11, 13} | 1 | 20 | 21 | 0.97 | 25.6 |
| mixed {5 … 13} | 1 | 20 | 17 | 0.94 | 24.4 |

Contacts differ by 3% between composite and prime, well under the 15% limit. The wording "never exceeds about one in seven" for same 7 was loose: the largest share reached was 0.21, because the seven weekday groups differ in size by chance.

**R3 (the relation predicts better than the rate): partly held.**
- The number of groups equalled the gcd of all periods in **200 of 200** random sets.
- Among the 187 sets with gcd 1 (all of which reached 90%), R² for log(days to 90%) was 0.580 with presence alone and 0.608 with mean 1/gcd added: a gain of **0.028**, below the 0.05 the plan required. **This part failed.**

**R4 (connectors): mostly held.**

| Agents with period 5 added | Groups | Runs reaching 90% | Median days to 90% |
| --- | --- | --- | --- |
| 0 | 2 | 0 | — |
| 1 | 1 | 20 | 29.5 |
| 2 | 1 | 20 | 26 |
| 5 | 1 | 20 | 18.5 |
| 10 | 1 | 20 | 20 |

One connector joined the groups every time. Speed improved from 1 to 5 connectors, but not from 5 to 10, so "days fall as m grows" holds only up to 5.

## What this means

- **Rhythms are a relation, and the relation decides whether a population mixes.** This is the prime story moved from the size of one group to the relation between cycles, and it is exact: a shared divisor in everyone's rhythm is a fault line that no amount of contact can cross.
- **Primes are the safest rhythms** because they share no divisor with any shorter rhythm; mixed rhythms do just as well. As in the cohesive-sizes pilot, what matters is the absence of a shared divisor, not primality as such.
- **The relation decides *whether*, not *how fast*.** Once a population is connected, spreading speed depends mostly on how often agents show up. That limits what the arithmetic can explain.
- **A single off-beat member reconnects a split population.** That is the seam and liaison idea of the primes chapter (D56) in the language of rhythms: one return route across a fault line is enough to join, more routes make it faster, up to a point.

## Limits

- One shared place, exact periods, no slips. Real people attend several places and change days. Real fault lines will be partial.
- R1 and the joining part of R4 follow from the Chinese remainder theorem; they check the code. The informative parts are R2's comparison at equal contacts, R3 and R4's speeds.
- No literature check has been done. Meeting patterns of periodic agents, synchronised schedules and periodical cicadas are studied fields; this is needed before calling anything new (D47).
- An analogy worth checking, not a claim: contact surveys in epidemiology count contacts. In this model, equal contact counts hide whether a population can mix at all.
