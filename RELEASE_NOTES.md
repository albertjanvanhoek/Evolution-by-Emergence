# Welcome to the Real World

*How You Live in Your Own Simulation of Reality — and How We Can Still Share a World*  
**A Theory of Persistence, Emergence, Learning, and Correctable Intelligence**

**Evolution by Emergence v23.3**

v23.3 keeps everything in v23.2 and adds work done between 8 and 23 November 2026, none of it in the core:
- [`CORE.md`](CORE.md) and [`EbECore.lean`](formalization/ebe-core/EbECore.lean) are unchanged; the core still audits **96** results.
- **A probabilistic ledger for learning** (D50): a working note with a script, revised after an outside review. It claims no new mathematical result.
- **The Ten Verbs Hypothesis** (D51): its versions as lineage, a feasibility study of whether a task can tell the verbs apart, four outside reviews, and a brief for an independent experiment.
- **A working note, "Perplexity as the Workbench's Clock"** (D52): OpenAI's published pretraining curve read through two January 2026 preprints.
- **A proof attempt on the Yang–Mills side** that D(p) never decreases. It is not a proof.
- [`DIALOGUE.md`](DIALOGUE.md) now runs to D54.

Nothing is removed. **This release should not be read as new theory.** Each addition is labelled where it stands as a working note, a feasibility study or an attempt. **No human expert has reviewed any of the additions.**

## 1. The core

Unchanged in its results and its table. No Lean module was added in this release.

## 2. A probabilistic ledger for learning (D50)

[`research/probabilistic-ledger/`](research/probabilistic-ledger/README.md), a working note with a deterministic script, outside the core. It compares two ways to charge for misfit: counting wrong worlds, as in `LearningRatchet.lean`, and the log-loss of the actual world.

- **What it shows, each in its model:** log-loss does not move when a wrong world is split with its mass kept, if the level of scoring is declared; with noise, a false record becomes a debt that honest observations repay; the two terms of progress become a chain rule with redundancy and synergy; with a right instrument the expected gain of an honest turn is never negative.
- **What it does not claim:** every identity used is standard; the note is not a validated resource ledger; nothing physical is claimed.
- **Outside review:** [`verification/audits/2026-11-17-probabilistic-ledger/`](verification/audits/2026-11-17-probabilistic-ledger/REVIEW.md). It reproduced every number and found the prose stronger than the code in twelve places. All were accepted and corrected, with a [response](verification/audits/2026-11-17-probabilistic-ledger/RESPONSE.md). Its verdict on novelty: nothing mathematical is added.

## 3. The Ten Verbs Hypothesis (D51)

[`research/ten-verbs-hypothesis/`](research/ten-verbs-hypothesis/README.md): versions 0.1 to 0.5 kept verbatim as lineage, and a feasibility study in one model of the ten verbs as parameters (seeded parameter and model recovery, and a knockout matrix that checks only the model's architecture).

- **In this model:** with rich belief reports most verbs are recovered well; with only choices recorded the belief verbs blur, so the hypothesis's main test could fail for reasons of measurement alone.
- **Four outside reviews,** kept verbatim. They supported merging it as "a documented feasibility experiment, not as validation of the Ten Verbs Hypothesis." One earlier conclusion was withdrawn after the first.
- **Closed as a feasibility study** by the author's decision. An unfinished four-model comparison is kept in `wip/`, marked not run and imported by nothing.
- **Next:** an independent experiment, with a brief for a modeller in [`research/incompatible-accounts/`](research/incompatible-accounts/BRIEF.md) that does not mention the verbs, and a separate analysis plan for after the design is frozen.

## 4. Perplexity as the Workbench's Clock (D52)

[`papers/perplexity-workbench-clock/`](papers/perplexity-workbench-clock/README.md), a working note. It reads OpenAI's published base-model perplexity curve (22 November 2026) through two of the author's January 2026 preprints on functional information.

- **What it argues:** held-out loss is a scale for functional information in order, though not in magnitude; thresholds set where capabilities appear and velocity sets when; dependence between capabilities gives a partial order, not a fixed sequence; capability is a stack that a base-model index sees only the bottom of.
- **What it tests:** five predictions, each with what would count against it. One of them, even spacing of the bands, already fails a first check against the published numbers. A study design on open model checkpoints is given and has not been run.
- **How well it is checked:** the paper's README lists how each source was seen. Most were seen only as abstracts or excerpts. No literature audit has been done.

## 5. The Yang–Mills working space

[`research/yang-mills-mass-gap/CPN_D_MONOTONICITY.md`](research/yang-mills-mass-gap/CPN_D_MONOTONICITY.md), with a pilot script: an attempt to prove that D(p) never decreases. **No proof.** It gives an exact reformulation as a correlation inequality, two lemmas with proofs, a proof that the purely geometric route fails, and an exact reduction of the weak-coupling case. One lemma needed a repair while drafting and needs a second reader. The working space still contains **no mass-gap result**.

## 6. Front door and metadata

- [`README.md`](README.md) lists the probabilistic ledger and the perplexity note, and its line on the Ten Verbs Hypothesis now matches D51.
- [`verification/README.md`](verification/README.md) lists the outside review of the probabilistic ledger.
- `RELEASE_VERSION`, `CITATION.cff`, `.zenodo.json`, the README citation, the `ebe_core` dependency example and the integration check are synchronized to v23.3. The public title is unchanged.
- The stable Zenodo DOI used across the release lineage is `10.5281/zenodo.15207807`. Zenodo assigns the exact v23.3 version DOI when this GitHub release is archived.

## 7. Status of the claims

- **Proved:** nothing new in this release. The Lean results of earlier releases are unchanged.
- **Numerical results** (sections 2 and 3) hold for the models written, and those models were written by the assistant.
- **Not new:** the probabilistic ledger adds nothing mathematical, by its review; the perplexity note rests on known results, named in it.
- **Working notes, feasibility studies and attempts** are labelled as such where they stand.
- **Persistence is not goodness.** Values are stated separately (D7).

## 8. Open work

- **A human reader** for all of sections 2 to 5.
- **The author's reading** of the probabilistic ledger note and its response (D50), of the feasibility study's results (D51), and of the whole perplexity note (D52).
- **The independent experiment** on incompatible accounts, built by someone other than the assistant.
- **A pilot run** of the open-checkpoint study in the perplexity note.
- **A second reader** for the repaired lemma in the D(p) attempt.
- **Carried forward:** the open work of v23.2, including the creed's draft sections, a lawyer's reading of the legal note, and the "Not yet formal" list in [`CORE.md`](CORE.md).

## Since this release

- **Loss of control, a reading note (D61).** [research/loss-of-control/](research/loss-of-control/README.md) reads a video on AI safety against the theory and names three challenges: irreversibility, deduction against training, and verification that can be recognised. No Lean result changed.
- **Returning strength (D95).** The [fixed-node extension](research/returning-strength/README.md) gives an exact criterion for nonperiodic activity when activation reads clipped weights and links update separately. Two examples show how changing durations affect event order. A separate Lean audit covers 30 new public theorems and two existing lemmas. The original network rule and the core audit are unchanged.
- **When a reply changes what can be learned (D96).** [Research note and finite checks](research/reciprocal-learning/README.md) with a core Lean module. Under a specified route rule, shortcuts change arrival times. A coincidence can then leave a local association that supports another write after the networks disconnect. The 96 core results are unchanged.
- **When can a network restore a connection? (D98)** [Pulse timing and repair](research/ring-memory/README.md) extends the prime-ring calculation to all sizes. Under the specified update, a record formed at seven lets the eighth site acquire a second connection. With a fresh pulse and at least eight ticks, either can restore the other after a single erasure. Two instances of `EmergentUnder`, a grid test and a graded-weight counterexample to automatic retention are outside the 96-result core.
- **Which order of losses can a network survive? (D98 follow-up)** [Repair times and weight expiry](research/ring-memory/RENEWAL.md) derives the exact effect of order from two path lengths. Without automatic retention, a ten-site example needs three writable positions for full renewal from one seed at a four-tick deadline. The [literature comparison](research/ring-memory/PRIOR-WORK.md) makes no priority claim.

- **A quality of the whole that no node can see (D97).** [An example of emergence](research/prime-ring/README.md): in a ring where every node passes a fixed number of places onward, a ring of 7 lets every rhythm reach every node and rings of 6 and 8 do not, while all three look the same from every node. `PrimeRing.lean` checks the three cases. The 96 core results are unchanged.
- **[Reflective doubt (D103)](research/reflective-doubt/README.md).** Lean separates conflicting reports, checking a past answer and changing the reader. A two-route example includes a failed check that disables both routes. The model assumes a checker. The 96 core results are unchanged.
- **[Making a future, making a past (D104)](research/making-time/README.md).** A bridge and two readings of a cancelled crossing illustrate when the maker can leave. Under cumulative filtering, Lean characterises which claims need repeated defence. A new meaning can survive all the evidence, and a false claim can survive a blind spot. The 27 public theorems join the package audit. The EbE core is unchanged.

- **The ethics is derived, not added (D55).** Working agreement 6, `CORE.md`, the creed, the live research notes and four Lean comments said that values are stated separately, citing D7, while D7 was still open. The author's view is now recorded: the conduct the theory describes is derived from the conditions of continued existence of a learning process. Two limits stay: the derivation is about persistence without end, so lasting for a while proves nothing; and what is owed to parts the network does not depend on is open (D7). No Lean result changed. The archive is kept as written. Section 7 above describes v23.3 as released.
- **A book chapter on primes, reciprocity and the Riemann hypothesis (D56).** `Chapters/Chapter_14.tex`, added after Chapter 13. It reads results on cyclic networks and coprimality, the spectrum of named matrices, stability conditions (damping stronger than mutual reinforcement), Ramanujan graphs and scale through Evolution by Emergence, each with its limits. It states the author's prediction about the November 2026 proof with criteria that can fail, and lists tests that separate agreement from accuracy and correction. The first draft was revised the same day after an adversarial review (`verification/audits/2026-12-05-chapter-14/`). No Lean result changed. A section added on 6 December (D58) reads the shortened proof's parameter choice as a budget. A third review the same day found two errors and several overreaches; the section was cut back to an analogy of a kind that also fits Stepanov's method, with two hypotheses that are not yet tests.
- **A book chapter on primes, reciprocity and the Riemann hypothesis (D56).** `Chapters/Chapter_14.tex`, added after Chapter 13. It reads results on cyclic networks and coprimality, the spectrum of named matrices, stability conditions (damping stronger than mutual reinforcement), Ramanujan graphs and scale through Evolution by Emergence, each with its limits. It states the author's prediction about the November 2026 proof with criteria that can fail, and lists tests that separate agreement from accuracy and correction. The first draft was revised the same day after an adversarial review (`verification/audits/2026-12-05-chapter-14/`). No Lean result changed.
- **A two-threshold retention band (D57).** `RetentionHysteresis.lean`, outside the core: when building a module costs more than keeping it, a one-period decision rule leaves a band of workloads in which history decides whether the module exists, with a witness. Close to arithmetic; the band depends on the one-period horizon. With `research/loop-hysteresis/`: a brief for a test in supply networks and another agent's note on efficiency, retention and hysteresis.
- **Cohesive sizes on the growth path: a pilot (D58).** `research/cohesive-sizes/`: a pre-registered pilot, run by the assistant, on whether prime sizes are stepping stones for a growing network. At a fixed size they are; once size fluctuates, cohesion belongs to the neighbourhood of sizes visited, and sizes with no small divisors matter as much as primes. Average cohesion along the growth path is 1/ζ(2). Two design flaws are reported. No Lean result changed.
- **Rhythms: when do periodic schedules let a population mix? A pilot (D59).** `research/rhythms/`: a pre-registered pilot, run by the assistant. A divisor shared by every rhythm splits a population into groups that never meet, whatever the number of contacts; prime or mixed rhythms mix fully at equal contacts; one off-beat member reconnects. Once connected, how fast news spreads depends mostly on how often agents show up (one pre-registered prediction failed). A literature check finds the core known (sensor networks, epidemiology). Version 2 finds the fault lines fragile to slipping schedules but not crossed by moving between places. No Lean result changed.
- **Grokking at prime and composite moduli: a pre-registered pilot (D60).** `research/grokking-moduli/`: a literature check finds that networks learning addition modulo n can split residues into exact groups at a composite n, and that this is cheaper, but that training does not prefer it. The pilot asks whether networks generalise sooner at the primes 107, 109 and 113 than at the composites between 107 and 116. Plan and code are committed; the study run waits for the author's go. No Lean result changed.
- **Improving a network from outside (D59).** `research/outside-reconfiguration/`: an open research question. Can reconfiguration from outside, guided by a theory of configurations, create capabilities a network was not trained for, and can they accumulate without erosion? It separates what already exists (weight editing guided by interpretability, seen as search excerpts) from what may be open, reads four Lean results of `LearningRatchet` and `RatchetVelocityLedger` for this case, and states four hypotheses that could fail. No Lean result changed.
- **Tensor prices for the vortex model: partial execution (D62).** [research/tensor-prices-vortex/](research/tensor-prices-vortex/README.md) gives a translation table, conditional exact geometric prices and a finite rank counterexample to treating zero price increment as free reuse under local restrictions. Task 3's negative gate stops tasks 4, 6 and 7; tasks 5 (the bridge and the gap), 8 (the price of crossing) and 6 (a small dynamic vortex simulation) were then done at the author's request in declared models. Includes reproducible checks and a continuation log; no Lean result changed.
- **Informing and learning (D63).** A concept note, [`research/informing-and-learning/`](research/informing-and-learning/README.md), compares Ben Pace's essay "The Seven Virtues of Informing" with the creed's verbs and starts on the intersection of the two fields. The note is checked against the page text the author supplied. No Lean result changed.
- **[Reinvestment under a deadline (D68)](research/vortex-building-costs/README.md).** Exploratory work outside the core. The stricter primary test gave zero of 125. In a selected five-site follow-up, allowing the paid link to grow reduces the minimum number of earning stages from eight to one or zero. [Counterexamples and upkeep checks](research/vortex-building-costs/REVIEW.md) limit the interpretation of the construction savings. The service network never has to replace itself. A [separate brief](research/self-rebuilding-network/BRIEF.md) specifies a full-turnover test. No Lean result changed.
- **A network that must remake itself (D68).** A brief for an outside modeller, `research/self-maintaining-network/BRIEF.md`: can a transport network that pays for its own upkeep from the flow it delivers, with a local rule only, keep itself going, and does doing so widen or narrow what it can reach? It follows a review of pull request #174, whose network is not self-maintaining. Nothing is built yet.
- **Three-node renewal and finite activity (D93).** In the [network model](formalization/ebe-model/README.md), two pulses can select a direction that survives the repeated loss of every edge. [The proof guide](research/three-node-vortex/README.md) gives the parameter boundary and a limit on continued change after input stops. The package audits 37 additional public theorems. The 96 core checks are unchanged.
- **Links that make nodes (D94).** [An exploration](research/link-splitting/README.md) lets links above the cap split into new nodes. A Lean lemma shows that only locked pairs can trigger this. In simulation, connected pieces with inhibition and a limit on active nodes keep changing, but runs without selection change as much or more, and without randomness the network dies. With heritable rules forgetting is lost and the network explodes; with local competition it dies out. With fixed laws and only the use of links inherited, selection pushes nodes to spread their strength but does not help the network last. The 96 core checks are unchanged.
- **Two clocks (D99).** In the [network model](formalization/ebe-model/README.md), two rotating triangles joined by fixed links, under a rest rule, restart each other: a triangle erased completely at any phase is restored within six steps by its partner, though not always at its old timing. Alone, or with both lost, it stays dead. [The study](research/two-clocks/README.md) gives the search over 3,888 couplings and the limits. 18 more theorems are audited. The 96 core checks are unchanged.
- **Learned clocks (D100).** The links between the two triangles of D99 are now learned, by a timing rule with slow forgetting. A pair wires itself one-to-one and restores a completely dead triangle at every phase, while partial damage spreads unless the damaged triangle is silenced. Rings of up to 12 triangles wire themselves too; rings whose ties agree rebuild from a single survivor. [The study](research/learned-clocks/README.md) gives the counts and limits. 15 more theorems are audited. The 96 core checks are unchanged.
- **Recovery after a second loss (D101).** In [one ring of six](research/second-loss/README.md) the first repair returns all six rotations but leaves a neighbour vulnerable. At the same elapsed time a second erasure ends activity in the repaired ring while the intact control recovers. Withholding one directed input for one tick changes the outcome. [The review](research/second-loss/SCAR.md) links the failures to D100's timing condition, tests the direction of repair and checks one local correction in Lean. The model audit adds 32 theorems including the follow-up. The 96 core checks are unchanged.
