# Progress in an open commons: an overall synthesis

*Synthesis note · D81, rewritten for D85 · 15 December 2026 · written by the assistant on the author's request; no outside reader has checked it. The first version is in the git history.*

## The question

The author's own words frame this note.

- On the needs loop of #177 (D71): "as learning leads to more capacities to learn - an R of learning capacity".
- On the first conda-forge result (D74): "The R per package should be below 1 - as otherwise you get an exponential growing number of packages = but there ought to be a compression factor  - limiting the off spring - but with a growing overall capacity."
- After the first four studies (D81): "the "R of progress" is more abstract than one function or package - the progress comes from the growing commons (as each new birth adds to this commons as it allows for a feedback loop)."
- On the vortex (D82): "the growth of the commons allow for more, and more diverse opportunities for new packages to arrive. So within the full landscape of packages efficiency is increasing - more things can be done faster." and "(faster, more efficient, better, etc)".

## The answer in brief

**At every level we could measure, R is below one.** It is below one for a package, for the channel, and for the loop between the commons and the science that uses it. Nothing here amplifies itself for long. **The commons grows anyway, because it is open:** new people, new problems and new fields keep arriving, and their use of the commons grows fast. **What lasts spends most of its work keeping alive what others rely on.** New layers draw more than their size for a few years and then settle. The vortex, read as "the commons makes building faster", does not show. Read as "the commons couples to more of the world and is used in larger combinations", it does.

This is the evidence of one software channel (conda-forge), one literature (PubMed Central) and several small models. All of it is correlation, and all of it is the work of assistants. No human expert has read it.

## R at each level

| Level | What was measured | Value | Study |
|---|---|---|---|
| One package | later packages that reuse it, within three years (fractional credit) | 0.2 to 0.4, falling as the stock grows | D74 |
| A new layer, while it fills | what new hubs attract, against what their size predicts | about 2 at first, settling with age | D80 |
| The channel | feedback ratio in the idea-production form of a working paper on recursive self-improvement | about 0.47 | D78 |
| Commons and science, coupled | new tools per science-born tool, one generation later | about 0.26 (0.16 to 0.39) after word-like names are removed; the pre-registered 2.9 rests on word matches | D85 |

The only R above one is local and temporary: a new layer filling up. That fits the author's D74 remark: R per unit below one, with a compression factor, while overall capacity grows.

## What keeps it growing

- **Input from outside the channel.** 13–22% of new packages each year have no parent inside it (D74). The share of life-science papers that name these tools rose 27–51% a year from 2012 to 2025, in every field we looked at (D83).
- **Return from science, smaller than its use.** Papers that present a Python tool grew about 31% a year, and the share of new packages that cite a paper rose from 12% to about 18–21%. But use grew faster, so the return per use fell from about 74 to 15 per 1,000 papers (D84).
- **Combination.** Papers that use the tools name more of them together, 1.41 in 2012 against 1.81 in 2025 (D83). This is partly built in, since more of the listed tools exist later.

## What the lasting parts do

- **Upkeep dominates and grows.** About nine in ten builds go to what already exists, up from three in four (D78).
- **Upkeep is aimed at what others rely on.** Packages with more dependents get more builds (+10% per doubling) and more new versions (+8%), beyond age and past activity (D79). Among fading packages, those with more dependents are kept alive more often (D80).
- **Layers rise and the core re-centres.** New hubs draw about twice their size at first, then settle. The old core (numpy, scikit-learn, pandas) now draws less than its size predicts (D80). Lock-in fits the author's "hysteresis moment".

This is moderate evidence for the first half of "keep alive what keeps you alive - and improve it for the next generation". The second half has weaker support.

## Where science sits

Tools that come out of science reach papers more often than other new tools: 55% against 30% are named in at least one paper within four years (D85). But in the channel they gain fewer dependents than other packages of the same year (D84). Science returns tools that people use, and returns fewer of the layers that other packages build on. In EbE's terms, the coupling with science adds leaves faster than roots. The roots come mostly from general engineering.

## The vortex, face by face

| Face | Inside conda-forge | In the literature |
|---|---|---|
| Faster | uptake of new layers not clearly faster (F unresolved, D82) | later tools do not reach papers sooner (C1 unresolved, D83) |
| More efficient | new packages do not stand on more while adding less (E against, D82) | — |
| More possible | novel combinations stay near 70%, falling slightly (P against, D82) | papers combine more tools (C4 held, D83) |
| Better | later cohorts last longer (B held, D82; automation may explain it) | — |
| Wider coupling | — | use rises in every field (C3 held, D83); return grows but falls behind use (D84) |

## What this adds to EbE

1. **Lasting sits at or below R = 1.** R above one belongs to the filling phase of a new layer, not to the steady state. This revises the reading of the needs loop in #177.
2. **Progress is a property of an open network.** Neither the channel nor its loop with science amplifies itself. Growth needs a steady supply from outside: people, problems and fields. A closed commons with these R values would stall.
3. **A lasting commons mostly keeps alive what keeps it alive.** Each addition adds upkeep, and the loop pays only while what is added lowers the cost of what comes next by more than it costs to keep. The rising share of upkeep is the measured side of that balance. A model of self-improvement that counts all input as research leaves this term out.
4. **Roots and leaves differ.** What others build on and what people use are different routes of feeding the commons. Science feeds the second more than the first.
5. **Learning raises capacity only where it reaches what limits it.** In the models (#180, #181, #182), learning that only adds to a menu, without changing how the menu is searched, gave small gains and sometimes harm. This matches the author's phrase in D71, letting kept things "improve the search itself". It is untested in a model where the search itself learns.

## Models

| Pull request | What it showed | Its main limit |
|---|---|---|
| #180 (D75), a shared ceiling | Under one shared resource flow, self-rebuilding networks settle where each has one daughter on average. Equal-price alternatives add at most about 0.15% capacity. | The price factor has no measured value. |
| #181 (D76, another session) | A learned test can help acquire a second one, at narrow prices. The lead fades; a designed machine does better. | Learning only adds to a menu. |
| #182 (D77), a drifting world | A copy that stops learning beats one that keeps learning, because what is learned is not what the fixed search can use. | One controller, one world. |
| #178 (D72, another session) | Equally priced shapes differ only through what it costs to rebuild them. | A geometric model, not a living network. |

## What is not shown

- **Cause.** Every result on real data is correlation.
- **A clean coupled R.** The value of about 0.26 rests on a list of word-like names chosen after seeing the counts, a four-year window and a rough $q$. "Below one" is the best reading, not a pre-registered result.
- **Absorption.** That proven features move into the foundation fits the earliest Python backports, but the pre-registered test failed (D80).
- **EbE against its rivals.** Attachment models with ageing or fitness, and ordinary maintenance economics, predict several of the same patterns. A result that EbE predicts and they do not is still missing.
- **Other channels and literatures.** One packaging channel and one, mostly life-science, literature.
- **An outside view.** Working agreement 7 asks for a human expert and another model family to read this before it is cited.

## Next steps

1. Ask an outside reader, ideally someone who studies software ecosystems or science of science, to check the studies and this note.
2. Repeat the coupled R with a name test fixed in advance: count papers that cite each tool's own paper, rather than papers that name it.
3. Pre-register a model in which what is kept changes the search itself, against designed and frozen controls.
4. With the author, decide which of the open pull requests to merge, combine or close.

## Studies and verdicts

| Study | Folder | Pre-registered verdicts |
|---|---|---|
| D74, package vortex | [RESULTS.md](RESULTS.md) | V1 against, V2 held, V3 unresolved, V4 held |
| D78, feedback ratio | [rsi/](rsi/RESULTS.md) | R1 held, R2 held |
| D79, upkeep and dependents | [upkeep/](upkeep/RESULTS.md) | T1 held, T2 held |
| D80, emergence | [emergence/](emergence/RESULTS.md) | L1 held, L2 held, K1 held, B1 against |
| D82, the vortex in the channel | [vortex/](vortex/RESULTS.md) | E against, P against, F unresolved, B held |
| D83, the vortex in the literature | [literature/](literature/RESULTS.md) | C1 unresolved, C2 unresolved, C3 held, C4 held |
| D84, the return direction | [return-flow/](return-flow/RESULTS.md) | A1 held, A4 held, B1 held, B2 against |
| D85, the coupled R | [coupled-r/](coupled-r/RESULTS.md) | C1 held; C2 held as pre-registered but not credible (exploratory R about 0.26) |

The working paper used in D78 is the Anthropic Institute's *Recursive self-improvement and the pace of AI progress* (Working Paper No. 2026-04), read through its abstract and a summary of its PDF; the assistant is built by its publisher.
