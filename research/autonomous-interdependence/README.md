# Autonomous interdependence and peace: a first mathematical translation

**Status: exploratory.** One toy simulation and a set of definitions. No Lean module. Nothing here is claimed as new: a literature audit is needed first (working agreements 1 and 7). The conversation behind it is D102 in [DIALOGUE.md](../../DIALOGUE.md).

## The idea

The author's starting point (D102, in his words): lasting peace needs people to see each other differently. A person is a network of cells, a process. Society is a network that runs across borders. Food, clothes, houses and power are made by others. We are mutually dependent, and together we keep making, improving and ending processes.

He then gave it a short form: *autonomous mutual dependence*. Nodes differ, and have to. Each is autonomous, yet depends on the others and is connected to them.

This note asks: what is the mathematical form of that idea, and does a simple network model behave as the idea says?

## 1. Definitions

Nodes *i = 1…N*, goods or channels *r = 1…R*.

**1.1 Autonomous, not self-sufficient.** Each node has a state *x_i* that changes by its own regulation plus what comes in:

  dx_i/dt = f_i(x_i) + Σ_j w_ji · s_j(x_j)

and a viable region *V_i*. "Autonomous but dependent" means: with *f_i* alone, *x_i* leaves *V_i*; with *f_i* plus enough inflow, the node keeps itself inside *V_i*. The node does the regulating. The material comes from others.

**1.2 Difference makes the tie.** Let *c_i* be what node *i* makes and *n_i* what it needs, per channel. The value of a tie from *j* to *i* is

  K_ji = Σ_r (c_jr − n_jr)⁺ · (n_ir − c_ir)⁺

what *j* has to spare that *i* lacks. *Proposition 1:* if every node makes what it needs (*c_i ≥ n_i* in every channel), then *K = 0* everywhere: there is no reason for any tie. Ties carry value only where nodes differ. (One line: the second factor is zero.)

**1.3 Dependence and its direction.** *D_ij* is what *i* would lose if the tie to *j* were cut: here, the inflow from *j* over a horizon *H*. The skew *A_ij = D_ij − D_ji* says who depends on whom more.

The net flow on a tie, *Y_ij = F_ij − F_ji*, splits into two parts that do not overlap: a part that closes into loops, and a net-transfer part of the form *φ_i − φ_j*, which runs "downhill" towards net receivers. This is a standard split of flows on a network. The **net-transfer share** is the fraction of the net flow in the second part. Its **direction** is the correlation between a node's net inflow and its strength. Positive means the net transfer flows to the strong (capture). Negative means it flows to the needy (solidarity).

**1.4 Leverage.** *L_k* is the extra damage, summed over all other nodes, when node *k* drops out. A node with a high *L_k* holds the network hostage, whether it means to or not.

**1.5 Seeing.** *P_ij* is the dependence node *i* perceives, against the real *D_ij*. In the model, *P_ij = (1 − μ) · D_ij · noise*. A node breaks a tie (seizes the neighbour's stock) when the gain *G_ij* exceeds what it thinks it would lose plus a fixed cost *c_0*:

  break if  G_ij > P_ij + c_0

*Proposition 2 (by construction):* the tie is safe as long as μ < μ* = 1 − (G_ij − c_0)/D_ij. This is put into the model, not found by it. What the model adds is what happens to the whole network when many ties pass that threshold at once.

**Hypothesis (from the conversation).** A network of autonomous, different nodes stays without breaks when (a) its flows close into loops, (b) no node has high leverage, and (c) every node sees its dependence (*P ≈ D*).

## 2. The model

[peace_network.py](peace_network.py). 40 nodes on a random network (mean degree 6, plus a ring so that it stays connected), 4 goods, 500 steps (the first 100 are dropped), 20 seeds per setting. Each step:

1. **Produce.** A node makes goods with random shocks and occasional disasters. Unmet need in the past builds up damage, and damage lowers production.
2. **Share.** Goods flow from higher to lower stock along each active tie (diffusion). This is how dependence arises.
3. **Extract** (only in experiment E3). Four nodes pull a share τ of their neighbours' stock.
4. **Spoil and consume.** 5 % of stock spoils, then each node consumes its need.
5. **Decide.** Each node may seize part of one neighbour's stock by the rule in 1.5. Half the seized amount is destroyed, both sides take damage, and the tie is broken for 50 steps. The gain is the loot, worth more to a damaged node (weight β), plus a grievance term for what that neighbour has extracted.

Parameters:
- *h* is specialisation (0: every node makes everything; 1: one good each). Full specialisation raises productivity by 15 %. This is an assumption.
- *q* is concentration: the share of each good made by one dominant node.
- *μ* is how much dependence goes unseen.
- *τ* is the extraction rate.
- The wiring option links only nodes whose main goods differ.

All defaults are in the file. They were set by me in a few calibration rounds; see the limits below.

## 3. Results

![Six panels of simulation results](interdependence_results.png)

Six panels from the toy model. Means ± 1 standard error over 20 seeds (panel d: 6 seeds), with single runs as faint dots. (a) The break rate against specialisation, for the base model, a higher attack cost (*c_0* = 0.6) and a model in which need adds no value to loot (β = 0). (b) Dependence on the average tie and on the ties that were attacked. (c) The share of collapsed nodes (damage above 0.5) against unseen dependence μ. (d) The largest leverage of one node against concentration *q*. (e) Collapse against concentration. (f) Breaks with random wiring and with ties only between unlike nodes. All numbers below are in [data/summary.csv](data/summary.csv) and [data/leverage_summary.csv](data/leverage_summary.csv).

**R1. Specialisation alone does not bring peace. In this model it brings more breaks.** As *h* goes from 0 to 1, the mean dependence on a tie rises from 0.27 to 4.39. Breaks per node per 100 steps rise too, from 0.00 to 5.08, and the share of collapsed nodes rises from 0.02 to 0.28. The direction is the same with a higher attack cost (0 to 0.95) and when need adds no value to loot (0 to 1.11), but the level is much lower. Specialisation does three things at once. It creates dependence. It also creates uneven stocks, which are worth seizing. And it creates need where sharing lags, which makes seizing more tempting. In this model the second and third win.

**R2. Attacks land on the weak ties.** At *h* = 0.8, the average tie carries a dependence of 2.80, but the attacked ties carry 0.27. Ties between nodes that make the same good (competitors) are 18 % of all ties, yet they take 32 % of the attacks. When need adds no value (β = 0), they take 85 %. Interdependence protects the ties it runs along, and only those. Conflict goes where nothing is exchanged.

**R3. Not seeing the dependence is the strongest lever, and it tips.** At *h* = 0.8, raising μ from 0 to 0.5 doubles the break rate (3.75 to 7.06). Collapse goes from 0.12 to 0.64, and to 0.97 at μ = 0.75. With the higher attack cost the jump is sharper: collapse goes from 0.01 at μ = 0 to 0.13 at 0.5, then 0.97 at 1. That a single tie breaks when μ passes its threshold is built in (Proposition 2). That the whole network then collapses, because breaks cause need and need causes breaks, is not built in. The model finds it.

**R4. Concentration trades conflict for fragility.** As *q* goes from 0 to 0.6, the largest leverage of one node rises from 0.38 to 4.93. Breaks fall (3.75 to 1.63), but collapse rises from 0.12 to 0.99. The four dominant nodes are 10 % of the network and take 41 % to 84 % of the attacks. They are the richest targets, and when they are hit, everyone who depends on them goes down. A quiet network is not a healthy one.

**R5. Extraction raises breaks, and the extractors draw them.** As τ rises from 0 to 0.04, breaks rise from 3.75 to 4.66 and collapse from 0.12 to 0.22. Above that the effect levels off. The four extractors are 10 % of the nodes and draw 20 % to 34 % of the attacks.

**R6. The loop share, as defined in 1.3, does not predict peace here.** The net-transfer share falls with specialisation, from 0.98 to 0.35. So the flows close more into loops, yet breaks rise. At *h* = 0 almost all net flow is net transfer, but it runs to the needy (direction −0.76) and there are no breaks. Net transfer towards need is solidarity, not capture.

**R7. Linking only unlike nodes helps a little.** Breaks are lower by 8 % to 17 % (at *h* = 0.8: 3.75 to 3.13, standard errors 0.12 and 0.13). Collapse changes little.

## 4. What this changes in the hypothesis

| Condition | In the model |
|---|---|
| (a) flows close into loops | Not as stated (R6). What matters is that nothing is taken against the will of the giver (R5), and that net transfer runs towards need. Proposed replacement: **no extraction, and net transfer only towards need.** |
| (b) no node has high leverage | Supported (R4). Concentration lowers breaks and raises collapse. |
| (c) dependence is seen | The strongest lever (R3). Partly built in; the collapse at the network level is not. |
| new (d) | **Dependence has to run along every tie** (R2). Conflict lands where nothing is exchanged. |

So, in this model, "more interdependence" is not "more peace". Interdependence that is seen, spread over many nodes, free of extraction and present on every tie comes closer. This fits the author's own words in D102: the point is to *see* each other differently, not only to depend on each other.

## 5. Limits

- **A toy model with parameters I chose.** The model changed during calibration, and every change is in [peace_network.py](peace_network.py):
  1. sharing weights were made stable;
  2. damage now lowers production by at most half, so that nodes are not stuck in a poverty trap;
  3. stock spoils, so that it cannot pile up without limit;
  4. grievance now counts extraction only, because unequal sharing by diffusion is a gift, not a grievance;
  5. specialisation got a 15 % productivity gain.

  The levels of the results depend on these choices. Their directions held with the higher attack cost, the only robustness check done so far.
- **The decision rule is put in by hand.** Result R3 is partly by construction (Proposition 2). R1, R2, R4, R5 and R6 come from the dynamics, but they still depend on how loot, need and grievance were written.
- **No learning.** Nodes do not learn *P*. Here μ is fixed. In the author's own frame, seeing is learned, so a world-model term belongs here (see next steps).
- **No prices, no institutions, no repair of ties beyond a fixed wait.**
- **Leverage was measured without conflict, with 6 seeds.**
- **No literature check.** There is a large literature on trade and conflict, including the claim that trade makes war costly and the counterclaim that uneven dependence breeds power. I have not read sources for this note, so I cite none (working agreement 1). A literature audit should come before anything here is called new (D47).

## 6. Next steps

1. **Let the nodes learn *P*** from what they see, with honest and dishonest signals. Then "seeing" becomes the world-model question of [world-model-integrity](../world-model-integrity/README.md), and μ is no longer a dial.
2. **Repair:** let broken ties be rebuilt at a cost, and test whether forgiveness-like repair keeps the network out of the collapse in R3.
3. **Formalise the small parts in Lean:** Proposition 1 (no difference, no tie value) and Proposition 2 (the threshold μ*) are easy. The collapse in R3 is the interesting part and is not yet formal.
4. **Literature audit** and an outside reader for the model, from another model family.

## Files

- [peace_network.py](peace_network.py) — the model, the measures and the leverage test.
- [run_experiments.py](run_experiments.py) — reproduces all sweeps (about 90 seconds).
- [data/runs.csv](data/runs.csv) — one row per run; [data/summary.csv](data/summary.csv) — means and standard errors per setting.
- [data/leverage.csv](data/leverage.csv), [data/leverage_summary.csv](data/leverage_summary.csv) — the leverage test.
- [interdependence_results.png](interdependence_results.png) — the figure above.
