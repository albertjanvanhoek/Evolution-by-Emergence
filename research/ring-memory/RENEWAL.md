# Can an organisation persist when every active connection must be renewed?

*D98 follow-up · 19 December 2026 · [First example](README.md) · [Prior work](PRIOR-WORK.md) · [Reproduce](renewal.py) · [Results](renewal.json)*

In the first [eight-site ring](README.md#let-the-record-change-what-happens-next), a weight stays on until erased. Suppose instead that every active weight expires at the end of each episode. The only weights available next time are the ones the pulse has just written.

**Can the group keep doing something none of its members can do alone?** Yes, in the example below. After a temporary connection seeds a single weight, two writable positions can pass that weight back and forth. With three writable positions, the same network can build the whole set, renew it, and restore it after the loss of any one member.

Here a position, or slot, is a place where a particular directed connection may be switched on. The physical ability to write there survives. The active state expires. The clock, ordinary wiring, update rule and fresh pulses are supplied in every episode.

**What persistence costs in this example.** Each new pulse supplies the opportunity to write at full strength. Withhold a whole episode and every active weight expires. In the [separate graded example](MATHEMATICS.md#graded-weights), copying only 80% of the previous signal puts the fourth copy below a read threshold of one half. Indefinite renewal at a fixed useful strength would require compensating for those losses over time. The binary model supplies a full rewrite whenever the gate fires. It has no energy budget.

## One, two and three on the same ten sites

A pulse starts at S on tick 0 and spreads along every available arrow, one step per tick. The local gate opens at even ticks. All three weights follow the same rule. A pulse reaching a weight's **source** when the gate is open writes that weight for the next episode. No write changes the current pulse.

The ten sites are S and three groups of sites called X, Y and R, indexed 0, 1 and 2. The ordinary links work both ways.

- S connects to each X.
- Each relay R connects to the Y of the same index and the two X sites of **other** indices.
- The possible directed weights A, B and C run from each X to the corresponding Y. The diagram shows one effective route. The rest of the ordinary wiring is omitted.

![A pulse through A arrives at the other two sources on tick four. With one available slot the record dies, with two it alternates and with three it reaches full renewal.](renewal.svg)

**Preparation.** Initially every weight is off. Add a single temporary arrow Y1 → X0 for one four-tick episode. The path S → X0 → R1 → Y1 → X0 writes A at tick 4. Remove the temporary arrow and clear activity. With no temporary arrow, the source and clock alone cannot start this network from zero.

**Renewal.** With A active, a pulse takes S → X0 → Y0 → R0 and then reaches X1 and X2 at tick 4. X0 cannot receive that return via R0. A expires. B and C take its place if those slots are available. In the next episode each can recreate A and the other weight. No direct copying operation is supplied.

The figure fixes all ten sites, the ordinary connections, the preparation and the deadline. The three rows enable A alone, A and B, or all three. Two positions **can** keep an already full pair active. The difference is what happens starting with a single weight, including after damage.

## Why three is the minimum under these assumptions

Consider any fixed update map on sets of active weights, with no other changing state available to it. Assume that an empty set stays empty and that a singleton cannot write its own member. With at most two available positions, a singleton can only go blank or hand activity to the other position. No number of episodes can take a proper subset to the full nonempty set. This lower bound does not require the grid, a clock, or even a graph.

The example attains the bound. For any number of groups with the same wiring pattern, let $U$ be the set of writable positions and $S_t\subseteq U$ the active ones. At a four-tick deadline the pulse calculation gives

$$
S_{t+1}=\{j\in U:\ \exists i\in S_t,\ i\ne j\}.
$$

To see why these are all the writes, note that no X fires at tick 0 or 2. At tick 3 the source is silent and relay $R_i$ fires exactly when weight $i$ was on. These relay outputs are the only way back to an X at tick 4 after the temporary arrow is removed. Hence

- zero survivors give no writes,
- one survivor gives every position except itself,
- any two distinct survivors give every position.

With at least three writable positions, a single survivor therefore restores the full set in two episodes. Four works too. The minimum of three follows from the renewal rule, independently of primality. Any single loss from the full set is repaired in **one**. This remains true for any finite sequence of such losses with one full pulse after each. A mistaken activation in an empty network also spreads. The rule has no way to tell a legitimate seed from an error.

[PulseRenewal.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PulseRenewal.lean) proves the general lower bound (`three_needed`), the reduction from actual walks (`renew_iff`), the seed and the recovery results. [RingEmergence.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/RingEmergence.lean) verifies `renewal_emergence` with the repository's `EmergentUnder`. The capacity is complete renewal after any one loss, in one episode, for a nonempty collection of writable positions. A proper part disables one or more positions, leaving the ten ordinary sites in place. Erasing a weight and disabling its slot are different interventions.

## What changes the result?

**Clock.** At tick 6, a lone A can finally rewrite itself via S → X0 → Y0 → R0 → X1 → S → X0. This violates a premise of the lower bound. In the symmetric family with two through six groups, [the replay](renewal.py) checks every active set at deadlines 0 through 7. Before tick 4 there are no writes in an unassisted episode. At 4 and 5 the rule above holds. At 6 and 7 one survivor suffices for full renewal in one episode.

**Placement.** Keep all ten sites and the three X sources. Each source can target either other X or any of the three Y sites. At four ticks, **86 of 125** arrangements restore the full set after any single erasure. Only **one of those 86** rules out every weight renewing itself in isolation.

| In the $5^3$ assignments | At least one weight can renew itself | No weight can renew itself | Total |
|---|---:|---:|---:|
| Repairs every single loss | 85 | 1 | 86 |
| Fails at least one such repair | 39 | 0 | 39 |
| Total | 124 | 1 | 125 |

An arrow to another X can return via S. An arrow to a differently indexed Y can return via its relay. Both alternatives allow solitary renewal. We chose the arrangement in the figure and then enumerated these alternatives. The network never searched for it. The [saved counts](renewal.json) describe this restricted set of placements only.

**What persists.** In the full state the active pattern looks constant. The distinction between permanent retention and renewed activity can be tested by withholding one entire pulse episode. With automatic retention, the old weights stay on. Under the expiry rule every weight goes off. In both cases the ordinary network remains. This model does not reconstruct the clock, the slots, the pulse supply or the rule that makes a weight writable.

## Does the order of losses matter?

Return to the ring with both shortcuts active on eight sites and use the original **retention** rule. Turn off one weight. Give the network a fresh pulse with deadline $d$, commit the writes, then turn off the other weight. Give it another fresh pulse with the same recovery allowance of at least eight ticks in both orders.

| Deadline after the first erasure | Erase A then B | Erase B then A |
|---|---|---|
| 0–5 ticks | Both lost | Both lost |
| 6–7 ticks | Both lost | Both restored |
| 8 ticks or more | Both restored | Both restored |

The first erasure determines the route available to repair it. A alone takes six ticks to restore B. B alone needs eight to restore A. At tick 6 a network that first lost B has already recovered before losing A. In the other order the second loss takes away the last active weight.

**Remove automatic retention on the same ring.** With an eight-tick deadline A alone produces both weights, while B alone produces A and expires. A second undisturbed pulse then restores both. If A is erased before that second pulse, neither survives. Guaranteed restoration in **one** episode from either survivor now requires **14 ticks**, because that is how long B needs to rewrite itself. The walk is 0 through 7, then B to 1, then the ordinary route through 7 again.

[RepairWindow.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/RepairWindow.lean) proves the table for all deadlines, the eight-tick handover and the fourteen-tick bound. With retention and enough time, the two outputs are both the logical OR of the two inputs. The pair repairs a lost one but also propagates an erroneous one. It stores one bit about the two equally likely preparations in the [earlier test](README.md#how-much-information-did-the-second-connection-add).

## Predicting the deadline from the wiring

Consider any directed network with unit delays in which every ordinary edge changes colour. Let $s$ be the source. The only surviving shortcut is $A:u\to v$ with $u,v$ the same colour. The missing weight B has source $x$ of colour opposite $s$. Write $d_G$ for shortest **directed** distance using only ordinary edges. If the two ordinary paths exist, the first even arrival at $x$ is exactly

$$
T_{A\to B}=d_G(s,u)+1+d_G(v,x).
$$

Every successful walk has to use A. Keep the ordinary prefix before the first use and the ordinary suffix after the last use, joined by A once. This can only shorten the walk. It still lands at an even tick because the endpoints have opposite colours and exactly one step preserves colour. Taking the two shortest ordinary paths attains the bound. If either path is absent, the same decomposition excludes a successful walk.

With both shortcuts joining same-colour endpoints and both sources opposite $s$, exchange the roles for $T_{B\to A}$. Under retention the larger time is the guarantee for either loss. The absolute difference gives the number of integer deadlines at which erasure order changes the outcome, provided the final recovery pulse covers the larger time. An episode of length $d$ includes ticks 0 through $d$. It does not sum partial progress over multiple resets.

**Finite check.** Of the 4,096 directed graphs on a fixed two-by-three partition with each cross-colour arrow independently allowed, 487 are strongly connected. With source 0 on the two-site side, all six possible directed shortcuts between distinct sites on the three-site side give 8,766 first-arrival tests. The formula agrees with both tick propagation and a search over site and phase. The 15 unordered pairs per graph give 7,305 pair tests. In 3,201 pairs the directional times agree. In the other 4,104 the order matters for two, four or six integer deadlines. Pairs can share an endpoint.

The proof (`first_open_iff` and `pair_deadline`) needs only the indicated ordinary paths. The enumeration is a check on the proof's interpretation. The formula assumes **one** surviving shortcut. Several surviving shortcuts could cooperate on a shorter walk.

## Reproduce

From the repository root, with Python 3.10+ and the standard library, run

```sh
python3 research/ring-memory/renewal.py --check
python3 research/ring-memory/figures.py --check
```

[renewal.json](renewal.json) records the exact counts. The [Lean package instructions](MATHEMATICS.md#verification) cover all modules. [Prior work and limits](PRIOR-WORK.md) distinguish the known results from this construction.
