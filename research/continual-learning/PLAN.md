# What has to be renewed for learning to continue?

D86 · 15 December 2026 · design for an exact finite-state calculation

This plan comes **after** reading the FlySim source, testing its memory and action code in isolation and deriving an illustrative continuous-time renewal model. It precedes the discrete calculation below. The same investigator designed and will run it. This is a mathematical example, with no fitted parameters, sampling or claim of independent confirmation.

[EbE #181](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/181) asks how long a lead from a learned test lasts. Here the answer continually goes out of date. Which loss keeps costing the learner anything per round once it has had time to catch up?

## Protocol

A learner has one place to look. A fresh record directs action for L rounds including its first. An expired or cleared record does nothing. Only the evaluator can tell if an untested record is wrong. Nothing the learner does affects the schedule of moves.

1. Act on an active record. A correct action is worth +1 and a stale action −1. Inactivity is worth zero. The learner receives no feedback from this score.
2. With probability m the target moves to a fresh site, making every previous answer wrong.
3. A working checker obtains a verified observation with probability p if the record guided this round's action, q otherwise. Charge k per observation. A verification gives the current location for next round. Without one, age the record by one round. The **absence-only** control changes one rule. Checking an old site after a move reveals only that it is empty, clears the record and still costs k. An untargeted discovery can locate the new site.
4. A working checker fails with probability d. A failed checker cannot observe. When repair is enabled it makes one attempt per failed round, costing c whether successful or not. It succeeds with probability r. A failure or repair takes effect next round and leaves the record alone. An attempt cannot fail again from damage in that same round.

The independent draws for movement, observation opportunity and equipment state are common across comparisons. For differences of expectations we can propagate each marginal exactly. The replay comparison explicitly shares the keeper's actual observations. Charge every cost in the round incurred, including the final round. The running budget and repair recipe are supplied. There is no bankruptcy or survival outcome.

| Parameter | Primary choice |
|---|---|
| L | 3 rounds |
| p, q | 1/2, 1/20 |
| m, k | 1/8, 1/5 |
| d, r for damaged equipment with repair | 1/8, 1/4 |
| c | 1/4 per attempt |

Think of rounds as roughly 15 seconds if comparing with the action windows. These are independent Bernoulli assumptions, not a discretization of the exponential waiting times or measurements on a fly.

## Comparisons and failure criteria

Start with a working checker and a fresh correct record except for the intervention named below. Use full location feedback and undamaged equipment unless specified. Compute expected cumulative net return J over 1, 3, 12, 60 and 240 rounds and the limiting mean per round. Use rational arithmetic. Report the sign even when it runs against the interpretation.

- **Keep vs erase once.** Delete only the initial record and allow new observations. Expect the difference divided by the horizon to vanish. A strictly positive limiting difference would count against catch-up.
- **Keep vs freeze.** Keep the initial record but disable all observations from the start. Age as usual and refund observation costs. Expect a strictly positive limiting advantage for keeping the checking process. Zero or less fails.
- **Keep vs erase with replay.** Send the erased learner every observation obtained by the keeper at the same time and price. Compare the direct effect with the total effect of erasing once. Does directing search add to the initial record's value at 60 rounds? Zero or less for replay minus free erasure fails.
- **Repair vs never repair.** Expose both to damage. Disable repair in the second arm and refund its costs. Expect a strictly positive limiting gain from repair at the primary price. Find the break-even price and report what happens at c = 0 and 2 as well. A nonpositive gain at the primary price fails.

For each of L = 3 and 12 report the limiting results for the primary world and three one-at-a-time controls. Use absence-only feedback, set p = q = 1/20, or speed up moves to m = 3/4. Keep other settings fixed. In the equal-access control the replay and free erasure comparisons should agree in expectation. Check the renewal formula against state balance under full feedback. Check replay by conditioning on the time of the first observation.

These interventions supply a fixed way to check and a fixed way to repair. They cannot establish learning a new method, improving a learning rule, survival of a self-rebuilding robot, or plasticity in the simulated neural circuit.
