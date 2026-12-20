# Collective capability

16 December 2026 · Exploratory study · Independent review open

A smartphone makes it easier to reach someone. Suppose a group then uses
that contact to organise a local service. Would the service still be
possible if the original means of contact went away?

**Count the distinct things a person can reliably do with a fixed budget,
after the network has paid for its upkeep.** Call the average *collective
capability*, $C_t(B)$. Count each goal once, however many routes or tools
can deliver it. Keep the people, goal definitions, quality standard, time
limit and gross budget comparable. Its change is $\Delta C$. Its relative
growth over one interval is $\Delta C/C_t$ when the starting value is positive.

There is a second question. Can people use today's access to build what
they will be able to do tomorrow? **Even knowing every current message
route and cost cannot answer this question** in the example below. We also
need to know which routes builders may use and how they decide what to keep.

![A temporary link enables a second link that remains after the first is removed. Reuse changes sign with the build decision.](results.svg)

## One example you can check by hand

Sixteen towns lie on a ring. Keeping it costs four. A shortcut adds one
unit of upkeep. A hop costs four units. The budget of 23 covers upkeep
and **one chosen task**. All 240 ordered pairs of different towns are
potential messages. Every pair was physically connected from the outset.

* Without shortcuts each town can reach eight others. A temporary shortcut
  between 0 and 8 opens 50 pairs and loses none. Access rises from 128 to
  178 pairs, or from **8 to 11.125 destinations per town**. Fourteen towns
  gain and two stay level. Both networks get exactly this service.
* Now offer a permanent connection from 1 to 9. Builders allowed to take
  the shortcut pay 5 upkeep, 12 to cross three edges and 2 for setup.
  That fits. The other builders need eight hops just to get there.
* Remove the temporary shortcut. Town 2 can now reach 10 via 1 and 9 in
  three hops. It previously needed eight hops without the temporary link
  and five even with it. **Neither previous network could do this for 23.**

## Does the gain last?

For eight build periods both networks receive the same sequence of offers.
One lets builders cross the temporary link. The other reserves it for
messages. Withdraw the temporary link and its fee. Test access again.
Each comparison below is the exact expected difference in affordable
ordered pairs, averaged over all possible offer histories.

| Starting network | Immediate pairs opened in both arms | Build every affordable link | Choose for final access |
|---|---:|---:|---:|
| Ring | 50 | +59.93 | +68.88 |
| Ring plus a permanent link between 4 and 12 | 50 | −5.41 | +30.32 |

The last column is an **exploratory follow-up**. The first run exposed a
loss. With an existing shortcut, holding final upkeep to the control's
bill gives a route advantage of 23.57 pairs. Paying the actual difference
in upkeep costs 28.98 pairs. The resulting loss disappears when **both**
arms can decline projects to maximise expected final access. This policy
knows the offer distribution and prices, without seeing the future draws.
It is an upper benchmark under those assumptions. Nobody here learns it.

### Why I would keep two numbers for R

In the first row under automatic building, the reusable arm ends with
187.93 affordable pairs on average. The control has 128. Of the 65.33
gains, 27.69 are outside both original sets of possibilities. There are
5.41 losses. All figures below use unrounded inputs.

| What survives withdrawal per initially opened pair? | After 1 round | After 8 | After 32 | Eventual |
|---|---:|---:|---:|---:|
| Net difference, $R_{\rm net}$ | 0.286 | **1.199** | 0.870 | 0.868 |
| Additional pairs outside both earlier sets, $R_{\rm new}$ | 0.080 | **0.554** | 0.841 | 0.845 |

The net ratio includes replacements for capabilities first provided by
the temporary link. The novelty ratio excludes replacements and counts
gross openings. The two quantities answer different questions. At eight
rounds, the net ratio exceeds one in 41 of the 210 settings with a
positive denominator against the message-only control. The novelty ratio
never exceeds one on that grid. The grid has no population weights.

**A value above one at a chosen horizon gives no growth threshold here.**
The first row passes one, falls below it, and settles. The set of goals
is finite. The next investment can help, displace something or do both.
The experiment grants the first link and the work budget from outside.

## What the real data can tell us

[PR #179](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/179)
measured directed reach in conda-forge. I used its published snapshots
and paper–tool matches to check two ways of mistaking other changes for
a change in functional capability.

* **Growth without choosing targets for usefulness.** Across 18 dates,
  the fitted annual growth in mean reach was 19.28%. Twelve generated
  histories matching each date's node and link totals gave 27.40–29.60%
  when each newcomer chose older targets uniformly. They end at
  1,627–1,696 reachable nodes on average, versus 51.93 observed. They are
  poor replicas of the real graph. They show that a fast increase is
  possible even under this simple wiring rule. They cannot isolate the
  effect of the real selection process.
* **Better targeting at constant capacity.** With five unit checks,
  switching from a frozen 2019 order to last year's order covers 134,679
  instead of 117,535 of 215,729 paper–tool matches in 2020–25. The list
  still exposes five distinct tools. Mentions only provide weights for
  this replay. They say nothing about the time to complete a task.

## What I would measure next

Take an independently specified panel of tasks, such as getting a verified
reply from the right person before a deadline. Record success, time,
effort, maintenance and who is excluded. Include goals that neither
network can initially achieve. Give both groups equal access to an aid.
Vary whether they can use it to create a lasting shared resource. Withdraw
the aid, keep paying for what remains, then test on fresh instances with
the same standards. Include work displaced by upkeep. A faster old task
is a saving. A previously unaffordable goal is an opening. A surviving
difference between arms is evidence about reuse under that intervention.

## Inspect or reproduce

[Plan](PLAN.md) · [First-run amendment](AMENDMENT.md) ·
[Definitions, derivations and controls](METHODS.md) ·
[Exact horizons](data/horizons.csv) · [All budgets](data/budgets.csv) ·
[Choice follow-up](data/choice.csv) · [Observed and generated reach](data/growth.csv) ·
[Slopes](data/slopes.csv) · [Rankings](data/ranking.csv)

Python 3.12 and 3.13, standard library. Run from this directory. The tests
work offline. The full replay needs three files at the revision below.
The [workflow](../../.github/workflows/collective-capability-check.yml)
checks them out sparsely and verifies all file hashes before using them.

```sh
python3 -B -m unittest -v
work=$(mktemp -d)
rev=5016bda7bfd1475222f0f64ad37a9a09383f2c9e
git fetch origin "$rev"
git archive "$rev" research/package-vortex/literature/data/counts.json \
  research/package-vortex/reach/results/snapshots_all_nodes.csv \
  research/package-vortex/reach/results/snapshots_live_nodes.csv | tar -x -C "$work"
python3 -B run.py "$work/research/package-vortex" "$work/data"
python3 -B choice.py "$work/data/choice.csv"
python3 -B figure.py "$work/data" > "$work/results.svg"
diff -ru data "$work/data"
diff -u results.svg "$work/results.svg"
```

One investigator wrote the proposal, code and interpretation. The graph
comparisons and finite construction are open to independent review.
The formal core is unchanged.
