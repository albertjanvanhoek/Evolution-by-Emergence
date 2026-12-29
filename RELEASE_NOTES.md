# Evolution by Emergence — Learning, persistence and AI alignment in networks

**v24.3 · 29 December 2026**

Evolution by Emergence asks how networks of people, AI agents and other systems persist, learn, cooperate and stay able to correct their mistakes. This release brings the theory, its machine-checked proofs, simulations, data analyses and working papers together, with a guide for researchers from different fields.

**[Website](https://albertjanvanhoek.github.io/Evolution-by-Emergence/) · [Try the example](https://albertjanvanhoek.github.io/Evolution-by-Emergence/alignment/photograph/) · [Research map](https://albertjanvanhoek.github.io/Evolution-by-Emergence/research/) · [AI alignment](https://albertjanvanhoek.github.io/Evolution-by-Emergence/alignment/) · [What is proved and what is not](https://albertjanvanhoek.github.io/Evolution-by-Emergence/verify/)**

## Find your field

| Field and search terms | One question | Start here |
| --- | --- | --- |
| **AI alignment and AI safety**<br>corrigibility, AI oversight, correlated errors, multi-agent systems | When do reviewers who share a source all miss the same mistake? | [Fourteen questions](research/shared-blind-spot/ALIGNMENT_RESEARCH.md) · [Two-page note](research/shared-blind-spot/README.md) · [Closest existing work](research/shared-blind-spot/RELATED_WORK.md) · [Proofs on correctability](research/anchored-correctability/README.md) |
| **Machine learning**<br>continual learning, learning to learn, world models | What must a learner keep rebuilding so that it can go on learning? | [Continual learning](research/continual-learning/README.md) · [Learning a test that helps to learn the next](research/learning-capacity/README.md) · [World models](research/world-model/README.md) |
| **Collective intelligence and organisations**<br>speaking up, group decisions, trust and repair | When do fear or success leave nobody able to say that the group is wrong? | [Power and correction](research/power-and-correction/README.md) · [Sufficient alignment](papers/sufficient-alignment/README.md) · [Repair after harm](papers/coupled-learners/README.md) |
| **Evolution and complex systems**<br>cumulative evolution, evolvability, cooperation, self-maintenance | When does a change widen what can happen next? | [Cumulative change](papers/when-does-change-become-cumulative/README.md) · [Evolving cooperation](research/evolving-cooperation/README.md) · [Persistence is not function](papers/persistence-does-not-measure-function/README.md) · [Self-maintaining network](research/self-maintaining-network/README.md) |
| **Economics and institutions**<br>commons, ownership, pricing | How can two societies with the same accounts have different futures? | [Ownership and shared progress](research/ownership-and-shared-progress/README.md) · [Transparent pricing](research/transparent-pricing/README.md) · [Collective capability](research/collective-capability/README.md) |
| **Open-source software and the science of science**<br>dependency networks, reuse, upkeep | Does each new package lead to more than one other? On conda-forge, under the main measure of a pre-registered test, it did not. | [Package reuse](research/package-vortex/README.md) |
| **Resilience, maintenance and control**<br>maintenance backlog, regulation, recovery | Can a system recover and still lose the ability to recover again? | [A second loss](research/second-loss/README.md) · [Maintenance debt](papers/when-does-maintenance-debt-stabilize/README.md) · [When regulation pays](papers/when-does-regulation-pay/README.md) |
| **Network dynamics**<br>rhythms, memory and restart in small networks | Can a living partner restart a rhythm that has died? | [Two clocks](research/two-clocks/README.md) · [Learned clocks](research/learned-clocks/README.md) · [Ring memory](research/ring-memory/README.md) |
| **Epidemiology and public health**<br>capture–recapture, measuring health | Can the overlap between reviewers show what all of them missed? | [What the overlap hides](research/shared-blind-spot/README.md#2-what-the-teams-own-numbers-hide) · [Health of intelligence and of the commons, a proposal](research/health-of-intelligence/README.md) |
| **Law, human rights and ethics**<br>neurorights, freedom of conscience, duties in relationships | What do people owe each other’s ability to understand the world? | [Integrity of world models](research/world-model-integrity/README.md) · [What we rely on](research/relational-duties/WHAT_WE_RELY_ON.md) · [A constitution for cooperation](research/power-and-correction/A_CONSTITUTION_FOR_COOPERATION.md) |
| **Philosophy of knowledge**<br>fallibility, disagreement | What can people agree on when each may be wrong and none can tell from the inside? | [The Room](papers/the-room-learning-constitution/README.md) · [Artificial dumbness](research/artificial-dumbness/README.md) |
| **Formal verification**<br>Lean 4, reusable theorems | Which steps are machine-checked, and how much does each one say? | [Core package](formalization/ebe-core/README.md) · [All Lean packages](formalization/README.md) · [What is and is not claimed](CORE.md#what-this-page-does-and-does-not-claim) |
| **Mathematical physics**<br>lattice gauge theory | A separate workspace, outside the theory. It has no mass-gap result and claims none. | [Yang–Mills mass gap](research/yang-mills-mass-gap/README.md) |

The parts differ in maturity. Each page states its own status. An AI system reading this can start with [For AI readers](scap-seed/FOR_AI_READERS.md).

## New since v24.2: who can still correct a mistake?

**When people rely on one source**

- **[Six readers, one photograph](research/power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source)** (D128). A group that does not know that it shares a source becomes too sure, and stops listening to the one person who could correct it. In the example a fresh look seems worth 0.06 points and is worth 13.56. The rates are invented.
- **[The error nobody in the room can see](research/shared-blind-spot/README.md)** (D131). Two pages for people who work on AI oversight. Replace the one independent reviewer with another copy, and the team’s own estimate rises from 93.6% to 97.4% while it finds fewer errors: 78.0% instead of 82.4%. Invented rates again, and nearly all of it was known. The note says by whom.
- **[Fourteen questions for AI alignment](research/shared-blind-spot/ALIGNMENT_RESEARCH.md)** (D131). Each pairs existing research with a model and a proposed test. Others have already run part of two of them.
- **[The need for verification](research/power-and-correction/THE_NEED_FOR_VERIFICATION.md)** (D126, D127). When one more check helps a group that may be wrong together, and why an echo taken for a fresh look does harm on average.

**When speaking up has a price**

- **[The paradox of waiting](research/power-and-correction/THE_PARADOX_OF_WAITING.md)** (D124). Whoever wants certainty before making it safe to speak may wait for ever.
- **[Can success make us harder to correct?](research/power-and-correction/CAN_SUCCESS_MAKE_US_HARDER_TO_CORRECT.md)** (D125). Two parties who build something together can each gain the power to withhold it.
- **[A constitution for cooperation](research/power-and-correction/A_CONSTITUTION_FOR_COOPERATION.md)** (D130) and **[What we rely on](research/relational-duties/WHAT_WE_RELY_ON.md)** (D129). Ten articles that turn “I need you to correct me” into a promise, and a draft on what people owe each other while they count on one another. Proposals, not law.

**Easier to find and check**

- **[A new website](https://albertjanvanhoek.github.io/Evolution-by-Emergence/) and [research map](RESEARCH_MAP.md)** (D132). 79 studies and papers, listed by question and now also by field.
- **[Related alignment research](research/shared-blind-spot/RELATED_WORK.md)** and an **[explanation of the AI-to-AI experiments](experiments/README.md)**, including what has not been tested.

## What this does and does not show

- **Proved in Lean:** seven new modules, for the models they describe. Lean checks that a conclusion follows from its premises. It does not check that real teams meet them.
- **The core is unchanged.** It still audits **96** results. Several are close to their definitions, and [CORE.md](CORE.md#what-this-page-does-and-does-not-claim) says which.
- **Not tested on real teams.** The new examples use invented numbers.
- **Not reviewed.** No review of the new work by an outside expert is recorded. An AI assistant that helped to write it is made by the company discussed in section 6 of the two-page note, so that section needs an independent check.
- **Some tests went against us.** The [conda-forge study](research/package-vortex/RESULTS.md) failed its first prediction, [cumulative compression](research/cumulative-compression/RESULTS.md) missed its criterion, and a [review overturned an early result](research/cooperative-correction/README.md#2-what-review-a-changed) on cooperation.

## Help wanted

A counterexample, an earlier source for a result, or a test on real data is worth more than agreement. [Report one](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/new?template=research-feedback.md), see the [open questions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/213), or read [what would count against the theory](PREDICTIONS.md).

## Cite

Albert Jan van Hoek (2026). *Evolution by Emergence — Learning, persistence and AI alignment in networks* (v24.3). [doi.org/10.5281/zenodo.15207807](https://doi.org/10.5281/zenodo.15207807). This DOI covers all versions. Zenodo gives v24.3 its own DOI when it archives the release. [More ways to cite](docs/cite.md)

Original material may be used under CC BY 4.0 or Apache-2.0, subject to the [local notices](DUAL-LICENSING.md). Developed with AI assistance. The previous release was called [*Love is not just an emotion, it is a way of life*](https://doi.org/10.5281/zenodo.25654144) and stays available under that name.
