# A shared ceiling and the cost of a shared choice

**What.** PR #178's population model of self-rebuilding networks, rerun with one shared resource flow instead of a fresh patch for every daughter, and with a price for holding a choice among layouts in common. Dialogue entry D75.

**Status.** Pre-registered: [DESIGN.md](DESIGN.md) and the code were committed before the run. Standard library only; reproduced from a clean folder. No human reader has checked it.

**Result, with its limits.** Under a ceiling every arm persists with one daughter per network on average, and PR #178's extinction-versus-survival contrast becomes a 0.08% difference in how many networks the flow carries. Free alternatives add at most about 0.15% capacity, with a sign that depends on the cap. A price on holding a choice in common erases that gain at the smallest price tried, unless only a few producers must know. Kept every cycle, it costs 2% to 7% of capacity. The price factor λ has no measured value, and the price rule comes from a reading note, not a checked source. See [RESULTS.md](RESULTS.md).

**Files.** [model.py](model.py) (critical harvest, equilibrium mix, charges), [run.py](run.py) (all comparisons and verdicts), [test_ceiling.py](test_ceiling.py), [figure.py](figure.py), [data/](data/).
