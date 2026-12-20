# Making a future, making a past

**D104 · 20 December 2026** · [Lean proofs and worked example](../../formalization/cumulative-accessibility/CumulativeAccessibility/MakingTime.lean)

A ferry did not sail. Someone sees a reason to build a bridge. Someone else concludes that at least one bank must have been empty. What will still stand when each person stops intervening?

## Een toekomst maken, een verleden maken

Albert Jan van Hoek's original passage, in Dutch.

> Er zijn twee manieren om iets te laten bestaan wat er eerst niet was. De eerste begint in het hoofd. Je ziet in je wereldmodel een mogelijkheid die in de werkelijkheid nog niet bestaat. Door te handelen breng je de werkelijkheid ernaartoe, stap voor stap, en elke stap maakt de volgende mogelijk. Wat eerst alleen een idee was, wordt iets in de wereld: een organisatie, een gebouw, een systeem dat blijft draaien als de bedenker allang weg is. Dat is het maken van een toekomst.
>
> De tweede begint in de wereld. Er is iets gebeurd, en dat ligt vast. Wat het betekent, ligt niet vast. Door de interpretatie te veranderen, verandert wat er gebeurd is in het wereldmodel. Ook dat gaat stap voor stap: elke herinterpretatie wordt de grond voor de volgende. Zo ontstaat een verleden dat anders is dan het verleden. Dat is het maken van een verleden.
>
> Beide zijn even magisch. In het ene geval verandert een idee de wereld, in het andere verandert een idee hoe de wereld beleefd wordt. Het verschil zit in waar de magie landt. Wie een toekomst maakt, verandert de werkelijkheid, en die werkelijkheid draagt zichzelf daarna. Wie een verleden maakt, verandert alleen het beeld, en moet dat beeld blijven verdedigen tegen alles wat de werkelijkheid daarna laat zien.

## One event, three outcomes

The example fixes one day. People waited on both banks. The bridge and the two readings start from the same scene. The thought sequences are possible associations. The first thought need not logically imply the next.

| What is made | What the first step enables | What happens after the maker leaves |
| --- | --- | --- |
| A bridge | With the abutments in place, the deck can be installed. | An automatic signal alternates the direction of traffic. Given power and maintenance, the bridge remains usable. |
| A different meaning | Seeing how vulnerable the crossing was makes it possible to see that day as a reason to build. | The new meaning makes no new claim about who waited. It survives the photographs of both banks. |
| A factual claim about the past | Attributing the cancellation to demand leads to the claim that at least one bank was empty. | Each photograph alone leaves that claim possible. A pair showing both banks rules it out. |

The archive shows the west and east photographs alternately. In **every pair of consecutive rounds**, keeping the empty-bank claim tenable requires at least one departure from the rule of accepting all the evidence (`Ferry.every_pair`). Ignoring exactly the east photographs attains this bound (`Ferry.sharp`). A single permanent filter can do that. The count measures departures from a rule, and tells us nothing about the number of conscious decisions.

## What Lean checks

### Which part changes?

A scene has a past event, a plan, a present world and a reading of the event. An action uses the plan and acts on the world. A reinterpretation uses the event and acts on its reading. These choices isolate two processes that can interact in everyday life.

A `Chain` requires each next operation to have been unavailable immediately before its predecessor. Under this local assumption, omitting a step and trying to continue along the same route fails (`Chain.cannot_skip`). Other routes may exist. Given a completed plan and a changed reading, `where_change_lands` proves which parts of the scene remain fixed. Success of the plan is a premise.

### Can the maker leave?

Fix what happens without the maker at every time and which property should persist. A handover succeeds if that property holds at every later step. The state may keep changing. An invariant containing the starting state and preserving the property characterises success (`autonomous_iff_invariant`).

With unrestricted interventions before handover, **every path preserving the property must keep departing from the unaided dynamics exactly when no time and state allow a successful handover** (`defence_iff_no_handover`). This quantifies over all states. A failed handover from one state alone cannot establish that conclusion. In the bridge example, changing the dynamics so the deck always falls away reverses the result (`Ferry.fragile`).

### When must a reading be defended?

A reading is tenable if at least one history still possible supports its factual claim. Each new observation rules out incompatible histories. This is the intersection rule used by [WorldModel.follow](../../formalization/cumulative-accessibility/CumulativeAccessibility/WorldModel.lean), applied one observation at a time. Here the question concerns the survival of one claim across time.

For a claim possible in at least one history, `defence_iff` proves the following equivalence under this rule.

- Every path that keeps the claim tenable departs from the rule arbitrarily late.
- After every cutoff, some finite block of observations starting there rules out the claim, even with all earlier evidence set aside.

A single decisive observation can be ignored once. Recurring exclusion is stronger. With finitely many candidate histories for the claim, reliable observations, and renewed tests that eventually exclude every incorrect history after every cutoff, the need for repeated defence is equivalent to the claim being false (`defence_iff_false`). A reliable camera trained only on the west bank lets the false claim survive unaided (`Ferry.blind_spot`).

**Open question.** What happens when the same network can change which records reach it? The present proof holds the observation stream and the update rule fixed. It cannot determine whether a persistent filter needs upkeep, or whether the person who set it can leave.

## Check the proofs

From the repository root, with the pinned Lean 4.33.0 toolchain installed, the file can be checked on its own.

```sh
cd formalization/cumulative-accessibility
lean -DwarningAsError=true CumulativeAccessibility/MakingTime.lean
```

[AuditAll](../../formalization/cumulative-accessibility/CumulativeAccessibility/AuditAll.lean) imports the module. [VerificationSurface](../../formalization/cumulative-accessibility/CumulativeAccessibility/VerificationSurface.lean) prints the axiom dependencies of all 27 public theorems. The examples, including the one-off observation, are checked when the file compiles.
