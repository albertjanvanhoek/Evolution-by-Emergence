# Can a network become dependent on its own progress?

16 December 2026 · D88 · Exploratory mathematics and executable counterfactuals

A tree takes resources from its surroundings and changes what other
organisms can draw on. Some of those changes affect what the tree itself
can obtain later. Can two partners that renew each other's conditions of
existence be forced into increasingly complex organisation?

**The pair can live indefinitely on a simple exchange. But it can spend
its own surplus on infrastructure that later makes a longer cycle
necessary just to keep going.** In this model, the highest gross output
can coincide with no margin for recovery. The result concerns the timing
of work. A simple rule reading physical reserves can produce that timing.

[The experiment](PLAN.md) · [Derivations](METHODS.md) ·
[The critical case](BOUNDARY.md) · [Follow-up design](FOLLOWUP.md)

## The counterfactual

Follow the same two partners through six investments. They start with
two stores, no savings and the ability to produce half a unit of surplus
per round. They buy more storage whenever they can pay for it. Each extra
cell costs 1/24 of a unit each round. The environment and prices stay fixed.

By round 94 the pair can produce 7/8 of a unit per round. Keeping the
extra storage now costs exactly 7/8. Savings are zero at this point.
Remove **one unit** from A. All four continuations start with the same
reserves of eight and two and no cash.

| Decision after the loss | What the pair can still do |
|---|---|
| Keep all cells with only the usual exchange | Even the best rearrangement pays for at most **15 more rounds**. |
| Allow a single direct transfer of one unit | Failure can be postponed to **44 fully paid rounds**. |
| Let B give A two units once, before the second payment | A nine-round recovery restores the original eight-round cycle. **All infrastructure can be maintained indefinitely.** |
| Retire the last three empty cells without cost or refund | A seven-round routine returns both reserves to their starting levels and adds **3/4 of a unit** to savings every cycle. It can repeat forever. |

![Surplus, maintenance and minimum period as the partners buy storage, followed by four continuations from the same damaged state.](regeneration.svg)

This price and event were selected **after** examining the planned
expansion paths. The [reserve argument](BOUNDARY.md) applies more
generally at the critical bill. The program checked 15,917 legal
state–action combinations and 154 single-store losses across eleven
levels. It also tried every continuation after each of 16 one-unit
losses on the eight-round cycle. Depending on timing and which partner
lost the unit, the network could look healthy for another 5 to 54
fully paid rounds. In every case it eventually failed if it had to
retain the installation using only the ordinary exchange. Failure means
missing a replacement or a bill.

**What did the transfer change?** On the longest unaided path one
partner finishes with nothing, the other with 16. In the successful
alternative, after the first round A has 3 and B has 16. Move two from
B to A. The pair still holds 19 but can now pay for a larger activation
at A. Its return to B leaves enough for the intervening bills.
The [transfer check](BOUNDARY.md) came after seeing the stranded reserves.
It allows one timely, costless transfer in either direction and assumes
the ability to coordinate it. One initial hand calculation failed. The
record preserves that error and the [verified rescue](data/rescue.csv).

## How tomorrow's harvest is produced

[PR #184](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/184)
gave its network the same gross budget each period. Here A and B have
separate reserves. Both have to replace themselves every round. They pay
before receiving. Work by A enables B to capture resources from outside
and vice versa. A broken return path leaves no indefinitely viable
state in the twelve designs tested.

Each unit of effort mobilises three external units, with one lost per
activation. Sending one unit of effort enables two units of harvest.
Sending four together enables eleven. B can supply one unit of effort
per round. A can wait and work in batches. The partners store what fits
before releasing the excess. This asymmetry and the saving from batching
matter. The pair is an abstract accounting model. It has no fitted
ecological parameters.

### What survived the checks?

* **Survival alone does not force progress here.** Give each partner
  two units. Both spend one on replacement and one on service. Both
  receive two. This repeats forever with no growth and no spare output.
  That initial state also cannot finance a first upgrade.
* **Timing matters beyond the average.** Add a third service which
  enables both harvests and needs 5/6 of a unit every round. With stores
  of 7 and 12 the pair can just supply that rate. The shortest viable
  cycle takes six rounds. The service must be able to carry five bills
  between deliveries. With space for only four, every schedule fails.
  This shared dependency was imposed in the [follow-up](FOLLOWUP.md).
* **Longer cycles need no inner clock here.** At the smallest storage
  sizes for maximum output, A works when full. B works every round. The
  stores carry the timing. Giving both partners a proportional return of
  two per unit instead removes the gain from batching. Routing the original
  return to its own worker allows a one-round optimum at every tested level.
* **Equal protection and maximum output can favour different allocations.**
  With ten cells, splitting them 5 and 5 protects the full pair against
  the loss of four units from either store. The best split for sustained
  work is 4 and 6. It raises output from 1/2 to 2/3 but tolerates only
  three units lost from full stores and just one at the worst phase of
  its productive cycle. This shock test requires the two partners to
  survive. It imposes no extra bill.
* **Expansion can be financed and still end in failure.** Starting at
  level 2, free upkeep lets the pair buy its way to the imposed ceiling
  of 12 at round 78. At prices 1/16 and 1/10 the same spending rule
  misses a bill in rounds 125 and 84 respectively. A rule requiring an
  improvement in net output avoids both failures. The rules are supplied
  and know the prices. The network never learns them.

## Which quantity should we measure?

Call $W$ the **regenerative capacity** of this pair in work units per
round. It is the greatest sustained output after paying for both roles
and returning their reserves to the initial state. For stores U and V,
$W=1-1/q$ where $q=\min(U-1,\lfloor V/2\rfloor,12)$. The shortest
cycle attaining it has length q. A search over every action agreed with
the formula for all 195 paired designs. The [proof](METHODS.md) gives
the bound and an attaining schedule.

For a service that can carry h future payments, the greatest affordable
recurring demand falls to $1-1/\min(q,h+1)$. Subtract actual recurring
commitments to get the margin. A separate recovery test asks what can
be lost before *every* continuation fails. Their units differ. A single
reproduction number would obscure those differences.

## What this leaves open

The hypothesis worth carrying forward is narrower than a law of growing
complexity. **Investments can change what future generations must do
to retain the organisation they inherit.** In this experiment a supplied
investment rule creates the obligations. Whether the partners would
develop that rule, abandon an obligation, find a substitute or simplify
is open. The model tests neither a political system nor a general moral
claim about equality.

There is an empirical precedent for looking at both directions of an
exchange. [Kiers et al. (2011)](https://pubmed.ncbi.nlm.nih.gov/21836016/)
reported that plant and fungal partners adjusted resource transfers in
response to what their partners supplied. [Odling-Smee et al. (2013)](https://pubmed.ncbi.nlm.nih.gov/23653966/)
distinguish changing an environment from subsequent evolution in response
to it. Neither source establishes the equations or the timing thresholds
here.

A discriminating next test would use records of actual shared services.
Estimate production, payment timing, accessible reserves and recurring
costs **before** a recorded disruption. Compare cases with similar average
surplus and different delays. Predict the first missed renewal on held-out
histories. Compare this with a predictor using only average surplus.
A failure of timing and accessible reserves to improve prediction would
count against applying this mechanism there. Track substitutions,
emergency transfers and service retirement as possible explanations.
The present study contains no such observational validation.

## Inspect and reproduce

Python 3.12 or 3.13, standard library. Run from this directory. The
[workflow](../../.github/workflows/regenerative-capacity-check.yml)
rebuilds the tables and diagram offline after checkout and Python setup.

```sh
python3 -B -m unittest -v
work=$(mktemp -d)
python3 -B run.py "$work/data"
python3 -B service.py "$work/data"
python3 -B boundary.py "$work/data"
python3 -B transfer.py "$work/data"
python3 -B figure.py "$work/data" > "$work/regeneration.svg"
diff -ru data "$work/data"
diff -u regeneration.svg "$work/regeneration.svg"
python3 -B run.py "$work/ledgers" --full-trace
```

| Calculation | Evidence |
|---|---|
| [Physical ledger](renewal.py) and [cycle search](optimizer.py) | [All designs and controls](data/designs.csv), [storage splits](data/allocation.csv), [cycle phases](data/phases.csv) |
| [Paid expansion](expansion.py) and [main run](run.py) | [36 paths and upgrade dates](data/expansion.csv), [recurring commitments](data/commitments.csv) |
| [Shared service and shock tests](service.py) | [56 service settings](data/service.csv), [shock protection during production](data/protection.csv) |
| [Critical bill check](boundary.py) | [Weighted reserve audit](data/bound.csv), [last funded schedules](data/damage.csv), [retirement replay](data/retirement.csv) |
| [One direct transfer](transfer.py) | [Minimum transfer](data/transfer.csv), [nine-round recovery](data/rescue.csv) |
| [Tests](test_renewal.py) and [figure source](figure.py) | Exact arithmetic in the ledgers. Display only uses decimal plotting coordinates. |

A pair witness reads `x/y:a/b` for the initial reserves and efforts on
each round. In a service witness the first two fields are the stores,
then comes C's exact balance before the colon. Empty rates mean no
viable cycle. Tolerance −1 means the initial state is already outside
the viable set. The optional full trace records the cumulative ledger
every round. Prices, rates and balances use exact fractions.

One investigator designed the examples, ran the checks and wrote the
interpretation. Independent review remains open. The proofs are written
arguments with finite checks. The Lean core is unchanged.
