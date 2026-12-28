# Power and correction III

## Independent collaborators

> **Note, D126.** This text was supplied by the author on 28 December 2026, who has not said who wrote it. It is kept as written below this note. It describes the package it came with, which has 70 new theorems. The [module in this repository](../../formalization/cumulative-accessibility/CumulativeAccessibility/IndependentCollaborators.lean) keeps those and adds ten. The [README](README.md#part-iii-independent-collaborators) says what was added, what was known before, and how to read this text.

## 1. Why would two train a third?

> If the two of us can already work out the truth together, why would either of us pay for a third opinion?

A and B each see the setting of one device. Each needs to know the other setting. When they can exchange readings, both know the full state. Sometimes the link between them fails.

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

## 2. What does another voice add?

C added no information about the settings when the original link worked. C changed which failures the partnership could survive. To measure that contribution, compare two possible worlds that require different answers. Count how many independently controlled reports would differ between them.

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

Independence here concerns who can alter a report. Two sensors can measure exactly the same thing and still have different owners. The model makes no assumption that measurement errors are statistically independent.

Here the task is to recover both settings. A new voice raises D exactly when it distinguishes every relevant pair currently at the minimum. The proof allows arbitrary report contents and tasks. See `Evidence.recovery_iff`, `Evidence.new_member` and `Pair.five`.

## 3. Who can stop a correction?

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

## 4. What can the strongest still learn?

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

This identity relies on fresh, non-overlapping observations with equal value. Repeated observations, complementary clues and correlations can change it. The broader test on page 2 still applies to exact recovery. See `Specialists.retained_iff`, `Specialists.participation_iff` and `Specialists.attainable`.

## 5. When should units get smaller?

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

## 6. Can a fourth partner weaken the pact?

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

> The design challenge is to reduce what any one person can take away while preserving what each can contribute to the others.

See `Incentives.stable_iff`, `Incentives.constrained_optimum` and `Incentives.limited_exposure`. The package contains 70 new theorems checked in Lean 4.33.0, the earlier proofs, the design data and independent numerical tests.
