# Does redistribution improve joint survival?

16 December 2026 · Second exploratory follow-up · Specified after the
state and copying results, before the allocation calculations

Refilling stores improved survival in the first follow-up. It changed
both the quantity and the distribution of reserves. The question about
equality requires a comparison with **no change in quantity**.

## Intervention

Fix each of the four focal inherited pairs in turn. Start with the same
population of weather histories as in [the state comparison](FOLLOWUP.md).
At the end of 48 rounds, fork each surviving pair. Exactly once, before
the next loss, allow a lossless redistribution of the two integer stocks
within the original capacities. It cannot change the actions in the rule,
total assets, loss law or the identity of the partners. No new resources
arrive at the fork. Compare five policies.

1. Leave both partners as they are.
2. Minimise the absolute difference in stocks.
3. Minimise the absolute difference in fractions of capacity in use.
4. Choose uniformly among all allocations of the same total with each
   partner holding at least one.
5. Maximise survival prospectively over every allocation of the same
   total. This uses the known loss law and rule tables, with no knowledge
   of future draws. It is an upper bound for a single transfer.

Split ties uniformly. Compare exact survival over **another 48 risky
rounds** among the original survivors, and joint survival over 96 rounds
among all starts. For transparency, also show the probability of entering
a longer routine if losses stop immediately after allocation and the
mean number of units moved. Enumerate all 40 starting states for each
rule. Show all feasible splits of ten units under 0211, the total after
the two initial hits to A. This example was picked after the state check.

## How to read the outcome

Use 0211, the best reachable rule, as the focal comparison. Compare each
equalisation policy with doing nothing, with a random transfer and with
the one-time optimum. Test transfer of the sign to all three other rules.
An advantage over doing nothing in this population is an average effect.
A claim of universal optimality fails on even one feasible total with a
strict loss against the best split. A claim of necessity fails if a
less equal split ever ties or beats the most equal splits at that total.
Report both definitions. Distinguish stocks from equal exposure to risk,
equal rights or social justice. The partners are asymmetric by design.
This cannot test the latter claims.

Finally, check the distinction between long and indefinite survival.
With a loss at A every round, test the candidate potential `3x+y` against
every feasible mutual action. Bound the number of such losses a planner
can withstand even with full starting stores and complete information.
This concerns the original rules without transfers between rounds.
