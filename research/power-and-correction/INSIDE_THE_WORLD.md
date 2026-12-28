# Inside the world

> **Note, D128.** This text was supplied by the author on 28 December 2026. It was written by an assistant from another model family ([D130](../../DIALOGUE.md)). It is kept as written below this note. Its opening line is the author's own, from the exchange recorded in D124. It describes the package it came with, which has 92 new theorems. The modules in this repository, [EmbeddedObservers](../../formalization/cumulative-accessibility/CumulativeAccessibility/EmbeddedObservers.lean) and [VerificationBridge](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationBridge.lean), keep those and add ten. The [README](README.md#part-iv-inside-the-world) says what was added and how to read this text.

*Power and correction IV · The limits of a shared record*

## 1. Can we know the world from inside it?

> I am fundamentally uncertain, and I need you to correct me.

Six of us examine a photograph and agree that the lamp is on. A seventh person has a poor view of the lamp itself. Each of us, working alone, generally gives a more accurate answer than she does. Should we pay her to look?

| Access | Observation |
| --- | --- |
| Six readers | The same earlier photograph |
| Seventh observer | The lamp now |

The answer depends on what we have already learned. We may be almost certain about what the photograph shows and still be mistaken about the lamp. It could have gone out since the picture was taken.

### Does a finite mind have to be fallible?

Imagine a world with just two bits. One is outside the observer. The other is inside, and a physical constraint keeps them equal. Both settings are possible. By reading its own bit the observer can tell which world it inhabits. It can answer every yes-or-no question about that world.

Now allow the outside bit to change while the inside bit stays fixed. The same observer, with exactly the same capacity, can no longer tell what is happening outside.

**The decisive question is what can change in reality while everything available to us stays the same.** If the change affects an answer we care about, we have a reason to seek another way of checking.

Here “know” means that the evidence rules out every alternative answer in the model. We can have excellent grounds for acting long before we meet that standard. The photograph will let us put a value on that difference.

The examples are mathematical models. The opening line comes from the proposal that motivated this investigation. The proof names in the notes refer to the accompanying Lean edition. See `Capacity.perfect_finite_observer` and `Capacity.free_external_bit`.

## 2. What gets lost when we compress?

Suppose the world has four possible settings. Later we may be asked about either of two switches, so we need to distinguish 00, 01, 10 and 11. We have kept just one yes-or-no answer. Can one more person tell us everything else with one further answer?

| Saved answer | First switch on? | Both on? |
| --- | --- | --- |
| No | 00, 01 | 00, 01, 10 |
| Yes | 10, 11 | 11 |

In the first design we kept the position of the first switch. Our collaborator can tell us the second. In the second we recorded whether both switches were on. A “no” leaves three possibilities. Even someone who can see both switches has only two possible replies.

### What follows from finiteness

Count situations as different only if at least one relevant question has a different answer. Call the number of distinct answer patterns K. Count all the records the group can distinguish at decision time, including accessible notebooks, tools and messages. Call that number M.

**If K > M, some question must remain open in some situation.**

A report with B possible replies raises the capacity to at most M × B. The four settings show why that total can mislead. The collaborator must also distinguish the alternatives left behind **each particular record**.

This is a limit on a guarantee. A “yes” on the right identifies 11 perfectly. The capacity argument alone cannot tell us that we are uncertain here, now, about this particular question.

Two networks can therefore hold the same number of records and have quite different prospects for learning from the next person. It matters which distinctions their organization has preserved.

See `Capacity.some_gap`, `Capacity.group_bound`, `Capacity.local_bound` and `Four.local_codes`. The last result allows a different coding for each old record. A real observer may lack the access needed to implement it.

## 3. Can we run out of useful checks?

Suppose there are N possible situations. We have access to a pool of checks, perhaps infinitely many. Every situation fixes the result of every check. We can keep the answers and compare them freely. We want to preserve every distinction the entire pool could make.

**N possible situations need at most N − 1 checks.**

Start with all the situations in one group. Pick a check that separates two situations still grouped together. Keep the result and split each group according to the answer. Each useful check increases the number of groups by at least one. There can be at most N groups.

### Sometimes we need every one of them

A machine is working or has exactly one of three faults. Each specialist can test for just one fault. To certify that the machine is working, we need all three specialists.

| Situation | A tests | B tests | C tests |
| --- | --- | --- | --- |
| Working | No | No | No |
| Fault A | Yes | No | No |
| Fault B | No | Yes | No |
| Fault C | No | No | Yes |

If we skip the last specialist and both earlier tests are negative, a working machine and a machine with fault C look exactly alike. This is the worst case for four possible situations.

### What if every finite group fails?

For a given situation and question, there must then be **one alternative situation** with a different correct answer that no available check can distinguish from the actual one. The converse holds too. Recruiting more people who draw on the same pool can never close that gap.

`Catalogue.compression`, `Catalogue.all_needed` and `Catalogue.persistent_iff` concern exact distinctions. N counts complete situations, including anything that determines the test outcomes. New random draws, a changing environment or new methods can exceed this fixed catalogue. The proof does not give a procedure for discovering every available check.

## 4. What can survive every finite check?

Imagine an unbounded line of lamps. Each lamp may be on or off, in any combination. We can inspect any lamp we choose. Every reading is perfect, our entire record is preserved and we can decide where to look next after hearing everyone else.

> Are there lit lamps arbitrarily far along the line?

| Continuation | Previously checked lamps | Beyond all checks | Lit lamps arbitrarily far away? |
| --- | --- | --- | --- |
| A | Same readings | All off | No |
| B | Same readings | All on | Yes |

Take any completed finite investigation. Choose a position beyond all the lamps we inspected. Keep everything up to that position unchanged. Beyond it, turn every lamp off in one world and every lamp on in another.

Both worlds give exactly the same answers to every question we asked. Even our choices of where to look next would have been the same. Yet the answer to the question above is different.

### Why the assumptions matter

Here the **same question** stays open at every world after every finite investigation. We allowed every arrangement of lamps, and each observation depended on only a finite part of the arrangement. A law making the pattern repeat at a known interval could change the result completely.

We can still settle the state of any particular lamp by looking at it. That is a useful kind of progress. It also shows why the existence of an unanswered question, by itself, cannot establish that the next person can help answer it.

The alternative world can change as we look further. Any two different arrangements could be told apart by inspecting a lamp on which they differ. No single alternative has to fool every possible check.

`Inspection.persistent` covers all finite adaptive transcripts. `Inspection.finite_decision_iff` gives the local criterion. A finite record can settle a fact at this world precisely when some finite initial segment already fixes its answer there.

## 5. Could we all be wrong together?

Return to one finite question about the present. Is the lamp on? Three observers answer yes, yes and no. Everyone reports their judgment honestly. Imagine writing down who would have been right under each possible answer.

| Actual lamp | A says yes | B says yes | C says no |
| --- | --- | --- | --- |
| On | Right | Right | Mistaken |
| Off | Mistaken | Mistaken | Right |

The reports stay fixed. Only our explanation of them changes. In the first world C is mistaken. In the second, A and B are mistaken.

### An exact test for shared uncertainty

For any number of binary answers, reversing the truth forces us to reverse precisely who was right and who was wrong. There is only one possible pattern of errors that could explain these same reports under the opposite answer.

> The answer remains open exactly when that other explanation is still possible.

The word *possible* carries the argument. If we have independent grounds for ruling out two simultaneous mistakes, the second row is impossible. The majority settles the question even though any one of the three people could be wrong.

If each reader can be misled by the same outdated photograph, even unanimity can be compatible with either truth. The two explanations may have very different probabilities. Recounting the votes cannot rule one out.

A useful next move is to ask when the photograph was taken, or to send someone to look at the lamp.

The observers’ confidence is now itself a question for the group. What justifies our belief about which mistakes can happen together? That belief can be checked against cases where the truth later becomes available.

`Reports.mirror_iff` allows arbitrary restrictions on joint errors, including ones that depend on the truth. `Reports.three_can_know` checks the one-error guarantee. `Reports.still_open` applies only to conversations derived from the existing answers.

## 6. Who made the answer possible?

Suppose the lamp is behind a wall. A can compare it with a second lamp using a device that reports only “same” or “different”. B can make the same comparison between the second lamp and a third. C can look directly at the third lamp.

| Who | Observation |
| --- | --- |
| A | Lamps 1 and 2 differ |
| B | Lamps 2 and 3 match |
| C | Lamp 3 is on |

A says “different”. B says “same”. C sees that the third lamp is on. We can now work backwards. The second is on, so the first is off.

Remove C and we could switch all three lamps to their opposite states, keeping both comparisons unchanged. Remove B and we could reverse the first two lamps together. Remove A and we could reverse the first lamp alone.

### A problem with paying for immediate results

Whichever of the three goes first, they cannot settle the question. Whichever goes last appears to solve it. If we pay only the person who makes the final answer possible, everyone would have a reason to let someone else start.

This construction works for a chain of any length. More generally, an exact comparison network determines a lamp’s state if and only if there is a path of comparisons from that lamp to a direct reading. One new reading can therefore settle the state of a whole connected group.

> I may need you because you make it possible for somebody else to correct me.

This gives the group a reason to assess a proposed team as a whole. Immediate individual success would miss the contribution of the people who make the final check usable.

`Network.reach_iff`, `Network.one_more` and `Team.whole_team_iff` assume all lamp settings are possible and every delivered reading is exact. The result concerns the ability to settle this target. It makes no claim that partial reports never improve a forecast.

## 7. How much can the photograph tell us?

Suppose the photograph is equally likely to show the lamp on or off. In either case it matches the lamp now with probability 90%. Each reader interprets the photograph correctly 75% of the time. Their reading errors are independent given the image. They have no other information about the present.

| Unanimous yes readings | Lit in the photo | Lamp is on now |
| --- | --- | --- |
| 0 | 50.00% | 50.00% |
| 1 | 75.00% | 70.00% |
| 2 | 90.00% | 82.00% |
| 3 | 96.43% | 87.14% |
| 4 | 98.78% | 89.02% |
| 5 | 99.59% | 89.67% |
| 6 | 99.86% | 89.89% |

After six yes answers we are 99.86% sure the photograph shows a lit lamp. Our probability that the lamp is on now is 89.89%. Even a perfect reading of the photograph would leave the possibility that the lamp has changed.

### The limit on further learning

Let p be our current probability that the image shows a lit lamp. Let a and b be the probabilities that the lamp is on now if the image shows it on or off. Here a = 0.9 and b = 0.1. Our forecast for the lamp is p × a + (1 − p) × b.

Score each forecast by its squared distance from the eventual answer, coded as 0 or 1. The greatest possible reduction in expected error from more work on this image is

**p(1 − p)(a − b)²**

A perfect reading attains this bound. It holds for every finite sequence of further binary checks, even when later checks depend on earlier ones, provided that knowing the image makes those checks irrelevant to the lamp’s present state.

`Bridge.ceiling_bound` and `Bridge.sharp` prove the bound and its attainability. With a symmetric 10% mismatch, `Bridge.irreducible` gives a remaining expected squared error of at least 0.09. Discovering a time stamp that predicts change could break the premise.

## 8. When a less accurate observer wins

A reader working alone with this photograph gets the lamp’s present state right 70% of the time. The seventh person can look directly at the lamp from a distance. Her answer is correct only 60% of the time under either state, even after we account for what we have heard.

What should we do with one more opportunity to check? The table measures the expected reduction in squared forecast error. For legibility, one point is 0.0001 of that reduction.

| Prior yes votes | One more reader | Perfect image reading | One direct check |
| --- | --- | --- | --- |
| 0 | 400.00 | 1,600.00 | 100.00 |
| 1 | 240.00 | 1,200.00 | 71.01 |
| 2 | 61.71 | 576.00 | 35.44 |
| 3 | 9.68 | 220.41 | 20.54 |
| 4 | 1.22 | 77.10 | 15.66 |
| 5 | 0.14 | 26.12 | 14.08 |
| 6 | 0.02 | 8.76 | 13.56 |
| 7 | < 0.01 | 2.92 | 13.39 |

At three yes answers the direct check is already worth more than another reader. **At six it is worth more than perfect knowledge of the photograph.** Six is the first such point along the all-yes sequence for these rates. The inequality continues to hold as further yes answers accumulate.

### What does the seventh person change?

If she agrees, our probability that the lamp is on rises from 89.89% to 93.03%. If she disagrees, it falls to 85.57%. Either way, “on” remains the better guess. A decision scored only by whether we guessed on or off would miss the entire gain.

Suppose the direct check costs her 10 points and we pay 11 for doing it, whichever answer she brings. She gains one point. We gain an expected 2.56 points after paying her. At the same cost, even perfect access to the photograph would be too expensive.

There is a general reason for the crossover. As our knowledge of the common source approaches certainty, the most we can gain from it approaches zero. A separate check that retains its ability to distinguish truth from error can still help.

`Bridge.Example.threshold` proves the crossover for every length of the all-yes sequence. `Bridge.near_certainty` gives the general result for a fixed informative direct test and a shared source with symmetric residual error. Prices assume transferable benefits. The rates are illustrative.

## 9. What should we protect?

> If I can decide what you will tell me before you have looked, what do I gain by asking you to look?

Imagine giving the seventh person a better telescope while letting the six readers decide what she is allowed to report. If the answer that reaches us is the same whatever she sees, the value of improving her view disappears for us.

The risk begins earlier than outright censorship. We can give everyone different jobs, offices and names while training them all on the same record. We may get much better at interpreting that record. Who can still discover that it has gone out of date?

### A practical test for a new collaborator

Choose a question whose outcome can later be checked independently. Record the group’s probability before and after the new person reports. On fresh cases compare both forecasts with the eventual result. Include the occasions when everyone agreed.

Repeat the exercise with another reader of the old source at the same cost. Preserve the origin of each observation. If a team supplies a chain of checks, evaluate the team as well as each member. A performance measure based on how often a person changes the final answer would have rejected the seventh observer in our example.

### Where the argument ends

Our own uncertainty gives us a reason to seek verification. What gives us a reason to seek *you* is your ability to reach something we cannot readily check ourselves. That could change tomorrow. A new sensor, a new collaborator or a different question could change the value of the same relationship.

The economics concern the work of checking. They assign no price to a person’s worth. Nor do they prove that cooperation will maintain itself. We still have to make it possible for people to tell us what they found.

> Agree to pay for the check before you know the answer. Protect the person who brings it back.

The reporting result uses `heard_iff` and `already_known` from part III. The suggested field test and institutional choices are proposals. The proof package contains 92 new theorems and 48 earlier ones, checked with Lean 4.33.0.
