# Rebuild the helper or charge the battery? The robot of "The Arithmetic of Staying Alive"

**Status:** model and checks (15 December 2026). See [DIALOGUE.md](../../DIALOGUE.md), D69, and [RESULTS.md](RESULTS.md).

- [robot_counterfactual.py](robot_counterfactual.py): the model, shared by the author on 15 December 2026 with a short post. Kept as received. It is an exact paired simulation of the self-rebuilding robot in [*The Arithmetic of Staying Alive*](../../Individual_essays/The%20artihmetic%20of%20staying%20alive.tex). A harvester A costs 6 to rebuild, or 3 with a recycler B. B costs 2, and works only when scrap is not frozen. A battery holds 2. Every machine expires each cycle. On a frozen first day, A either stores its last 2 units or rebuilds B. From cycle 2, both worlds follow the same rule.
- [anticipate.py](anticipate.py): adds two ways of choosing to the same world:
  - a robot that **weighs possible futures**: it knows the rules and what is left in the current season, but not the order;
  - a **clairvoyant** robot.

  Both are exact, by enumeration and dynamic programming.

Run (standard library only):

    python robot_counterfactual.py --check   # the model's own checks
    python robot_counterfactual.py           # traces, paired table, sensitivity
    python robot_counterfactual.py --csv     # the 400 paired histories
    python anticipate.py --check             # the comparison in RESULTS.md, checked

The CSV the author shared is not stored here. `--csv` regenerates it cell for cell; the shared file differed only in line endings.
