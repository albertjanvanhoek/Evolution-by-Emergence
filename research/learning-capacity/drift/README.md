# One memory or the ability to keep learning?

**What.** PR #181's plate machine in a world whose plates come from a hidden region that moves now and then. After 20 rounds of learning, five copies run on the same plates: keep learning, erase once, freeze updating, single switches only, and a designer with two fixed probes. Dialogue entry D77.

**Status.** Pre-registered: [DESIGN.md](DESIGN.md) was pushed before any code, and the code before the run. Standard library only; reproduced from a clean folder. No human reader has checked it.

**Result, with its limits.** Erasing once stops mattering, as in #181. Freezing updating does not cost: in a drifting world the frozen machine identifies 0.016 to 0.025 more plates per round than the learner, and a fixed designer beats both. An exploratory diagnosis suggests why. Learning keeps the probes where the plates are, but the fixed search rule gains more from probes that answer "no". This holds for #181's controller and this world; a search that learned the region could reverse it. See [RESULTS.md](RESULTS.md).

**Files.** [run.py](run.py), [test_drift.py](test_drift.py), [explore.py](explore.py) (exploratory), [figure.py](figure.py), [data/](data/).
