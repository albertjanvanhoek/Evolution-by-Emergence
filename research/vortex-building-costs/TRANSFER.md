# Construction savings at a fixed budget with the paid link frozen

**With link 04 fixed, low upkeep, resistance-based construction prices and free removal, the same trial budget can cover a specified end graph that initially costs too much.** This is a construction cost comparison. [Strengthening 04](REVIEW.md) can defeat it. In [the five-node model](FRACTIONAL.md) there are three possible links between the interior leaves. The paying job never calls for any of them explicitly. Take the same small budget at the beginning and again during service. A particular change using **any one** of those links is initially out of reach. By the time the network can pay for survival it must have made each of the three changes affordable in a separate trial. It could not already have built that much of even one of them.

This is a consequence of a designed model. The probe, its size and its budget were chosen after studying the model. The three options need never actually be exercised. [The stronger result near the fastest possible transition](REPEATED.md) asks how often access must improve.

## 1. Compare identical targets and budgets

Use the notation of [the fractional calculation](FRACTIONAL.md). The inherited star connects 0 to 1, 2, 3 and 4. The paid job runs from 0 to 4. Added links to 4 are the spokes. Call 12, 13 and 23 lateral links.

In a **separate** test, retain the current configuration for one unit of upkeep, reconfigure it and cover one unit of upkeep on the result. The gross budget is $B=1/4$ in both arms. There is no operating income during the test. The same commissioning rule, conductance caps and free removal without salvage apply. No money or time from this hypothetical test enters the survival calculation. Existing investment is sunk. Abandoning it brings no refund.

The end graph $Y_{12}(t)$ is the base star plus conductance $t$ on 12 and **nothing else**. Even the added spokes are removed. A target thus means the same organization from every starting configuration. It is an alternative use of resources. It need not survive the lower price afterwards. Repeat separately for 13 and 23. This implements the cost comparison in [working theory §§8–10 and 19](../network-vortex-theory/WORKING_THEORY.md) with a fixed one-period retention fee and a fixed one-period target fee.

## 2. Why removing old links cannot hide a cheaper route

For any construction history starting at $G$, keep a second graph containing the **largest conductance so far on each pair**, including the initial graph. Build on that graph only when a running maximum rises. At that instant it contains at least the conductance of the actual graph on every pair. Its marginal price is no higher, since adding conductance cannot increase any effective resistance. All other payments can be omitted. For a finite jump use the same argument over the increments within it. For continuous paths of finite expenditure, positive variation is finite by the material charge. Running maxima increase only at new highs and by at most that positive variation. Limits follow by continuity of the potential.

Thus total spending is at least the [potential increase](NETWORK.md) from $G$ to this graph of maxima, even when its edges never coexisted. The potential is strictly increasing in every conductance. To end with $t$ on 12 when there was none, it is cheapest to build 12 directly in the retained graph, then discard unwanted links. Any detour must cover at least that same potential increase.

## 3. What the displayed route gains

With three equal spokes of size $x=u/(1-u)$, the interior leaves have equal voltage on the paid job. **Adding any lateral link saves exactly zero on that job.** On a separate unit current from 1 to 2, the potentials at 1 and 2 relative to the hub are $\pm1/(1+x)$, with the others zero. Hence $R_{12}=2(1-u)$. The exact trial cost for $t>0$ is

$$
C(u,t)=3h\,\mathbf{1}_{u>0}+h+\tfrac12t+\ln(1+2(1-u)t).
$$

It increases with $t$ and decreases strictly with $u>0$. The jump in upkeep from the base to the first earning state requires its own check. [The calculated limits](transfer.csv) include both fees.

| Starting state | Largest affordable $t$ on 12, rounded |
|---|---:|
| Base | 0.10704 |
| First earning state, purchased with the grant | 0.12356 |
| After four upgrades paid for by service | 0.13478 |
| After all eight upgrades paid for by service | 0.15312 |

Along these equal-spoke configurations, eliminating $u$ gives a direct relation between measurements on two different pairs,

$$
R_{12}=\frac83-\frac{2}{3R_{04}} .
$$

Measuring the operating resistance alone would therefore predict the cost of the untried connection under this symmetry and charging rule. This identity need not hold on an asymmetric network.

The same gross budget opens a further interval of untried targets at every step of [this route](schedule.csv). Restoring the previous conductance for free before the test removes that interval. Later upgrades pay the same retention fee because upkeep is per active link. The initial upgrade pays a higher fee. If the construction price ignored every other added link, the log term would instead be $\ln(1+2t)$ throughout this route and the transfer gain would disappear. The service itself rewards the spokes, which also happen to help with this different construction job.

## 4. The construction comparison at 4.20 with 04 fixed

Set $t=0.11$ and $T=4.20$. Allow unlimited stages, partial links, every build order, saving cash and dismantling. The next steps cover asymmetric routes too.

### A. Two time bounds

Write $z$ for initial capital plus cumulative positive service margins up to the price change, ignoring losses. As in [the timing proof](THEOREM.md), every survivor must reach $z=W$ by the cut. For a net earnings cap $c$, the time to do so is at least

$$
\int_K^W \frac{dw}{\min(c,r(w))}.
$$

[The check](transfer.py) discards the first sliver of this interval up to $F(0.210514)>K$. It then uses 1,024 equal intervals in $u$ up to $223/531$, bounds each rate by the right endpoint and rounds durations down. With $c=1$ the result exceeds 4.0924. With $c=9/19$ it exceeds 4.2751. Two consequences follow.

* Before the cut and before raising $W$, every survivor must earn a net margin above $9/19$ for a positive amount of time. This requires $q>0.9$ because gross savings are $q/(1+q)$.
* Even the complete graph earns at most $3/5$ per time. Therefore $z(T)<W+(3/5)(4.20-4.09)=W+0.066$.

### B. There is too little time to have built the target already

Consider the graph of maxima from section 2 through the cut and, if necessary, up to viability after it. We may use a limiting graph $H$. It contains every pre-cut conductance, has $q(H)\ge q_*=3(223/531)$, and costs at most $z(T)$ from the base.

To justify the last step, any post-cut state with nonnegative margin has at least three active additions and $q\ge q_*$. Until such a state the network can only spend what it already had. More formally, if positive income ever accrues after the cut, take prefixes with a positive margin at the endpoint and arbitrarily little cumulative positive post-cut income. Their maxima graphs have cost at most $z(T)$ plus that income. Take a convergent subsequence in the closed six-dimensional conductance box. If no such income accrues, the network must still approach or reach $q_*$ or higher. Otherwise the loss rate stays bounded away from zero and a finite bank empties. In either case monotonicity and continuity of resistance and potential give the claimed $H$.

Each spoke in $H$ exceeds $1/4$. Even with all other edges full, reducing one spoke from 1 to $1/4$ raises service resistance from $2/5$ to $31/70>0.45-3h$. This follows from the rank-one formula, using a potential difference $1/5$ on that spoke in the complete graph. Thus each $u_i=x_i/(1+x_i)$ lies in $[1/5,1/2]$. Write $Y$ for the sum of the three lateral conductances in $H$. The [trial voltage inequality](FRACTIONAL.md) now gives

$$
q(H)-\sum_i u_i\le (3/10)^2 Y .
$$

In the same cost proof, correcting this possible deficit costs at most $4(3/10)^2 Y$. Material and the interior determinant charge at least $(1/2+(2/3)\ln(5/2))Y$ for lateral links. Subtracting the deficit correction gives

$$
D(H)\ge F(q(H)/3)+0.74Y\ge W+0.74Y.
$$

Consequently $Y<0.066/0.74<0.09$. This bound counts the largest amount ever installed on each lateral link before the cut, including amounts later removed. None can have reached 0.11.

### C. The same unvisited target now fits the same budget

Take a pre-cut earning state from A with $q>0.9$. Its lateral sum is below 0.09 by B. For any two of the interior leaves, say 1 and 2, the trial voltage bound and $u_3\le1/2$ give

$$
s=u_1+u_2>0.9-1/2-0.09/4>3/8.
$$

Ignore all lateral conductance to get an upper bound on $R_{12}$. Solving the interior equations with injections $+1,-1,0$ gives

$$
R_{12}\le 2-s+\frac{(u_1-u_2)^2}{1+\sum_i u_i}
\le 2-\frac{s}{1+s}<\frac{19}{11}.
$$

The first expression follows by substituting $v_i=(1-u_i)b_i+u_i v_4$ and $v_4=(u_1-u_2)/(1+\sum_i u_i)$, with $b=(1,-1,0)$. Any existing piece of 12 reduces the amount still to buy. Charge the full 0.11 anyway and all six initial fees plus the target fee. The comparison is

$$
\begin{aligned}
\text{base minimum} &= h+0.055+\ln(1.22)>0.256,\\
\text{later upper bound} &= 7h+0.055+\ln(1.19)<0.247.
\end{aligned}
$$

The same $0.25$ lies strictly between them. The argument works simultaneously for the three possible pairs, with one trial budget per alternative. Dropping every addition before the test restores the base cost. This compares retention with loss at equal gross resources.

## 5. Precisely what follows

At 4.20 in the restricted design, every survivor must improve its margin and make the three target configurations separately affordable by using its retained structure as scaffolding. A survivor might gain access on spending the opening grant. The analysis does not force eight separate transfer events at 4.20. The displayed route has them. The proof for all routes permits partial experiments below the stated size and does not guarantee that 12 has zero service value on an asymmetric route. It also leaves open how the system would choose, learn about or value the new options. All three are counterfactual opportunities.
