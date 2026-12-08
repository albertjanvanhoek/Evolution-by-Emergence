# Tensor prices / vortex execution log

## Resume here

Started 8 December 2026. Branch: `research/tensor-prices-execution`.
Brief: [BRIEF.md](BRIEF.md), inherited unchanged from PR #166,
commit `f81757df0ecae64707d33db4382faf266ffec344`.

The author asked to execute the brief and work on a PR with an external log so
the work can continue across sessions. This branch is that record. No merge is
authorized. No large experiment is authorized or needed for tasks 1–4.

## Task ledger

| Task | Status | Gate / next action |
|---|---|---|
| Source audit | In progress | Read the paper's actual definitions and proofs used by the translation; pin sources. |
| 1. Translation | Pending | List exact maps, missing counterparts, and arbitrary modelling choices. Stop on a failed required map. |
| 2. Minimal model | Pending | Only if task 1 admits a clearly scoped model; distinguish prices from operational cost. |
| 3. Repetition threshold | Pending | Check attainability and whether zero price increment implies a free operation. Stop if the proposed bridge fails. |
| 4. Diversity benefit | Pending | Only after the preceding gates; benefit must be a declared assumption. |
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

## Where I'm unsure or disagree

The key unresolved issue is whether an exact tensor price is an attainable
construction cost in the proposed organizational model. A lower bound alone
cannot replace a vortex cost parameter. No verdict yet.
