# One memory or the ability to keep learning? A drifting world

*D77 · 15 December 2026 · design recorded, committed and pushed before any calculation in this folder*

PR #181 kept or erased one learned test in a world where every plate is drawn afresh from all 66 wirings. The erased copy caught up, and the lead faded. A working note the author shared (*FlySim and continual learning*, not in the repository) proposes a different contrast: in a world that keeps changing, compare the value of **one memory** with the value of **the ability to keep acquiring and correcting memories**. Its claim, stated as a hypothesis: "A vanishing per-round cost of deleting one record can coexist with a strictly positive long-run cost of losing the updating process." The author asked to continue with this test ("Yes please continue").

This design uses #181's machine unchanged (`machine.py`: controller, prices, harvest 43, copy price 1, two probe slots, seven pulses). Only the world and the arms are new.

## The drifting world

Terminals 0 to 11, as in #181. At any time the world has a **region**: a set $S$ of six terminals. Each round's plate is a pair drawn uniformly from the 15 pairs inside $S$. At the start of every round after the first, with probability $\mu$ the region is redrawn uniformly from all 924 six-terminal sets (it may by chance be the same set). The controller does not know $S$; it starts every plate with all 66 wirings, as in #181. So a learned probe helps only through the tests it makes available.

All randomness comes from SHA-256 of UTF-8 strings, as in #181: `D77/{w}/{mu}/{seed}/region/{round}/{retry}` for region draws and `D77/{w}/{mu}/{seed}/plate/{round}/{retry}` for plates, unsigned big-endian, reduced by rejection to a uniform index. A region change is decided by the first 64 bits of `D77/{w}/{mu}/{seed}/move/{round}` compared with $\mu\cdot 2^{64}$. Every arm in a history sees the same regions and plates.

## Arms

Each history starts from the empty seed machine and learns normally for 20 rounds (the warm-up). At the boundary after round 20 it forks into five arms, which then run 60 further rounds on the same plates:

1. **Keep.** Continue normally.
2. **Erase once.** Delete all held probes at the fork; then learn normally. (The deleted copies' fees are not spent.)
3. **Freeze updating.** Keep the probes held at the fork; never add or replace one. It still pays to copy them and still identifies plates with them. At these prices freezing saves the issue fee but buys no extra pulse (seven pulses with zero, one or two probes, with or without the issue reserve), so the ledger records the saving and the score is unaffected.
4. **Singles only.** No probes, no learning.
5. **Designer.** Two permanent manufactured probes {0,1} and {2,3}, paid every round, no learning (as #181's designer).

The note's fourth branch (replay observations to separate choice from observation) is omitted. In this machine the next plate never depends on what the machine did, so that branch would be identical to keep by construction. This is a limit: the note's mechanism in which following a memory brings the learner to new evidence is absent here.

**Score.** Plates identified per round. Also recorded: issue, copy, pulse and unused work; the share of held probes that lie inside the current region.

## Settings

- Primary: region size $w=6$, $\mu\in\{0, 0.02, 0.05, 0.1, 0.2\}$, primary $\mu=0.05$ (a region lasts 20 rounds on average).
- Sensitivity, no predictions: $w=4$ and $w=12$ at the same $\mu$. At $w=12$ the region is always all terminals, so this is #181's world and $\mu$ must have no effect (a check).
- 4,096 histories per setting.

**Blocks.** Early block: rounds 1–20 after the fork. Late block: rounds 41–60 after the fork. Differences are per round, averaged over the block, paired by history; intervals are mean ± 1.96 standard errors over histories.

## Predictions (w = 6)

| | Prediction | Holds if | Counts against |
|---|---|---|---|
| D1 | **Erasing one record stops mattering.** Late-block keep − erase is near zero at every $\mu$ | every 95% interval inside (−0.02, +0.02) plates per round | any point estimate outside that band |
| D2 | **Losing the ability to update keeps costing.** Late-block keep − freeze is positive at every $\mu>0$ | all four lower bounds above 0 | any point estimate at or below 0 |
| D3 | **That cost grows with drift**, from $\mu=0$ to $\mu=0.1$ | late-block keep − freeze point estimates strictly increase over 0, 0.02, 0.05, 0.1 | not strictly increasing |
| D4 | **In a drifting world the learner beats the designer.** At $\mu=0.05$, late-block keep − designer | lower bound above 0 | upper bound below 0 |

In each case a result between "holds" and "counts against" is reported as unresolved. $\mu=0.2$ is reported for D3 without a prediction, since a world that changes too fast may outrun learning.

**Checks, not predictions.** At $w=12$ the plates are uniform over all 66 whatever $\mu$; the random streams differ with $\mu$ only through the seed string, so each arm's late-block mean must agree across $\mu$ within Monte Carlo error. The work ledger balances every round. All arms start the fork from the same warmed-up machine.

## Limits known now

- The region structure, its size and the drift law are chosen, not measured.
- The controller, prices and tie rule are #181's; the tie rule makes plates on low terminals easier for every arm.
- No action changes access to evidence; only the passage of time and the arrival of plates do.
- Learning here adds tests to a menu; the search rule itself stays fixed. The author's stronger idea, that what is kept improves the search itself, is not tested.
- One investigator; same model family as #181's.
