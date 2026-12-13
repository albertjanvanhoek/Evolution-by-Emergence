# Timing of reinvestment under an increasing earning rate

This model of compounding assumes that upgrades can be financed from operating savings, with an increasing attainable earning rate and no installation delay. The mathematical claim is about the number of times a better way of operating must actually be used to earn the means of changing again. The network example was designed after [the census](CENSUS.md). No empirical regularity or priority claim is implied.

## 1. An operating margin has two effects

Imagine a network that is paid for transporting a fixed load. Better connections save energy on that job. They can also save energy on a different job, the construction of the next connection. Those are different transactions. The first changes the rate at which the network can accumulate funds. The second changes how far those funds go. Charging both jobs against the same source of funds makes it possible to ask about solvency.

Suppose today's payment falls permanently at service time $T$. A configuration that can meet tomorrow's price can operate forever at that price. What matters today is how early the network can reach such a configuration. It may keep serving, build, bank earnings, or choose another route. Once the payment falls, every configuration short of viability loses money. Waiting in such a state can no longer finance the transition.

## 2. A timing theorem

Measure money in units of work. Let $K>0$ be the opening grant above a working base, and $W>K$ the minimum construction outlay that permits continuing service after the cut. For a state $G$, let $D(G)$ be a lower bound on cumulative outlay required to have that state. The money has been spent. It cannot be recovered by selling the structure.

Assume the following on the relevant interval.

1. Before the cut the service margin $s(G)$ is the payment rate less running costs and upkeep. All positive margin may be reinvested. No borrowing, external capital, interest or salvage. This assumes that the network can spend its operating savings. Changes cost work and take zero time on the service clock.
2. At any cumulative outlay bound $w$ in $[K,W]$, every state with $D(G)\le w$ has $s(G)\le r(w)$, where $r$ is positive, continuous and strictly increasing.
3. One **nested family** $G(w)$ attains those margins and costs. The grant reaches $G(K)$, then moving from $G(w)$ to $G(v)$ for $w<v$ costs exactly $v-w$. The state $G(W)$ can serve indefinitely at the lower price. At the specified lower price every state costing less than $W$ loses money. If available funds stay strictly below $W$, their loss rate is bounded away from zero (proved for the example below).
4. No missed work or suspension of the contract. The payment change is exogenous. The service clock is time actually serving, and a continuous policy must respect the same cash constraint at every instant.

**Count a stage when a new highest positive margin is used to earn funds.** A constant margin used over ten periods still counts once. Falling below the best rate and returning to it adds no stage. More formally, take the running essential supremum of positive earning rates up to viability, ignoring times of measure zero. Count its distinct positive levels used over nonzero intervals when it is a finite step function. A continuously increasing record uses unboundedly many levels. The final state is not counted unless its earnings are needed to continue building.

**Proposition.** The shortest service time to viability using at most $m$ such stages is

$$
T_m=\min_{K=w_0\le \cdots\le w_m=W}
 \sum_{i=0}^{m-1}\frac{w_{i+1}-w_i}{r(w_i)} .
$$

Equality at the deadline is allowed. The lower bound still holds with only a rate bound and a necessary outlay. Attainability uses the nested family. In general the best states at different budgets need not lie on one affordable path.

**Why even a clever alternative is covered.** Let $z(t)=K+\int_0^t \max(s(G_v),0)\,dv$ before the cut. This counts positive margins after upkeep and ignores losses. Cash on hand plus cumulative spending is at most $z(t)$. In particular $D(G_t)\le z(t)$. Every solvent route must cross $z=W$ by the cut. Otherwise it has access to strictly less than $W$ forever, since subsequent net earnings are negative until viability. A finite bank then runs out.

For a route with at most $m$ record levels, split the increase of $z$ at the successive record changes, stopping at $W$. At the start of a stage with $z=w_i$ the new rate is bounded by $r(w_i)$. This also follows by continuity for a level approached immediately after the boundary. All other rates in that stage are no higher. Earning the next difference therefore takes at least the indicated time, even if the network later spends savings from a better past state. Ignoring losses and idle time favours competitors. Conversely, build $G(w_0)$, earn the next difference, spend it and repeat along the family. This attains each partition sum. Compactness gives a minimum.

**A useful distinction.** A sequence of different states can have one earning stage. A controller can also stay fixed while its network sets many successive records. The theorem constrains the causal use of improving operating capacity. It says nothing about how a controller discovers its policy.

## 3. An arbitrary finite number of improvements can be required

Let $f=1/r$ and define the limiting time

$$
T_*=\int_K^W f(w)\,dw .
$$

Each sum is an upper sum for this decreasing function. Splitting any nonempty interval strictly improves the optimum for the next stage count. Hence $T_{m+1}<T_m$ and $T_m$ decreases to $T_*$. For **each** $m\ge 2$, any deadline in $[T_m,T_{m-1})$ forces at least $m$ stages and permits exactly $m$. All network parameters, the job and the two prices may stay the same. Only the time of the price change varies.

If $0<l\le -f'(w)\le L<\infty$ then

$$
\frac{l(W-K)^2}{2m}\ \le\ T_m-T_*\ \le\ \frac{L(W-K)^2}{2m}.
$$

On an interval of width $d$ the excess is between $ld^2/2$ and $Ld^2/2$ by integration. For the lower bound use $\sum d_i^2\ge(W-K)^2/m$. For the upper bound take equal increments of work. The example has a smooth increasing cost curve with strictly positive derivative on a compact interval and a smooth strictly increasing margin there, with positive derivative. These derivative bounds therefore exist.

So close to the fastest feasible transition the required number of record stages grows in inverse proportion to the time remaining **above** that limit. The deadline changes across instances. Each individual trajectory can end its improvements at solvency. If arbitrarily smooth simultaneous investment is admitted, the idealized path $dw/dt=r(w)$ attains $T_*$. At an earlier cut even that path fails.

**What breaks this conclusion.** Give every financed update a fixed extra delay $\delta>0$ during which no revenue accrues, with the deadline now counting those delays. With one such delay per stage and no other costs of delay, the time of the best $m$-stage implementation is $T_m+m\delta$ for exactly $m$ stages. The excess over $T_*$ is at least $l(W-K)^2/(2m)+m\delta$. Now only finitely many stage counts can be competitive. A minimum conductance increment, finite precision, costly search or installation delays can limit the effect. A sufficiently large grant pays for the whole change at once.

### Prior result on optimal partitions

For a continuously differentiable $f$, [Tasaki (2009), Theorem 1.2](SOURCES.md) applied to $-f$ gives the stronger limit $m(T_m-T_*)\to(\int_K^W \sqrt{|f'(w)|}\,dw)^2/2$. This identifies the leading constant once the timing problem is reduced to optimal upper sums. Eight is specific to the chosen cut and the fixed-04 design. [Changing the direct capacity](REVIEW.md) can reduce the minimum to one or zero at that same cut.

## 4. How this bears on the vortex

The [core account](../../CORE.md) asks for improved slack and wider access to subsequent change. The quantity $r(w)$ is a best attainable net earning rate at a given outlay. A vertical gain in that curve accelerates financing. A change in the cost of the next structure affects how much work is required to reach a given capability. Both can arise from one physical change. [The network proof](FRACTIONAL.md) derives the curve and switches the two effects down separately.

A rise in margin can pay for *more of the same kind of change*. The fractional example proves that such repeated improvements can become necessary under time pressure. [A separate argument](REPEATED.md) connects speed to a lower price for building other strengths of the same kind of link, with the direct link fixed. It has a fixed set of possible links, one service and a fixed rule. It does not show invention of new methods, the appearance of a new level of organization, an increase in the unbounded space of possibilities, or a necessity to keep innovating after solvency. This distinguishes the result from a demonstration of the full hypothesis.

A possible empirical test is to measure costs and margins from separate interventions, estimate the attainable frontier on training cases, then predict the minimum number of productive stages at new deadlines. If a credible route lies above the measured rate bound, the proposed bound fails. If the frontier cannot be traversed without extra work, the predicted optimum is too optimistic. The theorem alone supplies neither measurement.
