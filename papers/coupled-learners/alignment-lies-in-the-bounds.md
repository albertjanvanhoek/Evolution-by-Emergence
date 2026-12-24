# Alignment lies in the bounds: conversation, changing worlds and second-order learning in coupled learners

Draft manuscript, part 2 of 2 · 24 December 2026, corrected after an outside review the same day · \[AUTHOR: names, affiliations, contributions\]

## Abstract

Two learners that affect each other will make errors about each other, in a world that keeps changing. We ask what it means for them to be aligned. A companion paper shows that a pair in which harm accumulates and accounts of the other justify further harm needs two corrective behaviours: acknowledgement and revision. Here we ask whether learners can restore these behaviours by talking, and what remains stable when circumstances change.

In a minimal model, talking about the pattern restores a pair only if both respond, and only within a limited time. The window is longer when the meaning of a signal was agreed beforehand. We define alignment by the bounds within which a pair moves, not by the content on which it agrees, and prove that a pair stable in the worst case stays within its bounds along any path. In simulated worlds that become much harder, pairs that revise their bounds and pass them on keep up. A strict fixed agreement does better while the world stays within its range.

Each element has relatives in existing literature. The contribution is to connect them in one model of a pair. The results are mathematical and simulated, not empirical.

## Introduction

Alignment is often described as agreement: two parties want the same, or one adopts the values of the other. In a changing world, such agreement expires. What was right yesterday may be wrong today.

This paper takes a different starting point. Two learners remain aligned if they can keep correcting each other while everything else moves. We split this into four questions, each of which has its own literature.

| Question | Where it is studied | What is known | What we add |
| --- | --- | --- | --- |
| Can talking restore a failing pair? | Conversation analysis | Repair is frequent and takes similar forms across languages ([Dingemanse et al. 2015](https://doi.org/10.1371/journal.pone.0136100)) | A time limit after which repair no longer prevents a break |
| Why does the same message stop working? | Models of source reliability | Different trust in sources can drive beliefs apart when evidence is mixed ([Henderson and Gebharter 2021](https://doi.org/10.1007/s11229-021-03244-y)) | The account to be corrected also sets the weight of the correction |
| What stays stable in a changing world? | Viability and resilience | Persistence can be defined by staying within constraints ([Martin 2004](https://www.ecologyandsociety.org/vol9/iss2/art8/)) | Bounds derived for a pair of learners, with the room to move they leave |
| Who sets the bounds, and how do they last? | Organisational learning, institutions, cultural evolution | People can change governing rules, and rules can evolve ([Argyris 1976](https://doi.org/10.2307/2391848), [Ostrom 2014](https://doi.org/10.1007/s10818-013-9154-8), neither read in full) | Revising and passing on compared within one model |

The closest relative deserves separate mention. [Walker et al. 2004](https://www.ecologyandsociety.org/vol9/iss2/art5/) distinguish how far a system can change before it cannot recover, how close it is to a threshold, and the capacity of its actors to move thresholds. They call the last one adaptability. Our second-order learning is adaptability in this sense, applied to a pair of learners. We do not claim it as a new concept. Treating alignment as a region rather than a point is not new either: [Sufficient alignment](../sufficient-alignment/README.md) does so for networks. We compute explicit bounds for a pair.

In research on AI, a review of more than 400 papers argues that alignment between people and machines should be seen as mutual and changing over time ([Shen et al. 2024](https://doi.org/10.48550/arXiv.2406.09264), not read in full). In a simple game, a machine has reason to let a person switch it off as long as it is uncertain about what the person wants ([Hadfield-Menell et al. 2016](https://doi.org/10.48550/arXiv.1611.08219)). We add a dynamical question: how long does a pair remain correctable once errors accumulate?

## Model

The model is taken from the companion paper ([*What is missing when two learners fail*](what-is-missing-when-two-learners-fail.md)). Each person *i* has two stocks. The **backlog** P is harm done by *i* that has not been repaired. The **account** V is the part of *i*’s adverse story about the other that evidence does not support. A justified warning does not belong in V.

Person *i* first adds a small incident b and an act licensed by the account:

```math
X_i = P_i + b + k V_i
```

Part of the harm is acknowledged and repaired (α), and part of the account is revised (ρ):

```math
P_i' = (1-\alpha_i)\, X_i
```

```math
V_i' = (1-\rho_i)\,\bigl[\,u V_i + (1+q)\, X_i + h k V_j\,\bigr]
```

Here k is how strongly the account permits harmful acts, u how much of it carries over, q the extra account from expecting the other to be angry, and h the response to the other’s acts. The burden is P + V. The relationship breaks when either burden exceeds K. We use k = 0.3, u = 0.5, q = 0.2, h = 0.3, b = 0.05 and K = 20. These values are illustrative.

Without acknowledgement and revision the burden grows by a factor of 1.576 per step and the pair breaks at step 11. If both levels are equal for both people, the pair is stable above a critical level of 0.365. Neither person can meet the other’s minimum. The equation for V lets repaired harm still feed the account. The companion paper shows that thresholds change when it does not, and the results here have not been recomputed for that case.

## Talking about the pattern

### A minimal model of conversation

Both people start without either behaviour. From a chosen step onwards they discuss the pattern. If a person’s own backlog has grown since the previous step, their acknowledgement rises. If their own account has grown, their revision rises. Each increase closes a fixed share of the distance to 1, the learning rate.

We compare two forms of the same message:

- **A discounted message** comes from the other person and is judged through the account. Its effect is divided by 1 + V, so the heavier the account, the less gets through.
- **An agreed signal** has a meaning that both accepted in advance, such as a shared record or a rule for when to pause. It is not discounted.

The message says only: *this is growing on your side*.

### The time in which talking helps

| Learning rate | Latest effective start, discounted message | Latest effective start, agreed signal |
| --- | --- | --- |
| 0.1 | Step 3 | Step 8 |
| 0.2 | Step 5 | Step 9 |
| 0.4 | Step 7 | Step 10 |

1. **Talking works, within a window.** The behaviours rise until the stocks stop growing, and no further. The pair finds a sufficient level without being told what it is.
2. **The window closes from the inside.** The account that needs correcting also decides how much weight the correction receives. The later the same message comes, the less it achieves.
3. **Agreement beforehand keeps the window open longer.** The meaning of the signal is fixed before the conflict, so the account cannot redefine it.
4. **One learner is not enough.** If only person 2 responds, the relationship breaks at step 11 even when the conversation starts at step 1.

![Two panels showing burden over time under different conversations and the latest effective start by learning rate](figures/bounds-1-conversation.png)

Figure 1. Talking about the pattern restores the pair if both respond in time. (a) Larger personal burden at learning rate 0.2. (b) Latest step at which a conversation can start and still prevent a break; 0 means that no start is early enough. Paths are deterministic.

That an agreed signal is not discounted at all is an assumption. In practice, a heavy account may also undermine earlier agreements.

The window coincides with the period in which little seems wrong. At step 5 the burden is 1.8, or 9% of the breaking point. The growth of the burden is therefore a better warning than its size.

Everyday conversation offers a useful contrast. In 12 languages, people signalled trouble in understanding about once every 1.4 minutes, and the repair took about as long as the turn being repaired ([Dingemanse et al. 2015](https://doi.org/10.1371/journal.pone.0136100)). Those repairs concern hearing and understanding, among family and friends. They show that people can correct each other often and cheaply. Our model concerns what happens when that stops working.

## Alignment lies in the bounds, not in the content

We define alignment as follows: **two learners are aligned when, whatever their current positions, the burden between them stays within what both can bear and both can still be corrected.**

Alignment in this sense resembles a dance. The partners keep moving, no position is final, and what lasts is that each movement leaves room for the next.

### Any path within the bounds stays within the bounds

**Result.** Let incidents and licensing gains vary arbitrarily from step to step, between zero and fixed maxima. If the pair is stable at those maxima, its burden never exceeds the equilibrium burden that belongs to them, provided its stocks start below that equilibrium.

**Proof.** Write a step as x’ = Ax + c, and let B and d be the values of A and c at the maxima. All entries are nonnegative, so A is at most B and c is at most d, entry by entry. If x is at most y in every stock, then Ax + c is at most By + d. Let y be the equilibrium at the maxima, so that y = By + d. A path that starts at or below y therefore stays at or below y at every step. ∎

The result says nothing about which path is taken. Conflict, surprise and changing views are all allowed. With k at most 0.3 and K = 20, the largest incident that can recur at every step without breaking the pair is:

| Level of both behaviours | Largest sustainable incident per step |
| --- | --- |
| 0.30 | None: the pair fails even with minimal incidents |
| 0.37 | 0.10 |
| 0.40 | 0.77 |
| 0.50 | 3.62 |
| 0.60 | 8.00 |
| 0.70 | 15.43 |

More acknowledgement and revision do not make a pair more alike. They give it more room to move. In 2,000 simulated changing worlds at level 0.5, with incidents up to 3.62, no pair broke. At level 0.3, with incidents of at most 0.05, 555 of 2,000 broke within 500 steps.

This room corresponds to what resilience research calls latitude, the change a system can undergo before it can no longer recover. The definition by constraints follows viability theory, which asks whether a system can stay within a set of acceptable states rather than how fast it returns to a point ([Martin 2004](https://www.ecologyandsociety.org/vol9/iss2/art8/)). Our proof is simpler than that theory requires, because larger inputs can only ever increase the stocks.

### Alignment is not agreement

Two learners can disagree about many things and remain aligned. They can also agree on everything and be misaligned, if neither could correct the other when circumstances change.

Bounds are not entirely free of content. The pair must share some rule for what counts as evidence, since otherwise revision has no meaning. A change that exceeds the maxima, such as a crisis or a sudden loss, can push out a pair that was aligned before.

## Second-order learning: the bounds can be discussed too

| Level | What changes | Example |
| --- | --- | --- |
| First order | Positions within the bounds | Repairing a harm, revising a view of the other |
| Second order | The bounds and the means of correction | Agreeing on a new signal, a different limit, or what counts as evidence |

Organisational research makes a similar distinction between correcting errors under given rules and questioning the rules themselves ([Argyris 1976](https://doi.org/10.2307/2391848), not read in full).

**One bound cannot be given up freely.** A pair may revise any rule, provided the revision leaves later revision possible. If it abolishes correction itself, no further step from within the pair can restore it. This is an argument, not a simulated result.

The behaviours in this paper are best described by verbs: acknowledging, revising, telling, listening, agreeing on signals. They name both how two learners learn from each other and how they maintain their relationship. In a coupled pair, these are the same activity. Earlier work proposes ten verbs of learning ([Ten Verbs Hypothesis](../../research/ten-verbs-hypothesis/README.md)); how the behaviours here map onto them is open.

### Can pairs that revise their bounds follow a changing world?

Every pair has an agreement with two parts: a limit, the burden above which a person acts, and a reaction, how strongly acknowledgement and revision then rise. Acting costs effort, so both behaviours decline slowly when nothing prompts them.

- **Fixed** pairs keep their agreement. One version was fitted to the first world, as the cheapest agreement with almost no breaks there. A **strict** version acts ten times earlier.
- **Revising** pairs review their agreement every 50 steps. After a period with a high burden they lower the limit and react more strongly. After a calm period they relax both slightly.
- When a pair breaks, a new pair takes its place. It starts with the original agreement, or, if agreements are **passed on**, with a slightly varied copy from another pair.

| Agreement | Breaks, harder world | Breaks, much harder world | Breaks, calm then harder | Effort, harder world |
| --- | --- | --- | --- | --- |
| Fixed, fitted to the first world | 26.3 | 113.3 | 46.5 | 0.35 |
| Fixed, strict | 0.0 | 11.7 | 0.0 | 0.50 |
| Changed at random | 17.3 | 64.4 | 20.9 | 0.45 |
| Only person 2 revises | 16.3 | 99.8 | 35.1 | 0.61 |
| Both revise | 2.4 | 44.7 | 15.0 | 0.40 |
| Both revise and pass on | 0.3 | 1.9 | 1.4 | 0.41 |

Breaks are per 1,000 pairs per step, over the last quarter of the period or, in the third world, over the final third. Effort is the mean level of both behaviours over the whole period.

1. **A strict fixed agreement can be better, as long as the world stays within what it can handle.** In two of the three worlds it prevented every break, at higher effort. It was chosen with hindsight, which real pairs do not have.
2. **Beyond that range, only revision with passing on keeps up.** In the much harder world, the strict agreement begins to fail and continues to worsen, while the break rate of pairs that revise and pass on levels off.
3. **Passing on matters as much as revising.** Without it, every new pair has to rediscover what earlier pairs learned, and many break before they do. This agrees with a model of cumulative culture in which the fidelity of transmission mattered more than new invention ([Lewis and Laland 2012](https://doi.org/10.1098/rstb.2012.0119), not read in full).
4. **In this simulation, revision has to come from both sides.** That is not a general law. Where the other person keeps taking part and only a shared code has to be relearned, one person’s adaptation could be enough. Here, if only person 2 revises, breaks fall only moderately, and person 2 carries most of the effort (0.82 against 0.37 for person 1 in the harder world).

![Two panels showing break rates over time for fixed and revised agreements in two changing worlds](figures/bounds-2-second-order.png)

Figure 2. When the world moves beyond earlier agreements, pairs that revise and pass on keep up. (a) The highest licensing gain rises steadily from 0.3 to 2. (b) It stays at 0.1 for 4,000 steps and then becomes 0.9. Lines are means of five runs with 1,000 pairs each; bands run from the lowest to the highest run. The vertical scale is linear below 0.1.

Second-order learning is thus not free and not always superior. Its value lies in worlds that move beyond what earlier agreements were made for.

## People and machines

The argument uses only errors, stored consequences, a model of the other and mutual influence. A person and an adaptive AI system may have functional counterparts of all four. A system can leave the effects of its mistakes unaddressed and can hold an inaccurate model of its user. So can the user of the system. This does not require that the system feels guilt or has an inner life.

If the structure applies, four design implications follow:

- Correction must remain possible in both directions. Adapting only one side cannot meet the other side’s minimum.
- Signals for error should be agreed before they are needed, and should not pass through the model that they are meant to correct.
- The growth of unresolved errors should be monitored, not only the number of recent ones.
- What one pair learns about its bounds should be available to the next.

None of this is an argument for machines to resist human correction. It implies the opposite, because a system that does not respond to correction cannot be relied on to meet its own minimum. The two sides also differ in power, accountability and what they can lose, and the model does not represent those differences.

## What would count against this

| Claim | Observation that would count against it |
| --- | --- |
| Talking helps within a window | Late conversations are as effective as early ones at equal effort |
| The account sets the weight of correction | The same message has equal effect regardless of the receiver’s view of the sender |
| Prior agreement lengthens the window | Pairs with agreed signals recover no more often than pairs without |
| Alignment lies in bounds | Lasting pairs are better predicted by agreement on content than by mutual correction |
| Passing on matters | New pairs that receive earlier agreements do no better in harder conditions |

The fourth test is the most direct. It requires measuring agreement and correction separately, in many pairs, before the outcome is known. Dated public records of collaboration are better suited to this than private relationships.

## Limitations

The rules for conversation and revision were chosen, not derived, and their settings were not optimised. Correction is assumed to be well aimed: a growing stock is recognised as such. In real conflicts, whether an account is unsupported is often the core of the dispute. An existing model of source reliability finds that distrust reduces the weight of evidence but does not reverse its direction ([Henderson and Gebharter 2021](https://doi.org/10.1007/s11229-021-03244-y)). Our discount behaves the same way. If messages from a distrusted person count as evidence against them, the window would close sooner.

We also tried to simulate the loss of the ability to revise, by letting it wear away in calm periods. It hardly wore away in the worlds we used, so this test is uninformative.

## Methods

**Conversation.** Levels start at 0. After each step from the chosen start, α increases by ηs(1 − α) if the person’s own P has grown, and ρ by ηs(1 − ρ) if their own V has grown, where η is the learning rate. For an agreed signal s = 1. For a discounted message s = 1/(1 + V/w), with w = 1. The latest effective start is the last step from which the pair does not break within 400 steps. Values of w between 0.5 and 3 gave discounted windows between steps 2 and 8, always shorter than the agreed one.

**Changing worlds.** The largest sustainable incident is K divided by the equilibrium burden per unit of incident at k = 0.3. In the simulations, each person’s incident size and licensing gain were drawn uniformly between zero and their maxima, and redrawn with probability 0.1 per step. We ran 2,000 pairs for 500 steps per setting, starting from zero.

**Second-order learning.** We simulated 1,000 pairs for 6,000 steps in five runs per rule. Each pair’s licensing gain is redrawn with probability 1/150 per step, uniformly between 0.05 and a maximum. That maximum rises from 0.3 to 0.9 (harder), from 0.3 to 2 (much harder), or stays at 0.1 for 4,000 steps and then becomes 0.9 (calm, then harder). Incidents are exponential with mean 0.05. When a person’s burden exceeds their limit θ, α and ρ each rise by η(1 − level)/(1 + V/3). Both fall by 0.002 per step. Pairs start with θ = 5 and η = 0.2; the strict agreement has θ = 0.5 and η = 0.1. At a review, if the peak burden exceeded 5, θ is multiplied by 0.7 and η by 1.3 (at most 0.8). If the peak stayed below 1, θ is multiplied by 1.1 and η by 0.95. Random change uses the same upward factors and their inverses, with equal probability. Passed-on values vary with a log standard deviation of 0.1. A first version of the random control drifted towards strictness and was replaced by this neutral one.

**Literature.** Sources were found by targeted search, not a systematic review. “Not read in full” means that only an abstract or bibliographic record was consulted. These must be read before submission.

**Data and ethics.** No personal records were collected or analysed. \[AUTHOR: confirm ethics requirements, funding, competing interests, AI-use statement and target journal.\] The code is in [code/](code/reproduce.py).

## References

- Argyris C. Single-loop and double-loop models in research on decision making. *Adm Sci Q* 1976;21(3):363. [doi:10.2307/2391848](https://doi.org/10.2307/2391848) (not read in full)
- Dingemanse M, Roberts SG, Baranova J, et al. Universal principles in the repair of communication problems. *PLoS One* 2015;10(9):e0136100. [doi:10.1371/journal.pone.0136100](https://doi.org/10.1371/journal.pone.0136100)
- Hadfield-Menell D, Dragan A, Abbeel P, Russell S. The off-switch game. arXiv 2016. [arXiv:1611.08219](https://doi.org/10.48550/arXiv.1611.08219)
- Henderson L, Gebharter A. The role of source reliability in belief polarisation. *Synthese* 2021;199(3–4):10253–10276. [doi:10.1007/s11229-021-03244-y](https://doi.org/10.1007/s11229-021-03244-y)
- Lewis HM, Laland KN. Transmission fidelity is the key to the build-up of cumulative culture. *Philos Trans R Soc B* 2012;367(1599):2171–2180. [doi:10.1098/rstb.2012.0119](https://doi.org/10.1098/rstb.2012.0119) (not read in full)
- Martin S. The cost of restoration as a way of defining resilience: a viability approach applied to a model of lake eutrophication. *Ecol Soc* 2004;9(2):8. [Article](https://www.ecologyandsociety.org/vol9/iss2/art8/)
- Ostrom E. Do institutions for collective action evolve? *J Bioecon* 2014;16(1):3–30. [doi:10.1007/s10818-013-9154-8](https://doi.org/10.1007/s10818-013-9154-8) (not read in full)
- Shen H, Knearem T, Ghosh R, et al. Position: towards bidirectional human–AI alignment. arXiv 2024. [arXiv:2406.09264](https://doi.org/10.48550/arXiv.2406.09264) (not read in full)
- Walker B, Holling CS, Carpenter SR, Kinzig A. Resilience, adaptability and transformability in social–ecological systems. *Ecol Soc* 2004;9(2):5. [Article](https://www.ecologyandsociety.org/vol9/iss2/art5/)
- Companion paper: [*What is missing when two learners fail*](what-is-missing-when-two-learners-fail.md), draft of 24 December 2026.
