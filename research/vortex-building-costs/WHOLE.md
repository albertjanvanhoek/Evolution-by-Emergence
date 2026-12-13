# Whole links with the paid connection fixed and a permanent payment cut

An **exploratory** proof using the star singled out by a [planned sensitivity check](CENSUS.md). It changes the goal and timing of that test. Its conclusion depends on restricting the available upgrades. The last section gives a half-link counterexample. See also [the subsequent review](REVIEW.md) for what happens in the fractional follow-up when 04 may be strengthened.

## Rules and result

The initial star is 01, 02, 03, 04. Its four base links stay fixed. Only the six missing pairs are available. Each new link has unit conductance. While building one, incremental commissioning work uses the partly built link, but only completed links can be used to earn. Service can resume between purchases at any time. All prior and subsequent orders, simultaneous cash payments, banking and free removal of additions without salvage are allowed. The model excludes borrowing and extra compensation for building.

A unit service between 0 and 4 costs its effective resistance per time. It earns 1 until service time $T=7.37$, then 0.45 forever. Each added link costs $h=1/400$ per time. The opening reserve buys exactly one link. [The work law](NETWORK.md) is in force. There is no prescribed end graph, only continuous solvent service.

**Result.** With these parameters the network can pay for two more upgrades out of savings and remain solvent indefinitely. Suppress either the operating gain or the reduction in construction work at either of the two transitions and solvency becomes impossible even if that competitor pays no added upkeep. These are engineered interventions on the two bills. They do not measure free energy or discovery.

## Construction

Join vertex 4 to each of the three other leaves in turn. After $k$ such spokes the service resistance is $2/(k+2)$ from the parallel routes. The resistance between 4 and the next leaf is $1+2/(k+2)$. The three bills are therefore

$$
a=1/2+\ln 3,\quad b=1/2+\ln(8/3),\quad c=1/2+\ln(5/2).
$$

Pay $a$ with the opening grant. The rates before the cut are $s_1=1/3-h$, $s_2=1/2-2h$, $s_3=3/5-3h$. Wait $b/s_1$, spend all those earnings on the second link, wait $c/s_2$, then spend those earnings on the third. This takes **7.337252 or less**. The final cost is $0.4+3h=0.4075$, so after the price falls the retained network earns 0.0425 net per unit of time. No further changes are needed.

## Why substitution does not defeat the example

1. **Every viable graph contains all three spokes.** If one is missing, even the complete graph minus that spoke has resistance $7/15>0.45$ for service 04. This follows by the unit voltage equations or the checks over [all 64 retained subsets](persistence.py). Deleting further links cannot reduce resistance. After the cut every nonviable state without all spokes loses at least $7/15-0.45$ per time. Any successful post-cut purchases could have been paid for at the cut by spending the same cash immediately.
2. **No one can buy four additions in time.** Give away all upkeep. Even allow an extra grant $0\le d\le0.01$. The first two purchases cost at least $a,b$. Before the second purchase no state earns more than $1/3$ net, so it takes at least $3(b-d)$ time. Even with the complete graph the rate is at most $3/5$. For $T\le5b$, funds above the first $a+b$ cannot exceed $(3/5)(2b+3d)$. To see this, bound earnings up to the second purchase by its time divided by three, and everything after it by time times $3/5$. The most favourable split is the earliest possible second purchase. If the second purchase were made after the cut, the same work could be attempted at the cut. For purchases three and four, the pre-build resistance of an absent leaf pair is at least 1 and $2/3$, respectively. The former follows by enumerating the subsets of up to two additions, the latter by the complete graph minus one edge. The two bills together are at least $1+\ln 2+\ln(5/3)>2.20397$, while at most 1.79500 is available. These bounds also cover dismantling and repurchase.
3. **Only the six permutations of the three spokes remain.** Their costs and rates are identical. In all comparisons below the earning rates between purchases are nondecreasing. Building as soon as possible is optimal. Money banked early is allowed but cannot earn faster than the next state.

## Four interventions

Number the purchases, not the dates. A price intervention computes one purchase without the immediately preceding link, then restores normal pricing. A cash intervention denies the operating saving caused by the preceding purchase until the next purchase. It gives the earlier service rate during that interval. In all interventions waive **every** added upkeep charge permanently. All other features of the actual network remain available.

| Route or intervention | Time for three spokes if the first price continued | At $T=7.37$ |
|---|---:|---|
| Full, paying upkeep | $b/s_1+c/s_2$ ≈ 7.33725 | Survives |
| Price at purchase 2 without link 1 | $3a+2c$ ≈ 7.62842 | Fails |
| Cash for purchase 2 without gain from link 1 | Cannot fund purchase 2 | Fails |
| Price at purchase 3 without link 2 | $5b$ ≈ 7.40415 | Fails |
| Cash for purchase 3 without gain from link 2 | $3(b+c)$ ≈ 8.69136 | Fails |
| All purchases priced on the base | $5a$ ≈ 7.99306 | Fails |

The full route beats all four controls on $[b/s_1+c/s_2,5b)$ for the given grant. Increasing the grant by 0.01 still separates the policies at 7.37. An extra 0.02 lets the price-3 control finish in time. At $h=0.01$ the displayed interval is empty. The width is economically small and the parameters were selected. See [survival.csv](survival.csv) for outward bounds and the free-upkeep full control.

**Alternative commissioning protocol.** Charge the entire unit at the old network's resistance. Then $(a,b,c)=(5/2,13/6,2)$. With its own opening grant of $a$ and a different cut time of 10.70, the full route takes under 10.58953 and the quickest disabled three-spoke route needs more than 10.83333. A fourth purchase would need at least $8/3$ above $a+b$ against at most 2.618. This establishes existence under a second rule, not robustness to that rule at a common grant and deadline.

## A counterexample at precisely the original deadline

Allow half-links to operate. Keep charging full overhead even for a half-link. Deny **all** discounts from other added links. After the first spoke, spend $a$ on another full spoke, then $1/4+\ln 2$ on half of the third. This takes

$$
a/s_1+(1/4+\ln 2)/s_2<6.738.
$$

The service resistance is $3/7$ and $3/7+3h<0.45$. This arm survives easily. The whole-link conclusion at 7.37 depends on indivisibility. [The fractional analysis](FRACTIONAL.md) takes this objection literally and tests arbitrary increments under a different, earlier cut.
