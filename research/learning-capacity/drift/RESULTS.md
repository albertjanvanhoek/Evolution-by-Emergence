# One memory or the ability to keep learning? Results

*D77 · 15 December 2026 · model calculations, open for independent review*

**Status.** The [design](DESIGN.md) was committed and pushed to GitHub before any code existed. The run script and checks were committed and pushed before the run (18:31 UTC). The mechanism analysis in [explore.py](explore.py) was written after the run and is exploratory. A rerun from a clean folder gave identical files. No human reader has checked this.

**In one paragraph.** In a world where the plates come from a hidden region that moves now and then, erasing what a machine has learned once stops mattering within 40 rounds, as in PR #181 (D1 held). But the prediction that losing the *ability* to keep learning would keep costing failed, and in the opposite direction. A machine frozen at the fork identifies 0.016 to 0.025 more plates per round than one that keeps learning, whenever the region moves (D2 and D3 against). A designer with two fixed probes beats both (D4 against). The reason, found after the run, is that learning keeps the machine's probes inside the current region, where they mostly answer "yes". The fixed search rule, which treats every wiring as possible, gets more from probes that answer "no", and frozen probes drift outside the region and do exactly that. In this machine, what is learned (where the plates are) is not what the fixed search can use (where they are not).

![Plates identified per round, and the share of probes inside the current region](drift.png)

*Figure.* Region size six terminals; 4,096 histories per value of μ; rounds 41–60 after the fork. **a**, plates identified per round by each arm. "Erase once" lies on top of "keep learning". **b**, share of held probes with both terminals inside the current region. Paired 95% intervals for the differences are in [data/differences.csv](data/differences.csv); all are narrower than ±0.004 plates per round.

## The four predictions (region of six terminals)

| | Prediction | Result, late block (plates per round) | Verdict |
|---|---|---|---|
| D1 | Erasing once stops mattering at every μ | keep − erase between −0.0000 and +0.0003; every interval inside ±0.02 | **Held** |
| D2 | Losing the ability to update keeps costing at every μ > 0 | keep − freeze **−0.019, −0.025, −0.025, −0.016** at μ = 0.02, 0.05, 0.1, 0.2; all intervals below zero | **Against** |
| D3 | That cost grows with drift from μ = 0 to 0.1 | keep − freeze +0.000, −0.019, −0.025, −0.025 | **Against** |
| D4 | At μ = 0.05 the learner beats the designer | keep − designer −0.079 (−0.082 to −0.076) | **Against** |

Source: [data/report.txt](data/report.txt), [data/results.json](data/results.json).

## Details

**Learning does beat no learning.** Keep − singles is positive and grows with drift: +0.039, +0.048, +0.057, +0.064, +0.079 plates per round for μ = 0 to 0.2. So acquiring probes helps against a machine with none; it is continuing to *replace* them that hurts.

**Without drift, keep and freeze agree.** At μ = 0 the region never moves, all learned probes stay inside it, and keep − freeze is +0.0001 (−0.002 to +0.002).

**Smaller region, stronger effect.** With a region of four terminals, freezing beats learning by 0.032 to 0.046 plates per round for μ > 0, and at μ = 0 learning is worse than no learning at all (keep − singles −0.016).

**The whole-world check passes.** With a region of all twelve terminals, the plates are uniform over the 66 wirings whatever μ, as in #181. Keep's late-block mean stays between 0.426 and 0.430 across μ, keep − freeze stays within ±0.002, and the designer still leads by 0.026 to 0.030.

## Why freezing wins (exploratory)

[explore.py](explore.py) replays the first 1,024 histories with the step-by-step controller and records each probe pulse ([data/explore.json](data/explore.json)). Late block, region of six:

| | Probe pulses per round | Probe pulses answering "no" | Plates per round |
|---|---|---|---|
| keep, μ = 0 | 1.32 | 42% | 0.361 |
| keep, μ = 0.05 | 1.41 | 52% | 0.378 |
| freeze, μ = 0.05 | 1.29 | 67% | 0.397 |
| designer, μ = 0.05 | 2.00 | 68% | 0.448 |

The controller starts each plate with all 66 wirings and picks the test that splits them most evenly. A probe whose two terminals lie inside the current region is a good test in the controller's eyes, but on a plate from that region it answers "yes" more often than not, and a "yes" keeps many candidates. A probe outside the region almost always answers "no", and a "no" removes every candidate that touches either of its terminals at once. Learning copies solved plates, so it keeps the probes inside the region (85% at μ = 0.05). Frozen probes are left behind when the region moves (29% inside), and so they behave like the designer's. In a world without regions (all twelve terminals) the "no" share is the same for all three arms (68–69%), and the differences vanish.

## What this says

1. **One memory fades, as in #181.** After an erasure the machine relearns and the difference goes to zero.
2. **The ability to keep learning has no lasting value in this machine, and can do harm.** That is the opposite of the working note's hypothesis, and the opposite of what I predicted.
3. **The reason is a mismatch between what is learned and how it is used.** The machine learns *where* the plates are, but its fixed search rule profits most from tests about where they are *not*. Learning that adds to a menu without changing how the menu is searched can work against the learner.
4. **This sharpens the author's question rather than answering it.** "Learning leads to more capacities to learn" would here need the search itself to learn, for example to take the region as its prior. That is the step #181 left out, and this result says it may be the step that matters.

## Where I'm unsure or disagree

- **The mechanism is my reading after the run.** The diagnostic table is consistent with it, but it is exploratory and covers 1,024 histories.
- **It rests on #181's controller.** A controller that used the true distribution of plates, or learned it, could reverse the result. That is the next test, not a weakness of this one.
- **The world is chosen.** The region structure, its size and the drift law are mine. Two other region sizes give the same direction; other structures may not.
- **The note's mechanism is absent.** The note's case in which following a memory brings the learner to evidence cannot happen here, because the plates do not depend on what the machine does.
- **The designer is not free in principle.** Its two probes are assumed available without search; in a world where joint switches must be discovered, it would have to pay for that.
- **One investigator, one model family**, as in #181. Working agreement 7 asks for an outside check.

## Reproduce

From `research/learning-capacity`, standard library only:

```sh
python3 -B -m unittest drift.test_drift
python3 -B -m drift.run /tmp/drift && diff -ru --exclude=explore.json drift/data /tmp/drift
python3 -B -m drift.explore /tmp/explore.json   # exploratory diagnostic, a few seconds
python3 -B -m drift.figure /tmp/drift.png       # needs matplotlib
```

The run takes about 80 seconds.
