# Pilot: are prime sizes stepping stones for a growing network?

**Status:** pre-registration, written and committed before any run (5 December 2026). See D58.

**Who:** the assistant built and ran this pilot itself, at the author's request ("lets return to our path = lets do 2"). It is therefore not an independent test (D47, D51). It should be replicated by another modeller before any claim rests on it.

## The idea being tested

The author's target, as agreed on 5 December 2026: on the path of growing networks, prime sizes are the cohesive minima under rules nobody chose; the Riemann hypothesis says how regularly they occur and how far apart they can be; reaching one could be a step to a new layer, with hysteresis, as a turn of the vortex.

## Background that is fixed by arithmetic (no test needed)

A ring of n nodes in which each node links to the node k steps on falls into gcd(n, k) separate pieces. If the step k is drawn at random from 1 … n − 1, the ring stays whole with probability C(n) = φ(n)/(n − 1). C(n) = 1 exactly at primes. Call C(n) the **cohesion** of size n.

## Part A: the cohesion landscape along the growth path (descriptive)

For all sizes up to 10⁶, compute and report:
- the share of sizes that are prime, and the share with C(n) ≥ 0.9 ("near-cohesive"), in bands of size;
- the largest gap between consecutive primes and between consecutive near-cohesive sizes, in the same bands;
- the largest prime gap after p compared with √p · ln p (the order of the bound that the Riemann hypothesis gives, constants aside).

No prediction is tested in part A. It shows whether primes are isolated special points or the top of a graded landscape.

## Part B: a network whose size fluctuates under a drifting rule

**Model.**
- Size n_t = n* + x_t, where x_t is a random walk on {−w, …, w} that reflects at the edges (each period: −1, 0 or +1 with equal chance, staying inside the window). Window widths w ∈ {0, 1, 3}.
- Rule: each period, with probability q = 0.1 the step k is redrawn uniformly from 1 … n_t − 1. Otherwise the old step is kept, taken modulo n_t.
- Connection: the network is connected in a period if gcd(n_t, k_t) = 1.
- Integration (the shared state of the whole): if the network is not connected, it is not integrated, and divergence D grows by 1. If it is connected and was not integrated, it becomes integrated with probability exp(−D/τ), τ = 5; on success D resets to 0. Once integrated, it stays integrated while connected.
- 20 000 periods per run, 20 seeds per centre, first 1 000 periods discarded.

**Centres n\*.**
- Near 100. Primes: 101, 103, 107, 109, 113. Near-prime composites (smallest prime factor ≥ 11): 121, 143. Highly composite: 105, 120, 126.
- Near 1000. Primes: 1009, 1013, 1019, 1021, 1031. Near-prime composites: 1003, 1007, 1027, 1037. Highly composite: 1008, 1020, 1050, 1080.

**Measures.** Fraction of periods integrated, per centre, with a 95% interval over seeds. Windowed cohesion: the mean of C(n) over n* − w … n* + w.

**Hysteresis is built in** by the repair rule: integration is lost at once and regained slowly. Its size will be reported but it is not a finding.

## Predictions and what would count against

- **P1 (cohesion matters).** For w ∈ {1, 3}, prime centres are integrated at least 5 percentage points more of the time than highly composite centres of similar size. *If not, the cohesion picture fails in this model (F1).*
- **P2 (primality itself is not special).** Near-prime composites come within 5 percentage points of prime centres. *If this holds, what matters is having few small divisors, not being prime; that counts against the strong form "primes are the cohesive points" (F2).* The assistant expects P2 to hold.
- **P3 (the neighbourhood matters).** Across all centres, windowed cohesion explains the integration fraction better (higher R²) than whether n\* is prime. *If this holds, the spacing of cohesive sizes around a network's size matters more than its exact size; that supports the link with the Riemann hypothesis, which is about spacing (F3).* If it fails, the spacing link gets no support from this model.

## Limits, stated in advance

- A ring with one uniform step is a toy. Real networks have many kinds of links. The result applies to rotation-like rules only.
- The repair rule and its parameters (q, τ) are choices. Results will be reported for the stated values only, plus one check with q = 0.3 and τ = 20.
- Nothing here tests the Riemann hypothesis or uses its proof. Part A uses the size of known prime gaps.
