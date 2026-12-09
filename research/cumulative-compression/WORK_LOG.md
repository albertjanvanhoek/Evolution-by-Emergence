# Cumulative compression: work log

## Resume here

9 December 2026. Branch `research/cumulative-compression`, based on main
`7911ad0`. Companion to PR #169 (predictive vortex) and PR #167 (tensor prices).

**Status: plan frozen. No code, no results.**

## How it came up

After the adversarial review of #169, the author sent a proposal for the next
model: test whether a newly learned compression makes another, previously
inaccessible task solvable after paying all costs; compare a growing with a
fixed initial dictionary, retention with reconstruction, a causal removal of
each learned method, and a strong general solver; then close the resource loop;
use exact optimization under uncertainty as a benchmark; give the tensor
mathematics the job of bounding construction and transfer costs; and freeze it
in a new brief with the decisive failure criterion quoted in PLAN.md.

## Next

1. The author decides whether an outside reader checks PLAN.md first (section 8).
2. Implement `scripts/` and checks, commit before running; debug only on seeds
   outside 100 to 123.
3. Run the frozen conditions once; report the decisive criterion first.
