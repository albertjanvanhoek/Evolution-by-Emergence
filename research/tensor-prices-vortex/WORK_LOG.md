# Tensor prices / vortex execution log

## Resume here

Started 8 December 2026. Branch: `research/tensor-prices-execution`.
Execution PR: [#167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167).
Brief: [BRIEF.md](BRIEF.md), first inherited from PR #166 at commit
`f81757df0ecae64707d33db4382faf266ffec344`. The later version of the brief
(PR #166 head `ce4c49f8`) is merged into this branch; PR #166 is closed. That
version marks H3 as failing in the minimal model, citing this result, adds H6
and a new task 5 (the bridge and the gap), and renumbers the old tasks 5 and 6
as 6 and 7.

**Current outcome: task 3 is a negative gate, with a proof and a paid witness.
Task 5 (H6, the bridge and the gap) is done at the author's request, in a
declared wire-buying model: [BRIDGE.md](BRIDGE.md). Task 8 (H7, the price of
crossing) is done in a declared accounting model: [CROSSING.md](CROSSING.md).
Task 6 (dynamics) is done as a small deterministic simulation: [DYNAMICS.md](DYNAMICS.md).**
Tasks 4 and 7 remain deferred. The completed documents and
checks are listed below. Resume by reviewing the operational model, not by
assuming that zero price increment establishes free copying.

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
| 5. The bridge and the gap (H6) | Done in a declared model, at the author's request | [BRIDGE.md](BRIDGE.md): combining two fields at one site costs d(z,H_A)+d(z,H_B), so the first combination costs at least the distance between fields by any route, and later ones near a kept bridge at most 2\|z−c\|. Data test not run. |
| 6. Dynamics | Done as a small deterministic simulation, at the author's request | [DYNAMICS.md](DYNAMICS.md): the derived costs in a vortex loop give punctuated growth, waits that grow with distance between fields, shorter waits with more slack, and a transfer test that passes at low upkeep and fails at high upkeep. The leap needs stored slack and a long enough horizon, not a particular buying order; an online retention rule keeps sources only while they have reuse ahead. |
| 7. Optional Lean | Not started | Only for a useful small result after the mathematics is settled. |
| 8. The price of crossing (H7) | Done in a declared accounting model | [CROSSING.md](CROSSING.md): if lost ties are worth more per period than the part of being wrong a person carries, not crossing is cheaper for them at every horizon and any evidence strength; ties through a shared method survive crossing; the window for crossing closes as dependent structure grows; externalized cost can flip the choice. Data test not run. |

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
  49 geometry invariance controls, 64 resource catalogues and the threshold
  sensitivity witness. Output saved in `results/checks.json`. The final script
  reuses the already proved threshold algebra rather than duplicating its tests.
- Tasks 4–6 have not been executed. This is the brief's prescribed stop after
  a negative result, not a token-limit interruption.
- Next in this session: connect the script to the existing research CI, check
  the document links and summary claims, record the result in D62, and publish
  a final checkpoint. Do not start a diversity model or dynamic.

### 2026-12-08 — integration and final handoff

- The first mathematical checkpoint is commit `b8b02340ada75b26b2cfc435f2897cac7d0515f9`
  on PR #167. Later commits refine and integrate that checkpoint; the PR head is
  authoritative.
- Updated the folder index, repository index, release notes and D62. The
  original brief remains the record of the question. No main-branch change or
  merge was made.
- Added the witness script to the existing Network Vortex Research Checks
  workflow and its path filter, so a change here runs the four cheap scripts.
- Clarified the midpoint convention: z has no endpoint of the existing wire.
  Treating a physical tap as free requires a changed operation model.
- Verified locally: the new witness script passes; saved JSON matches a fresh
  run; all three existing vortex scripts pass; 145 relative Markdown links in
  the folder and front-door/release documents resolve; the README stays below
  250 lines; the repository's release-metadata/front-door shell check passes;
  `git diff --check` passes. These are local results. Remote CI is reported on
  the PR, without implying that upstream mathematical proofs were audited.
- No optional Lean module: the threshold identity already exists, and no Lean
  toolchain is installed here. The finite obstruction is proved in the note and
  checked with exact rational arithmetic; it is not labelled machine-proved.

### 2026-12-08 — task 5 (the bridge and the gap)

- The author asked: "please do step 5".
- Model: NOTE.md's wire-buying model extended to two labels, one per field.
- Result: the theorem K = d(z,H_A) + d(z,H_B), proved by flattening ranks across
  cuts plus max-flow min-cut, with a constructive upper bound. Consequences: the
  first combination costs at least the distance between fields by any route;
  later ones near a kept bridge cost at most twice their distance to it;
  keeping the bridge pays when (n−1)(D−2ρ) > h, the repetition threshold with
  derived c and r and a declared h.
- Checks: `python research/tensor-prices-vortex/scripts/check_bridge.py` passes
  (exact ranks on all 15 cuts at five sites, exact construction of the target,
  brute-force minimum cost on five configurations, leap and reuse numbers,
  prices as lower bounds). Output saved in `results/bridge_checks.json`; the
  script fails if a later run differs from it. Added to the research CI.
- A first run failed on a slip in the test route (one step missing); the route
  was fixed, not the model.
- Not done: the data test of section 5 of BRIDGE.md (needs the author's go),
  dynamics (task 6), q > 2, a third field between the two.

### 2026-12-08 — the price of crossing (H7, task 8)

- The author asked why crossing has a price, since some people deny facts, and
  then: "Yes add this".
- Added BRIDGE.md section 7, a check `leaving_is_free` (results file
  regenerated deliberately), H7 and task 8 in BRIEF.md, and a D62 entry.
- Finding: in the current wire model, leaving a label costs nothing, so denial
  cannot come from the cost of acquiring a fact. Task 8 adds exclusive labels,
  a declared value of ties, dependent structure and a horizon.
- Not done: task 8 itself.

### 2026-12-08 — task 8 (the price of crossing)

- The author: "Please continue".
- Model: one site, two exclusive belief labels, optional method label shared
  across groups; declared tie value, loss from being wrong, evidence strength,
  share of loss on others, one-off costs and horizon.
- Results P1 to P5 in CROSSING.md, each with a short proof. Checked by
  `python research/tensor-prices-vortex/scripts/check_crossing.py` (exact
  fractions; P3 on 26,400 combinations); output saved in
  `results/crossing_checks.json`. Added to the research CI.
- Not done: group responses, dynamics, data.

### 2026-12-08 — task 6 (dynamics)

- The author chose "Task 6: dynamic vortex" when asked how to continue.
- Read the existing plan in `research/network-vortex-theory/simulations/README.md`
  first and followed it: kept against ablated at the same gross budget, held-out
  unvisited targets, upkeep counted, failure cases kept.
- First parameter choice gave fields so rich that the leap was never saved
  for; values were lowered (v1 0.2, v2 1, upkeep 0.02) so that per-period slack
  is comparable to the leap. Both choices are declared in DYNAMICS.md.
- Checks: `python research/tensor-prices-vortex/scripts/simulate_vortex.py`
  (regression checks on outcomes; fails if output differs from
  `results/vortex_dynamics.json`; rerun with `--write` to regenerate). In CI.
- Not done: endogenous retention, other spending rules, a third field, crossing
  in the motion (DYNAMICS.md section 4).

### 2026-12-08 — task 6 continued (spending rules, decided retention)

- The author: "Yes please continue".
- Added spending rules (cheapest first, no storage, payback horizons) and an
  online retention rule (`retention="decide"`) to `simulate_vortex.py`. The
  earlier results are unchanged; the saved baseline only gained the new
  settings fields.
- A first check failed: without storage, nothing grows from one seed, so "no
  storage, no leap" was confounded. Added runs that start with full fields to
  isolate the leap; the check now tests that.
- Findings in DYNAMICS.md sections 4 and 5: the buying order does not decide
  the leap; stored slack and a long enough horizon do. Decided retention is
  about as good as the better fixed choice and avoids the high-upkeep stall;
  it keeps at most three sources at once and none at the end.

### 2026-12-08 — can bridges pay for bridges? (cascade)

- The author asked whether a bridge can be paid for by slack that an earlier
  bridge generates, in a chain, and then: "Yes please add".
- New script `simulate_cascade.py` (six fields, fields earn nothing, a
  starting fund pays the first bridge only). Output `results/cascade.json`,
  in CI.
- A first check failed: the assistant expected that a fixed value per gap with
  doubling distances would stop the chain. It only slows it, because opened
  regions keep earning and stored slack keeps growing. The check now tests
  slowing, and a horizon case shows where the chain does stop.
- Findings in DYNAMICS.md section 6.

### 2026-12-08 — a stepping stone

- The author: "please continue".
- New script `simulate_stepping_stone.py`: direct world against a world with a
  third field in the middle, same valuable sites and field income. Output
  `results/stepping_stone.json`, in CI.
- Findings in DYNAMICS.md section 7: the stepping stone does not lower the
  total cost of the first A+B (16 against a distance of 14), but halves the
  largest single leap, so it alone reaches A+B without storage or with a short
  horizon; with stored slack the direct leap reaches A+B sooner, but the
  stepping-stone world earns more by periods 20 and 40.

### 2026-12-08 — crossing and lock-in in motion

- The author: "PLease continue".
- New script `simulate_lockin.py`: CROSSING.md's accounting per site inside the
  bridge loop; only crossed A sites can serve as A's side of a bridge. Output
  `results/lockin.json`, in CI.
- A first run had a bug: ties gained to B were not reduced by the shared-method
  share, so sites crossed before any evidence, to gain ties. Fixed before any
  result was recorded.
- Findings in DYNAMICS.md section 8: too little shared method gives full
  lock-in and no bridging; enough gives crossing within two periods; late facts
  leave holdouts and cost value; externalized loss can block crossing; seeing
  others cross makes 3 to 4 more sites cross than frozen ties.

### 2026-12-08 — synthesis

- The author: "So what does this mean? Lets do the synthesis".
- Added SYNTHESIS.md: today's results mapped onto the vortex spine with their
  status, five plain-language conclusions, what changed, what is not shown,
  and next steps in order (outside reader, literature audit, data test if
  approved, model gaps, Lean last). No new result.

### 2026-12-09 — plain verbs

- The author asked for "a proper verb assignment" instead of names of people,
  and how to keep node and edge perspectives apart.
- Added PLAIN_VERBS.md: named methods as plain verbs, and the vortex's verbs by
  carrier (node, edge, group, whole network), with how the carriers connect.

### 2026-12-09 — the best strategy

- The author asked to "calculated/find an optimal strategy - and optimize it and
  translate it into normal verbs".
- New script `optimal_strategy.py`: exact backward computation over a compact
  vortex (save, cross, bridge, extend, release), two goals (own, collective),
  compared with the simple rules. Output `results/optimal_strategy.json`, in CI.
- Two corrections before results were saved: a tie loss had been charged in
  cases that start already crossed; and a first check expected crossing at a
  tie loss of 5, which failed because in those runs being wrong ate the whole
  surplus (kept as the "trap" case).
- Findings in OPTIMAL.md.

## Continuation instructions

1. Read the verdict and proof in NOTE.md sections 2–4 and the translation table.
2. Keep fixed which sites can act, which correlated resources are initially
   present, and which outputs count as the same task. Decide whether the intended
   application uses endpoint-only wires or additional access operations.
3. If replacing the failed bridge, specify procurement and storage over a stated
   horizon; compute actual route costs with and without retained structure,
   including whether that structure must be returned. Keep H as a bound until an
   attaining route is proved.
4. Require the vortex's endogenous/slow/paid/reused/transferable criteria before
   claiming a vortex result. No task-4 optimum, task-5 bridge result or task-6 dynamic is established. If
   the author approves continuing, task 5 (H6) is the natural next task: reuse
   the wire-buying model and compare a step into the gap with and without a
   bridge.
5. Seek an outside mathematical reading of the counterexample and the chosen
   operational semantics. The author's response and a broad connection remain
   open in D62. Leave merging to the author.

## Where I'm unsure or disagree

The proposed equality between price increment and reference cost fails in the
declared restriction model. The prices may still be useful as lower bounds after
the application supplies operations, equivalent workloads and upkeep. The
author's response to this finding is not yet recorded; the broad link stays open.
