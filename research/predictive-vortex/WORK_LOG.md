# Predictive vortex: continuation log

## Resume here

8 December 2026. Branch `research/predictive-vortex`, based on main
`7911ad0ad8f5a58ebad8d6587a37b537feffbc5b`. Companion to PR #167 at `239089ca`.
Another agent owns that branch. This branch is separate and targets main.

The author asked: "Please continue and implement this model/do the test".
The target is learned compression, independently scored prediction, paid reuse,
and transfer to untrained tasks. See [PLAN.md](PLAN.md) before changing anything.

**Status: implemented, run as frozen, corrected after an adversarial review; results in [RESULTS.md](RESULTS.md).**

## Checkpoints

- Read the repo's working agreements and the latest two commits on #167.
- Its cascade still pays a preset value per combination. This experiment makes
  any new income depend on predictions scored against hidden generated outcomes.
- Chose a finite parity language so discovery, representation codes, computation,
  and relation-tensor prices can be inspected exactly. An efficient algebraic
  baseline and same-history rebuilding are required controls.
- The new price theorem will be applied to learned relation tensors through
  invertible local maps. It is not being used as accuracy, income or actual cost.
- Next: publish the frozen plan and open the execution PR; implement the learner,
  operation ledger, world, tensor witness and tests; commit code before study runs;
  run the frozen conditions; report all outcomes and wait for CI. Leave merging
  to the author.

## Handover and implementation (8 December 2026, evening)

The first agent stopped after freezing the plan. The author then asked another
assistant session: "The other agent ran out of tokens - could you do the test of
169?" That session implemented the plan without changing it.

Code: `scripts/pilot.py` (the study) and `scripts/check_pilot.py` (CI checks:
accounting, information boundary, exact tensor witness, audit independence).
Debugging used only seed 999, outside the study's seeds 0 to 23.

### Implementation choices (open in PLAN.md, fixed here before the run)

1. **Later tasks.** Three pair combinations of the base rules, three base rules
   XOR one input bit, three pair combinations XOR one input bit. Input bits drawn
   per seed, duplicates avoided; task order shuffled per seed.
2. **Unrelated world:** random masks with the same weights as the shared world's
   tasks, independent of the sources. **Random world:** a fair random label per
   input, independent across tasks and passes.
3. **Inputs** are drawn without replacement within an episode, so fitting,
   checking and forecast inputs are disjoint.
4. **Cost machine.** Data arrive bit-sliced: one unit per 64-bit block read.
   A candidate costs 1 to propose, 1 per dictionary entry accessed, (w - 1) block
   XORs to form its parity vector (dictionary vectors are cached within an
   episode; raw masks are computed from scratch), and 1 block comparison.
   Prediction reads w forecast columns (2 blocks each) and XORs them
   (2(w - 1) units). Search stops when the next candidate plus the cost of
   predicting with it no longer fits the remaining budget.
5. **Raw search order:** by weight, then lexicographic; the constant zero first.
6. **Gaussian elimination** (bit-sliced): read 11 column blocks; per pivot, 2 to
   find it, 1 to form the row mask, 1 test and (if needed) 1 XOR per other column,
   1 to mark it; 2 for the consistency check; 1 per pivot to extract the mask.
   On 16 records this costs about 196 units.
7. **Algebraic learner:** if rank is 10, predict with the solved mask. If lower,
   determined outputs (forecast inputs in the row space) cost 40 x rank to find
   and are predicted with the same 15/16 confidence; the rest get 1/2.
8. **Rebuilt learner:** rebuilds rules from earlier episodes it saw solved, in
   order (sources first), by Gaussian elimination on 16 labelled records each;
   stops when a further rebuild would leave fewer than 40 units; then searches
   like the retained learner with the rebuilt rules; discards them afterwards.
9. **Retained learner:** its starting dictionary is the source rules that pass
   the promotion test. Upkeep h x 11 bits per entry is charged first each
   episode. Promotion needs 11 units left after prediction; a full dictionary
   (12) promotes nothing further.
10. **Scoring:** an uninformative prediction counts as not correct and costs 1 bit.
11. **Source learning:** unlimited budget, Gaussian elimination on the 32 fitting
    observations, checked on 16, forecast on 128; recorded separately; common
    to all learners.
12. **Price audit:** inputs on a 2 x 5 grid, task outputs at (3 + j, 3). The upper
    bound is a tree of wires (minimum spanning tree), which builds the shared label
    and, after local Hadamard maps, the relation tensor.
13. **Feedback test:** both passes (18 tasks); spend at most min(256, fund).

### Seen in the smoke test (seed 999), before the study

In the feedback loop the retained learner can bankrupt itself: if the first task
needs a rule outside its dictionary's reach, the raw search spends almost the
whole 256 and earns nothing. The plan has no stopping rule beyond the budget, so
this is kept as a possible failure mode, not fixed.

### Study run

- Code committed at `517d85d` before the run. Study run once:
  `python research/predictive-vortex/scripts/pilot.py --study --write` (about 11 s).
- After the run, one reporting field was added: the primary-test margin for the
  other shared-world conditions, marked secondary. All other output was checked
  identical to the first run.
- Results: [RESULTS.md](RESULTS.md). Primary test positive (24 of 24 seeds);
  net compression positive against the erased and rebuilt learners; feedback
  positive for the retained learner but bankrupt in 6 of 24 seeds; the
  algebraic learner wins at budget 512 and in the feedback loop; no gain in the
  unrelated or random worlds; the price audit changes nothing.

### Continue from here

- Nothing is pending in the frozen plan. Possible next steps, none started:
  a stopping rule for the search (to remove the bankruptcy failure), a second
  cost machine to test how much the crossover with the algebraic learner depends
  on the declared operation counts, and a richer family where the new tensor
  theorem could matter. Each would be a new, separately frozen plan.
- Merging is the author's call.

### Adversarial review and corrections (9 December 2026)

An adversarial review on the PR (by a session that helped write the plan; not
independent) found three problems. All three were checked and confirmed:

1. RESULTS.md misstated the unrelated-world feedback control: the algebraic
   learner goes from 1.0 to 17.7 solved there. Corrected.
2. The compression cycle is not isolated: with promotion off, the primary
   margin still holds (24 of 24) and feedback improves. Added two exploratory
   controls after the review (`promote=False`; use of later-acquired rules,
   1 of 93 solutions). Claims narrowed.
3. Two gaps in the work ledger, treated as implementation bugs:
   - the rebuilt learner's uncharged trial elimination is replaced by a
     declared bound (`gauss_bound`, 263 for 16 records), with a check that the
     bound holds;
   - source checking now charges reads of the active columns and labels and
     the XORs (+20 units per seed).

The first run's output is kept as `results/study_run1.json`. The study was rerun
(`--study --write`); no endpoint changed. In the feedback loop the rebuilt learner
now solves 0.13 instead of 0.21 and never goes bankrupt; mean source learning is
660.6 instead of 640.6.

### Continue from here

- To test the intended loop (new compressions enabling the next), the world must
  give later rules something to build on, and the test must check that they are
  reused. That is a new, separately frozen plan, not a change to this one.

