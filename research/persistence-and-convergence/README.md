# Do systems evolve towards the geometry they need to persist?

D114 · 21 December 2026 · Open hypothesis · [Worked example](TWO_SIGNALS.md) · [Exact check](check.py) · [Dialogue](../../DIALOGUE.md)

The question began with a Friday off. If I can see my own hours but only you can tell whether I saved work or passed it on to you, I need a way to hear from you. Exchange our positions and the same reasoning can run the other way. We started by asking [whether a rule I apply to you also applies to me](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/211).

That argument works backwards. We know what the two of us need to be able to do. We ask which relations would make it possible.

Then the author turned the question around. **Start before those relations exist. If we let the system evolve, will it build them?**

We had set out to understand reciprocity. Following that argument led to a much wider possibility about the direction of evolution in society, learning and ecology.

> **The conjecture.** Under repeated change and mutual dependence, systems that start out differently tend towards a common family of arrangements. These arrangements let them renew the conditions for their own adaptation. They recur because they give systems the best chance of continuing through further change.

The word *because* carries much of the argument. A system may keep a useful relation for a long time once it has formed. We still have to explain how a set of small, affordable changes can produce it in the first place.

## What would stay the same?

Imagine two groups running a participatory surveillance project such as Infectieradar. Both deliver the same report this week. In one group only the founder can trace a surprising answer back to a problem with the questionnaire. In the other, participants can flag the problem, a colleague can change the question, and a successor can check whether the change worked.

Now the founder leaves. The next problem is different. Which group can find it, fix it and teach someone else to do the same? This is a thought experiment. The history of a single project cannot settle the conjecture.

What might persist through all those changes is **the ability to change again**. People, questions and software can all be replaced. In the language of the learning verbs, the test is whether successors can still practise them. The work of maintaining the commons includes passing on that ability.

There is a further possibility. If a team leaves behind a method for changing questionnaires, a later team may be able to start a study the first team could never have run. We can ask separately what capacity survived, what became possible for the first time and how long it took.

[Geometry in D108](../capacity-in-geometry/README.md) describes which changes a system can afford and how many steps they take. Two quite different organisations can belong to the same family if both give access to the operations a task requires, within its budget and deadline. A route may pass through a colleague, an archive or a tool. Reciprocal access can exist without a pair of direct, symmetric links.

## Three claims that can come apart

| Claim | What to establish | What could defeat it |
| --- | --- | --- |
| **Necessity** | Work backwards from a specified task. Show which dependencies every successful solution must satisfy. | A solution handles every allowed case without the proposed dependency. |
| **Stability** | Start with the candidate arrangements in place. At equal resources, compare continued function and the ability to recover from a second disturbance. | A different arrangement recovers more reliably, or the apparent advantage depends on someone else bearing the upkeep. |
| **Convergence** | Start outside the family. Follow each system as it acquires, loses or rebuilds the relevant relations. | The family performs best once built, yet local changes lead elsewhere. Its share rises only because other systems disappear. |

For a claim of **greatest** stability, name the competing arrangements, the disturbances, the budget and the time horizon. A finite comparison can rank those candidates. Persistence without end is a stronger question.

The existing work already puts pressure on the conjecture.

- [D89](../evolving-cooperation/README.md) gives a pair whose best rule for joint survival over 48 rounds is unreachable from the ancestor by single edits that maintain or improve that score.
- [D101](../second-loss/README.md) gives a ring that resumes all its rotations after damage. A second loss can still silence it when the undamaged control recovers.
- [D110](../capacity-clock/README.md) asks how long it takes to acquire a function. [D111](../anchored-correctability/SCAP_TRANSMISSION.md) asks whether successors can still acquire one. Maintaining that capacity and expanding it are separate outcomes.

## When does reciprocity appear?

[Two signals](TWO_SIGNALS.md) gives each partner one piece of information the other needs. The only score is how often both answer correctly. Two directions of communication are necessary for perfect performance. The first direction alone earns no improvement.

A rule that keeps only improvements never builds the first link. A rule that accepts ties can build both links. Give it time to try changes safely and it reaches both with probability one in the limit. Make each mistake fatal while it is learning and only one in seven starting pairs ever reaches both, even though the share among survivors tends to one.

Now keep every proposed change, even one that makes performance worse. **The chance of forming both links for the first time is exactly the same as under the rule that accepts improvements and ties.** What changes is the chance of keeping them. In this example we can explain the direction of change in the population while still asking where the first working arrangement came from.

The example suggests a question about the commons. **Who maintains the conditions in which the first, still incomplete, change can survive long enough for the next one to make it useful?** The example grants that protection in one case. Explaining how a system comes to provide it for itself is open.

## What could the same mathematics mean elsewhere?

The correspondence is a proposal. Each row needs its own account of what moves, what it costs, where the system ends and what counts as a failure.

| Setting | Relation to specify before observing survival | A second test |
| --- | --- | --- |
| Society and the commons | People affected by a decision can get evidence to someone able to revise it. The decision and its effects reach those people again. | Replace the people in charge. Can a different error still be corrected? |
| Learning | Evidence can change an answer and the procedure used to check it. | Change which source is reliable. Can the learner revise its check again? |
| Ecology | In a model with a limiting resource, one process returns usable material to another that helps sustain the first. | Interrupt one return path twice. Track material, alternative paths and outside inputs. |
| Production | Some output can pay for replacing the means of production and teaching their use. | Retire the equipment and then its operators. Can their successors renew both capacities? |
| Human and AI cooperation | Each party has a route to challenge a decision using evidence unavailable to the other. | Change who has the decisive evidence. Can the correction still travel in time? |

In the learning example a message can distinguish two cases. In the ecological example material must move in sufficient quantity. A common diagram is weak evidence. The stronger test is whether the same constraint, translated into measurable quantities in advance, predicts which intervention will break renewal and which will restore it.

## A test that can fail

1. **Define the candidate family before the run.** Call it $G$. Choose the task, permitted routes, prices and deadlines. Classify arrangements by inspecting their routes independently of how long they last. Include alternatives that use different intermediaries.
2. **Test stability separately.** Install each candidate and its rivals. Repeat the same disturbances at matched resources. Measure both continued service and recovery after the next disturbance. Record external help. A rival that does better defeats the proposed ranking in that setting.
3. **Run forwards from several starting arrangements outside $G$.** Fix the permitted edits, how they are selected and a horizon $T$. Give the process no reward for resembling $G$. Compare with a control that tries the same edits with acceptance independent of performance. Check what happens when only one party needs the other's information.
4. **Keep the original denominator.** Record the fraction of all starts that reach $G$ alive by $T$, the fraction still alive in $G$ at $T$, and the fraction in $G$ among survivors. Track exits, re-entry and failures. If systems reproduce, distinguish independent origins from copies of one successful ancestor.
5. **Test the explanation.** Hold the edit proposals fixed and remove the disturbance that gives the candidate its advantage. If the advantage disappears but the rate of acquisition stays the same, look for an effect on retention. The edit rules themselves may make the arrangement easy to find.

For a concrete first comparison, predict a higher fraction of starts alive in $G$ at the chosen horizon under selection for continued function than in the control, across the starting arrangements named in advance. A high share among survivors alone cannot pass this test. A positive result would still leave open whether the same mechanism travels across domains.

[The existing predictions](../../PREDICTIONS.md) ask what we should find among systems that persist. This conjecture goes one step further. **Can we predict what will emerge by working out what it takes to keep going?**
