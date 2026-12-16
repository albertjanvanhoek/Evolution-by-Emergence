# Can local cooperation evolve under selection for survival?

D89 · 16 December 2026 · A finite model of two interdependent partners

Imagine two partners sharing ten units of reserves. Both must rebuild
themselves each round. Each can do work that enables the other to draw
resources from outside. The pair fails if either partner falls short.
Should the partner holding six give one to the partner holding four?

**The same transfer can help or hurt, depending on how a partner uses
its reserves.** In this model, changing two entries in A's rule reverses
the effect even when we hold the resources, B's behaviour and every
future loss fixed across comparisons. This was an exploratory finding.

![Giving A one unit lowers 48-round survival from 42.80% to 38.24% under 0211 and raises it from 49.45% to 52.48% under 0202.](transfer.svg)

[What made the first exchange possible?](ORIGIN.md) · [Original plan](PLAN.md) · [State and copying follow-up](FOLLOWUP.md) ·
[Redistribution plan](ALLOCATION.md) · [Derivations and checks](METHODS.md)

## Why the outcome changes

A stores at most five units and B eight. In every round an external loss
may remove a unit from one partner. Each then pays one for replacement
and chooses how much effort to spend using only its own remaining stock.
Both pay before receiving. A unit of effort lets the other harvest two.
Two together let the other harvest five. The four digits in A's rule
give its effort at stocks 2, 3, 4 and 5. At one both must rest. B always
works one when it can in the pairs below.

| A's stock after a loss decision | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|
| Ancestor `1111` | 1 | 1 | 1 | 1 |
| Best reachable by single improvements `0211` | 0 | 2 | 1 | 1 |
| Best of all 15,360 pairs `0202` | 0 | 2 | 0 | 2 |

Watch the first round with no loss. Under `0211` either split simply
repeats. A loss at A from 4–6 takes A straight to three, triggering a
double effort. The same loss from 5–5 leaves A at four, still working
singly. Under `0202`, starting at 5–5 immediately activates two units
and the pair reaches 4–8. Starting at 4–6, A rests and the pair reaches
5–4. A unit can change **which action is available under the rule**, as
well as how much protection the holder has. These traces illustrate the
mechanism. The probabilities include every continuation.

The [matched calculation](data/matched.csv) replays each future twice.
Under `0211` the transfer saves the pair in 5.93% of histories and costs
it survival in 10.49%. Under `0202` these numbers are 10.46% and 7.43%.
The reversal holds for all nine combinations of 24, 48 or 96 rounds
and total loss risk 1/16, 1/4 or 1/2 per round. These are sensitivity
checks on one selected example. The example came from the follow-up,
after inspecting the original results.

## What selection actually found

[The previous study](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/185)
supplied a productive exchange schedule. Here, we let **survival alone**
decide whether a proposed change to either partner's rule is retained.
The partners inherit their rules together. Cooperation is already present
in the ancestor. The question is whether more elaborate organisation
arises from it. We assume no cost for the tables or for trying a change.

In the primary test each round brings no loss with probability 6/8,
a unit lost by A with probability 1/8, or a unit lost by B with probability
1/8. Start each evaluation full and compare exact 48-round survival.

| Pair or decision rule | Joint survival | Repeating action period from full, losses off |
|---|---:|---:|
| Constant exchange when able, `1111` | 11.397% | 1 |
| First accepted change, `1211` | 11.784% | 1 |
| Best reached by single improvements, `0211` | 52.105% | 1 |
| Unique best local rule pair, `0202` | 53.515% | 2 |
| Maximum calm output from #185, `0004` | 0.000306% | 4 |
| Planner with both stocks and time left | 94.179% | Time-dependent |

* **The optimum alternates, but ordinary selection never gets there.**
  Exactly three pairs are accessible from the ancestor by single edits
  that never reduce survival, even allowing exact ties. The path ends
  at `0211`. The best escape by single edits goes through `0212` at
  46.781%. Even with arbitrary detours it takes a loss of at least
  5.324 percentage points in one step to reach `0202` from `0211`.
* **Only A needs to change.** B keeps the ancestral table in the unique
  optimum. Both functions remain indispensable for long operation.
  Requiring both partners to change would have missed the result.
* **The planned test for longer routines during selection failed.**
  After 64 proposals, strict and tie-allowing selection each average
  47.933% survival and put zero probability on a longer routine after
  refilling. Random changes average 0.212% survival but yield 4.970%
  longer routines. The optimum itself is constant at 24 rounds or at
  48 rounds with the lowest risk. Proportional returns remove the
  primary benefit of changing the ancestor. [All controls](data/comparisons.csv)

## What the reset erased

Keep `0211` fixed. Hit A twice, then stop losses. The pair now alternates
between reserves (2, 8) and (3, 6), producing half a surplus unit per
round on average. Hit B twice instead and the pair stays at (5, 6)
with no surplus. No rule changed. The stores carry information about
the past. There is no learning during a lifetime here.

Among `0211` survivors at round 48, **96.78%** settle into alternation
if losses stop and the stores are left untouched. That is **50.43% of
all starts**. Another 2.03% of survivors subsequently fail even without
further losses. Refill both partners and none alternate. If losses
continue, the same refill raises next-48 survival from 34.16% to 52.10%.
The longer routine can be a response to depleted reserves. Its presence
alone tells us little about the safety of the system. [Forks](data/forks.csv)

## Does equality help across all survivors?

Redistribute existing stores just once at round 48. Hold each survivor's
total fixed. Measure survival over the next 48 risky rounds among those
alive at the intervention. For each row the same survivors face all five
policies. Different rows have different histories of selection by death.

| A's rule | Leave alone | Nearest equal units | Nearest equal fraction full | Random feasible split | Best feasible split |
|---|---:|---:|---:|---:|---:|
| `1111` | 0.028% | 0.040% | 0.032% | 0.026% | 0.040% |
| `1211` | 0.051% | 0.208% | 0.112% | 0.105% | 0.216% |
| `0211` | 34.157% | 32.538% | 35.313% | 29.743% | 36.927% |
| `0202` | 35.655% | 40.962% | 38.214% | 35.185% | 45.440% |

Balancing **fractions of capacity** improves the average for all four
rules. It can still hurt individual pairs. With six units and `0211`,
the closest fractions give 2–4 and 13.43% survival. The 3–3 split gives
26.86%. Neither definition always maximises survival.
[All 160 rule–state combinations](data/splits.csv) · [Population effects](data/allocation.csv)

## Can a useful pattern spread by copying?

Copying `02` over `11` changes `0211` into `0202` in one proposal.
Allow such copies in a quarter of proposals, choosing the location
without knowing its benefit. The result separates finding the very
best rule from doing well on average.

| Proposals under strict selection | Probability at optimum after 64 | Expected survival |
|---|---:|---:|
| Single edits | 0% | 47.93% |
| Sometimes copy two entries | 61.31% | 44.07% |
| Sometimes copy in reverse order | 0% | 43.20% |
| Sometimes draw two fresh entries | 24.88% | 49.99% |

Copies can be rejected or tried before there is anything useful to
copy. Fresh edits also provide other ways of getting off the starting
rule. At all three larger sizes, with B fixed, copying again found the
optimum more often than fresh edits and gave **lower average survival**.
The planned consistency criterion for this exploratory follow-up failed.
[All comparisons](data/proposals.csv)

## What this means for EbE

A candidate measure of shared capacity is the chance that **both can
still replace themselves after a specified challenge**, given today's
distribution of reserves and their rules. Its change can be measured
with the same histories, total assets and horizon. At 4–6, switching
from `0211` to `0202` adds 6.65 percentage points of survival. At 5–5
it adds 14.23 points. The effect of changing the organisation depends
on how resources are shared. The [interaction](METHODS.md#measuring-the-change)
is 7.58 points. This is a finite measure of protection for one task.
It leaves the growth of the set of possible tasks open.

Indefinite survival requires a separate argument. With these finite
stores and independent recurring losses, **every policy eventually
fails with probability one**, including a planner that sees both stores.
Eight consecutive losses at A suffice at the primary size. In calm
conditions the ancestor can go on forever. [Proof and scope](METHODS.md#why-the-pair-cannot-last-forever-under-this-weather)

The pair has asymmetric roles, shared inheritance and an external
source of energy. The model omits bargaining, independent reproduction,
replacement of partners and the cost of redistribution. It cannot
establish an ethical principle, an economic prescription or a law of
ecology. The next discriminating test is to specify the partners'
replacement needs and response rules in a different network before
looking at outcomes. Predict which transfers help at fixed total assets.
Compare that prediction with equal shares, equal fractions and the
initial reserves alone. If the rules add no predictive power on new
histories, the proposed interpretation loses support.

[Reproduce the study and inspect the evidence](METHODS.md#reproduction)
