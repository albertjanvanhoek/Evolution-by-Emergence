# Cumulative compression: work log

## Resume here

9 December 2026. Branch `research/cumulative-compression`, based on main
`7911ad0`. Companion to PR #169 (predictive vortex) and PR #167 (tensor prices).

**Status: run once; verdict not demonstrated; results in [RESULTS.md](RESULTS.md).**

## How it came up

After the adversarial review of #169, the author sent a proposal for the next
model: test whether a newly learned compression makes another, previously
inaccessible task solvable after paying all costs; compare a growing with a
fixed initial dictionary, retention with reconstruction, a causal removal of
each learned method, and a strong general solver; then close the resource loop;
use exact optimization under uncertainty as a benchmark; give the tensor
mathematics the job of bounding construction and transfer costs; and freeze it
in a new brief with the decisive failure criterion quoted in PLAN.md.

## Decision on an outside reader

The author: "Go ahead - as I don't have access to other frontier models". So no
outside reader checked the plan before implementation (PLAN.md section 8).

## Implementation (before the study run)

Code: `scripts/cumulative.py`, checks `scripts/check_cumulative.py`, workflow
`.github/workflows/cumulative-compression-check.yml`. Debugging only on seed 999;
CI checks use seeds 900 and 901, never the study seeds.

Smoke test (seed 999) before any study run: at B = 128 no learner can acquire a
new rule, so [AMENDMENT_1.md](AMENDMENT_1.md) adds B = 256 as an exploratory
condition and declares the benchmark's simplification. The primary endpoint is
unchanged.

### Implementation choices (open in PLAN.md, fixed before the run)

1. **Base pairs and change:** 8 inputs shuffled into 4 pairs; the new b2 is a
   different pair drawn per seed.
2. **Reuse tasks:** 4 build on fresh tasks (depth 1), 4 build on those (depth 2);
   the modifier is one of the four base rules or one input bit, drawn per seed.
3. **Fresh tasks:** weight drawn uniformly from 2 to 5, then a uniform mask (the
   plan's "same weights as the reuse tasks" is approximate, because reuse tasks
   are built on fresh ones).
4. **Decoys:** A of weight 2 or 3, M a non-zero mask; fitting and checking inputs
   from M's kernel; forecasts labelled by B = A XOR M from the whole space.
5. **Post-change tasks:** pc1 = new b2 XOR b1; pc2 = pc1 XOR an input bit;
   pc3 = pc2 XOR b3; pc4 = pc1 XOR b4; placed in 4 of the slots from task 17 on.
6. **Order:** a random order respecting "parent before child"; non-post-change
   tasks fill slots 3 to 16 and the 4 remaining slots from 17 on.
7. **Unrelated world:** reuse and post-change tasks replaced by random masks of
   the same weights.
8. **Cost machine:** as in #169 with its review fixes; rule definition 9 bits;
   dictionary index 4 bits, input index 3 bits.
9. **Release:** by disuse (8 tasks) before upkeep; after scoring, entries used
   in a prediction below 90% are released. Source rules are never released.
10. **Strong solver:** elimination when its declared bound plus prediction fits;
    if the solution is not unique, it predicts nothing.
11. **Causal removal:** the growing learner is replayed up to the task, then the
    task is rerun with every later-acquired entry its solution used removed from
    the search (upkeep charged as in the original). A solution that used no
    later-acquired entry counts as not enabled.
12. **Resource loop:** budget per task = half the current fund; fund starts at
    256 after source learning; credit 4 per bit of gain on 64 forecasts.
13. **Tensor check:** inputs on a 2 x 4 grid, task outputs at (k, 4). Tensor
    bound = price of the new relation tensor minus the prices of the stored
    ones used, at least 0. Simpler bound = distance from the new output to the
    nearest site of the stored tensors.

## Study run

- Code committed at `c8cf031` before the run. Run once:
  `python research/cumulative-compression/scripts/cumulative.py --study --write`
  (about 11 s).
- Decisive criterion: the fixed initial dictionary performs just as well at every
  budget (0 of 24 seeds meet the margin at B = 128; 3 of 24 at the exploratory
  B = 256; 5 of 24 at 512). Verdict: not demonstrated.
- Mechanism seen in rare cases: removing a later-acquired rule made the task fail
  in 3 of 4 cases at 128 and 16 of 21 at 256.
- The strong solver solves almost everything from B = 256 on. The resource loop
  never takes off. The tensor bound is tighter than the simpler bound in 3 of 47
  constructions.

## Continue from here

Nothing is pending in this plan. RESULTS.md lists what a fairer next test would
need (recomputing expensive relative to reuse; a learning budget separate from
answering; inference before combinations). Each would be a new frozen plan.
Merging is the author's call.
