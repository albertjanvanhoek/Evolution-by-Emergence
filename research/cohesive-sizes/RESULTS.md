# Results: are prime sizes stepping stones for a growing network?

**Pilot, 5 December 2026.** Run by the assistant after the plan in [PLAN.md](PLAN.md) was committed. Not independent (see PLAN.md). Code: [landscape.py](landscape.py) and [fluctuating.py](fluctuating.py); output: `landscape.json`, `fluctuating.json`.

## Short version

- **At a fixed size, a prime size never splits.** That is arithmetic, and the run confirms it.
- **As soon as the size fluctuates, primes lose their advantage.** Every prime above 2 sits between two even numbers. What predicts how long a network stays whole is the cohesion of the sizes it actually visits (R² about 0.9), not whether its centre is prime (R² below 0.1).
- **Along the growth path, primes thin out, but cohesive sizes do not.** The share of primes falls from 25% to 8% between 100 and a million; the share of sizes with cohesion of at least 0.9 stays near 21%, and the largest gap between them stays at most 22, while prime gaps grow to 114.
- **The zeta function does appear, but not where expected.** The average cohesion along the growth path settles at 6/π² ≈ 0.608, which is 1/ζ(2): the chance that two random whole numbers share no divisor. That is the zeta function at s = 2, not on the critical line of the Riemann hypothesis.
- **The strong form of the idea does not survive in this model.** "Primes are the cohesive stepping stones" is replaced by "sizes with few small divisors are; primes are the top of that graded landscape".
- **Two flaws in the assistant's own design** are reported below. The vortex and "new layer" part of the idea was not tested: the hysteresis in this model was built in.

## Part A: the landscape along the growth path

Cohesion C(n) = φ(n)/(n − 1): the chance that a ring of n nodes with a random step stays whole.

| Sizes | Share prime | Share with C ≥ 0.9 | of which not prime | Mean cohesion | Largest prime gap | Largest gap between sizes with C ≥ 0.9 |
| --- | --- | --- | --- | --- | --- | --- |
| 3–100 | 24.7% | 24.7% | 0.0% | 0.634 | 8 | 8 |
| 100–1 000 | 15.9% | 20.1% | 4.2% | 0.610 | 20 | 14 |
| 1 000–10 000 | 11.8% | 22.0% | 10.2% | 0.608 | 36 | 18 |
| 10 000–100 000 | 9.3% | 21.3% | 12.0% | 0.608 | 72 | 22 |
| 100 000–1 000 000 | 7.7% | 21.3% | 13.7% | 0.608 | 114 | 22 |

- The largest prime gap below a million (114, after 492 113) matches the known value.
- All prime gaps from 31 on stay below 0.32 · √p · ln p. That is far inside the bound the Riemann hypothesis gives (constants aside), as expected at these sizes.
- The mean cohesion converges to 6/π² = 1/ζ(2). That the chance of two random whole numbers sharing no divisor is 6/π² is a classical result (from the assistant's knowledge, not checked here); the table agrees with it.

**Reading.** On the path of growing networks, primes become rare. A growing network does not have to wait for the next prime to find a cohesive size: sizes whose divisors are all large (such as 1 003 = 17 · 59) fill the gaps. As networks grow, primes become a smaller part of the cohesive sizes.

## Part B: a network whose size fluctuates under a drifting rule

### What the predictions said, and what happened

**Main parameters (q = 0.1, τ = 5): the run is degenerate.** Every network whose size fluctuates ends up permanently split, at every centre. The reason is a flaw in the assistant's design: divergence D only grows while the network is split and never decays, so after one long split the chance of re-joining (exp(−D/5)) becomes negligible and the split state absorbs. The predictions cannot be judged on this run.

**Check parameters (q = 0.3, τ = 20): informative.** Integration fraction, mean over centres:

| Window, scale | Prime | Near-prime composite | Highly composite | P1: prime − highly composite | P2: prime − near-prime |
| --- | --- | --- | --- | --- | --- |
| w = 1, near 100 | 0.561 | 0.533 | 0.548 | +1.3 pp | +2.8 pp |
| w = 1, near 1000 | 0.546 | 0.545 | 0.721 | −17.5 pp | +0.2 pp |
| w = 3, near 100 | 0.566 | 0.549 | 0.584 | −1.8 pp | +1.7 pp |
| w = 3, near 1000 | 0.572 | 0.541 | 0.605 | −3.3 pp | +3.2 pp |

| Window | R², windowed cohesion | R², centre is prime |
| --- | --- | --- |
| w = 1 | 0.935 | 0.061 |
| w = 3 | 0.909 | 0.002 |

At a fixed size (w = 0): prime centres stay whole all the time (1.00); near-prime composites between 0.84 and 0.93 of the time, close to their cohesion; highly composite centres rarely (0.00 to 0.16).

- **P1 failed** (prime centres were not 5 points better than highly composite ones; in two cases they were worse). But the comparison is confounded, a second flaw in the design: a window around an odd centre contains fewer odd sizes than a window around an even centre, and odd sizes are far more cohesive. Highly composite centres are even, so their windows are better. P1 as designed does not test what it was meant to test.
- **P2 held**: near-prime composites came within 3.2 points of primes in every case. Being prime is not the special property; having no small divisors is.
- **P3 held clearly**: the cohesion of the sizes a network visits explains its integration well (R² 0.91 to 0.94); whether its centre is prime explains almost nothing (R² 0.06 or less).

### Hysteresis

With the check parameters, a connected network that split within the last 10 periods was integrated between 67% and 98% of the time, depending on the centre, against 100% for one that had not. This difference is built into the repair rule and is not a finding.

## What this means for the idea

The idea as agreed: on the path of growing networks, prime sizes are the cohesive minima under rules nobody chose; the Riemann hypothesis says how regularly they occur; reaching one could be a step to a new layer, with hysteresis.

- **"Prime sizes are cohesive"**: true at a fixed size; it is arithmetic.
- **"They are the stepping stones on the growth path"**: not supported here. Once size moves, a network lives in a neighbourhood of sizes, and every prime's neighbourhood includes even numbers. Cohesion belongs to the neighbourhood, and cohesive neighbourhoods are made mostly of sizes with no small divisors, primes or not.
- **"The Riemann hypothesis says how regularly they occur"**: true of primes, but in this model prime spacing matters little, because near-cohesive sizes fill the gaps (largest gap 22 against 114 for primes up to a million). The zeta function enters instead through the average cohesion, 1/ζ(2).
- **"Reaching one is a new layer, with hysteresis"**: not tested. The hysteresis here was put in by hand.

A refined version that this pilot supports, and that a replication could test properly:

> Along the path of growing networks under rules nobody chose, cohesion is a graded property of the sizes a network passes through, set by how many small divisors they have. Primes are the top of this landscape, not its only stepping stones. Its average is 1/ζ(2).

## What a replication should change

- Let divergence decay while the network is connected, so that splitting is not absorbing.
- Compare centres of the same parity, or compare windows directly by their cohesion.
- Replace the fixed-step ring with a rule that has several steps, or with random rewiring, to see whether the divisor landscape still matters.
- Test the "new layer" part separately, with a mechanism in which re-joining after a split builds something that persists (see `research/loop-hysteresis/`), rather than a repair rule that encodes hysteresis directly.
