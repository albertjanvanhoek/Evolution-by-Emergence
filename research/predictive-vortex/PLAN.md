# Predictive compression and paid transfer: frozen pilot plan

8 December 2026. Written before implementing or running the study. This is a
small synthetic feasibility test, not a test of evolution in nature or science.
Related work: [PR #167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167),
read at `239089ca600bbd59af130d8977c34c3aa4538b37`. This experiment has its own
branch and does not change that agent's work.

## Question

Can a rule learned from observations become a paid, reusable method that makes
later, previously untrained prediction tasks accessible under a fixed budget?
Can measured predictive success, rather than a preset reward for building a
node, finance further learning? Does the new tensor-price theorem add an
essential constraint, or merely an interpretable bound in this restricted case?

The author clarified the target as an evolution of solution-space: new
compressions of external reality support better predictions and further
compressions. Here solution-space means tasks the learner can solve at stated
accuracy and cost. It does not mean that all mathematically possible functions
must be created anew.

## World and observations

- Ten binary input variables. The learner's language is parity (XOR) rules,
  including the constant zero. All 1,024 rules are expressible from the start.
- Each seed hides three base rules on a random partition of the ten inputs into
  groups of sizes 3, 3 and 4. The learner receives observations, never their masks.
- Three source tasks supply 32 fitting observations, 16 checking observations
  and 128 later forecast outcomes. Source discovery uses Gaussian elimination.
  Its charged cost and description lengths are recorded, not silently omitted.
- Nine distinct later tasks combine the hidden base rules and perturb those
  combinations by input bits. A second pass repeats those nine task functions
  with fresh observations. **The primary transfer endpoint uses only the first
  nine, untrained tasks.** Repetition is reported separately.
- Each later task supplies eight fitting observations, eight checking
  observations and 128 disjoint forecast inputs. Forecast labels are revealed
  only after the learner commits to predictions. No study endpoint can be used
  to refit that episode. Past outcomes can inform later episodes.
- Three worlds: shared rules; unrelated rules with matched support sizes;
  and independent fair random labels on later tasks. Sources are identical
  across these controls. The latter two test whether the design rewards mere
  retention or produces fictitious predictive gains.
- Seeds 0 through 23. The same observations are used in each paired comparison.
  No seed, task or failure is dropped after observing results.

## Learners

1. **Retained:** a dictionary of empirically successful parity rules becomes
   additional vocabulary. Propose single retained rules, XORs of two retained
   rules, a retained rule XOR one input, then raw parity masks. Charge dictionary
   access, construction, candidate evaluation, prediction and upkeep.
2. **Erased:** the same search language on raw inputs, with no compiled dictionary.
   This is a limited baseline and is not sufficient alone to establish the claim.
3. **Rebuilt:** has the same raw history as retained. It can reconstruct rules
   by Gaussian elimination, paying that work again, and use them for the current
   episode. It discards compiled rules afterwards. Partial rebuilding is allowed
   when its budget runs out. This distinguishes stored computation from extra
   evidence.
4. **Algebraic:** Gaussian elimination directly on the current labelled examples.
   Predict uniquely determined outputs and use probability 1/2 for unresolved
   outputs. This efficient known solver is required to expose an advantage that
   depends on making the fresh learner unnecessarily weak.

Search accepts a candidate only if it matches all fitting and checking labels.
Otherwise it returns the uninformative predictor. Predictions from an accepted
rule use probability 15/16 for its answer; unresolved predictions use 1/2.
This fixed confidence can fail, and held-out log loss records that failure.

Promotion happens only after forecast outcomes have been scored: at least 90%
forecast accuracy and positive coding gain after the rule definition's cost.
Promotion costs 11 units and needs room in the current budget. The dictionary
has at most 12 entries; no hidden true rule or future usefulness enters it.
This is a declared promotion heuristic, not optimal retention or slow retention.

## Accounting

Keep three ledgers separate.

1. **Work:** declared abstract operations, not joules or Python wall time. One
   record read, one candidate proposal, one dictionary access, one word XOR or
   comparison costs one unit. Vector operations are charged in 64-bit blocks.
   Rule storage costs 11 units; upkeep costs h per stored bit per episode.
   The implementation must report its exact operation vocabulary and reserve
   enough budget for any nontrivial forecast it commits to. Unspent work is not
   charged. Bookkeeping common to all arms is outside this abstract machine.
2. **Predictive description:** rule/dictionary description plus the negative
   base-2 log probability assigned to unseen outcomes. Dictionary definitions
   are counted once. Coding gain is relative to independent fair bits. A shorter
   program alone is not a successful compression if its residual is worse.
3. **Tensor price:** a conditional mathematical resource bound, not prediction
   error, program length or an automatically attainable operation charge.

Raw rule codes use one tag bit and ten mask bits. Dictionary-single codes use
`00` and a fixed-width index; pairs use `010` and two indices; rule-plus-input
uses `011`, a dictionary index and an input index. The index widths and dictionary
definitions must be included. Data are encoded with the probabilities above.
This is an explicit small code, not a claim to an optimal MDL implementation.

## Fixed-budget and feedback tests

**Fixed budget:** 64, 128 and 512 work units per later task. The primary condition
is 128, h = 0.1. Repeat the 128 condition at h = 2 as a costly-retention control.
All arms get the same gross allowance and raw observations. Initial dictionary
construction and later maintenance are charged. Report source-learning costs
separately and also include them in whole-history totals; marginal transfer may
be positive even when source acquisition has not yet been repaid.

**Feedback:** start after common source learning with 256 units, with at most
256 spent per task, h = 0.1. No later grant. After predictions are fixed and
outcomes revealed, credit four work units per bit of held-out log-score gain
relative to the fair predictor. Losses debit the fund; balances cannot go below
zero. Compare conversion 4 with conversion 0. The conversion is assumed and
reported, not derived from tensor prices. Compare all four learners. Do not
claim positive feedback merely because it was enabled: report how many later
tasks it actually makes solvable and whether acquisition and upkeep were repaid.

## Where the new mathematics enters

A learned parity rule on input sites S and output site z defines its *relation
tensor*: coefficient one exactly when y is that input parity. Over the rationals,
invertible local Hadamard maps take a shared-label diagonal to this even-parity
tensor (with a scalar normalization). Conditional on the preprint's theorem,
its price is therefore W(S union {z}). The zero-input constant is local and has
price zero. Prove this and check finite coefficients; do not identify a Boolean
XOR computation with an arbitrary free communication operation.

Place input sites on a fixed grid and outputs on another fixed grid, independent
of fit. Report these exact conditional prices and an explicit wire-network upper
construction bound. The tensor relation and the statistical predictor are linked
by their truth table, not by using price as a reward. Price computation is an
audit outside the learning policy and its budget.

**Dependency test:** remove the price audit and check that predictions and resource
ledgers are identical. In this parity family the same values can also be recovered
from geometric averages of cut ranks, so we expect the pilot to use a consequence
of the new theorem without requiring its full extension to arbitrary tensors.
That is a declared limitation, not evidence that the full theorem is redundant.
No matrix-multiplication or sunflower result is used. A genuinely indispensable
new spectral effect would need a later, richer example.

## Decisions and failure criteria

- A task is solved at at least 90% accuracy on its 128 unseen outcomes.
- Report paired solved-task differences, predictive log loss, charged work,
  dictionary-inclusive code length and the accessible task set for every arm.
- Call the *primary retained-transfer test positive* only if retained solves at
  least two more novel tasks than erased and at least one more than rebuilt in
  at least 18 of 24 shared-world seeds, with lower mean novel-task log loss.
- Report the algebraic comparison prominently even if the primary test passes.
  Matching an efficient solver limits the claim to the declared search procedure.
- Compression and feedback are separate gates: total dictionary-inclusive code
  length must improve to claim net compression; feedback must enable additional
  solved tasks to claim a resource-mediated cascade. Neither follows from transfer.
- Random labels must not show reliable positive predictive gain. A benefit that
  survives equally in unrelated worlds does not establish reuse of shared structure.
- Record costly-retention failures, wrong accepted rules, exhausted budgets and
  any discrepancy between a price bound and the construction cost.
- No assertion in CI requires the hypothesis to pass. CI checks the accounting,
  information boundaries, exact tensor witnesses and reproducibility.

## Scope and stopping

Run only this small finite pilot. No hyperparameter search, neural-network training,
large simulation or new Lean module. Fix implementation bugs with a written log;
if a design assumption changes, commit an amendment before rerunning and label
the new result exploratory. Preserve failed outcomes. Do not merge the PR.

## Where I'm unsure or disagree

Parity functions are deliberately simple and favourable to exact analysis. Shared
structure is built into the positive-control world; the test asks whether the
learner finds and reuses it at a net cost, not whether nature generally supplies
it. The efficient solver may erase much of the advantage. The cost machine,
confidence, code, geometry and payoff conversion are chosen. Designing and running
this pilot is not an independent review. This can establish a concrete mechanism
and its failure modes, not validate the general vortex theory or novelty.
