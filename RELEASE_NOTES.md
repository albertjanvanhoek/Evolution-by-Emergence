# Love is not just an emotion, it is a way of life

**Evolution by Emergence v24.1** · 24 December 2026

**A Theory of Persistence, Emergence, Learning, and Correctable Intelligence**

v24.1 keeps everything in v24.0 and adds the work of 20 to 24 December 2026: pull requests #211, #212 and #241 to #245. None of it enters the core. [`CORE.md`](CORE.md) and [`EbECore.lean`](formalization/ebe-core/EbECore.lean) are unchanged; the core still audits **96** results.

**One question runs through most of it:** what do learners who depend on each other need from one another?

Nothing is removed. **This release should not be read as new theory.** The additions were written and checked mostly by AI assistants, in dialogue with the author. They are not independent, and **no human expert has reviewed them.** The title is the author's. It names a way of living, not a measured result.

## 1. Does the rule apply to me? (D113)

[`research/rule-reciprocity/`](research/rule-reciprocity/README.md). In the example, my own record can look the same when software saved my work and when a colleague did it for me. If I decide from that record alone when to listen, I cannot listen only when I am wrong.

- **Proved, for a fixed rule:** three conditions that are together necessary and sufficient for always reaching the decision the rule requires. One is that I admit a report wherever my own record fits opposite decisions.
- **Status:** one Lean module and a finite check. The choice of the rule is a premise. The example is constructed.

## 2. Do systems evolve towards what they need to persist? (D114)

[`research/persistence-and-convergence/`](research/persistence-and-convergence/README.md). A conjecture, separated into necessity, stability and convergence.

- **The example:** two partners who each hold what the other needs. Keeping only improvements never builds the first link between them. Accepting ties can.
- **Status:** a conjecture with one exact small example. Convergence is open.

## 3. Which changes make learning necessary? (D117)

[`research/learning-necessity/`](research/learning-necessity/README.md). Change alone does not force learning. In a small example, retaining what feedback reported is needed only when covering every need does not pay, a mistake costs more than three successes earn, and the reserve can still carry one mistake.

- **Status:** one Lean module of 22 theorems and an exhaustive finite check. "Learning" means retention here. The number three belongs to the example.

## 4. Coupled learners (D119)

[`papers/coupled-learners/`](papers/coupled-learners/README.md). Three draft manuscripts about two learners who depend on each other. One hurts the other, is told so, and explains the report away.

- **What is missing when the pair fails:** in the model, behaviour that removes harm. Behaviour that corrects the story about the other can be needed as well. How soon depends strongly on whether repaired harm still feeds that story; three versions are compared.
- **Each person has a floor** that the other cannot supply.
- **Alignment as bounds:** a pair that is stable at the largest incidents stays within the same bounds along every path below them.
- **Corrected after an outside review** supplied by the author, which found a prediction that contradicted the model and a wrong number, among other things. The corrections are listed in the README of the set.
- **Status:** paper proofs and simulation, with code that checks the reported numbers of two of the three. Nothing is fitted to data. Not peer-reviewed; no Lean proofs. Nine sources are marked as not read in full.

## 5. Words from the dialogue (D118, D120)

- [Teach it back to me](research/discovarianism/sources/2026-12-23-teach-it-back-to-me.md): a dialogue on reciprocity, the capacity to refuse, and what returns to a learning network.
- [What Holds](Individual_essays/What_holds.md) and [What Holds Us Together](Individual_essays/What_holds_us_together.md): two short companion texts from one exchange between two AI models and one person.
- **Status:** essays and dialogue, not evidence.

## 6. The research agenda (D115, D116)

[`RESEARCH_AGENDA.md`](RESEARCH_AGENDA.md) orders the open questions by what they depend on, with an [inventory](research/AGENDA_INVENTORY.md) of the repository at v24.0. The order is the assistant's recommendation; the author has not ranked the questions.

## 7. Front door and metadata

- The release has a new title. `RELEASE_TITLE`, `CITATION.cff`, `.zenodo.json` and the README citation carry it. The README keeps *Welcome to the Real World* as its heading.
- `RELEASE_VERSION`, the `ebe_core` dependency example and the integration checks are synchronized to v24.1. Three keywords are added: coupled learners, repair, alignment.
- The stable Zenodo DOI used across the release lineage is `10.5281/zenodo.15207807`. Zenodo assigns the exact v24.1 version DOI when this GitHub release is archived.

## 8. Status of the claims

- **Proved in Lean:** the results of sections 1 and 3, as conditional implications about the rules written in them.
- **Proved on paper, or numerical:** section 4, for the models written.
- **Not proved:** the convergence conjecture of section 2, and everything in section 5.
- **Not new:** each note names close prior work where it knows it. No literature audit has been done (D47).

## 9. Open work

- **A human reader** for all of the above; for section 4 a mathematician and a psychologist.
- **A choice by the author** in section 4: which version of the account rule to use as the basis.
- **Tests** listed in the notes, and the "Not yet formal" list in [`CORE.md`](CORE.md).
- **Carried forward:** the open work of v24.0.
