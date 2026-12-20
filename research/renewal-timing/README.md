# Can one extra round change what a network can survive?

D90 · 16 December 2026 · A mathematical experiment on the origin of a relationship

Imagine that B and C take turns working. Together they could do a job
neither can do alone. They never meet. Removing anything from this
schedule can tell us what keeps the work going today. How would we
discover what B and C could do together?

**Let B stay one extra round.** In the example below, their first joint
action can renew the conditions for their second. The extra time is
withdrawn. A previously indispensable way of doing the job can now
disappear forever.

[Experiment plan](PLAN.md) · [Timing and proofs](TIMING.md) ·
[Exploratory follow-up](FOLLOWUP.md) · [What losses can reveal](PROBES.md)

## Two networks with the same history

A, B and C are capacities. Each instance normally lasts one round.
In both networks the following four ways of making fresh capacities
are possible. A letter on its own means the role can do the job alone.

| What must be made next | Who can do it now |
|---|---|
| A | B alone, or C alone |
| B | A and C together |
| C | A and B together |

The second network has one more possibility. **B and C together can
make the next B.** This still needs C. B cannot renew itself alone.

Start with A and B. B makes A and the pair makes C. Now A and C are
present. C makes A and the pair makes B. This repeats forever.
The two histories are identical. Under these rules, even every possible
sequence of removals starting on this cycle leaves the two networks
indistinguishable. A loss cannot bring B and C together.

Now block the usual route from A and C to B after the first round.
In two of the histories, first keep the original B available for that
one extra round. Give no further extension.

![Without overlap both networks fail. With overlap only the network where B and C can make B survives the permanent loss of the usual route.](overlap.svg)

In the last history B and C can now make B, while A and B make C.
They keep making the conditions that allow them to work together again.
The first B is long gone. The possibility of doing this work was built
into the second network. **One brief overlap enabled its first use
and made continued use possible.** This illustration was constructed during
the exploratory follow-up. It leaves the origin of the underlying
abilities open.

## A candidate measure of shared capacity

Hold the four original routes fixed as the list of things that might
break. There are 16 combinations of permanent failures, including none.
Count how many leave the process able to continue indefinitely. In this
model every surviving process must keep bringing back every role.

| Starting organisation | Survivable combinations out of 16 | Excluding the no-loss case, out of 15 |
|---|---:|---:|
| Taking turns, either network | 1 | 0 |
| Together, first network | 3 | 2 |
| Together, second network | 6 | 5 |

Each entry counts distinct challenges. No probabilities are assumed.
The fifth route in the second network stays outside the common list.
The [full comparison](data/challenges.csv) shows exactly which losses
are covered. Assessing failures of the fifth route would be a different
question.

Here is a precise sense in which a **number can be the shadow of
multiplication**. With everyone present, A has three tolerable patterns
of loss among its two routes. In the second network B can now tolerate
either fate of its usual route. C still needs its only route. So the
number of combinations is $3\times2\times1=6$. When they take turns,
the same multiplication overstates what the system can survive.
The inputs to those possible actions must also meet in time.

For a fixed challenge list, one candidate for $R$ is the **set of
challenges still survivable**. The count is a summary. Comparing the
sets also tells us what was gained and what was lost. Here the second
network gains five survivable challenges after a single intervention.
There is no continuing subsidy in the model. We have assumed that extra
time, concurrent actions and the external resources they use are
available. We have no estimate of their cost or of a growth rate in nature.

## What holds beyond the example?

[The previous study](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/f3f4df14cedab5efd34e5c6a99ea8e46fd3ec4a1/research/evolving-cooperation/ORIGIN.md)
asked how a network could get started. Here **minimal** means the
full group can renew all its roles in one round and no smaller nonempty
group can renew all of its own roles in one round. The outputs can be
produced together. Adding available roles can never obstruct production.

Under these assumptions there are three useful deductions.

1. **Every role has a deadline.** Every stretch of $n$ nonempty states
   in a minimal $n$-role network must contain every role at least once.
   A role can be absent now and essential over time.
2. **Timing can assemble the group.** If the ordinary process already
   continues indefinitely, let each new instance serve one extra round
   during assembly, founders included. All roles will be present together
   within $2n-3$ transitions for $n\ge2$. Then ordinary renewal keeps
   them together. A directed ring attains this bound. Extending only
   the founders can fall short. This result gives a sufficient duration
   for an intervention. It does not say the intervention is affordable.
3. **An indispensable job can have replaceable ways of doing it.**
   Permanently suppress a role across all its providers and the minimal
   system dies out. Suppress one route and survival can depend on whether
   the necessary partners ever coincide.

[Proofs, assumptions and counterexamples](TIMING.md)

### How often did the distinction arise in the specified finite classes?

| Roles | Maps examined | Minimal maps | Minimal maps with a recurring cycle below full presence | Of those, maps where a route is fatal to lose on a cycle but dispensable from full presence |
|---|---:|---:|---:|---:|
| 2 | 16 | 4 | 1 | 0 |
| 3 | 5,832 | 536 | 94 | 89 |
| 4 | 104,976 | 18,317 | 8,588 | 8,395 |

The first two classes allow a role to contribute to its own renewal.
The four-role class **excludes** that possibility, so the phenomenon
survives that restriction. The totals count labelled systems, without
a probability model for real networks. They cannot establish a trend
with size. [Survey](data/maps.csv) · [Interruption outcomes](data/routes.csv)

### Can we infer all the possible substitutes by watching failures?

In the four-role class there are 5,935 distinct records consisting of
a recurring cycle and the complete responses to removing any subset
at every phase. In **983** of them, compatible systems disagree about
whether losing a particular route after assembly is fatal. A second
analysis predicts exactly when this ambiguity is possible using only
the record and the stated model restrictions. [Result and limits](PROBES.md)

## The next question for EbE

An activity can be possible, performed and necessary under three
different conditions. The next test should distinguish those conditions
in a system where overlap consumes resources. Give two otherwise matched
self-rebuilding robot teams the same total extra operating time.
In one team use it to overlap complementary activities. In the other
spend it away from their meeting. End both interventions and disable
the usual route at the same time. Measure whether the substitute
recurs after every original participant has been replaced. If equal
resources without overlap give the same lasting protection, or if the
substitute needs continuing help, the timing explanation loses support.

The present study assumes fixed abilities, complete turnover, no
competition for inputs and synchronous rounds. It cannot establish
a universal list of verbs, the origin of the underlying rules or a
general pressure toward equality or complexity. The same investigator
designed and ran the study. Independent review remains open.

[Reproduce the results](TIMING.md#reproduction)
