# Modelling brief: can a network that must remake itself widen what it can reach?

**For:** a modeller, human or AI, who will check the literature, design and run a small simulation, and report what happened.

**Please read only this file** (and anything you choose from outside this repository) until your design is frozen (section 8). Other folders in this repository hold ideas this experiment will later be used to test. Reading them first would make the test weaker.

## 1. The question

Some systems exist only by remaking themselves. A flame is one: stop the fuel and it is gone. A cell is another. In the theory of autopoiesis (Varela, Maturana and Uribe 1974) such a system produces the parts that keep producing it. Its only constant is that process. It is open to energy but makes itself.

A transport network can be built to behave like this. Its links wear out unless they are rebuilt. The energy to rebuild them comes from what the network earns by delivering a flow. Nobody outside decides what to keep: each link follows a local rule. When the network cannot pay for its own upkeep, links weaken, the flow gets harder to deliver, and it earns less.

**The questions:**
1. **Closure.** With a local rule only, is there a range of conditions in which such a network keeps itself going indefinitely? When it fails, does it fail suddenly or decline slowly?
2. **Reach under one fixed job.** If the network only ever delivers one flow, does keeping itself alive raise, keep or lower its ability to serve flows it never delivered?
3. **Reach under a changing world.** If the flow it must deliver varies or shifts, does the structure it keeps make a new flow cheaper to take on than it would be for a network that never met variation, after paying for the extra upkeep?
4. **Feedback.** Does extra reach pay for itself? That is: does serving a new flow with retained structure raise what the network earns enough to keep that structure, or does upkeep eat the gain?

## 2. Check the literature first

Before building anything:
- **Adaptive transport networks**, in which a link's strength responds to the flow it carries:
  - Tero, Kobayashi and Nakagaki (2007), *A mathematical model for adaptive transport network in path finding by true slime mold*, Journal of Theoretical Biology 244, 553–564, doi:10.1016/j.jtbi.2006.07.015;
  - Hu and Cai (2013), *Adaptation and optimization of biological transport networks*, Physical Review Letters 111, 138701;
  - Ronellenfitsch and Katifori (2016), *Global optimization, local adaptation, and the role of growth in distribution networks*, Physical Review Letters 117, 138301.
- **Why networks keep loops**:
  - Katifori, Szöllősi and Magnasco (2010), *Damage and fluctuations induce loops in optimal transport networks*, Physical Review Letters 104, 048704;
  - Corson (2010), *Fluctuations and redundancy in optimal transport networks*, arXiv:0905.4947.
- **Autopoiesis and its computer models**:
  - Varela, Maturana and Uribe (1974), *Autopoiesis: the organization of living systems, its characterization and a model*, BioSystems 5, 187–196, doi:10.1016/0303-2647(74)90031-8;
  - McMullin (2004), *Thirty years of computational autopoiesis: a review*, Artificial Life 10, 277–295, doi:10.1162/1064546041255548.

Find out, with exact passages:
- whether a network that pays its own upkeep from the flow it delivers has already been modelled, and what was found;
- what is known about how much reach such networks keep for flows they were not shaped by;
- whether any of questions 1 to 4 is already answered. If one is, say so plainly. Reproduce the known result as a check, and narrow the experiment to what is open.

Take the equations from the papers, not from this brief.

## 3. What the model must have

The choice of mechanism is yours. Please include each of these properties, and say how your model meets it:
- **Wear.** Every link loses strength over time unless something rebuilds it.
- **Upkeep paid from inside.** Rebuilding is paid only from what the network earns by delivering its flow. Energy comes in from outside; structure does not. State how earnings and upkeep are measured, in one currency.
- **A local rule.** Each link responds only to what it can measure where it is: its own flow or pressure drop, and at most one shared signal such as the network's current balance. No global optimisation and no knowledge of the future.
- **Failure that is physical.** A shortfall must weaken links, not only make an account negative.
- **No forbidden shortcuts.** Any link, including those that carry the paid flow directly, may grow. Do not rule out the most direct way to serve the job.
- **Sizes.** A small network first (5 to 10 nodes), small enough to find every steady state. Then one larger network, for example a grid of about 100 nodes.

## 4. Arms

Run the same demands and the same energy supply in each:
1. **Self-maintaining:** the model of section 3.
2. **Free structure:** the same rule, but links never wear and upkeep costs nothing.
3. **Outside planner:** a global optimiser that knows the demands in advance and has the same energy budget.
4. **Fixed material:** the standard optimal-network problem with a fixed total amount of conductance, as in the papers of section 2.

Arms 2 to 4 tell apart what comes from having to remake oneself, from the local rule, and from a limit on material.

## 5. What to measure

- **Closure:** the region of parameters (energy supply, wear rate, upkeep cost) in which the network keeps going. At its edge: does it fail at once or decline slowly, and how long does a decline take?
- **Structure:** total conductance; number of independent loops (edges minus nodes plus components), counting only links above a threshold you state in advance.
- **Reach:** for a set of source–sink pairs that are never used for service (held out, chosen in advance), the cost of serving a unit flow: effective resistance, or energy per unit delivered.
- **Reach beyond material.** Any link added anywhere lowers the resistance between every pair of nodes. More material therefore always looks like more reach. So also compare each network with two networks made of the **same total conductance**:
  - (a) spread evenly over the same links;
  - (b) arranged as the best network for the trained flow alone.

  Report the reach that the amount of material does not explain.
- **Payoff of retained structure:** after a change of demand to a new pair, the time and energy needed to serve the new pair viably, starting from the retained network and from a fresh network with the same energy budget. Include upkeep.
- **Feedback:** whether serving the new pair from retained structure leads to keeping more structure afterwards, or less.
- **Spread:** several seeds, demand patterns and graphs. Report the spread, not only the mean.

## 6. What would count against

Write these down before running, and report against them:
- **No closure:** no parameter region in which the self-maintaining arm survives with a local rule. The model then cannot host questions 2 to 4. Say so and stop.
- **Reach is only material:** reach on held-out pairs is fully explained by total conductance (no gain over controls a and b).
- **Retained structure never pays:** after a change of demand, the retained network is never cheaper to adapt than a fresh one once upkeep is counted.
- **Only the smallest network:** the effects vanish in the larger network.
- **No loss of reach under one fixed job:** if a network serving one flow keeps or gains reach beyond material, report it. It would be unexpected given section 2, and so needs extra checks.

## 7. Out of scope

- No claims about organisms, organisations or people. This is a test in a physical model only.
- No formal proofs yet. A formal statement can follow if the results warrant it.

## 8. Freeze, then run

Before running, write down and commit:
- the model and its equations, with page references;
- how earnings, upkeep and wear are measured;
- the parameter ranges;
- the held-out pairs and the demand changes;
- the thresholds and settling criteria;
- the failure criteria of section 6.

Then run.

## 9. Report

Put in this folder:
- `LITERATURE.md`: what section 2 found, with passages;
- the code, runnable with a single command, with fixed seeds;
- `RESULTS.md`: what happened, measured against section 6, including what did not work.

Keep the runs small. If the larger network or the parameter scans would take more than a few hours of computing, ask the author before running them.
