# Welcome to the Real World

*How You Live in Your Own Simulation of Reality — and How We Can Still Share a World*  
**A Theory of Persistence, Emergence, Learning, and Correctable Intelligence**

**Evolution by Emergence v24.0**

v24.0 keeps everything in v23.4 and adds the work of the afternoon of 20 December 2026: four pull requests, #205 to #208. None of it enters the core:
- [`CORE.md`](CORE.md) and [`EbECore.lean`](formalization/ebe-core/EbECore.lean) are unchanged; the core still audits **96** results.
- **One question runs through all four:** how the organization of a network, which a snapshot of its accounts does not show, sets how fast it gains new capacity, and whether that capacity survives a handover.
- **Capacity in geometry** (D108): a concept note. No proofs.
- **The same present, two different futures** (D109): four Lean modules, a simulator and tables.
- **The capacity clock** (D110): four Lean modules, a complete count of a small design space and a simulation.
- **SCAP across generations** (D111): eight Lean modules, a handover simulation and a new prediction, D-P7.
- [`DIALOGUE.md`](DIALOGUE.md) now runs to D112.

Nothing is removed. **This release should not be read as new theory.** The four pull requests were written within one afternoon. Three were written and checked by AI assistants; the fourth was written by the assistant with the author. None is independent, and **no human expert has reviewed any of them.**

## 1. The core

Unchanged in its results, its wording and its table.

## 2. Capacity in geometry (D108)

[`research/capacity-in-geometry/`](research/capacity-in-geometry/README.md). It began with a podcast conversation between Donald Hoffman and Michael Levin. The author's reply: space and time are derived from change, and what lies underneath is the network's organization and what it allows, its "geometry".

- **The line in seven steps:** time as counted change; distance in accessibility space as the fewest affordable moves; functions laid out in that space; learning to learn as a change of the moves, which shortens paths; prediction as learning where functions lie; emergence that stays emergence when it is predicted; and the cost of all of this.
- **The author's meaning of emergence** is used: a function that no part has appears when the parts combine, and predicting it does not remove the emergence. The author holds that there is no floor to prediction, because learning keeps changing the space; the note reads this as a moving frontier, and he agreed.
- **Five hypotheses that could fail**, including a shuffle control (no layout of functions, no gain) and the author's bet that a scrambled network relearns faster, with a five-arm design that separates leftovers of the old task from a better ability to learn.
- **An open thought:** two clocks on Earth, the sun clock and a capacity clock that speeds up in blooms and slows in quiet periods.
- **Status:** words only. Step 4 is a reading of the existing second-order click, not a new result. Five papers were read through automatic accounts of their full text; the others are marked. No literature audit has been done (D47).

## 3. The same present, two different futures (D109)

[`research/ownership-and-shared-progress/`](research/ownership-and-shared-progress/README.md).

- **What can be forecast from the same accounts:** a forecast can be read from observations alone exactly when all states that give the same observations agree on it. The general statement is close to its definition; the substance is the worked example.
- **The example:** two societies with the same prices, profits and budgets. In one, owners can fund transport; in the other, only equipment. The chance that a new service is ready by round 2 is 93.75% against 75%.
- **Ownership:** under specified payment rules, a shared bill can concentrate ownership. Equal compound returns alone keep shares as they are; concentration needs a mismatch between who pays and who owns.
- **A markup can delay or speed** a shared upgrade, depending on which input is scarce. The results do not support a general claim that profit slows progress.
- **Status:** four Lean modules in cumulative accessibility. The institutional rules (a reset, a levy, a switch, a veto) are hypotheses, not models of real politics.

## 4. The capacity clock (D110)

[`research/capacity-clock/`](research/capacity-clock/README.md). The most direct sequel to D108.

- **Acceleration:** with retained functions, offers that are never withdrawn and full use of a fixed number of work slots, the rate of new functions rises exactly when there were spare slots and the round opened more new offers than it completed.
- **Distance:** when one supplier is enough and every offer fits, the round in which a function first appears equals its shortest distance from the start. This is step 4 of D108 in a special case.
- **Same history, opposite futures:** two networks with identical histories of available functions, and identical numbers of links per node, respond in opposite ways to the same reorganization (six services become four, or eight).
- **Learning from outcomes barely helps:** across all 614,656 small designs, a simple rule that learns from the pilot's outcome gains in 207,740 and loses in 205,308. Simulating both options from the known wiring never loses. This supports D108's claim that prediction means learning the map.
- **Lasting acceleration needs growing room to work:** under a fixed number of slots, speeds cannot keep rising.
- **Status:** four Lean modules. The functions, unit work, common rounds and retention were chosen; maintenance failures and backups are left out.

## 5. SCAP across generations (D111)

[`research/anchored-correctability/SCAP_TRANSMISSION.md`](research/anchored-correctability/SCAP_TRANSMISSION.md).

- **Teaching against copying:** two departing teams spend the same and hand over the same two answers. Only one teaches how to find the next. Under the chosen prices, its successors can add an answer each generation; the others cannot get past two under any allowed plan. A one-time grant of 1, 3 or 5 restarts growth at different costs to the old answers.
- **Transfer of decisions:** with faithful pooling and a deadline, every earlier yes-or-no decision transfers exactly when the successors can still tell apart every pair of situations they could tell apart before.
- **A relay:** a working source can send a new answer together with the instruction for finding the next source, across any number of generations.
- **A new prediction, D-P7** in [`PREDICTIONS.md`](PREDICTIONS.md): after turnover, a group taught how to restore its working relationships should outperform one given the same answers alone. Not run.
- **Status:** eight Lean modules in Anchored Correctability. The prices of teaching and rebuilding are stipulated, and the strongest result depends on them.

## 6. Front door and metadata

- [`README.md`](README.md) lists the four notes.
- `RELEASE_VERSION`, `CITATION.cff`, `.zenodo.json`, the README citation, the `ebe_core` dependency example and the integration check are synchronized to v24.0. The public title is unchanged. Four keywords are added: learning to learn, evolvability, institutional memory, succession.
- The stable Zenodo DOI used across the release lineage is `10.5281/zenodo.15207807`. Zenodo assigns the exact v24.0 version DOI when this GitHub release is archived.

## 7. Status of the claims

- **Proved:** the new Lean results are conditional implications about the rules written in them, mostly small constructed examples. None enters the core.
- **Not proved:** the concept note of D108 is words and hypotheses only.
- **Numerical results** hold for the models written. They were written and run by AI assistants.
- **Not new:** each note names close prior work where it knows it. No literature audit has been done (D47).

## 8. Open work

- **A human reader** for all of sections 2 to 5.
- **The author's reading** of D109 to D111, which record his questions but not yet his assessment of the answers.
- **Tests:** the shuffle control and the scramble bet (D108), dependency maps in a real service network (D110), and the turnover test D-P7 (D111).
- **Literature audits** before anything here is called new.
- **Carried forward:** the open work of v23.4, and the "Not yet formal" list in [`CORE.md`](CORE.md).

## Since this release

- [Does the rule apply to me?](research/rule-reciprocity/README.md) (D113). A Lean model of reciprocal duties and permissions, access to correction and the cost of delayed repair. Includes a worked example and a finite check. The 96 core results are unchanged.
- [Which changes make learning necessary?](research/learning-necessity/README.md) (D117, #230). A Lean module with exact conditions under which a fixed rule, feedback alone, or retained feedback keeps a small process going, and an exhaustive finite check. The 96 core results are unchanged.
- [Coupled learners](papers/coupled-learners/README.md) (D119). Three draft manuscripts on two learners who depend on each other: when an explanation enables the next act, what is missing when the pair fails, and alignment as staying within correctable bounds. With code that checks the reported numbers of two of them. Not reviewed. The 96 core results are unchanged.
