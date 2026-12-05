# Rhythms: when do periodic schedules let a population mix?

**Status:** one pilot, run by the assistant, not independent (December 2026). See [DIALOGUE.md](../../DIALOGUE.md), D59.

The idea: move the prime story from the size of one network to the relation between cycles. Two rhythms that share no divisor meet in every combination of phases; rhythms that share a divisor only ever meet in part of them.

- [PLAN.md](PLAN.md): the pre-registration, committed before any run.
- [RESULTS.md](RESULTS.md): what happened, against the plan.
- [rhythms.py](rhythms.py): the simulation (about 7 seconds).

**In short:** a divisor shared by everyone's rhythm splits a population into groups that never meet, whatever the number of contacts. Identical calendars split it most. Prime or mixed rhythms mix fully at the same number of contacts, and one off-beat member reconnects a split population. The arithmetic decides *whether* a population mixes; how fast is mostly set by how often people show up. The zeta function appears as 1/ζ(2) (share of coprime pairs) and ζ(3)/ζ(2) (chance that two random rhythms ever meet).
