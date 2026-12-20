# Improving a network from outside

**Status:** an open research question, 6 December 2026 (D59). Not a result. The general idea is not new (see "What already exists"); what may be open is a sharper version of it. No literature audit has been done (D47).

## The question

The author, in a conversation on 6 December 2026, after a morning on the proof of the Riemann hypothesis announced on 20 November:

> "Mijn idee was dus van buiten. Stel je kan alle weights lezen van een AI model - en je moet de patronen verveteren van buiten af"
>
> ("My idea was from outside. Suppose you can read all the weights of an AI model, and you have to improve the patterns from outside.")

> "Ik weet niet of het voorspelbaar is welke configuratie beter is. Want theoretisch zou dit inderdaar kunnen betekenen dat je achter dingen kunt komen zonder dat ze zijn onderzocht. Als je kunt voorspellen welke configuratie bijvoorbeeld een functie opleverd. Net als we misschien functies van eiwitten kunnen voorspellen."
>
> ("I don't know whether it is predictable which configuration is better. Because in theory this could indeed mean that you can find things out without them having been investigated. If you can predict which configuration yields a function, for example. Just as we can perhaps predict the functions of proteins.")

> "MAar we kunnen nu op twee manieren modellen verberteren: trainen op data en het model iets laten ontdekken. OF twee (ik weet niet of dat al gebeurd) - de weigths veranderen van buitenaf en daarna zien of het model beter functioneerd. - dit laatste is een conceptuele sprong. Een nieuw paradigm"
>
> ("But we can now improve models in two ways: train on data and let the model discover something. Or two (I don't know whether that already happens): change the weights from outside and then see whether the model functions better. This last is a conceptual leap. A new paradigm.")

Earlier in the same conversation he named what he studies: "De snelheid en scope het bereiken van van interne consistentie is het punt van onderzoek" ("The speed and scope of reaching internal consistency is the point of research").

The question, as the assistant sharpened it and the author accepted ("Precies - schrijf maar op"):

> **Can reconfiguration from outside, guided by a theory of configurations, create capabilities that the network was not trained for? And can such improvements accumulate without eroding earlier ones?**

## Two routes to a better network

1. **Train.** Show the network data and let a learning rule change its weights. The change comes from inside the training loop.
2. **Reconfigure from outside.** Read the weights, form a view of what the patterns do, change them, and test whether the network now works better. The change comes from an editor that is not the network.

Route 2 still needs a test against something outside the network. It moves the intelligence of the change from the gradient to the editor. It does not remove the world.

## Three layers of knowledge in a configuration

A trained network holds knowledge in three layers:

1. **Explicit:** what it already knows and does.
2. **Implicit:** what follows from what it holds, but has not been worked out.
3. **Absent:** what is not in it. No rearrangement can produce this; the information has to come from the world.

Route 2 can at most make layer 2 explicit. That is where "finding things out without investigating them" is possible, and only there. The proof of the Riemann hypothesis is a pure case of layer 2: no experiment was done, and the result was implied by the axioms. Protein structure prediction sits between layers 2 and 3: it generalises patterns from known structures to unknown ones, and works where the unknown resembles the known. Protein design, the inverse direction (from a wanted function to a sequence), narrows the search, but designs still have to be tested in the laboratory.

In the repository's terms, reaching layer 2 faster is the speed of reaching internal consistency.

## What already exists

*Sources below were seen as excerpts returned by a search tool on 6 December 2026, mostly abstracts. None was read in full. Search-engine excerpts are leads, not sources (working agreement 1). Each needs reading before it is cited in any deliverable.*

- **Blind change from outside.** Perturbing weights, testing, and keeping what works is old: neuro-evolution and evolution strategies. It is a form of training without gradients. *Not checked here.*
- **Informed change from outside** is an active field in 2026.
  - A survey at ACL 2026 (Findings), "Locate, Steer, and Improve: A Practical Survey of Actionable Mechanistic Interpretability", organises methods into locating, steering and improving, with weight editing among the ways to improve a model. *Excerpt of the first pages.*
  - Steer2Edit (arXiv:2602.09870, February 2026) turns steering vectors into rank-1 weight edits of single components, without training. Its abstract reports gains in safety (up to 17.2%) and truthfulness (9.8%) and 12.2% shorter reasoning on average. *Abstract excerpt.*
  - Lei and Ciobanu (arXiv:2605.28649, May 2026) used sparse-autoencoder scores to choose the layers into which a task vector is added, and report number-theory accuracy rising from 29.6% to 39.4% on one benchmark for a 4-billion-parameter open model. They also report that the intuitive approach, filtering the edit through autoencoder features, fails: interpretability worked for diagnosis, not for the intervention itself. Their task vector comes from fine-tuning on data. *Abstract excerpt.*
  - SCAN (arXiv:2603.15226, March 2026) addresses sequential editing, where accumulated edits erode earlier edited knowledge and can lead to forgetting and model collapse. *Abstract excerpt.*
  - SALVE (arXiv:2512.15938) presents a "discover, validate, and control" framework from unsupervised feature discovery to weight-space editing. *Abstract excerpt.*
  - Older work on locating and editing facts (ROME, MEMIT) and on task arithmetic. *Not checked here.*

## What may be open

In the work seen so far, edits from outside move, amplify, repair or remove capabilities that are already there or that came from training. The assistant did not find, in one search, an editor that creates a capability by rearrangement alone, predicted by a theory of configurations. One search finding nothing does not show that nothing exists. A literature audit is the next check (D47).

## What the repository's own models add

These are readings of small, conditional Lean models, not results about real networks. Each says only what its model says.

1. **The editor needs a different view.** In `LearningRatchet.lean`, a link to a learner with the same view adds nothing (`same_view_is_solo`). When blind errors cost more than the uptake, and the truth has not been lost and the starting reserve is enough, the learner fails alone and with a same-view link, but stays viable with a link to a different view (`link_decides`). Read for route 2: a copy of the model reading its own weights shares its blind spots. The editor should differ in training, in architecture, or in its means of checking (for example a formal check).
2. **Validation stays a separate step.** `RatchetVelocityLedger.lean` writes the speed of a ratchet as a product of opportunity, generation, resource feasibility, validation, retention and gain. Read for route 2: a theory of configurations can raise the quality of what is generated. It does not remove the validation factor.
3. **Retention can go wrong.** In `LearningRatchet.lean`, a retained false record lowers slack (`false_turn_lowers_slack`), and revision restores learning (`revision_restores_learning`). The erosion reported for sequential editing (SCAN, above) is an empirical counterpart, if the abstract holds.
4. **Widening is second order.** In `LearningRatchet.lean`, acquiring an operation from a source with a different view removes no error in that turn but changes which errors the learner can find alone (`acquire_widens`); `DynamicVortex.lean` defines the general `SecondOrderClick`. Read for route 2: an edit that makes the model better at finding things by itself is a second-order change, not a first-order fix.

## The parts of an outside meta-model

An editor that improves a network from outside needs at least:

1. **A reading map** from weights to behaviour. Many configurations compute the same function (neurons can be permuted, for example), so a pattern lives in a class of configurations, not in one.
2. **A measure of better** that comes from outside the network: the world, data, or a formal test.
3. **An edit rule** that proposes a change of weights.
4. **A check** that the edit helped without harm elsewhere. This is the weak point of current editing methods.
5. **Recursion:** the improved network may become the next editor, as long as it keeps a view different from what it edits.

## Hypotheses that could fail

Each would need its setting, budget and criteria fixed before any run. None is run. Running them would cost compute: ask the author first (working agreement 2).

- **H1. Theory beats blind search.** In small networks, an editor that reads the weights reaches a target capability with fewer evaluations than blind perturbation and selection given the same evaluation budget. *Counts against:* no advantage at matched budget. Then the theory adds nothing over search.
- **H2. Layer 2 without training.** Train a small network on two tasks f and g separately. An editor with access to the weights but no examples of the composed task f∘g edits the network so that it computes f∘g on held-out inputs. *Counts against:* the edit succeeds no more often than blind search at the same budget, or only when examples of f∘g are given.
- **H3. A different view finds more.** An editor of a different kind (different training or architecture) finds and fixes more planted errors than an editor that is a copy of the model. *Counts against:* the copy does as well.
- **H4. Improvements accumulate.** A sequence of edits, each validated against all earlier capabilities before it is kept, shows no erosion of earlier edits. *Counts against:* erosion even with full validation of earlier capabilities at each step.

## Where this is unsure

- **The general idea is not new.** Editing weights from outside and testing is an active field. What is claimed open is narrower: creating untrained capabilities by theory-guided rearrangement, and accumulating them. Even that may exist; no audit has been done.
- **Sources are thin.** Every source above was seen as an excerpt.
- **The links to the Lean models are readings.** The models are about finite sets of possible worlds and a ledger of slack, not about weights.
- **H2 may be too easy or too hard.** Composition in a small network may be reachable by trivial wiring, or impossible without data. The setting needs care before it can count for or against anything.
- **Written with an assistant.** The author's words are quoted; the sharpening of the question and the hypotheses are the assistant's.
