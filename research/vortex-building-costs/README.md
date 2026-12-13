# Can survival force a network to gain options it never tried?

**A network can have just one job and still have to become better at doing something else.** In this five-site example it earns its living by carrying a fixed load. To stay solvent after a payment cut, it has to improve its service repeatedly. In doing so it must also make a previously unaffordable connection possible, even when given exactly the same budget to build it. Nothing in the contract pays for that connection.

This is a conditional mathematical result from an exploratory model, with a choice of prices, construction rule and timing. It is a candidate mechanism for [the vortex in EbE](../../CORE.md). The arguments still need outside review.

![The five-node service network and bounds on the fastest time to solvency. Eight earning stages fit before 4.20. Seven cannot.](timing.svg)

## Why the same structure does two things

The network keeps what it saves on transporting a load from 0 to 4. It must pay the work of installing each upgrade. Delivering that work uses the network too. A retained link can therefore **increase the rate of saving** on the usual job and **decrease the cost** of building a different link.

There is a useful accounting check. Under [this construction rule](NETWORK.md) the total work for the same final graph is independent of build order if nothing is discarded. The timing of improvements still matters because it changes how quickly the network can earn that work. Counting a cheaper future purchase as present income would count a gain twice.

The green links are the upgrades on one successful route. The dashed link 12 is an unused alternative. On that route its endpoints have equal voltage. Installing it would save exactly zero on the paying job. Yet the upgrades make it cheaper to install.

## What is forced, and what is merely possible?

| Question | Result in this model |
|---|---|
| How often must a better margin be used to earn the next investment? | [Eight earning stages](FRACTIONAL.md) at a cut time of 4.20. A feasible route finishes before 4.1947. Every route with seven or fewer needs more than 4.2023. A stage is a new highest net earning rate used over time. |
| Could the network do this if each link had to be built without help from the other upgrades? | Even with free upkeep and arbitrarily many stages, it needs more than 4.2746. The same service income mechanism remains available. |
| Does access to an unvisited target improve for **every** survivor? | [Yes at 4.20](TRANSFER.md). Test the same end graph on a separate gross budget of 0.25, including upkeep. It costs over 0.256 at the start and under 0.247 at a later earning state. A survivor cannot have built that much of this link earlier, even if it dismantled it. This holds separately for each of three possible links. |
| Must access improve repeatedly? | [Yes for sufficiently tight deadlines](REPEATED.md). For any finite count there is a range of deadlines forcing that many ordered gains in both earnings and access. This uses increasingly fine distinctions between strengths of the same type of link. |
| Does 4.20 force eight gains in access? | The [example route](transfer.csv) has them. The all-routes proof at 4.20 forces eight **earning stages** and at least one gain in access compared with the base. |

The unused connections are separate tests of what can be done. The operating network gets no extra money from those tests. A fixed rule with full foresight can carry out the successful route. There is no requirement to invent a method, learn the future, or keep improving once the lower price is affordable.

## How we got here

1. [A tensor price for one destination](TARGET.md) gives an exact cost in a model of copying shared labels. It also exposes a boundary. A change in the value of an item for a future use creates no cash. [Reading notes and earlier work](SOURCES.md) separate this starting point from the transport model.
2. [The plan committed before enumeration](PLAN.md) and [the census](CENSUS.md) cover all 125 labelled five-node starting trees and 229 schedules per tree. The stricter primary criterion for two successive decisions passed on **0 of 125**. A longer service interval singled out one star shape.
3. [The whole-link follow-up](WHOLE.md) changes the goal to indefinite solvency. Half a link defeats the original necessity claim if partial links are allowed. The later analysis permits arbitrary fractions and uses an earlier deadline.
4. [The timing theorem](THEOREM.md), [the graph proof](FRACTIONAL.md) and [the transfer proof](TRANSFER.md) address the new question. [The work log](WORK_LOG.md) records the order, unsuccessful attempts and parameter choices. The first test retains its original verdict. The follow-ups are designed examples.

## Reproduce the checks

From the repository root with Python 3.10 or later and the standard library, run

```sh
cd research/vortex-building-costs
python3 census.py
python3 persistence.py
python3 fractional.py
python3 crosscheck.py
python3 target.py
python3 transfer.py
```

The [workflow](../../.github/workflows/vortex-building-costs-check.yml) runs the same checks. The census, persistence, fractional and transfer scripts compare the generated tables byte for byte with their committed copies. Use `--write` with those four only when deliberately regenerating them. The [second timing calculation](crosscheck.py) uses a different grid, logarithm evaluation and minimum calculation. Both timing calculations rely on the same reduction from all physical strategies to a bound on earnings. The small [destination check](target.py) uses floating point. The network decision bounds use rational arithmetic.

## Where I'm unsure or disagree

The pressure to acquire options here comes from the cost of being too slow. The strongest conclusion needs both a unique most efficient configuration at each relevant outlay and a different task that becomes cheaper along those configurations. A comparably fast design with no transfer would defeat this explanation in another system. A fixed time penalty for changing, limited precision or nonrecoverable operating savings could sharply restrict it.

For an independent review, start by trying to beat the bound with a cheaper asymmetric design, a dismantled trial or a route that banks cash. Then check whether the separate test of access matches the intended meaning of the vortex. No claim of priority, biological necessity or open-ended innovation is made.
