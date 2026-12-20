# A network that must remake itself

**Status:** brief, first run and Amendments 1 to 5 done (15 December 2026). See [DIALOGUE.md](../../DIALOGUE.md), D68b, D70 and D73. (This brief was numbered D68 on its own branch; the files here still say D68. On integration it became D68b, because #174 also used D68; see D106.)

**In short (after Amendment 4, which repaired the accounting the external review found faulty):**
- A self-maintaining network can grow from a seed to fill its world, but a single network is a lottery: most never land a job before their start-up money runs out.
- Honest open routing keeps more networks functioning than going it alone (more in 16 of 20 paired worlds, fewer in 0). Policing turns free riding from a gain into a loss.
- Memory that maintains without growing keeps more structure through lean seasons, but changes no network's survival.
- The direct test of a self-financing vortex could barely be run in this world. Where money was actually invested (5 pairs), it paid itself back in 3 and fully financed a further round in 1. The question stays open.
- **Amendment 5** brings #177's needs loop into the network: each newly connected place creates `v` new needs. With `v` ≤ 1 no network grows past a small area; with `v` = 1.5 or 2 almost all do. Growth stops when new needs land where the network already is. In a world where money is the limit, investing in expansion paid itself back and funded further exploration in 10 of 17 pairs where kept things create needs, against 5 of 26 where they do not. It brought growth forward, not further ([RESULTS_AMENDMENT_5.md](RESULTS_AMENDMENT_5.md)).
- The first run's broken parts are repaired ([RESULTS_FIRSTRUN_V2.md](RESULTS_FIRSTRUN_V2.md)). All results are the assistant's and provisional. See [the review and response](../../verification/audits/2026-12-15-pr176/RESPONSE.md).

- [BRIEF.md](BRIEF.md): for an outside modeller. Give them that file only.
- [check_174_review.py](check_174_review.py): two checks from the review that led here.
- First run, by an outside modeller: [LITERATURE.md](LITERATURE.md), [DESIGN.md](DESIGN.md), [simulate.py](simulate.py), [RESULTS.md](RESULTS.md).
- [AMENDMENT_1.md](AMENDMENT_1.md), [amendment.py](amendment.py), [RESULTS_AMENDMENT_1.md](RESULTS_AMENDMENT_1.md): a follow-up after a review of the first run, by the assistant (not independent).
- [AMENDMENT_2.md](AMENDMENT_2.md), [emergence.py](emergence.py), [emergence_report.py](emergence_report.py), [sanity_cap.py](sanity_cap.py), [RESULTS_AMENDMENT_2.md](RESULTS_AMENDMENT_2.md): a new model with emergence, innovation and collaboration, by the assistant (not independent).
- [AMENDMENT_3.md](AMENDMENT_3.md), [emergence3.py](emergence3.py), [emergence3_report.py](emergence3_report.py), [RESULTS_AMENDMENT_3.md](RESULTS_AMENDMENT_3.md): reality and same-history counterfactuals, by the assistant (not independent).
- [AMENDMENT_4.md](AMENDMENT_4.md), [emergence4.py](emergence4.py), [emergence4_report.py](emergence4_report.py), [RESULTS_AMENDMENT_4.md](RESULTS_AMENDMENT_4.md): repaired accounting, reruns and a direct test of the vortex, by the assistant (not independent).
- [AMENDMENT_5.md](AMENDMENT_5.md), [emergence5.py](emergence5.py), [emergence5_report.py](emergence5_report.py), [RESULTS_AMENDMENT_5.md](RESULTS_AMENDMENT_5.md): needs that kept things create, after #177, and a vortex test where money is the limit, by the assistant (not independent).
- [firstrun_v2.py](firstrun_v2.py), [firstrun_v2_compare.py](firstrun_v2_compare.py), [RESULTS_FIRSTRUN_V2.md](RESULTS_FIRSTRUN_V2.md): the first run's broken parts repaired and rerun (Amendment 4, Part 4).

**Raw results are compressed.** The five per-run files `emergence_results.json`, `emergence3_results.json`, `emergence3b_results.json`, `emergence4_results.json` and `emergence5_results.json` are stored as `.json.gz` (about 7 MB instead of 59 MB). The code and the result notes still name the `.json` files, and the code is unchanged, so that it stays as it was committed before each run. Unpack before running a report or spot check:

```bash
gunzip -k *_results.json.gz
sha256sum -c RAW_RESULTS.sha256   # the unpacked files are byte-identical to the originals
```

The unpacked files are ignored by git. They are kept, not dropped: every number in the result notes is regenerated from them by the report scripts, and producing them again takes about 15 to 31 minutes per amendment on two cores.

## Where this comes from

The author asked for an adversarial review of pull request #174 (vortex building costs). Then he asked:

> "Are the network autopeiotic? I mean I think the idea was based on this thought experiment of reproducing robots - it is in the repo somewhere."

The thought experiment is [*The Arithmetic of Staying Alive*](../../Individual_essays/The%20artihmetic%20of%20staying%20alive.tex). Its robot is nothing but its own rebuilding. It must harvest at least what rebuilding costs, every cycle, or it is gone. It has no durable core and cannot coast. [CORE.md](../../CORE.md) names autopoiesis as the root of the ledger: "a system that is its own rebuilding".

The network in #174 is not like that:

| | The robot | The #174 network |
|---|---|---|
| What must be rebuilt | all of itself, every cycle | nothing; links never wear, the base star is fixed |
| What happens if it cannot pay | it is gone | its account goes negative; the links stay |
| Who builds | the robot | partly the network itself: the flow that builds a link runs through its own links |
| Who decides | the system | a planner outside it, who knows the future |
| What it makes | itself, and copies | a transport service for a customer |

A machine that makes something other than itself, like a factory, is what Maturana and Varela call allopoietic. The #174 network is one.

The author then said:

> "Yes go straight to the brief though - lets explore this new direction"

## What the review of #174 found

The review was written by an assistant of the same model family as the one that wrote #174. It is not an independent reading. Four points matter here:

1. **The gain in reach is built into the cost rule.** In #174, building a link costs more when the resistance between its ends is higher. Adding conductance anywhere never raises any resistance. So any improvement makes nearby links cheaper to build.
2. **The paid link may not be upgraded.** #174 keeps the link 0–4 fixed. `check_174_review.py` lets it gain up to 1 extra conductance. The outlay needed to survive the price cut then falls from 3.54 to 1.76, against an opening grant of 1.60. The resistance on the test link 1–2 falls only from 2 to 1.82, not to 1.16. Most of the staged financing and most of the gain in reach disappear.
3. **"Eight stages" is set by the deadline.** The closer the deadline is to the fastest possible time, the more often the network must reinvest, as with compound interest. Any number of stages can be forced this way.
4. **Upkeep.** The planned test used upkeep 0.1 per link. The follow-ups used 1/400. In #174's own access test, the final state's advantage vanishes at upkeep 0.026 (`check_174_review.py`). At 0.1 it reverses.

Point 4 is a hint for this direction. In #174 the more a network has to pay to keep its structure, the less that structure buys. A self-maintaining network makes that cost central.

## The idea, in plain words

- A self-making network keeps itself by delivering a flow and spending what it earns on rebuilding its own links.
- Published adaptive network models come close. In them, a link's strength responds to the flow it carries. As the assistant recalls, links that carry little flow fade (to be checked in the sources; the brief asks for this). Optimal networks for one steady flow are trees; loops appear when flows fluctuate or links can fail (Katifori, Szöllősi and Magnasco 2010; Corson 2010; abstracts read).
- So the expectation is the reverse of #174. A network that keeps itself alive by serving one job should prune what that job does not use, and lose reach. Reach should survive only when the world keeps changing.

## Hypotheses (conjecture)

1. **Closure:** a network with a local rule can pay for its own upkeep from the flow it delivers, in some range of conditions.
2. **Pruning:** under one fixed job, keeping itself alive costs it reach for other jobs, beyond what the amount of material explains.
3. **Variation keeps reach:** under a changing demand, it keeps structure that makes a new demand cheaper to take on, after upkeep, than for a network that never met variation.
4. **The vortex:** that retained structure can pay for itself, so that reach and upkeep feed each other rather than upkeep eating reach.

If 1 to 3 hold and 4 holds somewhere, the reading for Evolution by Emergence would be this: a system that must remake itself widens its reach only when the world keeps changing, and only where the extra structure pays its own way. That reading would still need its own argument. The experiment tests only the hypotheses.

## What is known and what is not

- **Sources checked.** The bibliographic details of the papers in the brief were checked against publisher or repository pages. Some abstracts were read. No full text was read. The brief asks the modeller for exact passages.
- **Not known to the assistant:** whether a network that pays its own upkeep from its own flow has already been modelled, and whether it keeps reach for flows it was not shaped by.
- **Related:** pull request #160 has a brief on loops and hysteresis in the same family of models. A modeller may share code between the two, but the runs and failure criteria are separate.
- **Who built it:** an outside modeller ran the first study. The assistant ran Amendment 1 after that modeller could not continue.
