# A record, the next observation and the repair bill

[Study overview](README.md) · [Protocol](PLAN.md) · [Planned results](RESULTS.md) · [Continuous-time example](FLYSIM.md)

This note gives the derivations for the discrete model. The action comes **before** the move and the observation comes **after** it. A correct action is worth 1, a stale action costs 1. Each observation costs $k$ and each attempt to repair a failed checker costs $c$. The effect of either operation starts next round.

## 1. What does the initial record buy?

A record of age $j$ still directs action for $0\le j<L$. Its expected action score, conditional on having received no new observation since acquisition, is

$$
g_j=2(1-m)^j-1.
$$

Before the first observation the chance of a miss is independent of hidden correctness. Each of the $j$ prior moves must have spared the target for the record to be correct. The learner never sees the score. It sees only the outcome of an actual check.

### Hold future observations fixed

Use the undamaged checker. Compare the keeper with an erased copy that receives exactly the keeper's observations, pays for them, and does nothing until the first one. After the first observation the two have the same record, including the possibility that both now have no record. If the original record expires before then, its direct contribution is already over. In $H$ rounds the expected cumulative difference is therefore

$$
J_K(H)-J_Y(H)=\sum_{j=0}^{\min(H,L)-1}(1-p)^j g_j.
$$

Here $Y$ denotes replay. Before each contributing action there have been $j$ active misses. The observation fees cancel. In the primary world this sum stops at $193/128$ after three rounds.

### Let the erased learner find its own evidence

Write $E$ for free erasure. In its first round the erased copy either waits or pays for a discovery and starts the next round freshly informed. Thus

$$
J_E(H+1)=(1-q)J_E(H)+q[J_K(H)-k].
$$

Let $\Delta_H=J_K(H)-J_E(H)$ and $v_H=J_K(H+1)-J_K(H)$. Rearrangement gives

$$
\Delta_{H+1}=(1-q)\Delta_H+v_H+qk.
$$

For the parameter range in the plan, $v_H$ converges to the undamaged stationary return $V$. Since $0<q<1$, this is a contraction with convergent input. Subtract the limiting fixed point, split the geometric sum at any fixed index and let the tail input tend to zero. Hence

$$
\lim_{H\to\infty}\Delta_H=k+\frac{V}{q},
\qquad \lim_{H\to\infty}\frac{\Delta_H}{H}=0.
$$

At the primary prices $V=837/2720$. The total gap tends to $4321/680$ (6.3544). The part left after subtracting the replay gap is $52731/10880$ (4.8466). It includes changed observation fees as well as changed information. This limit and the identities below were derived after the planned comparisons.

**Boundary.** With $q=0$, the erased state is absorbing. Under $p<1$ and finite $L$ the keeper also eventually misses an entire window with probability one. Neither the finite limiting formula above nor a claim of indefinitely self-sustaining checks follows in that case.

## 2. A second calculation using cycles

A cycle starts with a new correct record and ends just before the next such start. The next record is correct even when a check merely reconfirms the previous location. The upcoming damage draw is independent on each successful check. This makes the initial equipment distribution the same in every cycle.

Use $d=0$ for undamaged equipment. For equipment with repair let $d$ be the chance of failure and $r>0$ the chance that one attempt succeeds. Row and column order is working, broken. Define

$$
P=\begin{pmatrix}1-d&d\\r&1-r\end{pmatrix},
\quad v_0=(1-d,d),\qquad
v_{j+1}=v_j\,\mathrm{diag}(1-p,1)P.
$$

The row $v_j$ is unnormalised. It gives the probability of reaching age $j$ with each equipment state after $j$ rounds without an observation. Write $a_j=v_j\mathbf{1}$ and $v_{j,u}$ for the working component. In one cycle the expected numbers of active and correct rounds are

$$
A=\sum_{j=0}^{L-1}a_j,\qquad
C=\sum_{j=0}^{L-1}a_j(1-m)^j.
$$

Full feedback always locates the target, so put $\gamma=0$. With absence-only feedback a targeted check may find an empty site and clear the record. The probability of that event during a cycle is

$$
\gamma=\sum_{j=0}^{L-1}p\,v_{j,u}\,[1-(1-m)^{j+1}].
$$

The exponent includes the move **after** action $j$. A cycle can contain at most one such empty-site observation, followed by untargeted search. The expected number of paid observations per cycle is $1+\gamma$.

The row entering inactivity is $w=v_L+\gamma v_0$. An inactive learner with working equipment waits an expected $W_u$ rounds until discovery. With broken equipment it first waits $1/r$ rounds to repair. First-step conditioning gives

$$
W_b=W_u+1/r,\qquad
W_u=1+(1-q)[(1-d)W_u+dW_b]=\frac{1+(1-q)d/r}{q}.
$$

Thus $D=A+w_u W_u+w_b W_b$ is the expected cycle length. The autonomous two-state equipment process spends fraction $d/(d+r)$ broken and attempts once each such round. The net return per round under repair is

$$
V_c=\frac{2C-A-k(1+\gamma)}{D}-c\,\frac{d}{d+r}.
$$

This also covers the undamaged process with $d=0$. For $d>0$ without repair, failure eventually occurs almost surely. The last record expires within $L$ rounds. The limiting return without repair is zero, as it is when updating is frozen from the beginning. With repair the break-even price is therefore

$$
c_*=\frac{d+r}{d}\,\frac{2C-A-k(1+\gamma)}{D}.
$$

If $c_*<0$, even zero repair fees leave this action policy worse than permanent failure in the long run. A positive average is compatible with a loss on an early round. It does not show that the machine can pay every bill when it falls due.

### Check against state balance

[learning.py](learning.py) also tracks the probability of every reachable combination of age, hidden correctness, equipment state and replay status. In replay, the state describes the keeper and a flag suppresses the partner's actions until the first observation. Multiplying by the one-step transition matrix and adding the expected ledger gives each finite horizon. Linearity of expectation suffices for differences of means. No joint distribution of individual treatment effects is claimed.

For each arm the program solves the stationary equations with normalisation, checks every equation including the omitted one, and rejects negative mass. In the live arms the inactive working state is reachable by a run of misses and, when needed, a repair. It has a self-loop. A discovery from there restarts the process. The waiting flag in replay disappears almost surely. The disabled arms end in a single inactive state. These facts give one aperiodic recurrent class per arm over the stated range.

[Tests](test_learning.py) compare the four exact rates (correct, stale, checks, attempts) with the cycle calculation for both feedback rules. In the undamaged full-feedback case $A=[1-(1-p)^L]/p$ and $D=A+(1-p)^L/q$. Substituting these into section 1 gives a simple expression for the long-run cumulative gain from directing search, beyond the direct replay gap,

$$
\lim_{H\to\infty}[J_Y(H)-J_E(H)]
=A\left(\frac{p}{q}-1\right)V.
$$

The same multiplier of future value appears in the [continuous example](FLYSIM.md) when differentiating with respect to the action window. Neither calculation grants the learner a free, permanent source of observations.

## 3. What if the alternative can afford just as many checks?

**Exploratory.** This question arose after the [planned results](RESULTS.md). Use full location feedback and $p>q$. A fresh record raises the chance of another check. Checks therefore cluster. Does this schedule earn more than a constant observation probability at equal long-run expense?

Let $z=1/D$ be the guided policy's average checks per round. Set the uniform probability in each working round to $u=z(d+r)/r$. This matches $z$ because the equipment is working a fraction $r/(d+r)$ of the time. Both policies face the same repair process. The full-feedback observation clock is independent of movement, so $z$ and $u$ stay fixed as $m$ varies. Since both active and inactive working rounds occur, $q<u<p$. This comparison equalises average fees. It requires a system able to redistribute its checks across time.

Let $N_j$ be the number of working rounds in the first $j$ rounds after a correct observation, following the equipment clock whether or not a check occurs. For $j<L$, conditional on this clock, the probability of making it to age $j$ with no intervening check is $(1-p)^{N_j}$ for guided search and $(1-u)^{N_j}$ for uniform search. The probability law of the clock just after a check is the same in both. The stationary mass at age $j$ equals the rate of checks times the chance of reaching this age. Equal fees cancel. Therefore the difference in net return per round is

$$
V_{\rm uniform}-V_{\rm guided}
=z\sum_{j=1}^{L-1}
\underbrace{\mathbb{E}[(1-u)^{N_j}-(1-p)^{N_j}]}_{B_j}
[2(1-m)^j-1].
$$

For each $j\ge1$ there is positive probability of at least one working round, so $B_j>0$. For $L\ge2$ the difference decreases strictly and continuously from positive at $m=0$ to negative at $m=1$. There is **exactly one crossover** for these two policies with compulsory action and full feedback. For $L=1$ the sum is empty. Equal access $p=q$ also gives a tie throughout.

For $L=3$, $p=1/2$, $q=1/20$ and no damage, $N_j=j$ and $z=u=4/17$. The difference reduces to

$$
\frac{4}{17}\frac{9}{34^2}(86m^2-240m+77).
$$

Its only zero in the unit interval is $(240-\sqrt{31112})/172\approx0.369849$. This number comes from the chosen probabilities and payoff rule. It is not a measured biological threshold.

### Separate investigating a lead from committing to it

Change one constraint. Suppose the learner may investigate on exactly the same schedule while declining the payoff-bearing action. The best age-only rule with known $m$ and these exogenous clocks replaces $g_j$ by $\max(0,g_j)$. No action changes future information or equipment under this new assumption. Every summand is now nonnegative. Uniform checking weakly dominates and the two policies tie for $m\ge1/2$. In the fast three-round example, both earn $(4/17)(1-1/5)=16/85$ per round without damage.

This identifies a way to challenge the result in a moving system. Measure whether an agent can go looking for evidence while avoiding the cost of committing to a stale answer. If the same movement unavoidably does both, the optional-action calculation is inapplicable. If it can do both separately, the guided advantage in the fast world disappears here.

[schedule.py](schedule.py) checks the identity against exact stationary solutions for the compulsory policies. [Further tests](test_schedule.py) check the polynomial and separately recompute the optional action scores with a shortened scoring window per check. [The table](data/schedule.csv) gives the checks, repair rates, prices implicit in the net returns, and both differences.
