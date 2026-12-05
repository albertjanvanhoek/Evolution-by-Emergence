# Pilot: do networks learn modular addition faster at a prime modulus?

**Status:** pre-registration, written and committed before any run of the study moduli (5 December 2026). See D60.

**Who:** the assistant proposed this test and builds and runs it itself, after the author said: "Yes please do this". It is not an independent test (D47, D51). The full run waits for the author's go on its cost (working agreement 2).

## Why this test

D58 and D59 moved the prime story from single sizes to relations: what matters is whether numbers share a divisor. A literature check on 5 December asked whether the same arithmetic shows up inside artificial neural networks. Networks trained on addition modulo n learn rotations at a few frequencies. A frequency that shares a divisor with n makes neurons fire on exact cosets (separate groups of residues); a frequency coprime to n gives only approximate cosets on one connected circle. For a prime n every frequency is coprime. One study (McCracken and others, arXiv:2505.18266, a preprint) found that networks do not prefer divisor frequencies, but that a network which does learn one needs fewer neurons.

Neither that study nor a short search (web, and one search of an ML literature index) found a matched comparison of how fast networks generalise at a prime modulus against neighbouring composite ones. This pilot makes that comparison. Whether it is truly new still needs a proper literature check (D47).

## Two readings, both from our own work

- **Cohesion reading (HP).** In D56 to D59 a prime size or a coprime rhythm gives one connected whole. If that helps learning, primes should generalise sooner or more reliably.
- **Divide-and-conquer reading (HC).** The Chinese remainder theorem splits a problem modulo a composite into smaller independent ones, and McCracken and others found divisor frequencies cheaper. If that helps, composites with many small divisors should generalise sooner.
- **Null (H0).** McCracken and others report that the modulus has little effect on what is learned. Then neither reading shows.

The assistant's prior leans towards the null. This is written down so that a null result is not later called a surprise.

## Model

- **Task:** given a and b in 0 … n − 1, predict (a + b) mod n.
- **Data:** all n² pairs; for each seed a random 30% is used for training and the rest for testing.
- **Network:** a two-layer MLP. Each input has its own learned vector (one per residue, width H = 256); the two are added, passed through ReLU, and mapped to n output scores. Cross-entropy loss.
- **Training:** full batch, AdamW with learning rate 10⁻³, betas (0.9, 0.98) and weight decay 1.0; at most T = 20 000 steps. Settings follow the standard grokking setup (Nanda and others, 2023) as far as an MLP allows.
- **Measured every 25 steps:** training and test accuracy.
- **Code:** numpy only, [grokking.py](grokking.py).

**Tuning, before the study moduli.** The settings above are tried on n = 96 and n = 97, which are outside the study set, two seeds each. If at least 3 of these 4 runs reach 99% test accuracy within T, the settings are frozen. Otherwise they are changed in this order until that holds: weight decay (0.5, then 2.0), learning rate (3 × 10⁻³), T (up to 40 000), width (512). Every tuning run is reported. The frozen settings are committed before any study modulus is run.

## Study design

- **Moduli:** every n from 107 to 116. Three primes (107, 109, 113) and seven composites: 108 = 2²·3³, 110 = 2·5·11, 111 = 3·37, 112 = 2⁴·7, 114 = 2·3·19, 115 = 5·23, 116 = 2²·29. The window is narrow so that size barely changes; it includes 113, the prime of the classic study, and its neighbour 112.
- **Seeds:** 5 per modulus, 50 runs. The seed sets the split and the starting weights.
- **Outcomes per run:**
  - **G**, grokking time: the first step at which test accuracy is at least 99%. A run that never gets there is censored at T.
  - **M**, memorisation time: the first step at which training accuracy is at least 99%.
  - **Divisor share D:** after training, the Fourier power of both sets of first-layer vectors (for a and for b), summed over the hidden units, at each frequency f = 1 … ⌊n/2⌋; D is the share of that power at frequencies with gcd(f, n) > 1. Its baseline B is the share of such frequencies among 1 … ⌊n/2⌋. For a prime, B = 0.

## Predictions and what would count against

- **P0 (does the setup work).** At least 80% of the 50 runs reach 99% test accuracy within T, and in each of them G is later than M. *If not, the pilot cannot say anything about speed; this is reported as a failed setup, not as a finding.*
- **P1 (primes, the main test).** Take the median of log G over the seeds of each modulus. Let Δ be the mean of these medians over the three primes minus the mean over the seven composites. Its p-value is exact: the share of the 120 ways to label 3 of the 10 moduli "prime" that give a Δ at least as extreme.
  - HP is supported if Δ < 0 and the one-sided p ≤ 0.05.
  - A prime penalty is reported if Δ > 0 and the one-sided p ≤ 0.05.
  - Otherwise no prime effect is found. With three primes the test is weak, so this does not show there is none.
- **P2 (divisors, graded).** Spearman correlation, across the 10 moduli, between φ(n)/n (the share of residues coprime to n; 1 − 1/n for a prime) and the median of log G.
  - HC predicts ρ > 0 (more divisors, faster); the cohesion reading predicts ρ < 0.
  - The p-value is two-sided, from 100 000 random permutations; ρ counts if p ≤ 0.05.
- **P3 (does the modulus matter at all).** The spread of the 10 medians (standard deviation) is compared with the spread expected from seed noise alone: resample, for each modulus, 5 values of log G from the pooled runs with the modulus labels removed, 10 000 times. If the observed spread is not above the 95th percentile, the modulus explains nothing beyond noise, and P1 and P2 are read as null whatever their p-values.
- **S1 (divisor frequencies, secondary).** For the 35 composite runs, the ratio D/B. McCracken and others predict no enrichment (ratio near 1); the Chinese remainder reading predicts a ratio above 1. Enrichment counts if the 95% bootstrap interval of the mean ratio lies above 1.
- **S2 (are divisor solutions faster, secondary).** Within the composite runs, the Spearman correlation between D − B and log G. A negative correlation with p ≤ 0.05 would say that runs that lean on divisor frequencies generalise sooner.

**Robustness check, stated now:** P1 and P2 are repeated after removing a straight-line trend of median log G in n. A result that holds only one way is reported as fragile.

## Cost

Measured on the tuning runs and reported to the author before the study run. Expected: a few minutes per run on two CPU cores, so a few hours for 50 runs.

## Limits, stated in advance

- One small architecture on one task. Transformers, other widths and other data fractions may behave differently.
- Three primes give little power: P1 can miss a real effect.
- The training fraction is fixed, so the number of training pairs grows with n² (about 16% across the window). The robustness check takes out a linear trend in n.
- G is measured on a grid of 25 steps.
- This tests how a network learns arithmetic. It does not test the cohesion story about groups of people or rhythms directly; it asks whether the same divisor arithmetic leaves a mark on learning.
- The assistant chose the design, the readings and the thresholds. A replication with another architecture by someone else would be the real test.
