# Love is not just an emotion, it is a way of life

**Evolution by Emergence v24.2** · 26 December 2026

**A Theory of Persistence, Emergence, Learning, and Correctable Intelligence**

v24.2 keeps everything in v24.1 and adds three essays: pull requests #247 and #248. None of it enters the core. [`CORE.md`](CORE.md) and [`EbECore.lean`](formalization/ebe-core/EbECore.lean) are unchanged; the core still audits **96** results.

**One question runs through them:** how should an intelligence, or a network, be organised if it can always be wrong?

Nothing is removed. **This release should not be read as new theory.** The two essays on artificial dumbness were drafted by AI assistants and are not independent. **No review by a human expert is recorded for any of the three.** The title is the author's, carried over from v24.1. It names a way of living, not a measured result.

## 1. Artificial dumbness: two essays on one brief (D122)

[`research/artificial-dumbness/`](research/artificial-dumbness/). The author's starting point: "I only have one single certainy, and that is that I know for sure that I can always be wrong." The [brief](research/artificial-dumbness/BRIEF.md), which an assistant wrote at his request, asks what follows from that for training and organising an intelligence. That assistant answered it, and so did a second one that had not seen the first answer.

- **[The first essay](research/artificial-dumbness/ESSAY.md)** separates what an intelligence may do at this moment from what it can achieve over time. Giving up some of the first can add to the second, but only under stated costs, risks and time limits.
- **[The second essay](research/artificial-dumbness/SECOND_ESSAY.md)** argues that the knowledge of being fallible has no address. It never says which belief is wrong, so it helps only once it is built into an organisation that finds errors. A [commentary](research/artificial-dumbness/SECOND_ESSAY_COMMENTARY.md) lists its strongest and weakest claims.
- **Where they differ:** the brief says constraints arise from recognising fallibility. The second essay rejects that. Constraint comes first, and recognition may only make it open to revision. This is open.
- **A toy simulation:** three communities that differ only in what they do with contrary readings. The one that recovers fastest when the world changes is also the one that adopts a falsehood when most observers repeat it. This follows from the rules of the model and is no evidence about real communities.
- **Status:** essays. The name and several of the ideas have close precedents, listed in the essays. No literature audit has been done. In the second essay, references whose text was not opened are marked, and what is said about them is unverified. Agreement between the two is not independent confirmation, since both follow one brief.

## 2. No god in the system

[The essay](Individual_essays/No-god-in-the-system.md), 25 December 2026. What a network can do belongs to its organization and not to one part. Centralization is something a network does, and can be useful. The question is whether the network can still undo it.

- **Status:** an essay. Its performance curves are hypothetical and labelled so. It states a hypothesis that could fail: that a network, in an environment that changes enough, may need to keep the capacity to reorganize its own centralization. The repository does not record how the essay was drafted.

## 3. Front door and metadata

- The README lists the three essays.
- `RELEASE_VERSION`, `CITATION.cff`, `.zenodo.json`, the README citation, the `ebe_core` dependency example and the integration checks are synchronized to v24.2. Two keywords are added: fallibility, epistemic maturity.
- The stable Zenodo DOI used across the release lineage is `10.5281/zenodo.15207807`. Zenodo assigns the exact v24.2 version DOI when this GitHub release is archived.

## 4. Status of the claims

- **Proved in Lean:** nothing new.
- **Numerical:** the toy simulation in section 1, for the rules written in it.
- **Not proved:** everything else in this release.

## 5. Open work

- **The definition of training in D122:** does recognising fallibility add anything that good error correction without it could not have? A test is described there and has not been designed or run.
- **A human reader** for the three essays, and a literature audit of the two on artificial dumbness.
- **Carried forward:** the open work of v24.1.

## Since this release

- [Power and correction](research/power-and-correction/README.md) (D124). Why someone who wants certainty before making it safe to speak may wait for ever, and how much protection ends the wait. A note, a text supplied by the author and a Lean module. It follows from a simple model of what speaking up costs, which has not been tested against data. The 96 core results are unchanged.
- [Can success make us harder to correct?](research/power-and-correction/README.md#part-ii-can-success-make-us-harder-to-correct) (D125). Two parties who need each other's knowledge build something that each can then withhold. When that takes away the guarantee that they can keep correcting each other, how much protection prevents it, and why listening to one side at a time is cheaper. A text supplied by the author, a Lean module and a finite check. Two parties, worst case, no data. The 96 core results are unchanged.
- [Independent collaborators](research/power-and-correction/README.md#part-iii-independent-collaborators) (D126). How many separate voices it takes to keep an answer correctable, what it takes to survive frightened silences that nobody notices, and why a response to misuse can also silence corrections. A text and a calculator supplied by the author, a Lean module and a finite check. The central conditions are known from coding theory. The 96 core results are unchanged.
- [The need for verification](research/power-and-correction/README.md#can-we-be-wrong-together) (D127). When one more check helps a group that may be wrong together, and when it does harm: a useful report helps as long as the group moves less than twice as far as it should, and an echo taken for a fresh look always does harm on average. A revised text supplied by the author and a Lean module. The 96 core results are unchanged.
- [Inside the world](research/power-and-correction/README.md#part-iv-inside-the-world) (D128). What a shared source can no longer tell a group, when one weaker but separate look is worth more, and why a group that does not know that it shares a source stops listening to the person who could correct it. A text supplied by the author and two Lean modules. The rates in the example are invented. The 96 core results are unchanged.
- [What we rely on](research/relational-duties/WHAT_WE_RELY_ON.md) (D129). A draft article, supplied by the author, on what people owe each other while they count on one another: notice in time, a response that can change what happens next, and freedom to leave. An ethical proposal, not law and not a result. With notes on what each clause rests on and three suggested changes.
- [A constitution for cooperation](research/power-and-correction/README.md#part-v-a-constitution-for-cooperation) (D130). Ten articles, supplied by the author, that turn "I need you to correct me" into a promise someone can invoke, with a Lean module on what such a rule can and cannot do. Added: in this model the promise fails when the person who speaks up has to pay for it, and two ways to prevent that. A voluntary proposal, not law.
- [The error nobody in the room can see](research/shared-blind-spot/README.md) (D131). Two pages for readers who work on AI oversight: what all reviewers miss when they share one source, why their agreement hides it, and why swapping an outsider for another copy can look like progress. The example uses invented rates and nearly all of it was known; the note says by whom. With a check script, a [map of related alignment research](research/shared-blind-spot/RELATED_WORK.md), a baseline for prediction P5, and an [explanation of what the experiments are](experiments/README.md). The 96 core results are unchanged.

- [Research map](RESEARCH_MAP.md) and [website](docs/index.md) (D132). A short route from the shared photograph to the assumptions, checks and open tests. The map indexes research and papers by question. The website distinguishes current work from the [historical book](docs/book/index.md). These changes affect navigation and presentation. The 96 core results are unchanged. The pages also name two preprints that measured part of the photograph example in AI models.
