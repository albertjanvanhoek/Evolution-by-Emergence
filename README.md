# Welcome to the Real World

## Evolution by Emergence

**What can a team still learn when all its reviewers share the same blind spot?**

Evolution by Emergence (EbE) studies how networks persist, learn and build new capabilities. One application to **AI alignment** asks who can still correct a mistake when people or AI agents rely on the same evidence.

Six people agree that a lamp is on. All six saw the same photograph. Would you pay for a seventh person to look at the lamp?

## Start here

| I want to… | Start with |
| --- | --- |
| See how a shared source changes a decision | [Six readers and one photograph](research/power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) |
| Understand the broader theory | [The core argument](CORE.md#the-core-in-one-paragraph) |
| Check a formal result | [Assumptions and Lean proofs](CORE.md#where-each-step-is-proved) |
| Challenge the theory | [Predictions and what would count against them](PREDICTIONS.md) |

**Coming from a particular field?** [Find your field](RESEARCH_MAP.md#find-your-field) lists where to start for AI alignment and AI safety, machine learning, collective intelligence, evolution and complex systems, economics and institutions, open-source software, resilience and maintenance, network dynamics, epidemiology and public health, human rights and ethics, philosophy of knowledge, and formal verification in Lean 4.

This is a candidate theory. Lean 4 checks deductions under stated assumptions. The examples illustrate what can happen in a model. Others have [measured part of the first one in AI models](https://arxiv.org/abs/2612.15557). Tests of the wider predictions in human and AI teams remain open.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.15207807.svg)](https://doi.org/10.5281/zenodo.15207807)
[![EbE Core](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/ebe-core-check.yml/badge.svg)](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/ebe-core-check.yml)
[![Anchored Correctability](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/anchored-correctability-check.yml/badge.svg)](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/anchored-correctability-check.yml)
[![License](https://img.shields.io/badge/license-CC--BY--4.0%20OR%20Apache--2.0-blue.svg)](DUAL-LICENSING.md)

Independent work by Albert Jan van Hoek, developed with AI assistance. The interpretations are the author's own. [Cite a version](#cite) · [Reuse the work](#license) · [Research website](https://albertjanvanhoek.github.io/Evolution-by-Emergence/)

## AI alignment and human cooperation

A volunteer agrees to cover one Friday. An assistant fills the next four. A second agent books transport. If the volunteer objects, which decisions can still change?

[AI oversight and shared blind spots](research/shared-blind-spot/ALIGNMENT_RESEARCH.md) connects human–human, human–AI and AI–AI cooperation to fourteen research questions. It covers the cost of speaking up, delegation, disputed consent and correlated errors in multi-agent systems. For work on corrigibility, one distinction matters. Preserving evidence that could reveal a mistake leaves open whether an agent will accept intervention or shutdown.

## Learning, persistence and collective intelligence

Two networks can do the same things today and have very different futures. A repair can drain the resources needed tomorrow, or leave a method that makes the next repair cheaper. The theory asks when retained organisation changes the set of actions a network can afford. The [full core](CORE.md) follows this argument in eight steps, from learning to the conditions under which errors stay discoverable.

- [Research map](RESEARCH_MAP.md) — browse the studies and manuscripts by question, from learning and institutions to timing and network geometry.
- [Research notes](research/README.md) · [Papers and manuscripts](papers/README.md) · [Formal verification](formalization/README.md)
- [Open research agenda](RESEARCH_AGENDA.md) · [Live questions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/213) · [Report a counterexample or a broken link](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/new?template=research-feedback.md)
- [Dialogue and decisions](DIALOGUE.md) · [Working agreements for contributors](CLAUDE.md) · [Historical v21 guide](RESEARCH_GUIDE.md)

## A result that changed under review

An early experiment attributed better estimates to cooperation through a shared reference. [Rechecking the arithmetic](research/cooperative-correction/README.md#2-what-review-a-changed) showed that the adjustments cancelled in the mean. Weighting the sources of errors explained the improvement. A [separate compression experiment](research/cumulative-compression/RESULTS.md) also missed its stated criterion.

## Verify

Run either example from the repository root with Python 3 and the standard library.

```sh
python3 research/power-and-correction/check.py
python3 research/shared-blind-spot/check.py
```

In the first example, the fresh look appears to be worth **0.06** points. Accounting for the common photograph gives **13.56**. At a price of **10**, the decision reverses. In the second, swapping out an outsider makes estimated coverage rise while actual coverage falls. Both calculations use constructed cases.

The [core package](formalization/ebe-core/README.md) audits **96** results in [one Lean file](formalization/ebe-core/EbECore.lean). With Lean 4.33.0 available, start in the repository root.

```sh
cd formalization/ebe-core
lake update
lake exe cache get
lake build EbECore
lake env lean EbECore.lean
```

[What is proved, assumed and open](CORE.md#what-this-page-does-and-does-not-claim) · [Other checks and audit counts](formalization/README.md#reproduce-the-checks) · [Verification of individual papers](verification/README.md)

## Book and earlier work

[Historical book and later chapters](docs/book/index.md) · [Essays](Individual_essays/) · [Earlier posts](Original%20linkedIN%20posts/) · [Presentations](Presentations/) · [Audio](https://soundcloud.com/emergence-223803727) · [Video](https://www.youtube.com/@AutonomousInterdependence)

## Cite

Use the [project DOI](https://doi.org/10.5281/zenodo.15207807) for the collection. It lists every archived version. The latest release is [v24.3 of 29 December 2026](https://doi.org/10.5281/zenodo.25751442), the first to include *Power and correction* and the shared blind spot study. To cite a single file, open the relevant GitHub file and press `y` to copy a permanent link to the exact commit.

[Machine-readable citation](CITATION.cff) · [Citation examples and version history](docs/cite.md) · [Release notes](RELEASE_NOTES.md)

## License

Original material is available under **CC BY 4.0 OR Apache-2.0**. Choose either licence, subject to the [local exceptions and third-party notices](DUAL-LICENSING.md). See the [CC BY](License) and [Apache](LICENSE-APACHE-2.0) terms.
