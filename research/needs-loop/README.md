# When do kept inventions create enough new needs to keep going?

**Status:** a working note with two small simulations, 15 December 2026 (D71 in [DIALOGUE.md](../../DIALOGUE.md)). Outside the core. No Lean, no data, no outside reader, no literature audit. The plan and the predictions for Part B were committed before its code was run: [PLAN.md](PLAN.md).

## The short answer

In this model, inventions that create new needs are **not enough** to keep going. Three things are needed together:

1. each kept thing creates **more than one** new need on average;
2. each kept thing **earns more than it costs** to keep;
3. the search for answers **does not get diluted** by everything that has already been kept.

When the search stays nearby, they combine into one tipping point:

    s * (v - 1) > d * w

| Letter | Meaning |
|---|---|
| `v` | new needs that one kept thing creates, on average |
| `s` | what one kept thing yields, minus what it costs to keep |
| `d` | how fast an unmet need fades |
| `w` | how many neighbours have to be tried to find the answer |

This says what follows **if** inventions create needs. `v` is put in by hand. The model does not show that inventions create needs, and it does not make a new kind of usefulness.

## Where the question came from

The author shared the transcript of an explainer video on how a network can draw new faces from random numbers, and asked how new things can emerge. Three levels came out of that conversation:

| Level | What is new | Where |
|---|---|---|
| 1 | a new example in a fixed space | the video |
| 2 | something that was possible, but out of reach without stepping stones | Part A |
| 3 | a new need, which did not exist before something else was kept | Part B |

## Part A: make, test, keep, build

A computer wires up random logic circuits from one simple part. 22 useful jobs are listed in advance, three of them hard (AND, OR and XOR of eight inputs). Each version gets 200 000 tries, repeated 10 times.

| Version | Jobs found, median of 22 (range) | Hard jobs, median of 3 (range) |
|---|---|---|
| Dice only | 7 (7–7) | 0 (0–0) |
| Dice only, up to 40 parts | 9 (9–9) | 0 (0–0) |
| Keep random results, no test | 8.5 (7–11) | 0 (0–1) |
| Keep everything, no test | 11 (11–13) | 0 (0–0) |
| Full loop, only the hard jobs rewarded | 7 (7–7) | 0 (0–0) |
| **Full loop** | **22 (19–22)** | **3 (2–3)** |

Keeping without testing buries the useful parts. Testing only for the end goal removes the stepping stones. This repeats, in a smaller form, what Arthur and Polak (2006) and Lenski and others (2003) already showed. The list of jobs was written by hand, so nothing here goes beyond level 2.

## Part B: kept things create the next needs

The model is in [PLAN.md](PLAN.md). In short: every kept thing creates a few needs. A need is met by combining that thing with one particular other thing. Needs that are not met in time fade. Tries are paid from the budget that is left after upkeep.

![Left: kept things over time for four designs; only the one that looks nearby and earns keeps growing. Right: the share of runs that go on, with the tipping point drawn as a line.](figures/needs_loop.png)

*Left: one run per design, `v` = 2, stopped at 5000 kept things. Right: 40 runs per cell, no outside support, stopped at 2000. The line was derived on paper before the run; it is not fitted.*

### It behaves like an epidemic that can create its own susceptibles

One kept thing leads on average to `R = v * p/(p+d)` further kept things, where `p` is how fast an open need is met. Above 1, needs pile up. Below 1, they run out. Two things follow.

- **The turning point is not the end.** When `R` drops to 1 there is still a stock of open needs, so growth goes on until it is used up. With everywhere-search on outside support alone, the turning point is at 142 kept things and the runs end around 247.
- **Growth can end itself.** If any two things may have to be combined, every new thing makes the next answer harder to find. Then `R` falls below 1 in the end, however many needs each thing creates and however much it earns, as long as needs fade and tries grow no faster than the number of kept things.

### Results against the predictions

| | Design | Predicted | Found (200 runs: median, 5–95%) | |
|---|---|---|---|---|
| B1a | everywhere, break even | stalls at 246 | 247 (217–273) | held |
| B1b | everywhere, earns | stalls at 532 | 533 (467–597) | held |
| B1c | nearby, breaks even | stalls at 401 | 394 (320–459) | held |
| B1d | nearby, costs more than it yields | stalls, at most 200 | 160 (139–174) | held |
| B1e | nearby, earns | goes on | 200 of 200 reach 5000 | held |
| B1f | everywhere, with search tools, earns | goes on | 200 of 200 reach 5000 | held |
| B2 | start from one need, 8 settings | matches the branching formula | largest gap 1.0 point (17.8% found, 18.8% expected; 4000 runs each) | held |
| B3 | grid of 169 settings | goes on only above the line | 2 cells on or below the line also reach 2000 | **failed as written** |
| B4 | neighbourhood grows with the total (power 0.25; 0.5) | stalls at 3928; 906 | 3781; 919 | held |
| B5 | every thing and pair written out, 40 runs | same as the count version within 10% | 244 against 247; 389 against 394 | held |

**The failed prediction.** One of the two cells lies exactly on the line, the other just below it. A check made afterwards ([followup_b3.py](followup_b3.py)) puts the cause in the stop at 2000. With 400 runs each, the cell on the line reaches 2000, 8000 and 32 000 in 65, 33 and 17 runs. The cell below it does so in 3, 0 and 0. Runs near the tipping point can last long before they end. The prediction should have allowed for that.

For the same reason, "goes on" in this note means "reached the stop". The simulation cannot show that a run never ends; only the formula says so, inside the model.

### Two ways out of the dilution

- **Look nearby (B1e).** This works only while the neighbourhood stays small. If it grows with the total, even slowly, the stall comes back later (B4). It also assumes that answers are nearby. If only a share of the needs has a nearby answer, `v` counts only that share.
- **Let kept things improve the search itself (B1f).** Here tries gain power in step with the number of kept things. That strength was chosen, not derived. Weaker tools only postpone the stall; the next section shows by how much.

### Learning to learn: how strong does it have to be?

The author read B1f as second-order evolution: "learning leads to more capacities to learn - an R of learning capacity" (D71). This section was added after that remark. It is **exploratory**, not in the plan ([followup_tools.py](followup_tools.py)).

Let the power of each try grow as `K^g`. With `g` = 1, 1% more kept things make each try 1% more powerful. Search is everywhere, kept things earn, 50 runs each, stopped at 20 000.

| `v` | `g` | Median final size | Runs that reach 20 000 |
|---|---|---|---|
| 2 | 0 (no learning to learn) | 533 | 0 |
| 2 | 0.5 | 1261 | 0 |
| 2 | 0.8 | 9503 | 0 |
| 2 | 1 | – | 50 of 50 |
| 2 | 1.5 | – | 50 of 50 |
| 0.9 | 1.5 | 85 | 0 |

Inside this model:

- **It has to keep pace.** With `g` below 1, learning to learn delays the stall, sometimes by a lot, and does not prevent it. From `g` = 1 it can.
- **It cannot replace new needs.** However good the search becomes, `R` never exceeds `v`. A perfect learner with too little left to learn still stops (last row).

**What is not modelled.** `g` is put in by hand, and learning capacity is not a thing of its own here: it cannot be lost, forgotten or become outdated. A real "R of learning capacity" would count how much new learning capacity one unit of it creates before it is lost. That needs a model with two kinds of kept things, answers and ways of learning, each helping to make the other. [Cumulative reproduction](../cumulative-reproduction/THEORY.md) (section 7) already has the condition for two coupled kinds at fixed rates: each can be too weak to go on alone, while together they go on, if the help between them is strong enough.

## What it adds here, and what it does not

- [Cumulative reproduction](../cumulative-reproduction/README.md) already has growth, loss, upkeep and a ceiling in this repository. It counts items and says that it does not represent item identities or needs. This note adds needs that belong to the thing that made them, and it leaves out loss of kept things.
- Step 5 of [CORE.md](../../CORE.md) says a kept item counts as cumulative only if it opens more than it costs. Inside this model, the tipping point says how much more: the earnings have to beat fading times search width. That is an illustration, not a new result for the core.
- It does not answer whether a learned method really opens a new task. The pilot in [#170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170) tested that for learned compressions and did not demonstrate it. In the terms used here, `v` may be close to zero there. That is evidence against assuming `v > 1`.

## Limits

- **`v` is assumed.** So are the fixed values of `s`, `d` and `w`. In reality each would change as things accumulate.
- **Needs have no content.** The model counts novelty. It cannot say whether a need is worth meeting.
- **Nothing is lost** once kept, and one shared budget pays for everything.
- **Formula and simulation share their assumptions.** Their agreement checks arithmetic and code, not the world.
- **One assistant** wrote the plan, the code and this note (working agreement 7).

## Known neighbours

Not a literature audit. Nothing here should be called new until one is done (D47).

- Arthur and Polak, [The evolution of technology within a simple computer model](https://sites.santafe.edu/%7Ewbarthur/Papers/AP-Complexity.pdf) (*Complexity* 11(5), 2006): the model behind Part A. They note that real technologies bring needs into being, and that their own list of needs is fixed in advance. Part B starts at that gap.
- Lenski, Ofria, Pennock and Adami, [The evolutionary origin of complex features](https://doi.org/10.1038/nature01568) (*Nature* 423, 2003): a complex function evolved in 23 of 50 populations when simpler ones were rewarded, and in none of 50 when only the complex one was.
- Tria, Loreto, Servedio and Strogatz, [The dynamics of correlated novelties](https://arxiv.org/abs/1310.1953) (2013): one novelty makes others possible, in an urn model. **The closest neighbour found; compare with this first.**
- Steel, Hordijk and Kauffman, [Dynamics of a birth–death process based on combinatorial innovation](https://arxiv.org/abs/1904.03290): items made by combining items, with loss and sudden growth.
- Weitzman, [Recombinant growth](https://doi.org/10.1162/003355398555595) (*Quarterly Journal of Economics* 113(2), 1998): the limit lies in working through possible ideas, not in generating them. That is close to the dilution found here.

How they were seen: the first two papers through a tool that returns a summary of the full text; the next two as abstract pages, also through that tool; Weitzman only as an abstract in search results.

## What would test it

1. **Measure `v`.** In a record of inventions with the needs they answered (patents, software packages that depend on each other, medical devices), count how many later needs name an earlier invention as their reason. Is it above 1?
2. **Measure dilution.** Does the effort per new result rise with the total stock, or with the size of the neighbourhood?
3. **Let needs arise.** Replace `v` by a rule in which needs follow from what the things do. This is the step that would reach level 3 in earnest.

## Reproduce

```bash
cd research/needs-loop
python circuits.py        # Part A, about 2 minutes on two cores, needs numpy
python needs_loop.py      # Part B, about half a minute, standard library only
python followup_b3.py     # the check on the two failed cells
python followup_tools.py  # how strong learning to learn has to be, exploratory
python figure.py          # needs matplotlib
```

Seeds are fixed. `--quick` runs a small version of the first two and writes nothing.
