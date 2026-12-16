# When can two nodes keep each other going without their original supporters?

D91 follow-up · 16 December 2026 · [Question](README.md) · [Lean proofs](Support.lean) · [Source history](INVENTORY.md#looking-behind-the-branches)

**A and B first meet because C and D keep them going. Two rounds later A and B can lose both supporters and keep each other going indefinitely.** This happens in the [unchanged network of #188][step], starting with no activity and no connections. The first meeting occurs four rounds after the last outside signal. A link that was unnecessary while it formed becomes indispensable after a loss.

There is a limit to this explanation. In this model, every group that can already keep all its members active together will eventually make **every pair** within it capable of doing so alone, given positive, uncapped reinforcement. That prediction gives a direct way to challenge the rule.

## Watch the dependency change

Give each node threshold 4. Every round, two different nodes active together gain 2 in each direction. Other links lose 1 down to zero. A node is active next round if its incoming signal reaches 4. Both updates read the old state.

Start from four silent nodes. Send 4 to each named node for three successive rounds, first CD, then ACD, then BCD. Stop all outside input. Read the row after each update. Weights are symmetric. The A–C and A–D links have the same weight, as do B–C and B–D.

| Step | Outside signal just given to | Active now | C–D | A to each supporter | B to each supporter | A–B |
|---:|:---|:---|---:|---:|---:|---:|
| 0 | None | None | 0 | 0 | 0 | 0 |
| 1 | CD | CD | 0 | 0 | 0 | 0 |
| 2 | ACD | ACD | 2 | 0 | 0 | 0 |
| 3 | BCD | BCD | 4 | 2 | 0 | 0 |
| 4 | None | ACD | 6 | 1 | 2 | 0 |
| 5 | None | BCD | 8 | 3 | 1 | 0 |
| 6 | None | ACD | 10 | 2 | 3 | 0 |
| **7** | None | **ABCD** | 12 | 4 | 2 | **0** |
| **8** | None | **ABCD** | 14 | 6 | 4 | **2** |
| **9** | None | **ABCD** | 16 | 8 | 6 | **4** |

At step 3 C and D keep each other active. Each can send 2 to A. Neither suffices alone. Together they bring A back. This meets the precise two-parent test in [#188][emergent]. B has just been active with C and D, so its links are about to gain strength too. The two newcomers take turns. Each gains 2 during its turn and loses 1 during the other turn. By step 6 C and D can activate both at once.

At step 7 A and B meet for the first time. At 8 they have a link. At 9 that link suffices. **The meeting, the formation of the link and its ability to sustain the pair are three events.**

## Remove the original support

On separate copies, permanently remove C and D. Keep A and B's actual activity, thresholds and mutual weights. Continue with the same update and no outside signal. The endpoint is whether both stay active at every later step.

| Intervention | Result checked in Lean |
|---|---|
| Remove C and D at step 7 or 8 | A and B both fall silent on the next step and stay silent. |
| Remove C and D at step 9 | A and B keep each other active indefinitely. |
| Same step 9 removal, also reset only A → B to zero once | B misses the next activation. Both are silent one step later and remain so. |
| Keep C and D at step 9, reset both directions between A and B to zero once | All four remain active indefinitely. |

At step 8 the link reaches 4 during the first update after removal. The next activation still reads 2. This explains the failure even though the required weight has been built by the end of that update.

Repeat the removal for each possible surviving pair. The [exact lists](Support.lean#L267-L286) contain **3, 5 and 6** successful pairs at steps 7, 8 and 9 respectively. All four nodes are active in all three states. Even the unweighted graph is identical at steps 8 and 9. There is a gain in the ability to withstand specified losses. These six counterfactuals are alternatives, with overlapping membership. They do not describe six simultaneous offspring.

### The same start can lead to endless alternation

Change only the amount lost in a round apart, from 1 to 2. At step 3 the entire state, including all weights, is identical. Afterwards the active sets are BCD, ACD, BCD, ACD, forever. Each two-round interval contains all four roles. A and B never meet. Lean checks the [two possible phases for every cycle](Support.lean#L368-L396). Recurrence alone cannot explain the new relation.

## Why the first act differs from the next

Two limits follow directly from the [update equations][step].

- **A node needs a first input.** An inactive node with all incoming weights zero cannot gain any while inactive. For its first activation, the outside signal must reach its threshold. Other nodes may be very active. This result would change with inherited incoming links or a different formation rule.
- **A relation can arise internally.** The outside signal never activates A and B together. They first meet through the earlier relations with C and D. The fixed rule for changing weights is supplied throughout. The network produces a new way to sustain activity under that rule.

Starting from zero also preserves equality of the two directions of each link. The [fan example][fan] in #188 has weight 3 from x to z and 0 back. Its calculation is valid from that starting state. [Symmetry rules out](Support.lean#L32-L53) reaching those weights from blank under the stated update, regardless of the outside signals. The four-node example gives a reachable instance of joint activation.

## Why success eventually makes every pair sufficient

Take any currently active group with zero self-weights. Suppose the signal from inside the group already meets every member's threshold. The members all stay active for the next step. Every internal link between distinct members strengthens, so the same reasoning applies again. After $n$ more steps the weight from $i$ to $j$ is exactly $w_{ij}+ng$, where $g$ is the gain.

Keep just $i$ and $j$ at that time. The pair stays continuously active without input exactly when

$$
w_{ij}+ng \ge \theta_j \quad\text{and}\quad
w_{ji}+ng \ge \theta_i.
$$

Necessity follows on the first update. Sufficiency follows because both links continue to strengthen. With positive uncapped gain both inequalities eventually hold for each pair. The [general proof](Support.lean#L55-L157) includes asymmetric initial weights and unequal thresholds. It does not assume that every surviving history contains such a continuously active group. The alternating control shows why that qualification matters.

**A test of the model.** Find a stable group that keeps all members active together. Measure thresholds, the weights and the gain before the test. Wait until the two inequalities predict that a preselected pair is sufficient. Isolate that pair while preserving its internal state and relevant environment. If the pair fails, at least one assumption or the proposed mapping fails. A permanently indispensable third role would require an explanation beyond this rule, for instance a limit on the contribution any one partner can make. This is a proposed test. No empirical case has been established here.

## How long does the first meeting take?

This extension is a written calculation. Use positive integer gain $g$, nonnegative integer fade $f$, and threshold and pulse size $2g$. Keep the same three groups receiving input. Put $d=\max(0,g-f)$. Throughout the alternating phase, C and D stay on and A–B has strength zero.

| Step | Active | Weight from each supporter to A | Weight from each supporter to B |
|---|---|---:|---:|
| $3+2k$ | BCD | $g+kd$ | $kd$ |
| $4+2k$ | ACD | $(k+1)d$ | $g+kd$ |

The first row holds at $k=0$. While $kd<g$, the two supporters bring A back and B drops out. A's incident supporter links fade, B's gain $g$, giving the second row. If $(k+1)d<g$, only B returns alongside C and D, giving the first row for $k+1$. Here the fade floors the weaker links at zero when $f\ge g$.

If $d=0$ the two rows repeat in activity. Otherwise let $K=\lceil g/d\rceil$. At the second row with $k=K-1$ both thresholds are met. The first meeting therefore occurs at $3+2K$. At that meeting both still receive sufficient support, and two gains build the missing A–B link. The first successful isolation is at $5+2K$. This timing is specific to the stated schedule. [A finite check](check_boundary.py) covers gains 1 through 32 and fades 0 through 40. For $d=0$ the script checks through step 39. The argument above supplies the all-time conclusion.

## What this connects in the repository

| Earlier question | What the example settles |
|---|---|
| [What must be in place before an emergent whole can support its parts?][barrier] | C and D keep the participants active before the new relation can do so. The rule has no resource cost for that work. The financing question stays open. |
| [What counts as emergence?][minimal] | At step 3 both parents are required to activate A. At step 7 a single one suffices. The output persists while the requirement for joint action changes. |
| [Which role has to return?][timing] | The three-role study fixes the production rules. Here the response to the same pair of active inputs changes with retained weights. In each case the test must specify which losses are permanent. |
| [Has a rule changed?][generator] | With weights held at their measured values, A alone can activate B at step 9 and cannot at step 8. The state-to-state law stays fixed. The [historical distinction](INVENTORY.md#looking-behind-the-branches) matters here. |
| [Is this a reproduction number?][reproduction] | EbE counts realized recursive successors under conditions that include retention and validation. A count of possible surviving pairs measures something else. |
| [Is this self-rebuilding?][robot] | The original robot replaces itself. This example renews activation and reinforces connections. The nodes and their update law are given. It leaves material replacement and the lifetime of the underlying machinery open. |

The most restrictive result is the one about **every** pair. If persistent specialization is central to the phenomenon, the present model can lose that specialization simply because the endpoints spend enough time active together. I would test that consequence before treating a rise in surviving pairs as evidence for a general direction of evolution.

## Verification

Run the following from the repository root in a full Git clone containing [the recorded #188 commit][model]. Use Lean 4.33.0 and Python 3.10 or later.

```sh
bash research/renewal-audit/check_support.sh
python3 -B research/renewal-audit/check_boundary.py
```

[The script](check_support.sh) builds the original model and its 26 checks in a temporary directory, then checks [24 further results](Support.lean) against that import. Both passed locally without a dependency on `sorryAx`. The gain and fade extension beyond the two specific settings is separate from the Lean proofs. The example was selected by exploring short input sequences. It is an existence example, with no claim about how often it occurs.

[model]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6
[step]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L76-L104
[emergent]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L239-L251
[fan]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean#L284-L312
[barrier]: ../../formalization/cumulative-accessibility/CumulativeAccessibility/EmergentAssemblyBarrier.lean#L10-L25
[minimal]: ../../formalization/cumulative-accessibility/CumulativeAccessibility/EmergentCapacity.lean#L32-L78
[timing]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/TIMING.md#L1-L33
[generator]: ../../formalization/cumulative-accessibility/CumulativeAccessibility/GeneratorRuleEvolution.lean#L8-L57
[reproduction]: ../../formalization/cumulative-accessibility/CumulativeAccessibility/EmergenceReproduction.lean#L10-L50
[robot]: ../../Individual_essays/The%20artihmetic%20of%20staying%20alive.tex
