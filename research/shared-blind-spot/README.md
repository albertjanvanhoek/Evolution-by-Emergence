# The error nobody in the room can see

*Two pages and references, for people who work on AI oversight. Albert Jan van Hoek, December 2026. Working note, written with AI assistants, not reviewed outside the project. You do not need the rest of this repository.*

Three AI reviewers check the same report. From the overlap in what they found, you estimate that together they caught 94% of the errors. The real figure is 75%. How could you have known?

**In short.** If all reviewers depend on one source, they all miss the errors that it cannot show, and their agreement does not reveal this. One outsider can, even a weak one. Replace the outsider with another copy, and the team finds less while its own numbers improve.

## 1. The limit case

Take a claim that is false. Suppose the source that all reviewers rely on looks exactly as it would if the claim were true. Then:

- **No reviewer can tell, and neither can all of them together.** More care or more reviewers of the same kind do not help.
- **One reviewer who can tell, without that source, is the only safeguard.**
- **Remove that reviewer, and nothing the team still has can reveal the error.**

The proofs are short and [checked by computer](../anchored-correctability/lean/AnchoredEvolution/GlobalLayer.lean) in Lean 4. They assume complete dependence on the source. Real reviewers depend on it only in part. This is a limit, not a description.

## 2. What the team's own numbers hide

Epidemiologists estimate how many cases their registers miss from the overlap between registers [1]. You can do the same with reviewers. The method has a known gap: a case that no register can catch is not counted, and nothing in the data says that it is missing [2].

An example with invented rates: a report holds 1,000 errors. The shared source cannot show 200 of them. Each of three reviewers finds 60% of the others, independently.

| | Suggested by the reviewers' overlap | True |
| --- | --- | --- |
| Errors in the report | 800 | 1,000 |
| Share found by the team | 93.6% | 74.9% |

Add more reviewers of the same kind, and the first number goes to 100%. The second never passes 80%.

Now add one outsider. She finds only 30% of the errors, but she does not depend on the source. Of her 300 finds, the team already had 225. That is 75%, the team's true coverage. **She does not have to be good. She has to be separate.**

Her reading is too optimistic if she shares part of the blind spot, or if errors that are hard for the team are hard for her too. The counts alone show neither.

## 3. A swap that looks like progress

Replace the outsider with a fourth reviewer of the same kind. Judged by the copies' own overlap, coverage rises from 93.6% to 97.4%. In fact the share of errors found falls from 82.4% to 78.0%.

In this model, once there are enough reviewers of one kind, even a very weak outsider adds more than another copy.

This suggests a rule: **before you remove or replace a reviewer, list the errors that only they found.** If the list is not empty, ask who will find those next. An empty list proves nothing.

## 4. What is already known

Nearly all of it.

- **AI reviewers share errors.** More capable models make more similar mistakes [3]. On one benchmark, two models that were both wrong gave the same wrong answer about 60% of the time, where chance would give a third [4].
- **The outsider's count has been done.** Eight models from eight families together missed 33% to 47% of the weaknesses that human reviewers of the same papers had raised [5].
- **Separate development does not guarantee separate errors.** Twenty-seven versions of one program, written independently, failed together far more often than independence allows [6].
- **The same reports can come from one source or from two.** The right answer then differs [11].
- **Overlap counts have been tried on AI agents.** The estimate does not show when it fails [7].
- **A copy can also fail on purpose.** A model can be told to ignore faults in the work of its own copy [8]. Nothing here covers a reviewer who hides what it sees.

We have not found the limit case stated exactly and used as such a rule. We did not search systematically.

## 5. A test that could prove this wrong

1. Plant errors at known places, and make them look natural.
2. Compare three teams of equal size: copies of one model, models from different families, and the copies with one member replaced by a person or tool that uses other evidence. Match the members on how many errors each finds alone.
3. Count the errors that everyone missed, and those that only one member found.
4. Fix beforehand what agreement by chance means, because the conclusion depends on it [9]. Allow for each member's accuracy, and then also for how hard each error is.

If the copies miss no more together than the mixed team, whichever way chance is counted, this limit case says little about real reviewers. The test has not been run.

## 6. A real setting

In December 2026, METR reported on how one AI company monitors its own agents [10]. The strongest agent was watched by models from the same company. A first layer of AI classifiers can block an action. A second layer, of AI monitors and then human reviewers, reads a sample afterwards. METR planted attacks 1,642 times. The reviewers flagged five, and the first layer had already blocked all five. METR found some evidence that the two layers miss the same attacks. It did not study in depth whether agents and their monitors fail together.

This fits the limit case. It also fits a simpler explanation: an attack that is easy to see is easy for every layer. And many were lost for other reasons: a third were never sampled, and AI filters dropped 94% of what the first AI monitor had flagged.

*The AI assistant that helped with this note is made by the company in that report.*

## 7. The question

Is there a setting in AI oversight where dependence on one source comes close enough to complete for this to matter? And how would you tell a shared source from errors that are hard for everyone? References to earlier work and objections are both welcome: [open an issue](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues).

## References

1. Van Hest and others (2007). [Estimating infectious diseases incidence](https://doi.org/10.1017/S0950268807008254). *Epidemiology and Infection.* Read in part.
2. Link (2004). [Individual heterogeneity and identifiability in capture-recapture models](https://doi.org/10.32800/abc.2004.27.0087). *Animal Biodiversity and Conservation.*
3. Goel and others (2025). [Great models think alike and this undermines AI oversight](https://doi.org/10.48550/arXiv.2502.04313). ICML.
4. Kim and others (2025). [Correlated errors in large language models](https://doi.org/10.48550/arXiv.2506.07962). ICML.
5. Wei and others (2026). [Second opinions or echoes?](https://doi.org/10.48550/arXiv.2612.05742) Preprint. It cites a theoretical argument on shared AI assessments that we have not read: Gans (2026), [Designing AI-augmented peer review](https://doi.org/10.3386/w35688).
6. Knight and Leveson (1986). [An experimental evaluation of the assumption of independence in multiversion programming](https://doi.org/10.1109/TSE.1986.6312924). *IEEE Transactions on Software Engineering.*
7. Theodoro (2026). [Estimating the agent actions that no log recorded](https://doi.org/10.48550/arXiv.2611.41784). Preprint, not peer reviewed.
8. Greenblatt and others (2023). [AI control: improving safety despite intentional subversion](https://doi.org/10.48550/arXiv.2312.06942). ICML 2024.
9. Jo, Garg and Raghavan (2026). [The subjectivity of monoculture](https://doi.org/10.48550/arXiv.2602.24086). NeurIPS.
10. Rein, Cooper Stickland and Wijk (2026). [Independent assessment of Anthropic's agent control and monitoring systems](https://metr.org/blog/2026-12-22-anthropic-control-assessment/). METR.
11. Bara (2026). [Epistemic Sybil resistance](https://doi.org/10.48550/arXiv.2609.01873). Preprint.

**Check it.** The numbers: `python research/shared-blind-spot/check.py`. The proofs: `cd research/anchored-correctability/lean && lake build`. The three statements of section 1 are `hub_determined_network_inherits_blind_spot`, `independent_node_pivotal_at_hub_blind_spot` and `losing_independent_node_seals`, in that order.

An AI assistant read these papers through a tool that summarizes the full text. Check a number against the paper before you reuse it. For the wider context, see [related work](RELATED_WORK.md).

**What happens after someone spots an error?** [Who can still correct us?](EbE-Alignment-Guide.md) ([three-page PDF](EbE-Alignment-Guide.pdf)) connects this example to the costs of speaking up and the fate of objections. [Fourteen questions for alignment research](ALIGNMENT_RESEARCH.md) pair existing work with tests for human and AI teams.
