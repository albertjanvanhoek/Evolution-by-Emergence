# Can a system persist without building on earlier learning?

**D67 · 13 December 2026 · Design fixed before execution**

This is a small mathematical experiment on the organisational and functional levels of EbE. It follows [D66](../README.md). It is separate from the proposed proof-search study. No claim about the order of discoveries, organisms or people follows from this experiment.

## Question and definitions

Hold the job, initial funds, income, available primitives and settlement rule fixed. How much does it cost to forgo a response to evidence, then to forgo memory, then to forbid newly acquired information from depending on earlier memory?

Learning here means a change shaped by evidence which survives its encounter and can affect a later response. We call successive changes cumulative **in content** when an earlier learned result helps construct the next retained result. We will separately ask whether the method changes and whether more types of task become affordable. A fixed algorithm can change its memory without developing a new algorithm. An updating system can be wrong or spend more than it saves. Neither success nor a positive balance is part of the definition.

## A fully specified task

A device must serve the correct one of two channels every round. The required channel at round $t$ is a hidden bit $x_t$. Every binary history is possible. There is no initial anchor. A valid policy must guarantee service on every history, with no guesses, skips or borrowing.

- Serving one channel costs a common baseline, already subtracted from income. Covering both costs an extra $r$.
- Absolute feedback reveals any one current or previous $x_i$ for $p$. Relative feedback reveals any one $x_i\mathbin{\mathrm{xor}}x_{i-1}$, for $2\le i\le t$, for $q$. Readings are correct. A repeat reading costs the same. No future observations are available.
- Computation within a round is free for all arms. They can choose any Boolean decoder. Carrying a bit over one boundary costs $h$, charged in the receiving round. The first round starts empty. No terminal salvage or charge for unused future storage.
- The times and indices of reads, mode of service, slot occupancy and choice of memory operation are scheduled independently of hidden bits. Their values may depend on the readings. Neither the schedule, balance, clock, output nor success signal can encode a second memory. A single-channel action must identify the correct bit. The two-channel action covers either outcome.
- The balance is settled at the end of each round. Each valid delivery earns $w$ net of the common baseline. Negative balance ends the run. Zero is viable. This accounting allows work within the round before settlement. It does not model prepayment.

| Arm | Allowed information |
|---|---|
| A · fixed | No paid observations and no memory. A known environment may be served directly. |
| B · respond | Any observations within the round. Each new round starts empty. |
| C · retain independently | As B, plus one bit. It can keep the bit unchanged, clear it or replace it with any function of this round's paid readings alone. It may use the old bit together with any readings to serve the current request. It can recalibrate whenever worthwhile. |
| D · build on memory | As C, with permission to use the old bit in constructing its replacement. Same sensing prices, one-bit limit and upkeep. |

Permissions are nested. A more capable policy can always decline to use its extra permission. The comparison measures the price of a restriction. It cannot show that giving a system the option to learn harms it. Test compulsory carrying separately.

## Planned analysis

1. Give explicit feasible policies and lower bounds for the cheapest sustained service in each class. Check startup funds separately from average costs. Give counterexamples for any claim equating persistence with increasing repertoire or a changing learning method.
2. Use $r=12$, $p=8$, $q=1$, $h=1$ as an illustrative case. These rates were chosen to separate candidate strategies. They are assumptions. At $w=5/2$ and $R_0=11/2$, compare the first round that no policy in each arm can afford. Also check the exact break-even income and the possibility of periodic fresh starts above break-even.
3. Independently of the long-run formula, enumerate feasible one-bit Boolean memories and actual observation subsets over all histories through four rounds. Permit fresh functions of paid readings in C and functions of the old bit plus readings in D. Report any mismatch with the cost calculation. Use a second solver over ages of retained measurements for horizons to 24.
4. Check all $r\in\{4,8,12\}$, $p\in\{1,2,4,8\}$, $q\in\{1,2,4,8\}$, $h\in\{0,1,3,7\}$. Count ties and report all regimes. The grid is a sensitivity check, not a population sample. Use exact arithmetic. Include known stable demand, cheap recalibration, high upkeep, unhelpful relative feedback and a trusted free public record of yesterday's bit as controls.
5. Challenge the one-slot limit. Derive a lower bound or find a counterstrategy when C can keep multiple independently acquired bits, paying per bit. Examine what an unbroken history of updates would actually require.
6. Measure the extra cost of each restriction per guaranteed delivery. Also compare minimum opening reserve and survival at equal funds. Track whether the set of supported jobs, memory capacity or update rule expands. Do not equate any surplus with its reinvestment.

## What would count against the interpretation?

- An equally affordable policy in a weaker arm refutes necessity for those parameters. A policy outside the permitted operations tests scope.
- A missed cheaper policy, a counterexample to a lower bound or any discrepancy between exact implementations suspends the affected result until resolved and recorded.
- If a single fixed rule suffices indefinitely, the example cannot establish that persistence forces acquisition of new methods or an expanding repertoire.
- If a free public record erases the difference, report the change in system boundary. The information still has to persist somewhere.
- A positive result in this deliberately chosen task establishes conditional possibility. Actual systems need independent evidence for the observation interface, costs and required reliability.

The design and implementation come from the same investigation. A separate computational route is a consistency check. Independent scientific review remains open. Any changes after inspection of outcomes will be recorded alongside the results.
