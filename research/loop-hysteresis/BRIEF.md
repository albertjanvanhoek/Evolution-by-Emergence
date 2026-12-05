# Modelling brief: do supply networks keep their loops once they have them?

**For:** a modeller, human or AI, who will check the literature, design and run a small simulation, and report what happened.

**Please read only this file** (and anything you choose from outside this repository) until your design is frozen (section 7). Other folders in this repository hold ideas this experiment will later be used to test. Reading them first would make the test weaker.

## 1. The phenomenon

Supply networks (leaf veins, blood vessels, power grids) are often trees when cheap and reliable, and grow loops when flows fluctuate or connections can fail. A loop is a second route between two points. It costs upkeep but keeps the network working when a link fails or demand shifts.

Two published results:
- Kaiser, Ronellenfitsch and Witthaut (2020), *Discontinuous transition to loop formation in optimal supply networks*, Nature Communications, doi:10.1038/s41467-020-19567-2, arXiv:2011.11960. In an edge-damage model and a fluctuating-sink model, loops appear abruptly as the cost of new edges falls. Loopy networks appear as new local minima of the dissipation through a saddle-node bifurcation; the tree stays a local minimum.
- Klemm and Martens (2024), *Non-local transitions and ground state switching in the self-organization of vascular networks*, arXiv:2407.04120. In the adaptive model of Hu and Cai (2013), where conductances adapt to minimise pumping power plus upkeep, rapid and large fluctuations give bistability between tree-like and cyclic networks, and the two can swap places as the cheapest state.

**The questions:**
1. When a network adapts only locally (it follows its own cost gradient and does not search for the global minimum), does it show **hysteresis**: does the switch from tree to loops happen at a different parameter value going one way than the switch back going the other way?
2. Is the capacity a loop adds **reused**: does the loopy network pay off across many different disturbances, or only for the one it formed under?

## 2. Check the literature first

Before building anything:
- Read the two papers above, Hu and Cai (2013), and Martens and Klemm (2017, *Transitions from trees to cycles in adaptive flow networks*, arXiv:1711.00401).
- Find out whether hysteresis in loop formation under local adaptation has already been shown, in these papers or elsewhere.
- Report what you find, with the exact passages. If hysteresis is already shown, say so plainly. The experiment then narrows to question 2, and to reproducing the known result as a check.

## 3. What the simulation should contain

The choices of mechanism are yours. Take the equations from the papers, not from this brief. Please include at least:
- **A small network first:** one source and a few sinks, small enough that every local minimum can be found. Then one larger network (for example a grid of about 100 nodes).
- **Local adaptation only:** an update rule that moves each network towards lower cost from where it is, such as the Hu–Cai rule. No global search during the sweeps.
- **A control parameter swept slowly up and then down:** the cost of new edges, or the size of the fluctuations, or both in separate runs. At each step, start from the network the previous step ended in, and let it settle.
- **Disturbance scenarios for question 2:** a fixed, varied set of edge failures and demand patterns that the network did not form under.

## 4. What to measure

- **Loops:** the number of independent cycles (edges minus nodes plus connected components), counting only edges above a small capacity threshold that you state in advance.
- **Cost:** the objective of the model you use, split into its parts (dissipation or pumping power, and upkeep).
- **Hysteresis:** the parameter value where loops appear on the way up and where they vanish on the way down, the width of the gap between them, and how that width depends on network size and sweep speed.
- **Reuse:** for each disturbance scenario, the cost of the loopy network and of the tree at the same parameter value. Count n, the number of scenarios in which the loopy network is cheaper. Also report the one-off cost of building the loops, the extra upkeep per scenario, and the saving per scenario, so that a reader can check whether the saving over n scenarios exceeds the cost of building and keeping the loops.
- **Robustness:** repeat with several random seeds, demand patterns and graphs. Report the spread, not only the mean.

## 5. What would count against

Write these down before running, and report against them:
- **No hysteresis:** the up-sweep and down-sweep switch points coincide within the stated numerical tolerance, at every network size and sweep speed you try.
- **Hysteresis only as an artefact:** the gap shrinks to zero as the sweep is slowed down, or vanishes when you settle each step longer.
- **No reuse:** the loopy network is cheaper only under the disturbance it formed under, or its savings across the scenario set never cover building and keeping the loops.
- **Only in the smallest network:** the effects disappear in the larger network.

## 6. Out of scope

- No claims about organisations, ecosystems or people. This is a test in a physical model only.
- No formal proofs yet. A formal statement can follow if the results warrant it.

## 7. Freeze, then run

Before running the sweeps, write down and commit: the model and its equations (with page references), the parameter ranges, the sweep schedule and settling criterion, the capacity threshold for counting loops, the disturbance scenarios, and the failure criteria of section 5. Then run.

## 8. Report

Put in this folder:
- `LITERATURE.md`: what section 2 found, with passages.
- the code, runnable with a single command, with fixed seeds;
- `RESULTS.md`: what happened, measured against section 5, including what did not work.

Keep the runs small. If the larger network or the sweeps would take more than a few hours of computing, ask the author before running them.
