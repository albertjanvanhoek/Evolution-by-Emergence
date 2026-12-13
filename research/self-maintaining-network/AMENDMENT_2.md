# Amendment 2: can slack, innovation and collaboration emerge?

**Status:** frozen before any run (13 December 2026). Amendment 1 and the first run keep their verdicts.

**Who:** the assistant that wrote the brief and ran Amendment 1. Not independent (working agreement 7).

## Why

A sanity check after Amendment 1 showed that the first model could not show the author's expectation: a network that gets leaner makes slack, and slack makes it more stable. The reasons were in the model:
- the balance was capped and the surplus thrown away;
- the growth rule turned money into thicker links instead of keeping it;
- income never changed;
- links could only grow where flow already ran, so slack could buy nothing new.

With the cap removed, the longest lean season the network survived grew from 3.7 time units early on to 21.6 later (S1, energy 1.3 times the threshold). With the cap it stayed at 5.2.

The author then asked:

> "So - now you might want to introduce emergence. As there ought to be a path for innovation. Let it interact and allow for the possibility of collaboration. (we are trying to simulate reality - so make it real - and let slack "emerge" - I don't know - do your math wizzardy things to make this happen)"

## The model

A **world**: a 12 × 12 grid of sites. Any two neighbouring sites can be joined by a link. Flow follows the physics of the earlier runs: it splits over routes in proportion to their conductance, and moving a unit of flow over resistance R costs R per unit of time.

**Jobs appear and disappear.** New jobs arrive at random, 0.5 per unit of time on average. A job asks for a unit flow from one site to another, 2 to 8 steps apart. It pays π per step of distance per unit of time while it is served, and it lasts on average 50 time units. Nobody pays for a job that is not served.

**Lean seasons.** At random times (on average once every 100 time units) all payments fall to 30% for 15 time units.

**A network** (an agent) starts as one site with four links of conductance 0.5, and a balance of 20. It owns the links it builds. Each step:
1. **It serves** every job whose two ends it can reach and whose start lies on its own links. If a job loses money for 10 time units in a row (payment below its resistance), the network drops it.
2. **It earns** the payments of the jobs it serves. It pays the dissipation on its own links.
3. **Its links wear** at rate δ = 0.5, and it **rebuilds** them from its balance at cost u = 2 per unit of conductance.
4. **It stores** what is left. Stored energy leaks at 1% per unit of time. There is no cap.
5. **It explores.** When its balance is above a reserve (5 time units of upkeep, plus 1), it spends a share η = 0.2 per unit of time of the excess on new links. Each new link (conductance 0.2) goes to a random free spot at the edge of its network. A new link that carries no flow wears away.

**The rebuilding rule.** Each link grows if the dissipation it saves is worth more than it costs to keep, and shrinks otherwise:

  rebuild rate of link e = C_e · max(0, δ + β (Q_e² / C_e² − u δ)),  with β = 0.5.

Q_e²/C_e² is how much dissipation one more unit of conductance would save. u δ is what keeping that unit costs per unit of time. The link uses only what it can measure where it is. Left alone, a link carrying flow Q settles at C = |Q| / √(uδ), the cheapest size for that flow. So slack is not put in by hand. It emerges from a local rule that does not waste. On one path of d steps the surplus per job is then d (π − 2√(uδ)) = d (π − 2). Below π = 2 no job pays.

**Several networks.** In the collaboration runs there are four networks, starting at sites (3, 3), (3, 8), (8, 3) and (8, 8). A link belongs to whoever built it. A job is sold by the network that holds the strongest link at the job's start. Four ways of living together:
- **solo:** each network routes only over its own links;
- **open:** each network may route over everyone's links. The seller pays each carrier its cost (its share of the dissipation and of the upkeep caused by the seller's flow) plus a premium of 10%;
- **open with a defector:** as open, but network 1 never pays what it owes;
- **policed:** as open with a defector, but a network stops letting a partner use its links once that partner owes it more than 5.

## Tests

**Sanity checks first.** One network.
- **A1, efficiency makes slack.** The rule above against the rule of the first run (growth ∝ φ(B)|Q|^(4/3)). Measure: surplus as a share of revenue, and balance, over time 200 to 400.
- **A2, slack makes it durable.** Grow for 200 time units, then stop exploring. Then compare storing slack against keeping no more than the reserve, through a forced lean season (payments at 30%, from time 210 to 240, no random seasons). Measure: survival and size at time 400.
- **A3, slack buys reach.** η ∈ {0, 0.05, 0.2, 0.5}. Measure: sites reached and jobs served at the end; return on exploration (revenue minus dissipation, over energy spent exploring).

**B, emergence.** One network, π ∈ {2.2, 3, 4}. Measure over time: sites reached, jobs served, balance, survival. Vortex test: does a higher balance now go with faster growth in reach over the next 20 time units?

**C, collaboration.** Four networks, π = 3, the four ways of living together. Measure: jobs served and total balance (time 200 to 400), networks alive, each network's balance, and debts.

All runs: 400 time units, step 0.1, 5 seeds each. Expected computing time: minutes.

## Predictions (written before running)

1. **A1:** the new rule keeps a larger share of revenue as surplus than the rule of the first run.
2. **A2:** storing slack gives higher survival through the forced lean season.
3. **A3:** reach and jobs served rise from η = 0 to η = 0.05, and exploration returns more than it costs at η = 0.05 and 0.2.
4. **B:** at π = 3 and 4 the network grows from its seed, and its reach keeps rising for a while; at π = 2.2 it stays small or dies. A higher balance goes with faster later growth in reach (positive correlation).
5. **C:** open serves more jobs and keeps more total balance than solo. The defector ends richer than its partners, and total balance falls below open. Policing restores most of the open result.

## What would count against

- **F0, a sanity check fails.** Then the model cannot carry B or C. Report it, and read B and C with that in mind.
- **F1, no emergence:** at no π does the network grow beyond its seed and keep growing for a while.
- **F2, no vortex:** the balance shows no positive relation with later growth in reach.
- **F3, collaboration does not pay:** open serves no more jobs than solo.
- **F4, defection does not pay the defector:** the defector is no richer than its partners. That would not count against the theory, but it would show the model does not capture the incentive to defect.

## Limits known before running

- One grid, one wear rate, one cost. Jobs and seasons are random but have fixed rates.
- Exploration is blind: new links go to random free spots at the edge. No network plans or predicts.
- The premium (10%) and the debt limit (5) are chosen, not derived.

## Change after a smoke test, before the study run (13 December 2026)

**What happened.** With the rules above, a smoke test (seed 0; one network, and four networks open) ended with every network dead within about 60 time units. The physics and energy-book checks passed.

**Cause.** A network served every reachable job at a full unit of flow, even over thin new links. A path of new links (conductance 0.2) costs 5 per step to carry a unit of flow, against a payment of 3 per step. The losses drained the balance before the links could grow, and then upkeep could no longer be paid.

**Change.** Each served job is now carried at the volume x that maximises its payment minus its dissipation: x = min(1, f·pay / (2R)), where f is the season factor and R the job's resistance. Payment is paid per unit delivered, so it scales with x. No job is carried at a loss. A thin route carries a little flow, earns a little, and its links grow if the flow is worth it. The patience rule no longer triggers; it is left in the code. Nothing else changed: not the parameters, the tests, the predictions or the failure criteria.

**Seen in the smoke test after the change** (seeds 0 and 1, before the study run):
- some networks die early (one network, seed 0);
- others grow from their seed and cover the whole grid within about 80 time units, after which their balance runs into thousands;
- in lean seasons a network shrinks its links sharply and regrows them afterwards.
