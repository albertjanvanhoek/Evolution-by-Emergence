# Where this work touches research on AI alignment

*29 December 2026. Written by an AI assistant. A first map for readers from the field, not a literature review.*

For proposed tests, see [fourteen questions for alignment research](ALIGNMENT_RESEARCH.md). Each question connects a source to an EbE model and follows a correction from the first warning to the next decision.

Until now this repository cited almost none of the work below, although some of it is close. This page says what is close, what differs, and what the repository does not cover.

**How it was read.** Except where a row says otherwise, through a tool that summarizes the full text. Check a number or a quotation in the paper before you reuse it.

| Topic | Work | Where it touches this repository | What differs |
| --- | --- | --- | --- |
| **Reviewers that share errors** | [Goel and others 2025](https://doi.org/10.48550/arXiv.2502.04313); [Kim and others 2025](https://doi.org/10.48550/arXiv.2506.07962); [Wei and others 2026](https://doi.org/10.48550/arXiv.2612.05742) | Prediction [P5](../../PREDICTIONS.md), [GlobalLayer.lean](../anchored-correctability/lean/AnchoredEvolution/GlobalLayer.lean), and parts III and IV of [Power and correction](../power-and-correction/README.md) | They measure real models. The repository has an exact limit case and no measurements. |
| **Copies counted as evidence** | [Gao and others 2026](https://arxiv.org/abs/2612.15557) (abstract only); [Bara 2026](https://arxiv.org/abs/2609.01873); for people, [Enke and Zimmermann 2017](https://doi.org/10.1093/restud/rdx081) (record only) | The [photograph example](../power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) and `Unaware.stops_listening` | The closest work to that example. Gao and others measure AI models that can pay for another measurement, after copies of one reading. Bara lets agents read one document separately, and finds that counting their reports as independent makes the result far too sure (one small model, synthetic memos, nothing to buy). He also proves, for two yes-or-no reports, that the same reports can call for different conclusions depending on their source. The repository has one exact model in which a group stops looking at a given price, and stays that way. |
| **What counts as too much agreement** | [Jo, Garg and Raghavan 2026](https://doi.org/10.48550/arXiv.2602.24086) | The baseline that P5 needed | They show that the answer depends on the baseline and on which questions and models are compared. P5 did not name a baseline until this page was added. |
| **Corrigibility** | [Soares and others 2015](https://intelligence.org/wp-content/uploads/2024/10/Corrigibility.pdf); [Holtman 2019](https://doi.org/10.48550/arXiv.1908.01695) (both: abstract only) | [Anchor-Safety](../anchored-correctability/ANCHOR_SAFETY.md) | They ask whether an agent has reasons to resist correction, and how to design it so that it does not. Anchor-Safety asks whether the information needed for a correction still exists. An agent can meet one and fail the other. The repository does not model an agent that resists. |
| **AI control** | [Greenblatt and others 2023](https://doi.org/10.48550/arXiv.2312.06942); [METR 2026](https://metr.org/blog/2026-12-22-anthropic-control-assessment/), a test of such controls in use at one company | `recognised_tests_trap` in [Power and correction](../power-and-correction/README.md); [Loss of control](../loss-of-control/README.md) | They assume that a model may work against its overseers, and test protocols against that. The repository says that tests a model can recognise give no certainty. It offers no protocol. |
| **Gradual disempowerment** | [Kulveit and others 2025](https://doi.org/10.48550/arXiv.2501.16946) | Step 6 of [CORE.md](../../CORE.md), predictions P7 and E1, and `reciprocity_is_load_bearing` in [PersistenceFirst.lean](../anchored-correctability/lean/AnchoredEvolution/PersistenceFirst.lean) | Both hold that dependence keeps the strong answerable. They argue it for economies, cultures and states, where AI may end the dependence on people. The repository shows with one small example that lasting does not by itself require answering to anyone. It does not say what could replace the dependence. |
| **Many agents together** | [Hammond and others 2025](https://doi.org/10.48550/arXiv.2502.14143) (abstract only) | Predictions P1 to P7 | They name three ways to fail: miscoordination, conflict and collusion. The repository treats the first two in small models and hardly mentions collusion. |
| **Alignment in both directions, and care** | [Shen and others 2025](https://doi.org/10.48550/arXiv.2512.21551) (abstract only); [Civic AI and the 6-Pack of Care](https://afp.oxford-aiethics.ox.ac.uk/article/civic-ai-and-6-pack-care-reimagining-ai-alignment-relational-health) (excerpts only) | [Duties to a relationship](../relational-duties/README.md) | Closest in outlook. They come from human-computer interaction and from care ethics. The repository adds a reading of existing rights, and proposals that no lawyer has reviewed. |

## What this changes for the repository

- **P5 is not distinctive.** Work on algorithmic monoculture and on independent software versions points the same way. A positive result would support P5 without supporting the wider theory.
- **The photograph example is not an untested idea.** For AI models that receive copies, much of it has been measured. We have not found a study of the choice to buy a check after separate readings of one source, of the same choice by people, or of recovery over time. This was not a systematic search.
- **Two gaps are now named:** an agent that resists correction, and agents that collude.
- **The most useful thing to borrow** is measurement. Wei and others already count what an outside reviewer finds and a panel misses.

## Not covered

This was a targeted search. It leaves out most work on scalable oversight, debate, interpretability and value learning. No one from the field has checked it.
