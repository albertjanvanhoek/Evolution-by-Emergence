# The same present, two different futures

*D109 · Research example · Conditional results in Lean, with synthetic inputs*

A hospital board has to decide whether to plan around a new service in two rounds. It will proceed if there is at least a 90% chance that the service will be ready. Two societies show the board the same accounts. Both have the same prices, profits, equipment and transport budgets. In one, owners can help pay for transport. In the other, they can only buy equipment.

**The first board can plan on the upgrade in round 2. The second has to wait until round 4.** Both eventually get it with probability one in this example. The difference matters to someone making a decision today.

Try [explore.html](explore.html) locally in a browser. Start with **Delay**, then **Same price, add a link**. Change the initial shortage with **Speed up**. The [exact table](deadlines.csv), [ownership experiment](OWNERSHIP.md) and [Lean proof guide](PROOFS.md) can be read directly here. No observations of a real hospital or country enter these examples.

## What must a society know about itself?

Let $s$ be the complete state, including rules and connections, and let $O(s)$ be the part people can see. Let $F(s)$ be a particular prediction, such as a deadline probability under a specified policy. There is a function of the snapshot alone that gives the correct prediction for every state **if and only if**

$$
O(s_1)=O(s_2)\quad\Longrightarrow\quad F(s_1)=F(s_2).
$$

[`forecast_iff`](../../formalization/cumulative-accessibility/CumulativeAccessibility/SharedProgress.lean) proves both directions. If every compatible state agrees, pick any one of them to forecast. A single pair that disagrees rules out an exact forecast from those observations alone. An average over possible hidden states would require a distribution over them. Identical complete states under the same law have identical forecast distributions.

Here the missing fact can be discussed in a meeting. **Can the owner finance the transport link, and will the contract direct the money there?** A balance sheet can omit the answer. A contract, or the response to a small funding request, can reveal it. For the two candidate rules considered here, observing which one operates is sufficient. No claim is made that every hidden institution can be learned this way.

## What a higher price changes

There are buyers, owners, a transport project, an equipment project, and a shared service. Buyers purchase one fixed bundle per round. Its base price covers costs. After that purchase, buyers could fund $a$ units of transport and owners could fund $b$ units of equipment. One unit of either costs one. The two budgets are separate.

A markup $m$ on the bundle transfers money from buyers to owners, reducing the buyers' transport contribution by $m$. Let $r$ be the amount the owner puts back into transport. In the full reinvestment case, owners buy equipment with the rest. The diagram shows one round. The price of the existing bundle differs from the future user fee for the new service.

```mermaid
flowchart TD
    B[Buyers] -->|"markup m"| O[Owners]
    B -->|"a − m"| A[Transport]
    O -->|"r"| A
    O -->|"b + m − r"| K[Equipment]
    A --> J[Paired attempts]
    K --> J
    J -->|"first success"| S[Shared upgrade]
    S --> B
    S --> O
```

Everything depends on what the two projects do together. An attempt to launch the new service needs one route component and one equipment component. A component can wait and can be used once. For arbitrary nonnegative integer deliveries $A_j,B_j$, the cumulative number of possible attempts by round $t$ is

$$
K_t=\min\left(\sum_{j=1}^t A_j,\sum_{j=1}^t B_j\right).
$$

Pair as soon as possible. The attempts in round $t$ are $K_t-K_{t-1}$. These are opportunities along a path with no prior success. One success is enough. An unused equipment unit is still an asset. It cannot transport a patient.

### When does profit slow progress?

For constant flows and $0\le r\le m\le a$, put $d=m-r$ and let $h=\max(a-b,0)$ be spare transport capacity. Full reinvestment preserves $a+b$ exactly. The number of attempts per round changes from $v_0=\min(a,b)$ to $v_1=\min(a-d,b+d)$.

| Net shift to equipment | Attempts per round | Example starting with 3 route units and 1 kit |
|---|---|---|
| $d=0$ | Unchanged | $3+1$ gives 1 pair |
| $0<d<h$ | More | $2+2$ gives 2 pairs |
| $d=h>0$ | Unchanged | $1+3$ gives 1 pair |
| $d>h$ | Fewer | $0+4$ gives 0 pairs |

If the owner keeps all the markup in cash, the inputs are $(a-m,b)$. The owner has the missing $m$ in cash. This delays progress exactly when $m>h$ and can never speed it up under these rules. The fully reinvested case is the harder test. Even spending all the money on a useful input can delay a service that needs both.

Assume that the next attempt fails with probability $q$ conditional on all previous failures, unchanged across arrangements. For $0<q<1$, the chance of availability by any positive integer deadline is strictly increasing in speed.

$$
P(T\le t)=1-q^{K_t}=1-q^{tv}\quad\text{for constant flows.}
$$

This follows by multiplying conditional failure probabilities. Lean uses that law explicitly and checks the recurrence, bounds, ordering and limit. With a shared sequence of outcomes the faster schedule can use every success available to the slower one by the deadline. The comparison then holds without picking a probability law, though strict improvement need not hold on every sequence.

### Two comparisons with different meanings

Take $a=b=2$, base price 5, $q=1/2$. Each round continues under a fixed purchasing contract through the planning horizon. The markup is one for the last three rows.

| Contract | Price | Route | Kit | Owner cash kept per round | Chance by round 2 | First round at 90% |
|---|---:|---:|---:|---:|---:|---:|
| At cost | 5 | 2 | 2 | 0 | 15/16 | 2 |
| Take cash | 6 | 1 | 2 | 1 | 3/4 | 4 |
| Invest only in equipment | 6 | 1 | 3 | 0 | 3/4 | 4 |
| Invest the markup in transport | 6 | 2 | 2 | 0 | 15/16 | 2 |

Compare the first and second rows to isolate taking cash. Compare the last two to isolate the routing rule while holding the markup and total investment fixed. One feasible change is to allow and commit the owner to finance the missing route. Cost pricing is another. When $a=3,b=1$, the same one-unit markup invested in equipment instead **raises** the probability from 75% to 93.75%. The mechanism predicts a reversal when the bottleneck changes.

## Who is worse off?

**First measure the option.** Define a qualifying service by five conditions that must hold together. Here one successful rollout delivers all five by construction.

| Service | Time to reach care | User fee | Equipped bays | Treatment options | Safety checks |
|---|---:|---:|---:|---:|---:|
| Existing | 40 minutes | 5 | 1 | 1 | 1 |
| Upgraded | 20 minutes | 3 | 4 | 3 | 2 |

These are hypothetical specifications. Counting safeguards measures availability of those features. Patient safety, treatment efficacy and quality of life would need separate evidence. An attempt tests whether the service can be launched. It is not a clinical trial.

**Then measure personal access.** Let $u_i$ and $w_i$ be person $i$'s chances of meeting the target without and with rollout. Hold these conditional chances fixed across contracts. A change in the rollout probability from $P_0$ to $P_1$ changes their chance by

$$
(P_1-P_0)(w_i-u_i).
$$

If every owner and every buyer depends on this service and benefits from it, each loses a chance of timely access when rollout slows. With universal access to the upgrade and no current substitute the loss is **18.75 percentage points** by round 2. Someone with chances 40% and 80% loses 7.5 points. An owner with an equivalent private service before and after loses nothing on this measure.

**Finally count the money.** Consider one owner and 99 buyers. Let $V_i$ value having the service in time relative to missing the deadline, already allowing for personal access. Work in a common unit with linear utility. The direct two-round transfers are $c_0=2$ for the owner and $c_i=-2/99$ for each buyer. They sum to zero. With $P_0-P_1=3/16$ the change is

$$
\Delta U_i=c_i-V_i(3/16).
$$

The cash case gives the owner the full two units. In the reinvestment case we can give the owner the same credit by valuing the extra residual claims at par. This is an extra valuation assumption. It gives no second cash payment and does not value every use of spare equipment. It assumes the buyers also forgo claims worth their payment. These direct valuations are separate from the shared service benefit.

| Value of timely rollout to each person | Owner change | Each buyer's change | Sum over 100 |
|---|---:|---:|---:|
| 16 | −1 | $-3-2/99$ | −300 |
| 8 | +0.5 | $-1.5-2/99$ | −150 |

The owner loses overall exactly when their value exceeds $32/3$. The first row is an example of a strict loss for every person. The second shows why aggregate loss alone cannot establish that. With different preferences, substitutes, future returns or uses of reserves, the private comparison must be recomputed.

## How a rule can change the future

In the [interest model](OWNERSHIP.md), a growing concentration of claims can activate a wealth levy. A coalition may be able to veto that response. Both societies can follow **the same observed trajectory**, including their current tax law, right up to a vote. The veto only becomes visible when the rule is tested.

An optional experiment joins the models. Suppose the vote also permits and commits a separate service contract to fund transport. Both contracts have the same price and gross markup. The coalition's veto leaves the equipment-only contract in place. [`common_history` and `divergence`](../../formalization/cumulative-accessibility/CumulativeAccessibility/InstitutionalMemory.lean) prove agreement before the vote and different rollout probabilities at every positive project deadline under that coupling. The levy never finances the project. Linking both decisions is an explicit institutional assumption. A society could vote on them separately.

In EbE terms the candidate for capture is a persistent rule that lets a group direct resources in a way that degrades a shared capability. The party receiving the payment can depend on that capability too. [P10](../../PREDICTIONS.md) concerns conservation under transfer. Here the instantaneous total is conserved while the number of complete attempts by a date changes. [Bottleneck allocation](../../formalization/cumulative-accessibility/CumulativeAccessibility/BottleneckAllocation.lean) uses a product of two capacities. Here an indivisible pair is needed. [Transparent pricing](../transparent-pricing/README.md) considers access at today's price. This example follows the time until a different option becomes feasible. See also [structural epistemic dynamics](../structural-epistemic-dynamics/README.md) and [making a future](../making-time/README.md).

## What could overturn this explanation?

1. **Track the marginal payment.** Does paying an extra unit actually displace the complementary investment? If buyers spend less elsewhere or a lender fills the gap, the posited channel can disappear.
2. **Measure the bottleneck before the change.** Record delivery dates, inventories, staffing, costs and failed attempts. If two investments substitute for one another, the pairing assumption needs replacing.
3. **Choose the deadline and service threshold in advance.** Estimate rollout separately from access by income, geography and ownership. Evaluate actual quality and safety independently. Include people who never reach the service.
4. **Compare projects with different financing rules.** Test whether the effect reverses across pre-existing shortages, accounting for demand, risk and why the rules changed. A markup can also increase the success chance per attempt. If that happens compare $q_1^{K_1}$ with $q_0^{K_0}$ directly. Fewer attempts alone no longer decide the result.
5. **Account for other returns.** Test whether reserves protect later capacity or whether a private substitute insulates the owner. Neither the wiring nor the willingness to pay is identified by the observed price.

This is an existence result and a set of conditional predictions. It supplies no estimate of the sign or size of the effect in an actual economy.
