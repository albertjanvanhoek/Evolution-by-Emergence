# Tensor prices / vortex execution log

## Resume here

Started 8 December 2026. Branch: `research/tensor-prices-execution`.
Execution PR: [#167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167).
Brief: [BRIEF.md](BRIEF.md), inherited unchanged from PR #166,
commit `f81757df0ecae64707d33db4382faf266ffec344`.

The author asked to execute the brief and work on a PR with an external log so
the work can continue across sessions. This branch is that record. No merge is
authorized. No large experiment is authorized or needed for tasks 1–4.

## Task ledger

| Task | Status | Gate / next action |
|---|---|---|
| Source audit | Targeted reading complete | [SOURCES.md](SOURCES.md) pins the paper and states which proofs were not audited. |
| 1. Translation | Complete, partial match | [TRANSLATION.md](TRANSLATION.md); proceed only in the declared static tensor model. Upkeep and dynamics have no native counterparts. |
| 2. Minimal model | Complete | Exact wire/diagonal/product scores and contraction bounds in [NOTE.md](NOTE.md). |
| 3. Repetition threshold | Negative gate reached | Interior copying can have zero price increment but positive operational cost. Stop as directed by the brief. |
| 4. Diversity benefit | Deferred by task 3 gate | No benefit model fitted or result claimed. |
| 5. Dynamics | Not started | Requires successful gates and separate approval before an expensive run. |
| 6. Optional Lean | Not started | Only for a useful small result after the mathematics is settled. |

## Checkpoints

### 2026-12-08 — initialization

- Read PR #166 and its full brief; it is open and unmerged.
- Read `CLAUDE.md`: preserve source/claim boundaries, record disagreements,
  use a PR against `main`, and leave merging to the author.
- Created an execution branch from the brief's exact head. The PR will include
  the brief as its prerequisite until #166 is merged.
- Retrieved the upstream paper's source directory at `openai/math@231fff3d`.
  Only discovery has happened so far; no mathematical finding is claimed here.
- Next: finish the repository reading and inspect the source definitions for
  compatible prices, restrictions, copying and contraction before task 1.

### 2026-12-08 — mathematical checkpoint

- Read the actual price calculus and copying proof, the mean-width argument,
  and the Hilbert-space construction at upstream commit
  `231fff3d84657fd4e36282e32c099d048bbe6b68`. The full existence proof and Lean
  development are not audited. Earlier-work checks cover selected original
  passages in Wigderson–Zuiddam and Bryant–Tupper; no novelty claim.
- Task 1 admits a static product-of-diagonals translation only. The table keeps
  all missing counterparts explicit. Existing `PaidReuseHierarchy.lean` already
  proves the additive threshold identity; no duplicate module is warranted.
- Task 2 computed triangle, square, mixture and hull-extension prices.
- Task 3 found a decisive counterexample: at sites 0,1,2 on a line, adding a
  common-label copy at the middle keeps geometric price fixed but raises the
  middle-party flattening rank from 1 to q. Local restrictions cannot do this.
  Tensor powers and unchanged catalysts do not remove this obstruction.
- In the explicitly declared three-party binary-wire procurement model, the
  operation costs exactly 1: a cut-rank lower bound matches an explicit local
  construction after buying one wire. Its Euclidean price increment is 0.
- `NOTE.md` gives the proof, the exact scope of the negative result, the score
  version of the repetition identity, and a threshold sensitivity example.
- Ran `python research/tensor-prices-vortex/scripts/check_tensor_prices.py`:
  passed. It checks q=2,3,4 with exact rational ranks, 13 price examples,
  49 geometry invariance controls, 64 resource catalogues and 1,920 threshold
  identities. Output saved in `results/checks.json`.
- Tasks 4–6 have not been executed. This is the brief's prescribed stop after
  a negative result, not a token-limit interruption.
- Next in this session: connect the script to the existing research CI, check
  the document links and summary claims, record the result in D62, and publish
  a final checkpoint. Do not start a diversity model or dynamic.

## Where I'm unsure or disagree

The proposed equality between price increment and reference cost fails in the
declared restriction model. The prices may still be useful as lower bounds after
the application supplies operations, equivalent workloads and upkeep. The
author's response to this finding is not yet recorded; the broad link stays open.
