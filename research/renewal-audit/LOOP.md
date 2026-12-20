# The same connections can be alive or silent

D91 · [#188, the network revision](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/README.md) · [Update rule](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L76-L104) · [Executable checks](check_loop.py)

The author's [correction in #188](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/DIALOGUE.md#L1465-L1475) puts the changing network first. Its two-node example lets us answer a precise question about the first act. **How long must outside help last before the partners can keep each other active?**

## A one-round difference

Start with two silent nodes, p and q, and no connection. Each needs 4 units of input to be active next round. Supply 4 to each for either two or three rounds and then stop. When both are active together, both directed connections gain 2. Otherwise they lose 1 down to zero. There are no self-connections.

**The two updates are simultaneous.** The next activity is determined by the old weights. The new weights are determined by the old activity. A connection strengthened during this step cannot rescue an activation that needed that strength at the start of the step.

| Completed steps | Two rounds of help | Strength each way | Three rounds of help | Strength each way |
|---:|---|---:|---|---:|
| 0 | Silent | 0 | Silent | 0 |
| 1 | Both active | 0 | Both active | 0 |
| 2 | Both active | 2 | Both active | 2 |
| **3** | **Silent** | **4** | **Both active** | **4** |
| 4 | Silent | 3 | Both active | 6 |
| 6 | Silent | 1 | Both active | 10 |

At step 3 the entire weighted graph is identical and all future outside input is zero. In one history the connection reached strength 4 **one update too late**. In the other, activity is still crossing it. Strength alone loses the distinction. The state in #188 already stores both activity and weights.

Increasing the first two pulses to 6 each matches the total supplied by three pulses of 4 and still leaves the pair silent at step 3. There is also a timing-only comparison with the same three pulses and the same last pulse.

| Shared sequence of inputs to each node | After four steps | First step without further help |
|---|---|---|
| 0, 4, 4, 4 | Both active, strength 4 | Both active, strength 6 |
| 4, 4, 0, 4 | Both active, strength 3 | Silent, strength 5 |

Here activity at withdrawal is identical. The retained strength distinguishes the outcomes. **One comparison holds structure fixed, the other holds activity fixed.** Neither alone identifies whether the interaction continues.

## Exact conditions for this pair

Assume two distinct nodes listed once each, zero self-weights, positive thresholds, nonnegative gain and positive fade. Give no further outside input. Continued activity means that at least one node is active at every future step.

**From any state, activity continues indefinitely exactly when both nodes are active now and each incoming weight meets its receiver's threshold.**

If those conditions hold, both remain active and both weights can only increase. Repeat. If a condition fails, at most one node will be active after one step. With no self-connection, at most one can then be active at any later step. The two endpoints are never active together, so both weights fade to zero and silence follows. This proves the claim without estimating survival from a finite trace.

For an initially silent pair with no weights, equal threshold $\theta>0$ and gain $g$, give both nodes threshold input for $L\ge1$ consecutive rounds. The first pulse switches them on and adds no weight. Each further round adds $g$. They are active at withdrawal with strength $(L-1)g$ each way. They therefore continue exactly when

$$
(L-1)g\ge\theta .
$$

For $g>0$ the shortest such pulse has $1+\lceil\theta/g\rceil$ rounds. For $g=0$ no finite pulse of this form works. This is a threshold for **this update rule and schedule**. It does not claim that every network needs simultaneous activity. With zero fade, for example, sufficiently strong links can carry a single alternating activation forever.

## Which verb does the connection perform?

The model's [reinforcement rule](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L111-L155) tests co-activity. A counterfactual test of actual influence asks whether deleting an edge changes the next activation while keeping the other inputs fixed. They disagree in both directions.

- **Influence without reinforcement.** Let only p be active. A weight of 4 from p to q activates q. Deleting it would prevent q's activation. Yet that weight falls to 3, since p and q were not active together.
- **Reinforcement without influence on that step.** Both nodes can be active with zero weights and both receive external input 4. Each incoming link is unnecessary for the next activation. Both weights grow to 2.

This explains why the alternating pair in [#186](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f3f4df14cedab5efd34e5c6a99ea8e46fd3ec4a1/research/evolving-cooperation/ORIGIN.md#L15-L41) can go on forever while the same pattern loses its links under positive fade here. In #186 the capacities to make the other are fixed. In #188 the condition that preserves the channel is simultaneous activation. Whether an interaction should reinforce a connection through coincidence, actual transmission or causal necessity is a substantive choice for the phenomenon being modelled.

The [three-node example](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L284-L318) gives another useful warning. At first neither parent can activate the target alone. Later one can. Measured from that single parent, required outside input falls from 2 to 0. Efficiency improves while **the need to cooperate on this job decreases**. The target still works, yet it no longer meets the original two-parent emergence test. Tracking the persistence of a capacity and the persistence of a dependency gives different answers.

## Status

The [Lean workflow at this revision](https://github.com/albertjanvanhoek/Evolution-by-Emergence/actions/runs/49807186642) passed the [26 named checks](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/Audit.lean). The [loop witnesses](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L253-L282) include activity at time 6, after outside input has ended. The all-time argument, minimum pulse and matched counterfactuals above are written deductions in this review. They have not been added to the Lean surface.

Run `python3 -B check_loop.py` in this folder. It transcribes the two-node update, checks both comparisons, and checks the formulas on 1,260 pulse settings and 27,648 states with parameter choices. These finite checks guard against timing and arithmetic errors. The proof of indefinite activity uses the invariant above. Persistent activity here can involve unbounded weights. The model supplies the update rule and the nodes, and does not establish physical replacement of those nodes, a steady resource flow or the origin of the rule itself.
