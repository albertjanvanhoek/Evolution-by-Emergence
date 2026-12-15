# Progress in an open commons: what the December studies show

*Synthesis note · D81 · 15 December 2026 · written by the assistant on the author's request; no outside reader has checked it*

## The question

Three remarks by the author frame this note.

- On the needs loop of #177 (D71): "as learning leads to more capacities to learn - an R of learning capacity".
- On the first conda-forge result (D74): "The R per package should be below 1 - as otherwise you get an exponential growing number of packages = but there ought to be a compression factor  - limiting the off spring - but with a growing overall capacity."
- On all four conda-forge studies: "the "R of progress" is more abstract than one function or package - the progress comes from the growing commons (as each new birth adds to this commons as it allows for a feedback loop)."

## The claim, with its limits

**Progress is a property of a coupled, open network. A lasting part of that network sits near R = 1 and spends most of its work keeping alive what others rely on. R above 1 appears where a new layer fills up, and where the commons is coupled to people, problems and tools outside it.** The evidence is one software channel (conda-forge) and several small models. It is correlational where it uses data. It is all the work of assistants, and no human expert has reviewed it.

## The evidence

### Real data: conda-forge (PR #179)

| Study | What it found | Its main limit |
|---|---|---|
| D74, the package vortex | Packages gain 0.2 to 0.4 reuse offspring each within three years. The rate per package falls as the stock grows. | V1 was nearly decided by its design: fractional credit sums to births. |
| D78, the feedback ratio | In the idea-production form of a working paper on recursive self-improvement, the ratio is about 0.47, the steady regime. Births per build fell by two-thirds. The share of builds spent on existing packages rose from 74% to about 90%. | 16 trending points; the interval is probably too narrow. Builds are work on the commons, not research effort. |
| D79, upkeep and dependents | Packages that others depend on get more builds (+10% per doubling) and more new versions (+8%), beyond their age and past activity. | Correlation. Past activity explains more than half of the raw pattern. |
| D80, emergence | New layers (pydantic, rich, fastapi, polars, jax, transformers and others) first draw about twice what their size predicts, then settle. The old core (numpy, scikit-learn, pandas) now draws less than its size predicts. Packages whose own activity fades are kept alive more often when others depend on them. | Attachment models with ageing or fitness predict the same rise and fade. Absorption into Python did not show as a pre-registered result. |

### Models

| Pull request | What it showed | Its main limit |
|---|---|---|
| #180 (D75), a shared ceiling | Under one shared resource flow, self-rebuilding networks settle where each has one daughter on average. Equal-price alternatives add at most about 0.15% capacity; a price on holding a choice in common erases that. | The price factor has no measured value. |
| #181 (D76, another session) | A learned test can help acquire a second one, at narrow prices. The lead from keeping it fades; a designed machine does better. | Learning only adds to a menu; the search rule stays fixed. |
| #182 (D77), a drifting world | A copy that stops learning beats one that keeps learning, because what is learned (where targets are) is not what the fixed search can use. | One controller, one world. |
| #178 (D72, another session) | Equally priced shapes differ only through what it costs to rebuild them. | A geometric model, not a living network. |

### The vortex, as the author defined it (D82)

The author defined the vortex as a growing commons that makes building faster, more efficient, more possible and better. A pre-registered test of four faces ([vortex/RESULTS.md](vortex/RESULTS.md)) found one held and two failed: new packages did not stand on more while adding less; novel combinations stayed at about 70% but fell slightly; uptake did not clearly speed up; later cohorts lasted longer, which automated rebuilding may explain. At package level in this channel, the vortex is not visible.

### The coupled system, seen from the literature (D83)

Outside the channel, a pre-registered count in PubMed Central ([literature/RESULTS.md](literature/RESULTS.md)) found two faces of the vortex. The share of papers naming one of 18 Python packages rose in all six life-science fields, by 27% to 51% a year from 2012 to 2025, and papers that use the tools name more of them together (1.41 to 1.81). Later packages did not spread faster or to more fields than older ones. A mention is not use, PMC covers only the life and health sciences, and the rise in tools per paper is partly built in, since more of the listed packages exist later.

### The return direction (D84)

Science also gives back ([return-flow/RESULTS.md](return-flow/RESULTS.md)). Papers that present a Python tool grow about 31% a year, and the share of new conda-forge packages that cite a paper rose from 12% to about 18–21%. But use grows faster than return (about 74 tool papers per 1,000 using papers in 2014, 15 in 2025), and packages that cite a paper gain fewer dependents than others. The loop is closed but not balanced: science returns end tools faster than foundations. The paper flag is noisy (by hand, about a third point to the package's own paper), and dependents are only the in-channel route.

## What this adds to EbE

1. **Lasting sits near R = 1.** Measured per package or per network, R is below or close to 1 in every case we tested. A count that grows by R above 1 for long would grow exponentially, and nothing here does. This revises the reading of the needs loop in #177: the condition R > 1 belongs to the filling phase of a new layer, and to the coupled system, not to the steady state of one channel.
2. **A lasting commons mostly keeps alive what keeps it alive.** About nine in ten builds go to what already exists, and that upkeep leans towards what others depend on. This is moderate evidence for "keep alive what keeps you alive". The second half of the author's sentence, "improve it for the next generation", has weaker support: new versions follow dependents too, but less strongly.
3. **Progress comes through coupling and re-centring, not self-amplification.** Growth is carried by newcomers with no parent inside the channel (13–22% a year), by packages that arrive already written, and by new layers whose pull rises while the old core's pull falls. The channel's own feedback ratio is about one half.
4. **Each addition also adds upkeep.** The loop pays only while what is added lowers the cost of what comes next by more than it costs to keep. The rising share of upkeep is the measured side of that balance. A model of self-improvement that counts all input as research would leave this term out.
5. **Learning raises capacity only where it reaches what limits it.** In the models, learning that only adds to a menu, without changing how the menu is searched, gave small gains and sometimes harm. This matches the weakest-link point of the working paper, and the author's own phrase in D71, letting kept things "improve the search itself". It remains untested in a model where the search itself learns.

## What is not shown

- **Cause.** Every result on real data is correlation in one channel.
- **The coupled R.** The R of progress the author describes lies in the coupling with people, problems and tools outside the channel. D83 shows that coupling deepening in the life-science literature, and D84 shows a return that grows but falls behind use. Neither gives an R: the two arrows are measured in different units.
- **Absorption.** That proven features move into the foundation fits the earliest Python backports, but the pre-registered test failed.
- **EbE against its rivals.** Attachment models with ageing or fitness, and ordinary maintenance economics, predict several of the same patterns. A result that EbE predicts and they do not is still missing.
- **An outside view.** Working agreement 7 asks for a human expert and another model family to read this before it is cited.

## Next steps

1. Ask an outside reader, ideally someone who studies software ecosystems, to check the four conda-forge studies and this note.
2. Pre-register a model in which what is kept changes the search itself, against designed and frozen controls.
3. Put the two arrows in one unit, to estimate the coupled R: for example, follow the packages that cite a paper and count the papers that later use them. D83 and D84 measured each arrow on its own.
4. With the author, decide which of the open pull requests to merge, combine or close.

## Sources

The studies are in this folder: [RESULTS.md](RESULTS.md), [rsi/RESULTS.md](rsi/RESULTS.md), [upkeep/RESULTS.md](upkeep/RESULTS.md), [emergence/RESULTS.md](emergence/RESULTS.md), [vortex/RESULTS.md](vortex/RESULTS.md), [literature/RESULTS.md](literature/RESULTS.md) and [return-flow/RESULTS.md](return-flow/RESULTS.md). The models are in pull requests #178, #180, #181 and #182. The working paper is the Anthropic Institute's *Recursive self-improvement and the pace of AI progress* (Working Paper No. 2026-04), read through its abstract and a summary of its PDF; the assistant is built by its publisher.
