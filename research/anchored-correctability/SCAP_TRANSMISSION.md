# What must the next generation inherit?

A hospital team is about to leave. It hands over the answers to every question it has resolved. A second team does the same and also teaches its successors how to run a test, whom to ask, and how to get a correction into a decision in time. On their first morning both successor teams give exactly the same answers.

**What happens on the first question the departing team never faced?**

That is a way to test transmission of organization. It is also a way to test the Sustainable Collaborative Alignment Protocol (SCAP) after the people who established it are gone.

[Proofs and reproduction](SCAP_CHECKS.md) · [Run the example](sim/succession.py) · [Saved histories](sim/results/succession.csv)

## One handover, two futures

Here is a deliberately small example. A desk holds two verified answers. A lab can test one more question. Each generation must decide how many answers to copy, whether to teach and re-establish the working relationship, and how many tests to run. The decision at the desk closes after one exchange round.

Both handovers below spend four units. Both pass on exactly the same two answers. Even the full set of possible worlds left open at the desk is identical.

| What the outgoing group pays for | Cost | Desk answers now | Method available to successors |
|---|---:|---:|---|
| Copy two answers and teach the method | 2 + 2 | 2 | Yes |
| Copy two answers and run a test without a working return route | 2 + 2 | 2 | No |

Copying alone costs two and gives the second group the same future in this model. The extra test controls for spending. Its result stays at the lab.

Each successor receives a fresh budget of four plus one unit per inherited answer. An answer costs one to copy. A test costs two. Restoring the two directions of communication costs two if the method is inherited. Reconstructing lost know-how costs five more.

The trained successor can copy both answers, renew both links and run a test for six. The other group has the same six, but rebuilding alone costs seven. Within this budget even sacrificing the entire archive cannot restart the process. There is no saving, borrowing, independent reinvention or outside help in this case.

| Strategy | Start | Generation 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teach and add one each time | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| Copy only | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Lost method, one extra unit once | 2 | 0 | 1 | 2 | 3 | 4 | 5 |
| Lost method, three extra once | 2 | 2 | 3 | 4 | 5 | 6 | 7 |
| Lost method, five extra once | 2 | 3 | 4 | 5 | 6 | 7 | 8 |

These are feasible histories. There is a stronger result about the second row. **No sequence of allowed decisions starting from that loss can take the desk past two answers without changing the constraints.** Lean also proves the minimum one-time additions in the last three rows. One buys the method at the cost of the old file. Three restore the method while preserving both answers. Five also buy an immediate gain.

A review at generation one would rank the cheapest restart last. By generation four it has overtaken copying alone. That comparison counts currently usable answers. If losing an old answer even temporarily is unacceptable, the cheap restart is inadmissible. The model makes that choice visible.

## What is being transmitted?

[SCAP v2, principle 9](../../papers/sufficient-alignment/SCAP_V2.md) describes a handover of $(M,Q,C)$. In this example $M$ is an archive of answers, $Q$ is the procedure that produces a new reading, and $C$ is the organization that gets it to the place where it can change a decision. A generation may copy an answer, repeat a test, or pass on the means of testing again. We supply the testing procedure and allow its working organization to be lost and rebuilt.

What could “teaching the method” physically involve? Suppose two routes can be tried and only one works. A successor has one attempt to obtain a still unknown report. To guarantee success for either report, **the inherited message must let the successor identify the working route**. If it cannot, the wrong attempt returns silence for both possible reports. No decoder can reliably recover the answer from that silence.

No recoding of the old answers alone can solve this when the working route varies independently of those answers. Two attempts suffice if both routes can be tried. The value of the instruction depends on the time available.

We can run this through any number of replacements. Each working source sends a new answer together with instructions for finding the *next* working source. The successor acts on that message. The route may change at every generation. Starting with a correct guide and a source that can supply the next guide, Lean proves by induction that the record contains all the answers so far and the correct next instruction. The sequence of files agrees with the paid one-test strategy above.

This is one mechanism for reproducing organization. The lab's ability to supply the next guide is a real assumption. The price of teaching is specified separately. How an initially unorganized group discovers the procedure remains open.

## A general test for successful transmission

Fix the possible worlds, a decision seat and a deadline. People hold local readings. A reading can affect the decision only through a chain of links active in the right order. A report that crosses a link in one round can be forwarded in the next. Waiting takes time.

Write $u\sim_G v$ if every source that can reach the seat by the deadline has the same reading in worlds $u$ and $v$. For any deterministic process whose updates use only local memory and available incoming messages, those worlds must still look identical at the seat. Conversely, if all active links convey meaning faithfully and can carry full records, simultaneous pooling retains exactly the worlds allowed by those readings.

For the resulting class of decisions guaranteed correct across the possible worlds, Lean proves

$$
\text{Every binary task available to the old group transfers}
\quad\Longleftrightarrow\quad
\forall u,v,\quad u\sim_{\rm new}v \ \Longrightarrow\ u\sim_{\rm old}v.
$$

In words, **no distinction that used to arrive in time is lost**. If an additional pair of worlds becomes distinguishable, there is a specific question the successors can now answer that their predecessors could not. If a distinction disappears, there is a question they have lost. Both can happen at once. A count of tasks alone can conceal replacement of one capacity by another.

This permits changes of members, roles, codes, routes and deadlines. One sufficient teaching strategy is to make each formerly accessible reading recoverable from a timely successor reading. The theorem links this to the repository's [correction-preserving transitions](lean/AnchoredEvolution/CorrectionTransition.lean). A narrower declared set of tasks may need fewer distinctions.

## What SCAP guarantees, and when

The [existing SCAP invariant](lean/AnchoredEvolution/SCAP.lean) requires connectivity, faithfulness, openness to evidence, bounded repair and affordability. The new process puts a challenge, simultaneous exchanges including waits, and the final revision on one clock. A review with $D$ exchange rounds takes $D+2$ steps. Under a repair bound $R$, a baseline route of $m$ links suffices within $m(R+1)$ exchange rounds. For a finite connected group this gives a common finite time by which the pooled evidence suffices for every jointly determined binary task at that seat.

**Two groups satisfying SCAP can still differ at a deadline.** A link available immediately transmits a new result in one round. The same link first available at tick one transmits it in two. Both have bounded repair. Both satisfy the five clauses with the actual review records. Only the first can use that result in a one-round decision. A procedure that merely admits everything allowed by the evidence could also ignore all distinctions. The pooling law supplies the stronger update.

This extends the geometry in [#205](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/205) to time-ordered routes. [#206](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/206) asks who can finance a shared upgrade. Here the budget pays to reproduce the means of correction. In the matched networks of [#207](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/207), keeping the arrangement gives six services early. The same reassignment yields four or eight. In our extension a lab can test which layout applies. The best choice in both worlds is attainable precisely when that test is made and its result arrives by the cutoff. The [cross-check](SCAP_CHECKS.md) uses the actual network calculations.

## A strategy for maintaining and increasing capacity

Fix a catalogue of independent binary questions about a stable world. Questions are copied in order. The lab starts at the first missing answer and can retest discarded entries. With $n$ old answers, let $c$ be the copying price, $q$ the test price, $F$ the cost of renewing the organization including reconstruction when needed, $L(n)$ the number of test places, and $B(n)=b+\eta n$ the budget. Assume $c\le q$.

Copying all $n$ answers is possible exactly when $cn\le B(n)$. To retain those answers and add at least $r>0$, the following conditions are jointly necessary and sufficient in this technology.

$$
\text{delay}<D,\qquad r\le L(n),\qquad cn+F+qr\le B(n).
$$

Sufficiency follows by copying, teaching and testing. Necessity follows because retesting discarded answers cannot be cheaper than copying them and every fresh answer must reach the desk. The file used by each new group is reconstructed from the preceding review. An explicit example corrects a false last entry by preserving the trusted part and retesting the suspect one. Locating the suspect entry is assumed.

Starting with the method, with at least one test place at every size and otherwise fixed terms, **one or more new answers every generation forever** is feasible exactly when the first such handover is timely and affordable and $\eta\ge c$. With lower returns, maintaining an ever larger archive eventually exhausts the fixed contribution. This is a statement about unbounded growth under linear prices. Maintenance of a finite archive can remain possible.

A separate example gives acceleration. Let the budget be $4+3n$, keep the same costs and supply $n+1$ parallel tests. After copying and renewal, enough remains to add $n+1$ answers. The trajectory is $2,5,11,23,47,\ldots$. The gain doubles each generation. This needs growing work capacity, a continuing supply of useful tests and enough communication capacity to carry each batch. SCAP alone supplies none of those resources.

## A test outside the model

Give successor teams the same verified answers and the same total training time. In one condition teach how to reproduce a result, reach an independent source and correct the shared procedure. After turnover, change which route works and introduce a previously unseen question and a planted error. Record how many old answers remain usable, time to the first correct new answer, time to correct the error, and the resources spent. Repeat with a short deadline and again with enough time to try every route.

Equal performance on old questions is the intended control. If procedural transfer buys no advantage on new questions under time pressure, or if its costs erase the gain, that counts against the proposed mechanism in that setting. This experiment has not been run on people.
