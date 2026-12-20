# Welcome to the Real World

*How You Live in Your Own Simulation of Reality — and How We Can Still Share a World*  
**A Theory of Persistence, Emergence, Learning, and Correctable Intelligence**

**Evolution by Emergence v23.4**

v23.4 keeps everything in v23.3 and adds the work of 24 November to 20 December 2026: 44 pull requests, #158 to #202. None of it enters the core:
- [`CORE.md`](CORE.md) and [`EbECore.lean`](formalization/ebe-core/EbECore.lean) are unchanged in their results; the core still audits **96** results. Their wording now says that the conduct the theory describes is derived, not added (D55).
- **One model for EbE** (D89, D93 to D95, D99 to D101): a new core-Lean project, [`formalization/ebe-model/`](formalization/ebe-model/README.md), in which evolution, hysteresis and emergence are facts about one network that changes with use.
- **Primes, reciprocity and rings** (D56 to D60, D72, D75, D97, D98): a book chapter, five pilots, a geometry note and seven Lean modules.
- **Retention, reinvestment and the vortex** (D62 to D71, D73): what kept work pays for, in models and on data. Several results are negative and are kept as such.
- **A real commons** (D74, D78 to D86): pre-registered tests on conda-forge and PubMed Central.
- **Learning capacity, renewal and cooperation** (D76, D77, D86b to D91, D96): self-rebuilding machines, mutual renewal and reciprocal learning.
- **Notes** on outside reconfiguration, loss of control, informing, autonomous interdependence, reflective doubt, making time and structural epistemic dynamics, and one archived conversation.
- [`DIALOGUE.md`](DIALOGUE.md) now runs to D106. Six numbers that two branches used are told apart by a "b" (D106).

Nothing is removed. **This release should not be read as new theory.** Each addition is labelled where it stands as a working note, a pilot, a brief or an exploration. Most were written and run by the assistant, so they are not independent. **No human expert has reviewed any of the additions.**

## 1. The core

Unchanged in its results and its table.

- **The ethics is derived, not added (D55).** Working agreement 6, `CORE.md`, the creed, the live research notes and four Lean comments said that values are stated separately. They now say that the conduct the theory describes is derived from the conditions of continued existence of a learning process. Two limits stay: the derivation is about persistence without end, so lasting for a while proves nothing; and what is owed to parts the network does not depend on is open (D7). No Lean result changed. The archive is kept as written.
- `CLAUDE.md` gains one convention: how to choose a dialogue number (D106).

## 2. One model for EbE (D89, D93 to D95, D99 to D101)

[`formalization/ebe-model/`](formalization/ebe-model/README.md), core Lean with no Mathlib, beside the core and not in it. The author's correction set its form: "the model is a network model with evolution and hysteresis - there is no ledger".

- **The model:** nodes; connections with a whole-number strength; a node fires when outside input plus input from active nodes reaches its threshold; connections between nodes active together strengthen, and the rest fade.
- **26 results** about that rule: variation, selection, a derived ledger, efficiency, hysteresis and emergence. They are close to their definitions.
- **Three-node rotation and finite activity (D93):** two pulses can select a nine-step rotation in which every link vanishes and is rebuilt. Under the stated finite assumptions, a fixed network of this kind repeats its activity once input stops.
- **Links that make nodes (D94):** a lemma that only locked pairs can trigger a split, and simulations of splitting at one parameter point.
- **Returning strength (D95):** with a finite readout and separate weight updates, activity never repeats exactly when some single link grows without bound.
- **Two clocks, learned clocks and a second loss (D99 to D101):** two triangles can restart each other through fixed links, and also through learned ones. A ring that recovers from one loss can be left unable to recover from a matched second loss.
- **Checks:** `Audit.lean` prints 130 axiom lines and `HandoverAudit.lean` 32, none with `sorryAx`. Python replays agree with Lean. Each result is one rule, often one parameter setting.

## 3. Primes, reciprocity and rings (D56 to D60, D72, D75, D97, D98)

- **Book, Chapter 14** (D56, D58): [`Chapters/Chapter_14.tex`](Chapters/Chapter_14.tex), on primes, reciprocity and the Riemann hypothesis. Three outside review rounds found the synthesis stronger than its results; the chapter was cut back to what holds ([reviews and response](verification/audits/2026-12-05-chapter-14/RESPONSE.md)). Its reading of the proof as a budget is an analogy with two hypotheses that are not yet tests.
- **A brief on hysteresis** (D57): [`research/loop-hysteresis/`](research/loop-hysteresis/BRIEF.md), for another modeller, with `RetentionHysteresis.lean`. The module is close to arithmetic; switching-cost hysteresis is known.
- **Pre-registered pilots** on cohesive sizes (D58b), rhythms (D59) and grokking at prime and composite moduli (D60). Properties of single things (a prime size) shrank under testing; properties of relations (a shared divisor) held.
- **Prime organizations** (D72) and **a shared ceiling** (D75): at odd sizes the regular polygon uniquely maximizes one shared price exactly when the number of sites is prime, which is classical geometry. A population model fails its own robustness criterion.
- **Prime rings and ring memory** (D97, D98): six Lean modules, `PrimeRing` to `RingEmergence`. In a ring of 7 every rhythm reaches every node; in rings of 6 and 8 some do not, while each node sees the same locally. After a ring of seven grows to eight, a shortcut formed at seven can help the new site acquire its own, which can then restore the first.

## 4. Retention, reinvestment and the vortex (D62 to D71, D73)

- **Tensor prices** (D62): substituting tensor-price increments for the vortex's building cost fails; a counterexample raises a rank at zero price.
- **Predictive vortex** (D64): retaining learned rules makes later untrained tasks accessible. What carries it is keeping the source rules, and at a larger budget a solver that keeps nothing does better. Compressions building on compressions are not shown.
- **Cumulative compression** (D65) and **its budget window** (D67b): a newly learned method opening a new task is **not demonstrated**. A window exists where it helps a little; no budget passes the pre-registered criterion.
- **Retention and the cost of forgoing learning** (D66, D67) and **reinvestment under a deadline** (D68): timing bounds and worked costs in specified models.
- **A network that must remake itself** (D68b, D69, D70, D73): a brief, a first run by an outside modeller and five amendments by the assistant. An external review found the energy accounting faulty; it was repaired and rerun. Investment brought growth forward, not further. The raw results are stored compressed.
- **The needs loop** (D71): going on needs more than one new need per kept thing, a profit on keeping it, and a search that is not diluted. The number of needs per invention is assumed, not shown.

## 5. A real commons (D74, D78 to D86)

[`research/package-vortex/`](research/package-vortex/SYNTHESIS.md): pre-registered tests on conda-forge (35,057 package names) and PubMed Central.

- **At the package level conda-forge is not a self-amplifying vortex:** mean R is 0.20 to 0.39, below 1 in all five cohorts. Offspring per package fall as the stock grows. It persists on input from outside the channel.
- **The coupled loop with science is closed but not balanced:** science returns more each year, but less than it draws.
- The verdicts depend on the credit rule, and one prediction was close to decided by the design. Both are stated in the study.

## 6. Learning capacity, renewal and cooperation (D76, D77, D86b to D91, D96)

- **A self-rebuilding machine** (D76, D77, D86b): a learned test can help acquire another, but the amplification prediction failed. In a drifting world, the value of continued updating reverses sign with the order in which equally ranked tests are tried.
- **Shared access, mutual renewal and evolving cooperation** (D87, D88, D89b, D90): exact counts in small specified models of what a temporary link leaves behind, when a pair depends on its own expansion, which local rules spread under selection for joint survival, and when a brief overlap creates a lasting substitute.
- **A renewal audit** (D91): what has to come back for a network to continue, with an inventory of all Lean sources.
- **Reciprocal learning** (D96): `ReciprocalLearning.lean`. A fresh reply can make a coincidence possible that simultaneous reads cannot, within an exact timing window.

## 7. Notes, briefs and an archive

- **Improving a network from outside** (D59b), **what a video on losing control asks of the theory** (D61), **informing and learning** (D63), **structural epistemic dynamics** (D105): concept notes and open questions. Nothing in them is machine-checked.
- **Autonomous mutual dependence** (D102): a first mathematical translation and a toy model. Unseen dependence was the strongest lever towards collapse. Nothing is called new.
- **Reflective doubt** (D103) and **making a future, making a past** (D104): Lean modules on when a network can check its own reader, and when the maker of a change can leave.
- **Discimus, ergo sumus** (D92): an archived conversation. The assistant knew the theory, so its agreement is not independent support.

## 8. Front door and metadata

- [`README.md`](README.md) lists the new work. [`verification/README.md`](verification/README.md) lists the reviews of Chapter 14 and of the self-maintaining network.
- `RELEASE_VERSION`, `CITATION.cff`, `.zenodo.json`, the README citation, the `ebe_core` dependency example and the integration check are synchronized to v23.4. The public title is unchanged.
- The stable Zenodo DOI used across the release lineage is `10.5281/zenodo.15207807`. Zenodo assigns the exact v23.4 version DOI when this GitHub release is archived.

## 9. Status of the claims

- **Proved:** the new Lean results are conditional implications about the rules written in them, mostly small finite models, and many are close to their definitions. None enters the core.
- **Numerical results** hold for the models written. Most of those models were written and run by the assistant.
- **Negative results are kept:** cumulative compression (D65, D67b), the vortex on conda-forge (D74), the amplification prediction (D76) and the robustness criterion of the prime population model (D72).
- **Not new:** many pull requests name close prior work. No literature audit has been done for most of them (D47).
- **The conduct is derived, not added** (D55), with the two limits in section 1.

## 10. Open work

- **A human reader** for all of sections 2 to 7.
- **The author's reading** of the work he has not commented on, as each dialogue entry records.
- **Independent runs** of the briefs on hysteresis (D57), a self-rebuilding network (D68) and incompatible accounts.
- **Literature audits** before anything here is called new.
- **Carried forward:** the open work of v23.3, and the "Not yet formal" list in [`CORE.md`](CORE.md).

## Since this release

- **Capacity in geometry (D108).** A concept note: second-order learning read as shorter paths through accessibility space, predictability as the learned shape of that space, and learned prediction as a shortcut that leaves emergence intact. No simulation, no Lean, core unchanged. See [research/capacity-in-geometry/](research/capacity-in-geometry/README.md).
- [The same present, two different futures](research/ownership-and-shared-progress/README.md) (D109). Four Lean modules, a simulator and reproducible tables. A shared bill can concentrate ownership under specified payment rules. A markup can delay or accelerate a shared upgrade depending on which input is scarce. The results are conditional research examples outside the core.
- [The speed of access to new functions](research/capacity-clock/README.md) (D110). Four Lean modules and a simulation show how overlap and spare resources affect first arrivals, and when a network can use past delivery to improve its next project. Includes two networks with identical histories and opposite responses to the same change.
- [SCAP across generations](research/anchored-correctability/SCAP_TRANSMISSION.md) (D111). Timely correction, transferring knowledge and organization, and the cost of maintaining or increasing capacity after turnover. Includes eight Lean modules in Anchored Correctability and a reproducible simulation. The core is unchanged.
