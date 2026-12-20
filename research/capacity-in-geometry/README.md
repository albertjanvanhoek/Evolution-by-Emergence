# Capacity in geometry: learning to learn as shorter paths (D108)

*20 December 2026 · concept note · no simulation, no Lean, no change to the core · literature partly checked (see [References](#references)) · not yet reviewed*

## Where this comes from

The note began with a podcast conversation between Donald Hoffman and Michael Levin. Both argue that space and time are not the basement of reality. Hoffman builds space and time from Markov chains over conscious experiences ([Hoffman et al. 2024](https://doi.org/10.20944/preprints202410.1305.v1), a preprint, not read in full). Levin shows cells, tissues and gene networks solving problems in spaces we cannot see, such as gene-expression space and the space of body shapes.

The author's response:

> I am totally there with Levin, really not sure about Hoffman. What my guess would be is that it moves through (network) geometry - see my EbE work. Space and time are indeed derivatives and both are a function of something else - I mean what is time if there is not change - time is only relevant as a measure if there is change/movement - and this is relative to each other - same for space. But what is not relevant for time and space is the geometry of the units of the network - and what the geometry allows. (geometry is perhaps not the best word - but is the best I can find).

He then chose not to simulate emergent space, and set the focus:

> I want to concentrate on the learning - and the learning of learning. This second order evolution. As second order evolution can speed up the process of going through accessibility space - this is independent of space and time - and yet speeds up everything. Hence this is where I would focus. An for me this is the capacity - to understand emergence - so the prediction of the appearance of function/capacity from individual components. It is demistifying emergence. But emergence remains emergence. But if the predictability increases it reveals something about emergence. And this is in the geometry - there is capacity in geometry.

This note writes out the line that connects these points, in seven steps. Each step says what it rests on and how far it goes.

## The line in seven steps

### 1. Time is counted change

A clock is a regular change that we compare other changes with. Without change there is nothing to count. In this note, one step is one change of the network. "Faster" then means fewer steps to reach something, not fewer seconds.

*Rests on:* a choice of description, which matches the relational view of time. It is not a result.

### 2. Accessibility space has a shape

Take every configuration a network can be in. From each one, the network can afford some changes: its **move set** `M`, paid from slack. Link two configurations when one move turns the first into the second. Then define:

> `d_M(x, y)` = the fewest affordable moves that take configuration `x` to configuration `y`, using moves from `M`.

That distance is the "geometry" the author means. Strictly, it comes before geometry. It needs no positions, angles or coordinates, only what can reach what, and in how many steps. Physicists call this layer *pregeometry*.

*Rests on:* a definition. Note that the distance depends on the move set. Change what the network can do, and the shape of the space changes with it.

### 3. Functions sit somewhere in that space

A function (a capacity, a behaviour, a solution) is a region of configurations that achieve it. How functions are arranged in the space can be measured, and two lines of work have measured it.

- **How rare a function is.** Functional information is `I = −log2 F`, where `F` is the fraction of all configurations that reach at least a given degree of function. In digital organisms (Avida), the plots of `I` against degree of function show steps, which the authors trace to separate "islands" of solutions. A statistically random control shows no steps ([Hazen et al. 2007](https://doi.org/10.1073/pnas.0701744104)).
- **How close new functions are.** In RNA molecules of length 30, sequences that fold into the same structure form large connected networks. The more robust a structure (the larger its network), the more *different* structures lie one mutation away from that network (Spearman 0.55). Robust structures make more novelty reachable, not less ([Wagner 2008](https://doi.org/10.1098/rspb.2007.1137)).

So "there is capacity in geometry" has a precise and tested form: **how functions are laid out in accessibility space sets how much is within reach.** This is the **capacity of the space**.

### 4. First-order learning moves. Second-order learning changes the moves.

First-order learning takes steps through the space with a fixed move set. Second-order learning changes the move set. It keeps modules, reuses them as parents, recombines earlier solutions and builds new kinds of trial. If kept moves stay available and new ones are added, then:

> `d_{M(t+1)}(x, y) ≤ d_{M(t)}(x, y)` for every `x` and `y`,

and the inequality is strict wherever a new move opens a shorter path. **Second-order learning contracts distances in accessibility space.** This is the precise sense in which it "speeds up everything" without speeding up any clock: the same new function costs fewer steps.

This is a reading of what the repository already has, not a new result. Step 5 of [CORE.md](../../CORE.md) turns a search over `q^k` joint possibilities into `k·q` trials, and calls the widening of what can be tried a *second-order click*, checked in [`ModuleGeneratedEvolvability.lean`](../../formalization/cumulative-accessibility/CumulativeAccessibility/ModuleGeneratedEvolvability.lean) (`new_parent_set_implies_secondOrderClick`). That theorem says the search operator strictly expands. This note adds the view of that expansion as a contraction of distance. The inequality itself is close to trivial: more moves cannot make shortest paths longer. The content lies in which moves arrive, how much shorter they make the paths, and what they cost (step 7).

Three findings from outside the repository fit this reading.

- **Evolvability as fewer steps to novelty.** Kirschner and Gerhart define evolvability as the capacity to produce heritable, selectable variation. One of its two parts is reducing the number of mutations needed for a new trait. They name properties that do this: weak regulatory links, compartments, redundancy, and exploratory processes such as the immune repertoire. They argue that evolvability can itself evolve, while calling that hard to prove ([Kirschner & Gerhart 1998](https://doi.org/10.1073/pnas.95.15.8420)). "Fewer mutations per new trait" is a shorter distance in accessibility space.
- **Changing goals can speed evolution.** Kashtan, Noor and Alon evolved logic circuits, neural networks and RNA structures. In one circuit model, the median time to solve a goal fell about tenfold, from 80,000 to 8,000 generations, when the goal switched every 20 generations between versions that share sub-goals. For the hardest goals the speed-up reached about 100 to 1,000 times, and it grew with how hard the goal was. The speed-up needed hard goals, switches that come neither too fast nor too slow, and successive solutions only a few changes apart. Their proposed mechanism is that switching moves the population to a region where the solutions for both goals lie close together ([Kashtan et al. 2007](https://doi.org/10.1073/pnas.0611630104)). That is a searcher relocating to where the shape of the space favours it.
- **Learning to learn in animals.** Monkeys trained on hundreds of discrimination problems came to solve new ones almost at once ([Harlow 1949](https://doi.org/10.1037/h0062474), not read in full; the original text could not be reached here).

**An analogy from epidemiology.** Measured by air-travel flows rather than kilometres, two cities can be "close" despite being far apart. Epidemic arrival times follow that effective distance, not the map ([Brockmann & Helbing 2013](https://doi.org/10.1126/science.1245200), not read in full). A kept module acts like a new flight route in accessibility space, and the author's "bridge between two fields" (D62) is the extreme case. One costly link makes a whole region cheap to reach.

### 5. Predicting function is learning the shape

A searcher that can tell, before building a configuration, whether it will do something useful does not need to try everything. Let `Q_t` predict the function of configurations the searcher has not yet built. Its accuracy on such configurations is the **predictability** at time `t`.

The claim of this note:

> **Rising predictability and shrinking effective distance are two views of one learned structure: the searcher's model of where functions lie.**

A better map lets the searcher pick moves that head toward functions, so fewer steps are wasted. The author's earlier question of whether one can predict which configuration of a network yields a function, without testing it (D59b, [outside reconfiguration](../outside-reconfiguration/README.md)), is the same idea seen from outside. Levin's lab works on it in biology: automated exploration tools map which goal states gene regulatory networks can reach ([Etcheverry et al. 2025](https://doi.org/10.7554/eLife.92683), not read in full).

### 6. Emergence stays emergence, and prediction is a shortcut

The author's view (D108):

> For me emergence is something like - the verb hoovering emerged with putting together the hoover - but the function of the hoover - by combinding its parts can be predicted. Say now with alphafold and other AI models learning more about nature - is in a way understanding emergence - they make predictions of a fold that will emerge - and perhaps can also make inferences about functions of unseen molecules - I am not sure what he means with "no shortcut" but I think AI brings important short-cuts - but it remains a prediction.

Two meanings of "emergence" need to be kept apart.

- **The author's meaning.** A function that no part has appears when the parts are combined. "Hoovering" appears when the hoover is put together. Predicting it does not take the emergence away: the function still lives in the combination, even when it can be foreseen. On this meaning, "emergence remains emergence" and "emergence can be predicted" are both true. This is the meaning the note uses.
- **A narrower technical meaning.** Bedau calls a state *weakly emergent* when it can be derived from the parts and their rules, but only by running the system step by step. He treats this as a fact about the system, not about who is looking. He also says that a state with a shortcut is not weakly emergent in this sense ([Bedau 1997](https://doi.org/10.1111/0029-4624.31.s11.17); paraphrased from an automatic account of a full-text copy).

The author's example shows why the two meanings matter. Protein folding was long treated as something to simulate step by step. A learned model now predicts many structures from sequence without running the folding ([Jumper et al. 2021](https://doi.org/10.1038/s41586-021-03819-2), not read in full). The prediction is learned from data rather than derived, and it stays a prediction that has to be tested. So in Bedau's terms, much of folding turned out to have shortcuts. In the author's terms, the fold is still emergent, and now it can also be foreseen.

This is also step 4 seen at the scale of science. A good predictor is a kept move that shortens paths: in protein design, fewer molecules have to be made and tested to find one that works. Tools for learning and inference are learning to learn.

A rising predictability curve therefore **maps where shortcuts exist in accessibility space.** It can show:

- exact or near-exact prediction where the space has regularities, modules or symmetries;
- prediction in a statistical sense, where a learner knows which regions are rich in function without deriving any single case.

**Is there a floor?** The two views are recorded in D108.

- **The assistant:** for computer programs in general there is one. No general method can predict the long-run behaviour of every program without running it (the halting problem). So within any one fixed system, some questions have no shortcut.
- **The author:** "I think there is no floor - as the learning changes the environment and new things emerge - that is the power of emergence - and geometry."

The two can both hold. The floor result is about a fixed system. The author's point is that a learning network never stays fixed: what it learns changes its environment and its own moves, and so changes the space itself. Then there is no fixed floor, but a **moving frontier**. Each shortcut found makes new combinations reachable, and some of those are new things no one can yet predict. This has a consequence: if prediction ever caught up completely, nothing new would be emerging. "No floor" and "never fully predictable" would then be two sides of the same open-ended process.

### 7. It costs

Kept modules, extra moves and a predictor all need upkeep, paid from slack. A contraction of distance counts only if the steps it saves are worth more than its upkeep. The repository already has three mixed results on this:

- in [learning capacity](../learning-capacity/README.md) (D76), a learned test helps learn the next one in 175 of 274,560 starts at one price schedule, and the advantage fades as a deprived machine catches up (at most 0.321 extra methods);
- in the [predictive vortex](../predictive-vortex/README.md) pilot, kept source rules pay under a tight budget, but rules learned later did not build on each other;
- in [cumulative compression](../cumulative-compression/README.md), cumulative expansion through newly kept compressions was not demonstrated.

So the repository has not yet shown that second-order learning pays its way over many rounds. This note does not change that.

## Two kinds of capacity

| | Capacity of the space | Capacity of the searcher |
|---|---|---|
| What it is | How functions are laid out: how rare they are, and how close to each other | How quickly a searcher reaches them: its move set and its predictor |
| Changed by | The rules of the substrate (chemistry, physics, the network's update rule) | First-order learning (where it stands) and second-order learning (what it can do) |
| Measured by | Functional information; number of distinct functions within `k` moves | Steps to the next new function; predictability on configurations not yet built |
| Examples | RNA neutral networks; islands of solutions in Avida | Kept modules; learning sets; changing goals; an AI that learns which stimuli make which xenobots |

Observed speed depends on both. Second-order learning raises the searcher's capacity directly. By adding shortcuts it also changes how near functions are *from where the searcher stands*. The space itself does not change. What changes is the searcher's distance to what was always there. Levin's "pre-established harmony", where gene networks have competencies nothing selected for, is capacity of the space waiting for a searcher.

## Hypotheses that could fail

No run is proposed here (the author chose not to simulate at this point). These are the forms a test would take.

- **H1. Steps shrink.** With second-order learning, the number of steps to each new function falls across successive functions, more than for the same learner with its move set frozen.
- **H2. Steps and predictability move together.** The fall in H1 comes with a rise in predictability on configurations not yet built. If steps fall while predictability stays flat, or the reverse, step 5's claim fails.
- **H3. No shape, no gain.** Shuffle which configuration has which function, keeping how often each function occurs, so the layout carries no structure. Second-order learning should then give no speed-up, and predictability should stay at chance. If the speed-up survives the shuffle, it does not come from capacity in geometry.
- **H4. Net of costs.** Steps saved must exceed the upkeep of what is kept. If not, there is no click (consistent with D76).

- **H5. Scramble the learner, keep the space (the author's bet).** The author's version, for a trained network that translates English into French: "scramble the capacity - if the network still remains better at learning - I am happy to take the bet it will recover this capacity quicker - as it will be more efficient in doing so." Prediction: the scrambled network relearns the task in fewer steps than the same network started fresh. The speed-up should grow with how much structure the scramble leaves. A network carries capacity at two levels: its wiring (which units can affect which) and its weights (how strongly). Scrambling weights keeps the wiring, so even a fully scrambled network keeps that part.

**What "learning to learn" means in H5.** The author: "And we have to define what learning to learn means. As in this example we should more or less assume that the network still has access to the same training data or so - so that it can in theory rerun what it did before. But with or without the gained capacity to learn."

So the comparison holds everything fixed except the learner's history:

- **Fixed:** the wiring, the learning rule (how weights are changed, and how fast), the training data, and the budget of steps.
- **Varied:** whether the network has been through earlier learning.
- **Measured:** the **cost of learning**, meaning the steps (or examples) needed to reach a set level of performance.

*Learning to learn* is then: after earlier learning, the cost of learning goes down compared with a learner that has the same wiring, rule and data but no history.

Relearning the *same* task cannot separate two causes. A scrambled translator that relearns French fast may just keep leftovers of French (first-order memory), or it may have kept a better ability to learn (second-order). A *new* task separates them. Five arms:

| Arm | Start | Learns | What it shows |
|---|---|---|---|
| A | fresh weights | French | baseline for French |
| B | trained on French, then scrambled | French | relearning (leftovers plus ability) |
| C | fresh weights | a new task (e.g. German) | baseline for the new task |
| D | trained on French, then scrambled | the new task | ability to learn that survived the scramble |
| E | trained on French, not scrambled | the new task | ordinary transfer (upper bound) |

- B faster than A, but D no faster than C: the scramble left leftovers of French, not a better learner.
- D faster than C: learning to learn survived the scramble. This is the author's bet in its strict form.
- In each arm, check first that the scramble brought French down to chance, and measure how far the weights moved.

One point follows from the definition. In an ordinary network the learning rule is fixed by its builders, so the network cannot improve its own moves. Its only way to learn to learn is to move its weights to a **better starting point**: a place in accessibility space from which many tasks are near. That is capacity in geometry in its plainest form. It also explains the assistant's doubt about a full scramble: a full scramble moves the network away from that place. A learner whose rule can itself change (a network that learns how to learn) would keep part of its second-order capacity in the rule, where a weight scramble does not reach.

H3 and H5 together make a two-by-two design: scramble the space or keep it, scramble the learner or keep it. Capacity in geometry predicts that only "space kept, learner kept" is fast; that scrambling the learner costs less than scrambling the space; and that scrambling both is slowest.

Possible test beds, if wanted later: the repository's own small machines ([learning capacity](../learning-capacity/README.md), [cumulative compression](../cumulative-compression/README.md)), circuit evolution under changing goals as in Kashtan et al., or a lab robot that learns which stimuli produce which xenobots, scored by hit rate over rounds.

## An open thought: two clocks on Earth

The author: "I am wondering - because in a way or time on earth is starting to tick faster - as new capacities arrive faster", and later: "the clock doesn't have a constant speed - but fastens and slowers - just like in recorded fossil records - with blooms and slower periods".

Step 1 makes this precise. If time is counted change, the choice of what to count is the choice of clock. Earth has at least two:

- **The sun clock.** One orbit is one year. It runs at a steady rate.
- **The capacity clock.** One tick is one new capacity. Its rate against the sun clock is what second-order learning changes.

Physical time does not speed up. What changes is how many ticks of the capacity clock fit into one tick of the sun clock. The author's point is that this ratio does not only rise. It speeds up in blooms and slows in quiet periods.

The note's steps give a reading of both:

- **Blooms** come after a shortcut that opens a whole region of accessibility space at once: a new module, body plan or tool, the "bridge between two fields" of D62. Many functions become near together.
- **Slow periods** come when no such shortcut has been found, or when the network loses what it maintained (links, slack, shared knowledge), so that paths lengthen again.

This is a reading, not a result. Two cautions apply to any test. Recent changes are better recorded than old ones, so a naive count always seems to speed up toward the present. A fair test needs one measure of "new capacity" used the same way for every period, such as functional information. Diversification rates in the fossil record would be one data source. Nothing here has been checked against them.

## Where I'm unsure or disagree

- **"Independent of space and time."** The speed-up does not depend on space and time *as a description*. It still runs on a substrate and has to be paid for, and counting steps is itself a clock. I would say "measured in steps, not seconds" rather than "independent".
- **The core inequality is nearly trivial.** Adding moves cannot lengthen shortest paths. The substance is in which moves arrive and what they cost. I present step 4 as a reading of the existing second-order click, not as a new result.
- **The meaning of emergence.** My first draft of step 6 put Bedau's limit first. The author disagreed (D108), and step 6 now uses his meaning. We agree that prediction does not remove emergence, and that learned models bring real shortcuts. On the floor, the author holds there is none, because learning keeps changing the space. I read that as a moving frontier rather than a floor (step 6), and he agreed with that reading.
- **Is step 5 new?** The links between evolvability, robustness and the shape of genotype space are well studied, and so is meta-learning in machine learning. The new part, if any, is joining predictability and distance contraction into one measurable claim, with the shuffle control of H3. I have not checked that this is new. Working agreement 7 asks for a literature audit before calling it so.
- **Hoffman.** The author rejects Hoffman's view that consciousness is basic. This note keeps the network as basic. It shares Hoffman's mathematics (chains over states, nested communities) but none of his metaphysics.
- **How much of the author's bet (H5) I share.** For a light scramble (added noise, part of the weights shuffled) I expect him to win: a network kept near its trained configuration should relearn quickly. For a full shuffle of every weight within each layer I am not sure. That keeps the wiring and the overall size of the weights, but not which weight sits where, so it may relearn no faster than a fresh start with the same wiring. I have not checked the literature on relearning in neural networks for this note.
- **The word "geometry".** I use it for step counts on a network of allowed changes. No other geometric property is assumed.
- **Reviewed by:** nobody yet. The literature summaries below say how each paper was read.

## References

Read through an automatic account of the full text (methods and results seen; check exact numbers against the paper before reusing them):

- Hazen, R.M., Griffin, P.L., Carothers, J.M. & Szostak, J.W. (2007). Functional information and the emergence of biocomplexity. *PNAS* 104, 8574–8581. [doi:10.1073/pnas.0701744104](https://doi.org/10.1073/pnas.0701744104). Free in [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC1876432/).
- Kashtan, N., Noor, E. & Alon, U. (2007). Varying environments can speed up evolution. *PNAS* 104, 13711–13716. [doi:10.1073/pnas.0611630104](https://doi.org/10.1073/pnas.0611630104). Free in [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC1948871/).
- Kirschner, M. & Gerhart, J. (1998). Evolvability. *PNAS* 95, 8420–8427. [doi:10.1073/pnas.95.15.8420](https://doi.org/10.1073/pnas.95.15.8420). Free in [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC33871/).
- Wagner, A. (2008). Robustness and evolvability: a paradox resolved. *Proc. R. Soc. B* 275, 91–100. [doi:10.1098/rspb.2007.1137](https://doi.org/10.1098/rspb.2007.1137). Free in [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC2562401/).
- Bedau, M.A. (1997). Weak emergence. *Noûs* 31 (Philosophical Perspectives 11), 375–399. [doi:10.1111/0029-4624.31.s11.17](https://doi.org/10.1111/0029-4624.31.s11.17). Paraphrased from an automatic account of a full-text copy.

Not read in full (record and abstract only, or less):

- Jumper, J., Evans, R., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature* 596, 583–589. [doi:10.1038/s41586-021-03819-2](https://doi.org/10.1038/s41586-021-03819-2).
- Brockmann, D. & Helbing, D. (2013). The hidden geometry of complex, network-driven contagion phenomena. *Science* 342, 1337–1342. [doi:10.1126/science.1245200](https://doi.org/10.1126/science.1245200).
- Etcheverry, M., Moulin-Frier, C., Oudeyer, P.-Y. & Levin, M. (2025). AI-driven automated discovery tools reveal diverse behavioral competencies of biological networks. *eLife* 13, RP92683. [doi:10.7554/eLife.92683](https://doi.org/10.7554/eLife.92683).
- Harlow, H.F. (1949). The formation of learning sets. *Psychological Review* 56, 51–65. [doi:10.1037/h0062474](https://doi.org/10.1037/h0062474).
- Hoffman, D.D., Prakash, C. & Chattopadhyay, S. (2024). Traces of consciousness. Preprint, not peer-reviewed. [doi:10.20944/preprints202410.1305.v1](https://doi.org/10.20944/preprints202410.1305.v1).

Every DOI above resolves to the paper named, and Crossref lists no retraction or correction for any of them (checked 20 December 2026).
