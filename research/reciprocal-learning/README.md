# When a reply changes what can be learned

*D96 · 18 December 2026 · A mathematical example in two interacting networks. The rule is a modelling choice. No claim of empirical validation or priority.*

[Lean proofs](../../formalization/cumulative-accessibility/CumulativeAccessibility/ReciprocalLearning.lean) · [Derivation and proof guide](MATHEMATICS.md) · [Reproduce the finite examples](check.py) · [Exact counts](results.json)

**Question.** Can something that A helps B acquire return to A, change what A can do, and thereby let B learn something it can later use without A?

In this model, yes. Removing one particular route from the reply prevents the final result. Returning that route alone restores it. The effect comes from the timing of two signals. A longer observation period by itself cannot make them arrive together.

## One exchange

Think of A and B as networks with input and output ports. They could also be two parts of one network. A route is a retained connection from an input in one bank to an input in the other. Each arrow takes one tick.

During training each network can retain a direct route for any journey of three arrows that starts in its own bank, passes through the other bank and comes back before the last arrow. A response that used to take three ticks can then be delivered in one. Old routes remain. All writes in one update read the same snapshot.

Here A sends its routes first. B updates, then replies. A reads the updated reply. The diagram shows the original arrows in solid lines. The two dotted arrows show the particular new routes that matter for this test. Other shortcuts are omitted.

```mermaid
flowchart TD
    a0["A · 0"] --> b1["B · 1"]
    a0 --> b6["B · 6"]
    b1 --> a2["A · 2"]
    a2 --> b3["B · 3"]
    b3 --> a4["A · 4"]
    a4 --> b5["B · 5"]
    b1 -. "B learns first" .-> a4
    a0 -. "A learns from the reply" .-> b5
```

1. **A helps B.** The route 2 → 3 from A lets B combine 1 → 2 → 3 → 4 into 1 → 4.
2. **B helps A.** That new route in B's reply lets A combine 0 → 1 → 4 → 5 into 0 → 5.
3. **The change returns to B.** Clear all activity. A single pulse at 0 now reaches B's ports 5 and 6 on the same tick. Before training, one arrived at tick 5 and the other at tick 1. They could never meet under this pulse protocol.
4. **B retains the coincidence.** In a separate memory, B connects every pair of its distinct ports that fire together. This gives B a local link between 5 and 6. The memory is read only after the pulse episode.
5. **The product is used again.** Disconnect A and discard both banks of crossing routes. Give B the same fixed local branch 5 → 7 in every condition. Pulse 5 once. If B retained 5 → 6, then 6 and 7 fire together and the same association rule links them. Remove port 5 and test 6 alone. There is now a direct response at 7.

The last step uses one additional local port. It introduces a supplied opportunity for learning. The only difference between arms is what the earlier exchange left available to use.

### Which part of the return matters?

The test uses one pulse, unit delays, no waiting at nodes and no further input. Signals follow every available outgoing route. B retains its updated routes even when the reply is edited.

| Training | Ticks at B5 | Ticks at B6 | B learns 5 ↔ 6 | B6 activates 7 after removing 5 |
|---|---|---|---|---|
| None | 5 | 1 | No | No |
| B learns, A stays fixed | 3, 5 | 1 | No | No |
| Both learn from the old snapshots | 3, 5 | 1 | No | No |
| B returns only its new route 1 → 4 | 1, 3, 5 | 1 | Yes | Yes |
| B returns everything | 1, 3, 5 | 1 | Yes | Yes |

Erasing the association between 5 and 6 before the local episode also removes the final response.

The stronger test masks each transmitted route separately. A can withhold any subset of its four initial routes. B can withhold any subset of the three routes that could appear in its reply. A retains its full original routes for its own calculation. A mask can suppress a route but cannot fabricate one.

**Exact result.** The final direct response exists if and only if A sends 2 → 3 and B allows its new 1 → 4 through. Lean proves the equivalence in `Fork.second_generation`. Enumeration gives 32 successful and 96 unsuccessful mask settings. This is a count of interventions, with no assumed distribution over them.

## What did the exchange actually create?

- **Reach.** Every shortcut across banks has an original path behind it. Unrestricted reach to an individual opposite port stays the same.
- **Timing.** Two separately reachable signals can become jointly reachable at one instant. Their joint arrival can be absent at every tick of the original system.
- **A new local route.** A separate rule makes simultaneous arrival causally effective. The resulting local connection can participate in another write. After the second write even the first association can disappear.

The model is deliberately explicit about the last two assumptions. If separate arrivals can be buffered indefinitely, the timing advantage vanishes for this task. If coincidence leaves no usable trace, synchrony can occur without the later transfer.

## When does the fresh reply matter?

Suppose each target has a unique original arrival tick, with the earlier one at $d$ and the later one at $e$. Both are odd. After one round the updated reply enables a coincidence unavailable when both sides read old snapshots **exactly when**

$$
3d < e \le 4d+1.
$$

At $d=1$ the only possible $e$ in this interval is 5. With a longer gap, one round can be insufficient even with the new reply. With a shorter gap, the other schedule can already succeed. Multiple arrival times require testing all pairs of original lengths, as proved in [the general criterion](MATHEMATICS.md#when-two-signals-can-meet).

Both schedules update each bank once. The serial schedule has a longer chain of dependent operations. These results establish an advantage at a specified round count. They provide no comparison of wall-clock speed, energy or work.

### An exhaustive check of a small class

Take A ports 0, 2, 4 and B ports 1, 3, 5, 6. Each of the 12 cross-bank pairs can be absent or point from the lower label to the higher one. This gives 4,096 acyclic networks. Pulse A0. For every graph, test all six unordered B target pairs. Of 24,576 graph–pair tests, 9,463 have both targets individually reachable. The counts below refer to these same 9,463 cases.

| Maximum accepted gap in ticks | Already meet the test | Newly meet it after one round | Of those, absent in both controls | Graphs containing such a case |
|---:|---:|---:|---:|---:|
| 0 | 7,207 | 2,256 | **18** | **15** |
| 2 | 9,445 | 18 | 0 | 0 |
| 4 | 9,463 | 0 | 0 | 0 |

The controls freeze A or let both banks read the old snapshots. The gap tolerance changes only the detector. At zero tolerance, 1,184 graphs have at least one newly coincident pair. The specific effect of B's fresh reply is much rarer. All 18 cases have original arrival sets {1} and {5}. After two simultaneous rounds every reachable pair in this class meets at tick 1.

The enumeration is a check on the model, not an estimate of frequency in nature. The proof guide also [derives the count of 18](MATHEMATICS.md#counting-the-18-cases) directly.

## Back to the conversation

The motivating example was an exchange that changed what could be asked next. One person contributes a distinction. Another turns it into a test. The first can then apply the test to a new case and teach someone else to use it. A useful experiment would remove the original partner, withhold the record or provide it to a new pair, and test a different case. This would help locate the retained capacity in a participant, in the shared record or in their combination.

The present example puts the final memory in B. It does not show where human or machine memory actually resides. Its two roles can be implemented inside a larger network. Its mathematics makes no claim about consciousness or changes to a language model's trained parameters.

[The earlier structural proposal](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/172) leaves the mechanisms open. This study chooses one. [The vortex](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/191) asked what can persist through renewal. Here the question is what one exchange makes possible for the next. Neither periodicity nor perpetual growth is required.

**Open test.** Can a network acquire the timing and association rules themselves under limited memory, noisy signals and a cost for writing? Here the rules are given, links never decay and enough storage is available. Finite banks can saturate. The example establishes two successive uses, with no implication of indefinite accumulation.

## Reproduce

From the repository root with Python 3.10+ and Lean 4.33.0 available, run

```sh
python3 research/reciprocal-learning/check.py --check
cd formalization/cumulative-accessibility
lean CumulativeAccessibility/ReciprocalLearning.lean
```

The Python script uses only the standard library. Omit `--check` to print the counts. The Lean module compiles on its own. The package audit also imports it and checks the axioms of all 33 declarations listed in the [verification surface](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationSurface.lean).

The [proof guide](MATHEMATICS.md) includes the general two-network protocol, the convention example about learning to communicate, and a map from equations to theorems.
