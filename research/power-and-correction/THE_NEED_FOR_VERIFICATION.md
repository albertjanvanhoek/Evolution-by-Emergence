# The need for verification

> **Note, D126 and D127.** This text was supplied by the author on 28 December 2026. It was written by an assistant from another model family ([D130](../../DIALOGUE.md)). It is the revised edition of part III and takes the place of an earlier one, *Independent collaborators*. It is kept as written below this note. It describes the package it came with. The modules in this repository, [Verification](../../formalization/cumulative-accessibility/CumulativeAccessibility/Verification.lean) and [IndependentCollaborators](../../formalization/cumulative-accessibility/CumulativeAccessibility/IndependentCollaborators.lean), keep its theorems and add to them. The [README](README.md#part-iii-independent-collaborators) says what was added, what was known before, and how to read this text.

*Power and correction III · Independent collaborators · Revised edition*

## 1. We can be wrong together

> I am uncertain, so I ask you to check. You agree with me. What have we learned?

It depends on how you came to agree.

Suppose I tell you it is noon. You look at the clock on the wall and confirm it. If I read that same clock, you may have caught a mistake in my reading. We have learned very little about whether the clock itself is right.

A third person looks at a different clock. Before we count that as another check, we need to know how the clocks were set. They might both have been set by me.

### What I need from you

I can look again. I can check my reasoning. You can find a mistake in an argument I have read a dozen times. Yet if two possible situations leave exactly the same record and require different answers, even perfect reasoning from that record has a limit. It must give the same answer in both situations. In at least one, it will be wrong.

That gives me a reason to seek another observation. It gives me a reason to seek **you** when your experience, tools or position let you make a check I cannot make for myself. And once I depend on your judgment, I have a reason to protect your freedom to tell me when I am wrong.

### Why the question stays open

Two people can settle a particular question. That says little about the assumptions that made the answer possible. To study persistent uncertainty, let us stay with just one claim and allow every observer to be fallible. Even if all messages arrive and everyone is honest, could the next observer still help?

The starting premise is fallibility. The proof makes it precise on the next page. It does not derive universal uncertainty from intelligence itself. See `Records.limit`, `Records.reprocessing` and `Records.two_can_settle` in the accompanying Lean source.

## 2. What if all three agree?

Start with two equally plausible answers to a yes-or-no question. Give each observer a separate check that returns the right answer three times out of four, whichever answer is true. In this example their errors are independent given the truth.

| Checks so far | Report from C | Probability the claim is true |
| --- | --- | --- |
| A and B say yes | Before asking C | 90% |
| A and B say yes | Independent yes | 96.4% |
| A and B say yes | Independent no | 75% |
| A and B say yes | C repeats A | 90% |

A and B both say yes. The probability that the claim is true is now 90%. If C agrees after checking independently, it rises to 96.4%. If C disagrees, it falls to 75%. Either way, yes remains the better guess. **C can improve our judgment without changing our answer.**

C’s dissent makes us less certain. That can be exactly what we needed. If C simply repeats A, the probability stays at 90%. Treating that echo as independent would make our estimate worse.

### A test for a useful contribution

Take everything the group already knows. Would C’s report be more likely if the claim were true than if it were false, or vice versa? If so, hearing it lowers the expected squared error of the group’s probability estimate. This remains true for correlated observers when we account for what has already been heard.

**Expected reduction in error = w(1 − w)(u − v)²**

In this example even a hundred unanimous reports are possible when the claim is false. As long as another informative check is available, it has positive expected value. Uncertainty alone cannot guarantee we will find one.

Here w is the probability of hearing yes, and u and v are the chances the claim is true after hearing yes and no. The formula assumes the conditional probabilities are correct. Every finite history leaves room for doubt if both truth values are possible initially and every report remains possible under either truth. See `finite_uncertainty`, `gain_iff` and `Example.same_verdict`.

## 3. What keeps a collaborator valuable?

> Today I can give you an answer. Tomorrow you may remember it perfectly and still need me to look again.

A report can enter our shared knowledge once. An independent observer can return to the world when it changes, test a new prediction or notice that an old assumption has stopped working. That ongoing capacity is what a group may have good reason to maintain.

### Can the next check pay for itself?

Consider the same observer as on the previous page. Give one point of value to one unit of reduction in expected squared error. The check costs 0.02 points. Its value depends on the evidence we already have.

| Situation | Expected gain | Cost | Net gain |
| --- | --- | --- | --- |
| A and B disagree | 0.06250 | 0.02 | +0.04250 |
| A and B agree | 0.00964 | 0.02 | −0.01036 |
| C repeats what A said | 0 | 0.02 | −0.02000 |

If the benefit exceeds the cost, the group can pay a fee that leaves both the group and the observer better off. They can agree on the fee before learning which answer the observer will bring. Paying only for agreement would give the observer a reason to hide a useful result.

There is a limit on a single question. Even perfect information can remove at most 0.25 units of expected squared error. Thirteen checks at 0.02 cost 0.26. On thirteen fresh, equally uncertain questions, however, one such check per question produces a total expected gain of 0.8125.

### The distinction that matters for power

A group can still need verification after it has ceased to need a particular report. And an observer may still be able to see an error after the group has made it impossible to say so. If the replies we allow are the same whatever the observer finds, we have destroyed the value of asking.

The model prices a service under a chosen objective. It makes no claim about a person’s worth. See `heard_iff`, `accounting`, `price_interval`, `Example.useful_but_costly` and `Example.renewed_work`.

## 4. When is a third observer worth training?

Let us isolate a second reason to support C. Even when two people can answer one narrow question together, they can lose the ability to check it. Here the measurements are exact and communication can fail.

A and B each see the setting of one device. Each needs to know the other setting. While their link works, they can identify both settings. Sometimes that link fails.

They can train C to observe independently whether the devices differ. C has no access to the individual readings. The comparison must come from the devices themselves. Computing it from the two messages after they arrive would fail precisely when needed.

| A sees | B sees | C observes | A infers B | B infers A |
| --- | --- | --- | --- | --- |
| 0 | 0 | Same | 0 | 0 |
| 0 | 1 | Different | 1 | 0 |
| 1 | 0 | Different | 0 | 1 |
| 1 | 1 | Same | 1 | 1 |

Take A’s perspective. If A sees 0, the first two rows look identical until C speaks. Across these four equally weighted cases, any decision based entirely on A’s own reading gets two right. With C’s comparison A gets all four right. The same holds for B.

### A collaboration nobody would finance alone

Give each partner three such sets of four decisions with the direct link unavailable. Each gains six correct predictions. Value one correct prediction at one transferable point. C’s training and service cost nine.

A and B each offer five points, conditional on all three accepting. A and B each gain six and pay five. C receives ten and spends nine. **All three are one point better off.** Each strictly prefers to accept when the others accept.

In general each partner gains two points per set of four cases. If both have at least one set, a fee split making all three strictly better off exists exactly when their combined gain covers C’s cost plus three points. With whole points, that leaves at least one for each participant.

The agreement is voluntary and binding once accepted. If everyone declines, one person alone cannot start it. The model establishes a strict equilibrium at joint acceptance and leaves the coordination problem open. See `Training.cofinance_iff` and `Training.no_start`.

## 5. What does another voice add?

In the device example, C protects against failure. To see which failures a group can survive, compare two possible worlds that require different answers. Count how many independently controlled reports would differ between them.

Now take the smallest such count over all the relevant pairs of worlds. Call it D. This is the minimum number of witnesses to a difference that matters for this task.

**D > r + 2f**

This condition is necessary and sufficient for guaranteed recovery when up to r reports can be missing and up to f of the remaining reports can be false. The listener knows which reports are missing. A controller can change its entire report at once.

### Why does a false report count twice?

A missing report removes one distinction. With a possible lie, the listener has to consider two explanations for the same transcript. One person might be lying in the first world and someone else in the second. The proof constructs a transcript compatible with both whenever the bound fails.

| Independent reports | D | One missing | One false |
| --- | --- | --- | --- |
| A and B | 1 | Fails | Fails |
| Add C’s comparison | 2 | Works | Fails |
| Also repeat A’s reading | 2 | Works | Fails |
| Also repeat B’s reading | 3 | Works | Works |

The fourth observer repeats A’s measurement independently. That helps in some cases. Two worlds can still differ only in B’s setting, so the weakest distinction stays at two. An independent repeat of B’s reading closes the remaining gap.

Here independence concerns control. Two sensors can measure exactly the same thing and have different owners. The model puts a bound on the number of faulty reports and makes no statistical assumption about their errors.

Here the task is to recover both settings. A new voice raises D exactly when it distinguishes every relevant pair currently at the minimum. The proof allows arbitrary report contents and tasks. See `Evidence.recovery_iff`, `Evidence.new_member` and `Pair.five`.

## 6. Who can stop a correction?

Keep the same three measurements. A and B report their settings, and C reports whether they differ. Compare two ways of getting these reports to a fourth person who must decide what happened.

| Topology | Paths per source | What one closure can do |
| --- | --- | --- |
| Shared relay | One | Block every report |
| Independent relays | Two | Block at most one source |

In the first design one relay can cut off every report. In the second, each source can send by either route. If a relay closes, the other carries all three reports. If a source goes silent, the other two still determine both settings.

### A reason to pay for someone else’s independence

Suppose the listener earns a premium only for a service that can always recover the two settings after any single closure. Paying for the extra route improves the listener’s own return exactly when the premium exceeds the price. Here the reward for reliability is assumed. The first example derived a gain from correct predictions.

A similar problem arises through ownership. Put A’s measurement and C’s comparison under the same controller. One withdrawal can now leave B’s reading alone. A listener who sees only B’s setting cannot reconstruct A’s.

The test applies from each listener’s position. A colleague may be able to correct my error even when every route for me to correct theirs passes through a single gate. Mutual access has to be checked in both directions.

A route is a list of permissions. Any one controller on it can stop delivery. Relays cannot forge reports. The listener can identify available sources and is outside the failure set. Two lines sharing one gate still depend on that gate. See `Routes.one_closure_iff`, `Routes.dual_works` and `Evidence.merge_exact`.

## 7. What can the strongest still learn?

Change the task. This time there are 144 distinct, equally valuable facts to learn in each round. Divide the observations among specialists. Each sees a different part and can share it directly with every other member. We now count how many facts remain available after one withdrawal.

| Allocation | Largest holding | Facts retained |
| --- | --- | --- |
| 72 + 72 | 72 | 72 |
| 72 + 36 + 36 | 72 | 72 |
| 48 + 48 + 48 | 48 | 96 |
| 36 + 36 + 36 + 36 | 36 | 108 |

Splitting just one of two equal blocs creates a third member. The other bloc still controls half the facts. Distributing the same observations evenly among three reduces the largest possible loss from 72 to 48.

### Two questions have the same answer

How much survives if any one member withdraws? How much can the member who knows the most still learn from the others? With M distinct facts and a largest holding of L, both answers equal **M − L**. Everyone strictly prefers access to working alone if the individual price is below that amount and everyone else participates.

With n active members, at least one must control the total divided by n, rounded up. Giving every member either the rounded-down or rounded-up share attains that lower bound.

For example, set the price of access to the other members’ reports at 80. The largest member in the uneven three-person team can learn only 72 new facts and would decline. In the equal three-person team, each can learn 96 and would accept.

This identity relies on fresh, non-overlapping observations with equal value. Repeated observations, complementary clues and correlations can change it. The broader test on page 5 still applies to exact recovery. See `Specialists.retained_iff`, `Specialists.participation_iff` and `Specialists.attainable`.

## 8. When should units get smaller?

Let each autonomous unit cost c points to maintain per round. Keep the 144 observations fixed and maximize what remains after the largest possible single withdrawal and the total maintenance bill. For each possible number of units we use the best allocation. A lower loss is better.

**loss = largest holding + c × number of units**

| Cost per unit | Best count | Largest holding | Net value |
| --- | --- | --- | --- |
| 25 | 2 | 72 | 22 |
| 16 | 3 | 48 | 48 |
| 9 | 4 | 36 | 72 |
| 4 | 6 | 24 | 96 |
| 1 | 12 | 12 | 120 |
| 0 | 144 | 1 | 143 |

The optimum moves from three units to four and then six as the price falls. At price one, twelve units of twelve are optimal. These comparisons include all counts from one through 144 and allow unequal allocations.

### An exact scaling result

Whenever M = c × n² for positive integers c and n, exactly n units minimize loss. At those points a fourfold reduction in cost doubles the preferred number of units and halves their size. Between those points, rounding matters.

More generally, if only the common cost per unit falls, the optimal count can rise or stay the same. This holds even with additional coordination costs if their schedule stays fixed. A high integration cost can keep the optimum unchanged all the way to zero unit cost.

The example treats each independent owner as one unit. Prices measure overhead in units of evidence value. The objective requires at least one unit and prices a worst case. See `Specialists.square_optimum`, `Specialists.cheaper_means_at_least_as_many` and `Specialists.plateau`.

## 9. Can a fourth partner weaken the pact?

Four equal specialists preserve more evidence after a withdrawal than three. Each individual now supplies less. What happens if a partner exploits a disclosure and only the person harmed can respond?

Suppose verified misuse earns 36 points now. Those responding withhold their next contribution from the offender for one round. Everyone else can keep exchanging observations. A future point is worth 0.9 points today.

| Equal division | Responders | Future loss today | Payoff from misuse |
| --- | --- | --- | --- |
| 3 units of 48 | One | 43.2 | −7.2 |
| 4 units of 36 | One | 32.4 | +3.6 |
| 4 units of 36 | Two | 64.8 | −28.8 |

With three members the immediate gain is smaller than the future loss. With four it is larger. Having one more member back the affected person reverses the incentive. Alternatively, if misuse can earn at most half the value of the victim’s next report, a response from the victim alone suffices at this discount rate.

### The design changes the optimum

With a unit price of nine and a fixed bonus of 36, four specialists are optimal on evidence and cost alone. If only the person harmed can respond, **no division among four or more members** can deter every misuse in this example. Three equal specialists are then optimal. Two responders can sustain the four-person design.

The comparison assumes verified misuse, a binding one-round response and fresh information that cannot be obtained elsewhere. Lean checks every finite sequence of deviations including the final settlement. It leaves open how partners verify abuse and why they would commit to the response. A correction or an honest mistake never triggers it.

> I need you to be able to check my conclusions. In a larger network I may also need to help you stay free to check someone else’s.

See `Incentives.stable_iff` and `Incentives.constrained_optimum`. The new foundation contains 48 theorems. Together with the three earlier files, the package includes 268 named theorems checked in Lean 4.33.0.
