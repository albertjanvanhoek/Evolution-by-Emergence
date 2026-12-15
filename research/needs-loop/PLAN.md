# Plan: when do kept inventions create enough new needs to keep going?

**Status:** frozen before the needs-loop model was run. 15 December 2026. D71 in [DIALOGUE.md](../../DIALOGUE.md).

**Already known when this was written.** Part A (`circuits.py`) was run in conversation first, so its results are not predictions. Part B (`needs_loop.py`) had not been written or run. Its predictions below were derived on paper.

## Question

A generator with a fixed decoder only fills in the space it was trained on. A loop of make, test, keep and build reaches further, but in Part A the list of useful jobs was written by hand. What happens when **kept things create the next needs**, and keeping costs something? Where is the tipping point between stopping and going on?

## The model (Part B)

State: `K` kept things and `O` open needs.

- **A need belongs to the thing that created it.** It is met by combining that thing with one particular partner. It did not exist before that thing was kept.
- **Try.** Each try combines two kept things. If the pair meets an open need, the result is kept: `K` goes up by one, and the new thing creates a random number of new needs, `v` on average (Poisson).
- **Fade.** An open need disappears at rate `d` (people work around it, the moment passes).
- **Pay.** The number of tries per unit of time is the free budget: `E(K) = B + s*K`. `B` is outside support. `s` is what one kept thing yields minus what it costs to keep. When `s < 0`, a new thing is refused if the budget could not carry it.
- **Where to look:**
  - *everywhere*: any two kept things. One open need is hit at rate `p = 2E / (K(K-1))`;
  - *nearby*: a kept thing and one of its `w` neighbours. `p = E / (K*w)`. This assumes the answer does lie nearby;
  - *everywhere, with search tools*: as *everywhere*, but kept things also make search better, so tries are multiplied by `K/100`.

## What follows on paper

An open need is met before it fades with chance `p/(p+d)`. So one kept thing leads on average to

    R(K) = v * p(K) / (p(K) + d)

further kept things. `R` above 1: needs pile up. `R` below 1: they run out. This is the reproduction number of an epidemic, with one difference: `p` depends on how much is already kept.

1. **Looking everywhere dilutes.** With `s > 0`, `p` falls like `2s/K`. So `R` ends below 1 for every `v` and every `s`, as long as needs fade at all. The turning point is where `p(K*) = d/(v-1)`.
2. **Overshoot.** At `K*` there is still a stock of open needs. Growth goes on until it is used up. The final size solves `O0 + integral from K0 to Kf of (v - 1 - d/p(k)) dk = 0`.
3. **Looking nearby does not dilute.** With `s > 0`, `p` tends to `s/w`, so `R` tends to `v / (1 + d*w/s)`. The tipping point is

       s * (v - 1) > d * w

4. **Any growth of the neighbourhood brings the stall back.** If `w` grows with `K` to any positive power, `p` goes to 0.

## Predictions

Settings for B1 unless stated: `v = 2`, `d = 0.01`, `B = 100`, `s = 1`, `w = 50`, start `K0 = 20`, `O0 = 20`, stop at 5000 kept things, 200 runs.

| | Design | Prediction |
|---|---|---|
| B1a | everywhere, `s = 0` | stalls; median final size within 10% of the formula in 2 |
| B1b | everywhere, `s = 1` | stalls; same |
| B1c | nearby, `s = 0` | stalls; same |
| B1d | nearby, `s = -0.5` | stalls at or below the ceiling of 200 |
| B1e | nearby, `s = 1` | at least 95% of runs reach 5000 |
| B1f | everywhere with search tools, `s = 1` | at least 95% of runs reach 5000 |
| B2 | nearby, `B = 0`, one open need at the start | share of runs that go on matches the branching formula within sampling error |
| B3 | nearby, `B = 0`, grid over `v` and `s/(d*w)` | runs go on only on the side where `s(v-1) > d*w` |
| B4 | as B1e with `B = 0`, `w = 50*(K/100)^a`, `a` = 0.25 and 0.5, stop at 20000 | both stall, within 10% of the formula |
| B5 | B1a and B1c again with every thing, neighbour and pair written out | same median final size as the count version, within 10% |

## What would count against this

- A design predicted to stall reaches the cap in more than 5% of runs.
- B1e or B1f stalls in more than 5% of runs.
- B5 disagrees with B1: then the count version does not describe the process it claims to describe.

## What this cannot show

- `v`, the number of needs per kept thing, is **put in**. The model says what follows if inventions create needs. It does not show that they do.
- A need here has no content. It is a pair that has to be found. The model counts novelty; it does not produce a new kind of usefulness.
- The formulas and the simulation rest on the same assumptions. Agreement checks the arithmetic and the code, not the world.
