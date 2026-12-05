# Cohesive sizes on the path of growing networks

**Status:** one pilot, run by the assistant, not independent (December 2026). See [DIALOGUE.md](../../DIALOGUE.md), D58.

The question: on the path of growing networks, are prime sizes the cohesive stepping stones under rules nobody chose, and what does the Riemann hypothesis say about them?

- [PLAN.md](PLAN.md): the pre-registration, committed before any run.
- [RESULTS.md](RESULTS.md): what happened, against the plan, including two flaws in the design.
- [landscape.py](landscape.py): part A, the cohesion landscape up to a million (runs in a second).
- [fluctuating.py](fluctuating.py): part B, a network whose size fluctuates under a drifting rule (about a minute with `--check`).

**In short:** at a fixed size a prime size never splits. Once the size fluctuates, cohesion belongs to the neighbourhood of sizes a network visits, and sizes with no small divisors matter as much as primes. Along the growth path primes thin out while near-cohesive sizes stay at about a fifth of all sizes, and the average cohesion is 6/π² = 1/ζ(2). The "new layer with hysteresis" part was not tested.
