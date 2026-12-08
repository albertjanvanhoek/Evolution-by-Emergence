# Informing and learning: where the two meet

**A concept note, 8 December 2026** (D63 in [DIALOGUE.md](../../DIALOGUE.md)). **Not a result.** It compares a recent essay on how to pass information on well with what this repository says about learning. Then it asks what lies where the two meet. Merging is the author's call.

**Status of the source.** The essay is Ben Pace, "The Seven Virtues of Informing", LessWrong, dated 5 December 2026: <https://www.lesswrong.com/posts/HdDzazyjGtw9u6nrt/the-seven-virtues-of-informing>. The assistant read it only through a web tool that returns a summary of the page, not the page itself. So, under working agreement 1, **everything said here about the essay is unverified.** That covers the names of the seven, their meanings, the examples and what was said in the comments. Nothing in this note quotes the essay. Before anyone leans on the comparison, the author or another reader should check section 2 against the page.

## 1. Why this note

The author, after reading the comparison in conversation:

> "Yes please add the above to the repo. As they are indeed related but don't do exactly the same. Information and learning are related fields and both are important. So the intersection between the two is also worth exploring."

So this note does two things. It records the comparison (sections 2 to 4). And it starts on the intersection (sections 5 to 7).

## 2. The essay, as summarised (unverified)

In the summary the assistant saw, Pace pictures a good reasoner as a node in a network of communication. A good node passes information on more accurate than it arrived, and sends it to the people who need it. He names seven practices:

1. **Explaining.** Making information that many people care about easy to understand.
2. **Hygiene.** Checking before passing something on, and saying exactly where it came from ("someone told me" rather than "it is so").
3. **Investigating.** Checking whether important claims hold, also claims about friends and allies.
4. **Targeting.** Noticing who would gain from something you know, and getting it to them.
5. **Integrity.** Refusing to be used to pass on falsehoods or misleading framings. This includes knowing others' incentives and your own weak spots for belief.
6. **Amplifying.** Spreading important, true information widely.
7. **Redundancy.** Repeating something the listener probably knows, when it matters a lot that they know it.

Two points from the comments, also as summarised: a reader compared the list with Grice's maxims of conversation, and said that redundancy clashes with the maxim of quantity, and that integrity assumes an adversary while Grice assumes a cooperative listener.

## 3. How the seven map onto this repository

The mapping is the assistant's reading. Another reader could map it differently.

| Pace (unverified) | Closest place here | How close |
|---|---|---|
| **Hygiene** | Creed line 9, "Ask where it was learned", and [WHERE_DID_YOU_LEARN_THAT.md](../identity/WHERE_DID_YOU_LEARN_THAT.md): where, when, why and from whom (`every_lesson_has_provenance`, in the model only). "Record honestly" and "Pass on honestly" in the [creed](../discovarianism/CREED.md). The duty to mark an uncertain claim as uncertain in [world-model-integrity](../world-model-integrity/README.md). | Very close. The four-part question is a fuller form of "say where it came from". |
| **Investigating** | "Try" and "Look". Creed line 7: keep open the routes that can show me wrong. "Weigh and accept a correction": do not set a signal aside because of who sent it. | Close. Checking claims about allies is the "who sent it" clause seen from the other side. |
| **Integrity** | [world-model-integrity](../world-model-integrity/README.md): a model can be damaged at its input, its update or its correction routes. `accepting_false_signal_loses_truth` and `own_evidence_cannot_evaluate_blind_correction` (LearningVerbs.lean). Section 7 of [Ten Verbs v0.5](../ten-verbs-hypothesis/sources/HYPOTHESIS_V0_5.md): provenance and independent checks against deceptive sources. | Close. The repository adds a reason, in a simple model: for an error you cannot find yourself, your own evidence cannot tell a true correction from a false one. What can is how reliable and how independent the source is. |
| **Targeting** | "What I do, with others": someone else has to look for me. Ten Verbs "Share", defined by private information the other lacks. | Partial. Here it is mostly a condition for being corrected. Pace makes it something a node does on purpose. |
| **Explaining** | D44, being told versus being taught. Creed line 6: make my reasoning visible. | Partial. |
| **Amplifying** | Mostly the other way round. Ten Verbs v0.5 section 6: a wider commons can reproduce and amplify errors. A shared layer passes on its blind spots (`hub_determined_network_inherits_blind_spot`). | In tension. See section 6. |
| **Redundancy** | [HEALTH_OF_THE_COMMONS.md](../health-of-intelligence/HEALTH_OF_THE_COMMONS.md): duplicated checks and diverse routes are worth having because they are inefficient. | Same word, different idea. Pace means repeating a message. The repository means having several independent routes. |

## 4. What each side has that the other lacks

**Here, not in the essay (as summarised):**
- **Repair.** Links break. Without repair a split is permanent (creed 3). The essay is about what flows along the links, not about keeping them.
- **Letting go.** A record can go stale when the world moves (`retained_record_goes_stale`).
- **Keeping up the means.** Learning and checking cost something, and someone has to pay (creed 8).
- **A scale of wrongs.** World-model-integrity separates honest error, uncertain claims, known falsehoods and deliberate manipulation.
- **Where the conduct comes from.** The essay offers its seven as virtues. This repository derives its conduct from what a learning process is (D55). Ten Verbs v0.5 ends by saying it is not testing whether ten virtues are desirable. Pace's essay is close to the "virtues" version that sentence sets aside.

**In the essay, thin here:**
- **The outward side.** Targeting, amplifying, redundancy and explaining are all things a node does to send information on. The creed's verbs are mostly about how a learner gets corrected and keeps its links. "Pass on honestly" says how to send, not whom to send to, how widely, or how often.
- **Everyday scale.** The essay's examples are small and daily. The repository's examples are mostly models.

## 5. The intersection: two sides of one edge

A first way to put it, offered for the author to correct:

- **Learning** is about the nodes. A model changes because of what reaches it.
- **Informing** is about the edges. A signal moves from one model to another, and can get better or worse on the way.

Each needs the other. A learner that gets no information has nothing to learn from (creed 2: correction has to come from outside). And a node can only pass something on better than it came in if it learns something on the way.

That last point can be made precise with a standard result of information theory, the data processing inequality. The assistant gives it from its own knowledge, without checking a source (working agreement 1). If a node only relays a message, without adding any evidence of its own, the relayed message cannot carry more information about the original event than the message it received. Relaying can keep information or lose it. It cannot add any.

So Pace's picture of a node that improves what passes through it has a condition. **The node has to learn.** It must bring evidence the message did not carry: check it against the world (Try, Look), against other sources (Investigating), or against where it came from (Hygiene, creed 9). An improving node is a learning node. A node that does not learn can at best pass things on without loss. This links the two fields: informing well is learning applied to what one passes on.

It also suggests a way to read the verbs. Several have an inward side (learning) and an outward side (informing):

| Verb | Inward: learning | Outward: informing |
|---|---|---|
| Honesty | Record honestly | Pass on honestly |
| Provenance | Ask where I learned it (creed 9) | Say where it came from (Hygiene) |
| Openness | Weigh a correction | Make my reasoning visible (creed 6), Explaining |
| Links | Keep and repair the link | Targeting: open a link to whoever needs it |
| Memory | Retain, and let go | Redundancy: help others retain |

Seen this way, the essay fills the outward column, and the creed is strongest in the inward one. Whether the outward side is a separate function, or only the inward verbs seen from the sender's end, is open. Section 7 suggests how to test it.

## 6. Tensions

**Amplifying.** Spreading a true and important message widely helps. But wide spread also makes many learners depend on one source, and then they share its blind spots. The repository's own section 7 of Ten Verbs v0.5 suggests a way to combine the two: whether amplifying helps depends on how reliable the source is and how independent the routes are. A possible rule, proposed and not derived: amplify what has been checked by independent routes, and say how it was checked, so that wide spread does not replace independent checking.

**Redundancy, two senses.**
- *Repeating a message* protects against loss: noise on the channel, or the receiver forgetting.
- *Independent routes* protect against shared error: one source being wrong for everyone.

Repetition does nothing against the second. Repeating a false message makes it more firmly held. So redundancy of the first kind is worth most after the message has been checked by redundancy of the second kind.

**Adversary or cooperative listener.** The comment about Grice (unverified) says integrity assumes an adversary and Grice assumes cooperation. Section 7 of Ten Verbs v0.5 already predicts both sides. Provenance checks and limits on access help where some sources deceive. The same limits delay useful correction where every source is accurate. So the tension is not something to settle once. It is a prediction that depends on conditions, and it can be tested.

## 7. What could be explored next

All proposals. None started.

1. **A competing coding scheme for the incompatible-accounts experiment.** The analysis plan ([../ten-verbs-hypothesis/briefs/ANALYSIS_PLAN_NEXT_EXPERIMENT.md](../ten-verbs-hypothesis/briefs/ANALYSIS_PLAN_NEXT_EXPERIMENT.md), rule 3) already compares the ten verbs with simpler explanations. Pace's seven come from another tradition and were written without this theory. They could be added as explanation (e). Then the analysis can ask which taxonomy better explains what the agents do, and whether targeting or amplifying explains anything beyond Share. **This must not reach the modeller.** The phenomenon brief stays free of any taxonomy. Changing the plan is the author's call; this note does not change it.
2. **Does targeting matter beyond sharing?** In a network with private information, compare agents that choose *whether* to pass something on with agents that also choose *to whom*. If whom-to-tell explains correction beyond whether-to-tell, targeting is its own function.
3. **When does amplifying help?** A small model: one source, many learners, routes that are more or less independent, and a source that is sometimes wrong. Find where wider spread stops helping and starts sealing an error. The repository's `hub_determined_network_inherits_blind_spot` is one end of this. Before building, search the existing modules for the same result (working agreement 7, D42).
4. **A literature audit before calling anything new (D47).** Fields to check, named from the assistant's own knowledge and not checked: Grice on conversation; information cascades in economics; the data processing inequality and relay channels in information theory; the epistemology of testimony; studies of how rumours change as they pass on. The point in section 5, that a node can only improve a message by adding evidence, is almost certainly known in some form.

## 8. Limits

- **The essay was read through a summary.** Section 2 may be wrong in its details. Check it against the page.
- **The mapping and section 5 are one assistant's reading.** Working agreement 7: models of the same family tend to share conclusions. A reader from outside should look.
- **No new formal result.** The theorems cited are existing ones, and each holds in its own simple model. The data processing point is cited from memory.
- **No literature audit yet.**

## 9. Where this meets the tensor-prices work (PR #167)

The author: "Yes - the two have to come together somewhere. So please assure it does." The work in [PR #167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167) (`research/tensor-prices-vortex/`) models edges directly: shared labels carried by wires that cost their length. Three links, each scoped to its own model:

1. **Section 5's point has a checked counterpart there.** NOTE.md in #167 proves that local operations at the sites cannot raise a flattening rank, so a new copy of a shared label needs a new wire: a new resource from outside. That is the tensor form of "a node that only relays cannot add information; to improve what passes through it, it has to bring something new". It is a proof in that model, not a check of the data processing inequality itself, which still needs its source.
2. **The outward virtues get a price.** In #167's wire model, targeting (opening a link to someone who needs it) costs the distance to them (BRIDGE.md, lemma). Targeting across fields is a bridge: the first combination of two fields costs at least the distance between them by any route. Amplifying is spreading one shared label to many sites, which is also why they share its errors (section 6 here). The proof in BRIDGE.md needs two routes that share no wire: redundancy in this note's second sense, independent routes.
3. **Informing has a limit.** CROSSING.md in #167 finds, in a declared accounting model, that when the ties a person would lose by accepting a fact outweigh the part of being wrong they carry, stronger evidence does not change their choice. Past that point, informing better (explaining, amplifying, repeating) does not help. What helps is a shared way of checking claims, so ties survive the change. That is close to Hygiene and creed line 9. And section 6's remark that repeating a false message makes it more firmly held matches the hysteresis result there (P4).

These are links in words between two models. Neither PR tests them together. Once both are merged, the link above can become a relative one.

