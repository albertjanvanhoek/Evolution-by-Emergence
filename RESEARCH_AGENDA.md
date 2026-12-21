# Research agenda

[Live checklist · 27 research questions](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/213) · [Sources, predictions and open decisions](research/AGENDA_INVENTORY.md) · [The core](CORE.md)

**Two teams can do exactly the same things today. Which will be able to do something new tomorrow?** Give both the same budget and deadline. One team relies on a single person. The other can replace that person, change the procedure and teach the next team how to do it. What would let us predict the difference *before* anyone leaves?

This is a proposed order of work as of 21 December 2026. Each issue names a comparison that could change the conclusion. The [live checklist](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/213) records progress. The [inventory](research/AGENDA_INVENTORY.md) explains what each issue draws on and what remains outside its first test.

## Four places to start

| Question | First useful result | What would change the argument? |
| --- | --- | --- |
| [#235](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/235) **Does a map of dependencies add predictive value?** | Match two service histories. Freeze a forecast of the next capability with and without the map, including the cost of obtaining it. | If prior performance predicts just as well, we need a narrower claim about the practical value of organisation. |
| [#239](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/239) **How does the first reciprocal link arise?** | Compare first formation with continued occupancy under matched opportunities to change. Charge for the first link while it is still useless on its own. | Selection might preserve a working arrangement without making it more likely to arise. |
| [#230](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/230) **Which changes require learning?** | Find two histories that call for different actions. Test the best fixed rule, feedback alone and feedback with memory against both. | If one fixed strategy survives every allowed history, identify the assumption needed to make learning necessary. |
| [#232](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/232) **Does the way a learner handles correction predict recovery?** | Match initial competence. Measure both acceptance of valid challenges and refusal of misleading ones. Predict recovery on fresh cases. | If agreement or initial ability explains the gain, narrow the proposed measure of correction. |

**My suggested first study is [#235](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/235).** Its definition of a usable capability can be reused in four comparisons. A small worked pair and a forecast protocol would make progress before a large experiment. For the more fundamental question of how useful relations arise, start with [#239](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/239) in parallel.

## What depends on what?

An arrow means that a later question uses a definition, comparison or measurement from an earlier one. A well specified negative result can supply it. These are research dependencies. They do not imply a theorem or require a pull request to be merged.

```mermaid
flowchart TD
    units["230 · What must persist?"] --> scales["231 · Costs across scales"]
    units --> domains["240 · Test across domains"]
    first["239 · First formation"] --> domains
    repair["229 · Second loss"] --> domains
    maptest["235 · Forecast capacity"] --> domains
    maptest --> learn["237 · Paid learning"]
    maptest --> ownership["238 · Distribution and loss"]
    maptest --> retrain["236 · Relearning"]
```

| Input | Where it is used | What to carry forward |
| --- | --- | --- |
| [#230](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/230) | [#231](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/231) | Which process has to renew itself, over what horizon and with which resources. |
| [#235](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/235) | [#237](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/237), [#238](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/238), [#236](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/236) | The same task, deadline, counterfactual and cost of making the task feasible. |
| [#230](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/230), [#235](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/235), [#239](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/239), [#229](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/229) | [#240](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/240) | A definition of persistence, a measurable capability, first formation and resilience to a second loss. |
| [#232](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/232) | [#234](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/234), [#233](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/233) | A score that separates justified revision from agreement under pressure. Use it after turnover and in the test of shared identity. |
| [#223](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/223) | [#224](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/224) | Which observations are independent and what history a learner keeps when revising an answer. |
| [#225](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/225), [#226](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/226) | [#227](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/227) | How a challenge reaches a decision and which parties can prevent that from happening. |
| [#221](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/221) | [#222](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/222) | An independently checked claim with assumptions, limits and a reproducible example for the book. |

### Why first formation deserves its own test

In the [two-signal calculation](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/2f32f2264ba445ab4d9e0904168d22508ba316c9/research/persistence-and-convergence/TWO_SIGNALS.md) proposed in [PR #212](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/212), a wrong answer ends the pair. Under the rule that keeps improvements and ties, the probability of two-way communication at round six is **73/74 among survivors**. The probability of being alive with both links is **73/512 among all starts**. Accept every edit and the latter probability drops to **9/512**. The probability of having formed both links at least once by then is **73/512** under either rule.

So a census of survivors would miss the question of origin. Keep separate records of who first built the relation, who retained it, who recovered it after damage and who disappeared. [#229](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/229) adds a further distinction. A recovered system may be able to work again while remaining vulnerable to a second loss.

For [#240](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/240), select a learning system, an institution and an ecological network. Define the predicted relation and a rival in advance. Remove the relation to test necessity, install it to test stability, and start without it to test convergence. Hold one domain back while specifying the comparison. A robust rival challenges uniqueness. A stable arrangement that cannot be reached challenges convergence under the allowed changes.

## Other work that can start now

| Issue | Contribution |
| --- | --- |
| [#228](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/228) | Rebuild every part of a working successor before crediting a new function. Give a fresh implementer only the [brief](research/self-rebuilding-network/BRIEF.md). |
| [#229](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/229) | Find local observations that distinguish a damaging timing shift from a healthy alternative. |
| [#223](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/223) | Let a checker be wrong and preserve the evidence for changing it. |
| [#225](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/225) | Vary the cost, speed and independence of correction routes together. |
| [#220](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/220) | Commission an independent model of incompatible accounts. Give its designer only the [phenomenon brief](research/incompatible-accounts/BRIEF.md) until the model is frozen. |
| [#226](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/226) | Let powerful parties control what evidence reaches a decision. [PR #211](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/211) supplies a proposed starting example. |
| [#217](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/217) | Track several carers, uncertain costs and respite. Test whose functioning declines first. |
| [#218](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/218) | Compare growth in software reuse with a network matched on arrival dates and links per newcomer. |
| [#219](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/219) | Give a fixed controller the same resources as a learner and test performance after a change and a return. |
| [#215](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/215) | Determine which equally priced arrangements are reachable and compare recovery after paired losses. |
| [#216](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/216) | Identify the extra commitments needed when the collective can survive the loss of one learner. |
| [#221](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/221) | Check the first three headline claims against their premises, reproductions and closest prior work. |

**Separate archive.** [#214](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/214) keeps the independent mathematical review and the two open crossing comparisons from [#145](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/145), [#146](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/146) and [#147](https://github.com/albertjanvanhoek/Evolution-by-Emergence/issues/147). Closing the old entries consolidated the list. All three questions remain open at this snapshot. No part of the EbE agenda requires a mass-gap result.

## What counts as progress?

1. State the question, competing explanation, unit, resources and horizon before looking at outcomes. Say which result would change the interpretation.
2. Link the evidence in the issue. For a proof, name the premises and a case satisfying them. For a study, preserve controls, failed starts, uncertainty and enough detail to reproduce the comparison.
3. Give a verdict at the level tested. A counterexample can settle a universal claim. A null result with wide uncertainty leaves the question open. A passing build cannot validate a real-world interpretation.
4. Record what the verdict changes for the linked questions. Mark a task complete when its deliverable is available. If a new question remains, give it its own scope and link back to the result.
