# Welcome to the Real World

*How You Live in Your Own Simulation of Reality — and How We Can Still Share a World*  
**A Theory of Persistence, Emergence, Learning, and Correctable Intelligence**

**Evolution by Emergence v24.2, “Love is not just an emotion, it is a way of life”** — a substrate-agnostic candidate theory of persistence and cumulative organization, with a machine-checked specialization for correctable intelligent systems. **New here? Start with [CORE.md](CORE.md):** what a functional world model is, then one model of learning, read as a network, and what follows from it, in eight steps on one page, checked in one Lean file.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.15207807.svg)](https://doi.org/10.5281/zenodo.15207807)
[![EbE Core](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/ebe-core-check.yml/badge.svg)](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/ebe-core-check.yml)
[![Anchored Correctability](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/anchored-correctability-check.yml/badge.svg)](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/workflows/anchored-correctability-check.yml)
[![License](https://img.shields.io/badge/license-CC--BY--4.0%20OR%20Apache--2.0-blue.svg)](DUAL-LICENSING.md)

## What this is

**Evolution by Emergence (EbE)** is a theory of persistence. It starts from learning in a neural network, read as a network. A configuration of connections exists only while it pays its way from a gradient, and it exists through its connections. In a world that can change in any direction, it can count on lasting only by changing with it, through feedback that arrives along its connections. Feedback plus retention is a learning loop, and when kept changes also raise the surplus, the loop becomes the **vortex**. What retained organization opens up next, the accessibility around which the earlier cores were built, is how the vortex turns. In a network, the whole's balance is the **commons**, the vortex of the whole: a node can live off its interest, its own creation plus what the commons regenerates, but taking more eats the principal, and not cheating gains more over time. The title's **simulation of reality** means the internal model through which a system experiences and acts in the world; it is not a claim that reality itself is simulated. The theory is a candidate architecture, not an established empirical law; [CORE.md](CORE.md) says what is proved, what is assumed and what is open. Its intelligent-system specialization adds one premise-free structural anchor — **claims that exclude each other cannot all be true** — and derives machine-checked constraints on how a learning system can change without making its remaining errors structurally undiscoverable. This is independent work by Albert Jan van Hoek; interpretations and applications are the author's own and are not institutional positions.

**The world model.** Every intelligence acts through world models; having a **functional** one takes work. A functional world model is held, for a stated scope and use, with the aim of fitting how things are, tested against evidence it cannot fix in advance, as sharp as that evidence supports subject to calibration, and correctable. In a collective it depends on two things: what contributors pass on, and how their contributions are combined. This is what the title asks, and since v23.0 it opens [CORE.md](CORE.md). The full account, revised after three independent reviews, is [World models, and what makes one functional](research/world-model/WORLD_MODEL.md); its narrow formal core is [`WorldModel.lean`](formalization/cumulative-accessibility/CumulativeAccessibility/WorldModel.lean), 30 checked results, of which five are in the core.

**Orientation.** When answers become cheap, the bottleneck moves from finding solutions to taking them up. Yesterday's aims become today's tools, and prediction becomes a tool to change what it predicts. This repository is written in that spirit: not to predict the future, but to help build it. That is a stance, not a result; see [Building the future](research/building-the-future/BUILDING_THE_FUTURE.md).

## Start here

| If you want to… | Go to |
|---|---|
| explore AI oversight and alignment in human and AI teams | [The error nobody in the room can see](research/shared-blind-spot/README.md) (two pages) · [Related work](research/shared-blind-spot/RELATED_WORK.md) · [Who can still correct us?](research/shared-blind-spot/EbE-Alignment-Guide.md) ([PDF](research/shared-blind-spot/EbE-Alignment-Guide.pdf)) · [14 research questions](research/shared-blind-spot/ALIGNMENT_RESEARCH.md) |
| see the core dynamic on one page | [CORE.md](CORE.md), checked in one Lean file: [EbECore.lean](formalization/ebe-core/EbECore.lean) |
| see what the framework predicts, and how it could be wrong | [PREDICTIONS.md](PREDICTIONS.md) |
| choose an open question and see what it depends on | [Research agenda](RESEARCH_AGENDA.md) · [Live checklist](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/213) · [Source inventory](research/AGENDA_INVENTORY.md) |
| explore the health of intelligence, and of the commons it lives in (concept notes) | [research/health-of-intelligence/](research/health-of-intelligence/) |
| see how the author and an AI assistant build this model together, where they disagreed and what decided it | [DIALOGUE.md](DIALOGUE.md) (AI assistants: start with [CLAUDE.md](CLAUDE.md)) |
| understand the central argument quickly | [SCAP Seed](scap-seed/SEED.md), then [Anchor-Safety](research/anchored-correctability/ANCHOR_SAFETY.md) |
| go deeper into the universal theory | [THEORY_CORE_V21.md](THEORY_CORE_V21.md) and [FORMAL_THEORY_MAP.md](FORMAL_THEORY_MAP.md): the v21 statement, centred on accessibility, which CORE.md reframes around persistence |
| see what one turn of learning consists of in a small model, and what an independent audit made of it | [LEARNING_DECOMPOSITION.md](research/discovarianism/LEARNING_DECOMPOSITION.md), then the [audit](verification/audits/2026-11-11-learning-verbs/AUDIT.md) and the [response](verification/audits/2026-11-11-learning-verbs/RESPONSE.md) |
| read the book sources | [Chapters/](Chapters/) and the [online book edition](https://albertjanvanhoek.github.io/Evolution-by-Emergence/) |
| check the proofs | [Verify](#verify) below |
| see what is proved, assumed and open | [Current scope](CORE.md#what-this-page-does-and-does-not-claim), [v21 claims](CLAIMS_V21.md), [ANCHOR_SAFETY.md](research/anchored-correctability/ANCHOR_SAFETY.md), [SELF_MODEL.md](research/anchored-correctability/SELF_MODEL.md) |
| start from the smallest replayable formal object | [scap-seed/](scap-seed/) |
| browse the papers | [papers/](papers/) |
| listen or watch | [Listen and watch](#listen-and-watch) below |
| cite the project | [Cite](#cite) below |

## The core in eight steps

The full statement, with every step's proof, is [CORE.md](CORE.md). It opens with what the theory is about:

0. **World models, and what makes one functional:** held to fit how things are, tested, as sharp as the evidence supports, and correctable; in a collective, contributors and the way they are combined both matter.
1. **Existence is paid for from a gradient:** slack is uptake minus upkeep.
2. **Existence through connections:** delete the return edge and the node it fed declines; a defector that cannot live alone gains at first and then falls with its partner (proved for two nodes without a new partner; with partner switching, until detection and reputation make the next partner cost more than defection saves); the same structure appears at every level, inward and outward.
3. **Selection comes free:** what pays its way lasts; selection selects persistence, not goodness.
4. **A changing world requires reconfiguration:** a sealed configuration cannot count on lasting; one that follows reliable feedback stays in step.
5. **The learning loop becomes the vortex:** kept changes that pay fund more trying and widen what can be tried.
6. **The commons is the vortex of the whole:** live off the interest, not the principal; capture pays at first, not cheating gains more over time, and rules make it pay now.
7. **Boundaries:** the vortex can stop.
8. **The same model across domains,** with intelligence worked out formally, as below.

### Step 8 worked out: intelligence in six steps

1. **The anchor.** Mutually incompatible live claims cannot all be true; while a live rival remains, certainty from inside a model is not itself a certificate of correspondence with reality. See [TheRoom.lean](papers/the-room-learning-constitution/TheRoom.lean) and the [SCAP Seed](scap-seed/SEED.md).
2. **Common ground.** Before agreement, informative content can itself be rivalled; the shareable structure is the maintained possibility of correction rather than a proposition all sides already accept. See [Alignment.lean](research/anchored-correctability/lean/AnchoredEvolution/Alignment.lean).
3. **Anchor-safety.** Learn, act and commit, but do not make a still-live error in a retained commitment structurally undiscoverable. See [ANCHOR_SAFETY.md](research/anchored-correctability/ANCHOR_SAFETY.md).
4. **Self-model.** Claims a system makes about itself receive no epistemic exemption from claims about the world. See [SELF_MODEL.md](research/anchored-correctability/SELF_MODEL.md).
5. **Shared layer.** A shared representation can help as a connector of independent views; if it becomes their common determinant, its blind spots can propagate through the network. This is an information-theoretic result, not a claim about nationality, ownership, training provenance or benefit distribution. See [GlobalLayer.lean](research/anchored-correctability/lean/AnchoredEvolution/GlobalLayer.lean) and [SharedLayerDynamics.lean](research/anchored-correctability/lean/AnchoredEvolution/SharedLayerDynamics.lean).
6. **Transitions.** A learning network may forget, compress, re-encode, rewire and change members provided blind live cuts do not expand. See [CorrectionTransition.lean](research/anchored-correctability/lean/AnchoredEvolution/CorrectionTransition.lean).

> **A healthy intelligence, individual or shared, does not need its parts to stay unchanged; it needs change never to erase the last way of discovering a still-live error.**

What else a healthy intelligence needs (grounding, learning that keeps what still works, affordable upkeep, recovery) and what makes the commons around it healthy are developed as concept notes in [research/health-of-intelligence/](research/health-of-intelligence/).

## Repository map

### Current core

[CORE.md](CORE.md) sets out the theory in eight steps. [EbECore.lean](formalization/ebe-core/EbECore.lean) lists the 96 checked results and their assumptions. The studies below explore extensions, examples and open questions.

The [v21 statement](THEORY_CORE_V21.md), [proof map](FORMAL_THEORY_MAP.md), [review scope](FORMAL_THEORY_ENDPOINT.md) and [specialization to intelligence](UNIVERSAL_TO_INTELLIGENCE.md) provide the technical background. The [Lean packages](formalization/) include [cumulative accessibility](formalization/cumulative-accessibility/).

### How networks persist and gain new capabilities

- [Capacity in geometry](research/capacity-in-geometry/README.md) (D108). Learning to learn read as shorter paths through accessibility space, and prediction as learning where functions lie. A concept note with hypotheses, no proofs.
- [How fast does a capacity become available?](research/capacity-clock/README.md) (D110). Two networks gain the same four functions, then gain three or nine. A second pair shows why even the full history of available functions may leave the effect of a reorganization undecided. Lean proofs and an interactive example.
- [Do systems evolve towards the geometry they need to persist?](research/persistence-and-convergence/README.md) (D114). An open conjecture about society, learning and ecology. In a two-signal example, selection changes how long reciprocal links last while leaving their first appearance unchanged.
- **Collective capability** — [research/collective-capability/](research/collective-capability/) counts what people can do at fixed cost and tests what remains when a shared link is withdrawn.
- **Regenerative capacity** — [research/regenerative-capacity/](research/regenerative-capacity/) tests how mutual renewal, timing and the cost of past investments constrain future survival.
- **Evolving cooperation** — [research/evolving-cooperation/](research/evolving-cooperation/) tests which local rules can spread under selection for joint survival and when the same transfer helps or hurts a pair.
- **Renewal and timing** — [research/renewal-timing/](research/renewal-timing/) asks when a brief overlap creates a lasting substitute, and which alternatives no sequence of losses can reveal.
- **One model (in progress):** [formalization/ebe-model/](formalization/ebe-model/README.md) — one network in core Lean whose connections change with use: evolution, hysteresis and emergence as facts about the same model, with the ledger derived rather than assumed (D89). Not yet reviewed.
- **A vortex in three connections (D93).** [See the two turns and the Lean proofs](research/three-node-vortex/README.md). Every link can vanish in turn while the order survives. The same rule also limits how long activity can keep changing in a fixed network after input stops.
- **When can activity stop repeating? (D95)** [The criterion and the two-network example](research/returning-strength/README.md) show how strength that is invisible now can affect the future when links fade. This extension changes the activity rule and keeps the original weight update.
- [What has to come back for a network to continue?](research/renewal-audit/README.md) compares activity, renewal and the formation of new connections. It includes a [Lean source index](research/renewal-audit/INVENTORY.md) for the 16 December 2026 snapshot.
- **Cumulative Reproduction Model:** [research/cumulative-reproduction/](research/cumulative-reproduction/) — production, loss, resource dynamics and numerical experiments.
- **Can learning reproduce learning capacity?** [A self-rebuilding machine](research/learning-capacity/README.md) can acquire a test that helps it acquire another. A paired experiment and an exact bound show how the lead fades in this finite model.
- **Continual learning** — [research/continual-learning/](research/continual-learning/) asks what it costs to lose an answer, the ability to check it, or the means to repair that ability. Includes a FlySim source check and exact comparisons in a changing world.

### Learning, evidence and correction

- **World models, and what makes one functional:** [research/world-model/](research/world-model/README.md) — a definition note: world model and functional world model, sharpness subject to calibration, correctability, and what a collective world model needs from its contributors and from how it combines them; with independent reviews and the responses; and a companion on the other models an intelligence keeps in order to act and persist.
- **Cooperative error identification:** [research/cooperative-correction/](research/cooperative-correction/README.md) — conjectures under investigation, revised after an independent review and an audit: whether different world models can expose each other's errors without a shared worldview, build a shared standard of evidence through interaction, and improve together, how much diversity of methods to keep, and when to stop investigating and act; with formal models and seeded simulations.
- **Anchored Correctability:** [research/anchored-correctability/](research/anchored-correctability/) — semantics, tracking, networks, persistence, SCAP, alignment, Anchor-Safety, self-model, shared layers and correction-preserving transitions.
- **Portable seed:** [scap-seed/](scap-seed/) — a smaller self-contained Lean project with its own ledger and simulations.
- [SCAP across generations](research/anchored-correctability/SCAP_TRANSMISSION.md) (D111). When can successors reproduce a way of learning? Identical archives can conceal different futures. Lean proofs and a handover simulation.
- [Which changes make learning necessary?](research/learning-necessity/README.md) (D117). When is a fixed rule enough, when is feedback enough, and when does the lesson have to be kept? Exact conditions in a small example, with Lean proofs and an exhaustive check.
- **Learning as a loop, in small models (working note, audited):** [research/discovarianism/LEARNING_DECOMPOSITION.md](research/discovarianism/LEARNING_DECOMPOSITION.md) — what one turn of learning as ruling out consists of, the blind spot and correction by another, being told and being taught, and the same loop on a resource ledger; three core-Lean modules outside the core. An [independent literature audit](verification/audits/2026-11-11-learning-verbs/AUDIT.md) judged it mainly a reconstruction of known ideas, and the repository accepts that.
- **The Ten Verbs Hypothesis:** [research/ten-verbs-hypothesis/](research/ten-verbs-hypothesis/README.md) — a hypothesis that learning splits into ten separable functions, versions 0.1 to 0.5 kept as lineage, and a feasibility study in one model of whether a task can tell them apart (parameter and model recovery, seeded), with four outside reviews. Nothing established; the model was written by the assistant. Next: an independent experiment, briefed in [research/incompatible-accounts/](research/incompatible-accounts/BRIEF.md).
- **A probabilistic ledger for learning:** [research/probabilistic-ledger/](research/probabilistic-ledger/README.md) — a working note with a script: counting wrong worlds compared with the log-loss of the actual world. Revised after an [outside review](verification/audits/2026-11-17-probabilistic-ledger/REVIEW.md), which found nothing mathematical added.
- **Perplexity as the Workbench's Clock:** [papers/perplexity-workbench-clock/](papers/perplexity-workbench-clock/README.md) — a working note: OpenAI's published pretraining curve read as a scale for functional information, five predictions with what would count against each (one already fails a first check), and a study design on open checkpoints that has not been run.
- **Loss of control (reading note):** [research/loss-of-control/](research/loss-of-control/README.md) — what a video on AI safety asks of the theory: four matches in words, and three challenges (irreversibility, deduction against training, verification that can be recognised). Not a result; the author's view is open (D61).
- **Artificial dumbness (two essays on one brief):** [research/artificial-dumbness/](research/artificial-dumbness/) (D122) — what follows when an intelligence organises itself around the fact that it can always be wrong. The [first](research/artificial-dumbness/ESSAY.md) separates what an intelligence may do now from what it can achieve over time; the [second](research/artificial-dumbness/SECOND_ESSAY.md) argues that fallibility never says where the error is, and adds a [toy simulation](research/artificial-dumbness/simulation/three_communities.py). They disagree on where constraints come from. Essays, not results; no literature audit.
- **Integrity of world models:** [research/world-model-integrity/](research/world-model-integrity/README.md) — a concept note: deliberate manipulation by words or by devices as two routes to one harm, and the neurorights read as part of existing human rights, which name principles and set boundaries.
- **Informing and learning:** [research/informing-and-learning/](research/informing-and-learning/README.md) — a concept note comparing an essay on seven virtues of informing with the creed's verbs, and a first look at where informing (the edges) and learning (the nodes) meet. Checked against the page text; nothing established.

### Cooperation and the commons

- [Does the rule apply to me?](research/rule-reciprocity/README.md) (D113). A free Friday can mean the software saved four hours or a colleague did the work. When does applying the same rule to myself require hearing from someone else?
- [The same present, two different futures](research/ownership-and-shared-progress/README.md) (D109). How payment rules change ownership and when profit speeds or delays a shared upgrade. Includes Lean proofs and a simulation.
- **Coupled learners (three draft manuscripts):** [papers/coupled-learners/](papers/coupled-learners/README.md) (D119) — how a pair gets stuck when harm is explained away instead of repaired, which behaviour is then missing, and why alignment lies in bounds rather than in agreement. Mathematics and simulation, not reviewed, no Lean proofs.
- **Transparent pricing:** [research/transparent-pricing/](research/transparent-pricing/README.md) — an application to economics: access at cost, a separate bounty for solving problems, every choice visible; with a standalone Lean package in [formalization/transparent-pricing/](formalization/transparent-pricing/README.md).
- **Progress in an open commons (pre-registered tests on conda-forge and PubMed Central):** [synthesis](research/package-vortex/SYNTHESIS.md) and [studies](research/package-vortex/README.md) — R per package stays below 1; most work is upkeep, aimed at what others depend on; new layers first draw more than their size, then settle; Python tools reach a fast-growing share of life-science papers, but new tools do not spread faster; science gives tools back, but less than it draws, and at the edge; the coupled loop probably runs below one, so growth comes from openness; the gain shows as reach, what each package can use, growing about 19% a year. Correlation; unreviewed (D74, D78–D86).
- **Tensor prices and the vortex model (partial execution):** [research/tensor-prices-vortex/](research/tensor-prices-vortex/README.md) — exact geometric scores in a restricted model, but a midpoint-copying counterexample shows that zero price increment need not mean zero reference cost. Task 3 is a negative gate; task 5 then shows, in a declared wire-buying model, that the first combination of two fields costs at least the distance between them by any route, and later nearby ones are cheap; task 8 does the accounting of why not accepting a fact can be the cheaper choice; task 6 runs the derived costs in a small vortex loop (D62).
- **The needs loop:** [research/needs-loop/](research/needs-loop/README.md) — a working note with two seeded simulations: when kept inventions create enough new needs to keep going, given upkeep and fading needs. In this model more than one new need per invention is not enough; the search must also pay for itself and not be diluted. The number of needs is assumed, not shown; no outside review.
- **Health of intelligence and of the commons:** [research/health-of-intelligence/](research/health-of-intelligence/) — concept notes, not results: a shared measure of the health of intelligence for people, AI systems and institutions, the health of the commons they live in, the research briefs and reports behind them, and their review.
- **The creed, and duties to a relationship:** [research/discovarianism/](research/discovarianism/README.md) — the current creed; its two newest sections, on what a learner does and on sins, are a draft that awaits the author's corrections. [research/relational-duties/](research/relational-duties/README.md) — duties to the quality of a relationship, with a [legal concept note](research/relational-duties/FALLIBLE_NOT_INCOMPETENT.md) that is a proposal and not law.
- **No god in the system:** [the essay](Individual_essays/No-god-in-the-system.md) — why no part of a network needs to be the source of what the whole can do, and why a network in a changing world may need to be able to undo its own centralization. An essay with hypothetical curves, not data.
- **Building the future:** [research/building-the-future/](research/building-the-future/README.md) — an essay, not a result: what changes when answers become cheap, and why responsibility shifts toward uptake.

### Book, papers and separate research archive

- **Book.** Start with the [LaTeX source](Instructions_to_complile_the_book.tex), [chapters](Chapters/) and [back matter](Backmatter/). The [website sources](docs/) and [site navigation](mkdocs.yml) cover the historical online edition.
- [Papers](papers/) and [independent verification material](verification/).
- **Yang–Mills routes and CP loop pinning (unreviewed research archive):** [research handoff](research/yang-mills-mass-gap/HANDOFF.md) — conditional Lean bookkeeping, exploratory pilots, candidate finite-graph arguments and open questions; **no mass-gap result**.

### Archive and lineage — kept in place, as written

Nothing in this release deletes, moves, renames or rewrites the historical corpus. The older cores and ledgers carry a short pointer to CORE.md at the top. Nothing in the archive is a claim of the current theory unless CORE.md states it.

- [THEORY_CORE_V17.md](THEORY_CORE_V17.md) — earlier recursive-organization core; superseded as the repository front door by the v21 universal synthesis.
- [THEORY_CORE_V20.md](THEORY_CORE_V20.md) — frozen retained-organization/accessibility peer-review core; inherited by later releases.
- [THEORY_CORE_V21.md](THEORY_CORE_V21.md) — the full v21 statement of the universal theory, centred on accessibility and inherited unchanged by v22; CORE.md reframes it around persistence, and its results remain valid.
- [THEORY.md](THEORY.md), [DYNAMIC_OVERVIEW.md](DYNAMIC_OVERVIEW.md), [APPLICATION_MAPPINGS_V17.md](APPLICATION_MAPPINGS_V17.md) — broader earlier syntheses and mappings; retained for lineage.
- [Individual_essays/](Individual_essays/) and [Original linkedIN posts/](Original%20linkedIN%20posts/) — essays and original posts, kept as written. Some essays were written by AI systems in conversation with the author, as their titles say; they are part of the record, not evidence for the theory.
- [ebe_science_religion_synthesis.md](ebe_science_religion_synthesis.md) — an earlier reflection on science and religion; interpretation, not a claim of the theory.
- [concepts.json](concepts.json) — the v17 concept graph, not updated since.
- [Discovarian_creed.tex](Discovarian_creed.tex), [Discoverian_creed_better.tex](Discoverian_creed_better.tex), [Discoverinan_creed_better_improved.tex](Discoverinan_creed_better_improved.tex) — historical creeds, kept as written. The current creed, with each line marked by what it rests on, is in [research/discovarianism/](research/discovarianism/README.md).
- [Presentations/](Presentations/) — presentation sources, kept as written; among them [Kwalitijd](Presentations/2026-10-08-kwalitijd/README.md) (October 2026, in Dutch), the story of this repository told through quality of life, looking ahead and choosing together.
- Rendered and source papers under [papers/](papers/) — including historical PDFs; source lineage is preserved rather than normalized.
- [RESEARCH_GUIDE.md](RESEARCH_GUIDE.md) maps the corpus as of v21. The [research inventory](research/AGENDA_INVENTORY.md) maps the v24.0 snapshot to the current questions.

## Verify

The principal packages use **`leanprover/lean4:v4.33.0`**. Start each check from the repository root.

**EbE core**

The commands below print the statements and axioms of the 96 results behind [CORE.md](CORE.md). The [package guide](formalization/ebe-core/README.md) also explains how to use them as a Lean dependency.

```bash
cd formalization/ebe-core
lake update
lake exe cache get
lake build EbECore
lake env lean EbECore.lean
```

**Cumulative accessibility**

```bash
cd formalization/cumulative-accessibility
lake update
lake exe cache get
lake build CumulativeAccessibility.AuditAll CumulativeAccessibility.VerificationSurface
lake env lean CumulativeAccessibility/VerificationSurface.lean
```

**Anchored Correctability**

```bash
cd research/anchored-correctability/lean
lake build
```

The audit files in `lean/AnchoredEvolution/` list the declarations checked for each topic. CI verifies the counts and rejects `sorryAx`.

| Audit | Declarations checked |
|---|---:|
| `Audit.lean` | 227 |
| `AnchorSafetyAudit.lean` | 16 |
| `SelfModelAudit.lean` | 11 |
| `GlobalLayerAudit.lean` | 4 |
| `SharedLayerDynamicsAudit.lean` | 11 |
| `CorrectionTransitionAudit.lean` | 16 |
| [`SCAPTransmissionAudit.lean`](research/anchored-correctability/lean/AnchoredEvolution/SCAPTransmissionAudit.lean) · [Handover checks](research/anchored-correctability/SCAP_CHECKS.md) | 82 |

Within the 16-result **Anchor-Safety** audit, 15 results are axiom-free; `anchorSafe_iff_cuts_separated` uses classical logic in one direction. Other older formal surfaces have their own explicit axiom reports; machine checking proves implications under stated premises, not empirical truth.

Two further packages have their own checks. Each command runs in a Bash subshell.

| Package | Command |
| --- | --- |
| [Cumulative Reproduction Model](research/cumulative-reproduction/) | `(cd research/cumulative-reproduction/lean && lean CumulativeReproduction.lean)` |
| [SCAP Seed](scap-seed/) | `(cd scap-seed && scripts/verify.sh)` |

The seed audits **184 headline results**. The integrated release matrix is [.github/workflows/v21-integration-check.yml](.github/workflows/v21-integration-check.yml); the deep package has its own [anchored-correctability workflow](.github/workflows/anchored-correctability-check.yml).

## What is proved, assumed and open

| Status | What it means here |
|---|---|
| **Proved** | Lean-checked implications under the definitions and hypotheses in the formal files; axiom status is printed in the audit files. |
| **Assumed** | Named premises such as liveness, open change, misfit costing slack and fit paying its way (from which correctability is derived; older files state the correctability aim directly), selection falling with cost, a node's return share and a commons that regenerates with its stock, evidence reliability where invoked, resource bounds, and model-to-domain mappings. |
| **Interpretation / open** | Empirical universality, whether real humans/organizations/models instantiate the predicates, numerical identity, causal social interpretations, political/normative conclusions, and other domain claims not established by the formal proofs. |

Full ledgers: [CORE.md](CORE.md#what-this-page-does-and-does-not-claim) for the core, [CLAIMS_V21.md](CLAIMS_V21.md), [ANCHOR_SAFETY.md](research/anchored-correctability/ANCHOR_SAFETY.md), [SELF_MODEL.md](research/anchored-correctability/SELF_MODEL.md), and [scap-seed/CLAIMS.md](scap-seed/CLAIMS.md).

Open problems remain visible rather than being converted into claims: the **reachability–independence trade-off** (including the Zollman-style concern that more connectivity can erase independent exploration), decoding and trust, total rather than merely pivotal contribution, the full upkeep/responsibility argument, and empirical tests of whether real updates are correction-preserving.

## Listen and watch

The work also exists as music, spoken word and video:

- **Emergence on SoundCloud:** https://soundcloud.com/emergence-223803727
- **Autonomous Interdependence on YouTube:** https://www.youtube.com/@AutonomousInterdependence
- **Online book edition:** https://albertjanvanhoek.github.io/Evolution-by-Emergence/

The website is the historical online book edition; this README is the current repository front door.

## Cite

The long-lived Zenodo DOI used across the release lineage is **10.5281/zenodo.15207807**. Cite the exact tagged release/Zenodo version when reproducibility requires a fixed snapshot; Zenodo assigns the v24.2 version DOI after archival.

```bibtex
@software{vanhoek_evolution_by_emergence_v24_2,
  author  = {van Hoek, Albert Jan},
  title   = {Love is not just an emotion, it is a way of life. Evolution by Emergence: A Theory of Persistence, Emergence, Learning, and Correctable Intelligence},
  version = {v24.2},
  year    = {2026},
  doi     = {10.5281/zenodo.15207807},
  url     = {https://github.com/albertjanvanhoek/Evolution-by-Emergence}
}
```

Plain text:

> van Hoek, Albert Jan. (2026). *Love is not just an emotion, it is a way of life. Evolution by Emergence: A Theory of Persistence, Emergence, Learning, and Correctable Intelligence* (v24.2). Zenodo. https://doi.org/10.5281/zenodo.15207807

See [CITATION.cff](CITATION.cff) for machine-readable citation metadata. The project was developed with substantial AI-assisted drafting, critique and formalization support; formal claims are checked by Lean, while authorship and responsibility for the released work remain with the named author.

## License

Except where a file or third-party notice says otherwise, original repository material is available under **CC BY 4.0 OR Apache-2.0**; choose either license. See [DUAL-LICENSING.md](DUAL-LICENSING.md), [LICENSE-APACHE-2.0](LICENSE-APACHE-2.0), and [License](License).

Some subprojects or third-party materials carry their own notices; those local terms remain authoritative.
