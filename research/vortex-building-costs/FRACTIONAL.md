# Eight earning stages at 4.20 with the paid link fixed

**Scope.** Eight stages are necessary and sufficient for this selected deadline only under the stated restrictions, including fixed conductance on 04, low upkeep and the chosen construction law. [The direct-link comparison](REVIEW.md) reduces the count to one or zero when that restriction is relaxed. The design assumes continuously adjustable additions, known future prices, an inherited working network and a fixed service. All constants are illustrative. The deadline was chosen after exploratory calculations. The count was then bounded over every permitted policy. See [the sequence of decisions](WORK_LOG.md) and [the general timing theorem](THEOREM.md).

## 1. The job and the accounting

Start with unit links 01, 02, 03, 04 on five vertices. Serve a unit current between 4 and 0. Service costs its effective resistance $R$ per unit of time. The buyer pays 1 up to $T=4.20$ and $p=9/20$ thereafter. The base network breaks even initially. Its common fixed costs are already netted out. Keep the four base links fixed. The remaining six pairs may each acquire conductance between 0 and 1. Each positive added link costs $h=1/400$ per service time regardless of size. Work is the currency. The initial reserve is $K=1/2+\ln 3$.

Use [the incremental construction law](NETWORK.md). On adding conductance $dx_e$ pay $(1/2+R_e)dx_e$, with $R_e$ evaluated in the current network. Commissioning flow and ordinary service are separate jobs. Construction is instantaneous on the service clock but its work must be funded before it occurs. There is no uncharged building, borrowing or sale. Free removal is allowed. Assume ordinary irreversible expenditure on every positive increment, also for continuous policies. A state can always be held fixed.

For comparison let $\alpha\in[0,1]$ be the fraction of construction savings due to *other* links that is realized. For each increment use a weighted average of the full price (weight $\alpha$) and the price with only that link's own progress available (weight $1-\alpha$). Ordinary service uses the actual network throughout. A second knob $\beta\in[0,1]$ limits reinvestment to that fraction of positive service margin. The rest is unavailable for construction. Losses are always charged. The main example uses $\alpha=\beta=1$.

## 2. A sharp lower bound for any configuration

Let $q=1/R-1$ be added effective conductance on the service pair. Set $u=q/3$. Call the three possible connections to 4 spokes, with added conductances $x_i$ for $i=1,2,3$. The three remaining possible links between 1, 2 and 3 have conductances $y_{ij}$. Write $Y=\sum y_{ij}$ and $u_i=x_i/(1+x_i)$. A spoke in series with its base link contributes $u_i$. One can never have $q>3/2$ by comparison with the complete graph, where symmetry puts the three interior voltages at $1/2$.

At any given $u$ the least construction outlay is

$$
F_\alpha(u) = \frac{3u}{2(1-u)}-3\ln(1-u)
     +\alpha\ln(1+3u)+3(1-\alpha)\ln(1+u).
$$

It is attained with three equal spokes of size $x=u/(1-u)$ and no other additions. These states can be built in increasing order for their exact price differences. The following proof matters because testing symmetric policies alone would discard alternative solutions.

**A bound on service.** Fix voltages 1 at 4 and 0 at the hub. Minimizing dissipation over the three interior voltages gives effective conductance. Testing the voltages $u_i$ that solve the problem without cross-links yields

$$
q\le \sum_i u_i+\sum_{i<j}y_{ij}(u_i-u_j)^2\le\sum_i u_i+Y/4.
$$

**Full construction.** In the grounded Laplacian let $A=I+\operatorname{diag}(x)+L_y$ be the interior block. Its Schur complement at 4 is $1+q$ (solve the interior equations at unit voltage). Thus the determinant is $(1+q)\det A$. The initial determinant is 1. From [the potential identity](NETWORK.md), total construction outlay is at least

$$
\tfrac12(\sum x_i +Y)+\ln\det A+\ln(1+q).
$$

For $A_t=I+\operatorname{diag}(x)+tL_y$, the largest eigenvalue is at most $2+3t$ since $L_y$ is bounded above in quadratic form by the unit triangle Laplacian. Consequently

$$
\frac{d}{dt}\ln\det A_t=\operatorname{tr}(A_t^{-1}L_y)
   \ge \frac{2Y}{2+3t}.
$$

Integration shows that the cross-links alone add at least $Y(1/2+(2/3)\ln(5/2))>Y$ for $Y>0$, counting the material and interior determinant terms only. The remaining spoke cost is $\sum_i g(u_i)$ with

$$
g(v)=\frac{v}{2(1-v)}-\ln(1-v).
$$

Here $g$ is convex, increasing and $g'(v)\le4$ on $[0,1/2]$. If $q$ exceeds $\sum u_i$, distribute the deficit among the three values up to the cap $1/2$. This is possible since $q\le3/2$. It adds at most $4Y/4$ to their total $g$ cost. If the sum already exceeds $q$, just decrease values. Jensen's inequality now gives a lower bound $3g(q/3)+\ln(1+q)=F_1(u)$. Equal spokes attain it.

**Construction without help from other links.** Each new link of size $x$ costs $x/2+\ln(1+2x)$, since the base resistance between its endpoints is 2. The corresponding spoke function is $g_0(v)=g(v)+\ln(1+v)$. It is convex on the same interval and $g_0'\le14/3$. Cross-links cost at least $(1/2+\ln 3)Y$ by concavity in $x$ and the endpoint chord. That exceeds $(14/3)Y/4$ for $Y>0$. The same deficit argument proves the bound $F_0(u)$. Both lower bounds have the same attaining configuration, so every mixture has the claimed bound. Removing conductance without refunds only increases cumulative outlay relative to these state costs.

## 3. Accounting for fewer links and lower upkeep

For the full network write $F=F_1$, $S(u)=3u/(1+3u)$ and $u(w)=F^{-1}(w)$. At outlay at most $w\ge K$ up to the viability threshold, the **best net margin** is exactly

$$
r(w)=S(u(w))-3h .
$$

The previous section proves this if at least three new links are active. It remains to rule out a cheaper way of operating with one or two links.

- At $q\le3/5$, the gross saving is at most $3/8$. The three-spoke margin already exceeds this at $u=0.21051$, which costs less than $K$.
- If at most two new links are active, then $q\le1$ by the trial voltages above. Apply the same full-price proof with only two spoke slots (pad with zeros). The cross-link argument still applies, since the deficit fits in two slots. Outlay is at least $2g(q/2)+\ln(1+q)$. For $q>3/5$ one active link cannot suffice, so the possible upkeep advantage is only $h$.
- Since $g''\ge2$, the function $g(v)-v^2$ is convex and vanishes at zero. Thus $2g(q/2)-3g(q/3)\ge q^2/6\ge0.06$. The derivative of $F(q/3)$ with respect to $q$ is at most 5. The same expenditure on three spokes can therefore add at least $0.012$ to $q$. The resulting increase in gross saving is at least $0.012/(2\cdot2.012)>h$. The upkeep advantage disappears.

All viable states need at least three active links, since $q\le1$ implies $R\ge1/2>p$. Equal spokes therefore minimize outlay for viability too. The target is

$$
u_*=\frac{1/(p-3h)-1}{3}=\frac{223}{531},\qquad W=F(u_*).
$$

At smaller outlay the best rate $r(w)$ is strictly below $1-p$, so after the price falls any fixed shortfall in funds entails a strictly negative upper bound on margin. Waiting cannot rescue a shortfall. This verifies the assumptions of [the timing theorem](THEOREM.md), including the ability to bank cash early.

## 4. Eight stages suffice

Buy equal spokes at $u=0.21051$. This costs less than the grant. Leave the tiny remainder unspent. For each row of [schedule.csv](schedule.csv), earn the entire increase $F(u_{i+1})-F(u_i)$ at the old rate $S(u_i)-3h$, then upgrade. Every update is funded from service. The eight waiting times add to less than **4.194627**. At the final $u=0.4202$ the ongoing cost is below 0.45 including upkeep. Freeze the network there.

The count is eight distinct productive margins used for financing, followed by the terminal configuration. It excludes the initial break-even base. Arbitrarily splitting one constant-rate waiting period does not change it.

## 5. Seven stages fail

We bound **all** real-valued switch points, including the ones between grid points. The timing theorem reduces every candidate with at most seven record stages to a partition in work. To ease the competitor's task, give it $F(0.210514)>K$ at the start. Use 1,024 equal intervals in $u$ from 0.210514 to $u_*$, with work nodes $w_i=F(u_i)$.

Round every internal switch **down** to its preceding work node $w_i$ and give it the rate at the **next** node $w_{i+1}$. Merge collapsed intervals. At any work level, the original segment covering that level started in a cell whose rounded start has already been reached. The rounded schedule is either in that cell's segment at a rate at least as large, or in a later segment with an even higher rate. It can only finish sooner. The discarded initial part of a partition can likewise only help. This is the direction required for a lower bound.

Let $B_k(j)$ be the minimum relaxed time to node $j$ in at most $k$ stages. Initialize $B_0(0)=0$ and all other entries to infinity. Take the smaller of $B_{k-1}(j)$ and

$$
\min_{0\le i<j}
 \left[B_{k-1}(i)+\frac{w_j-w_i}{S(u_{i+1})-3h}\right].
$$

[The program](fractional.py) rounds each duration further down. It uses lower endpoint work at $j$, upper endpoint work at $i$, and an upper rate, all in integer units of $10^{-12}$. Its finite sentinel exceeds the duration of a single direct step by many orders of magnitude. The [result](stages.csv) for seven stages is at least **4.202326**. The fine-tuning matters. These two certificates imply the same count throughout $[4.194627,4.202326)$, including 4.20. They do not locate the endpoints of the maximal interval.

## 6. Which mechanisms are required?

Even give a competing network free upkeep and arbitrary staging. For a selected $\alpha$, set $a$ just above the solution of $F_\alpha(a)=K$, verified in the code. A free-upkeep survivor needs $u\ge 11/27$. Divide $[a,11/27]$ into 32 equal intervals. Earning each work difference cannot be faster than earning all of it at the **right** endpoint's maximum gross rate. With fraction $\beta$ the necessary condition is

$$
\beta T\ge \sum_i \frac{F_\alpha(u_{i+1})-F_\alpha(u_i)}{S(u_{i+1})}.
$$

The lower bounds in [feedback.csv](feedback.csv) are deliberately optimistic. At $\alpha=0$ the right side exceeds **4.27466**. Even $\alpha=0.1$ requires more than **4.22080**. A smaller discount cannot help, since every incremental price is then weakly higher by resistance monotonicity. At $\alpha=1$ the bound exceeds 3.75263, so even full construction assistance requires reinvesting **more than 89.3%** of gross savings at this deadline, under a common fractional cap. This is a necessary bound. The minimum sufficient share may be larger.

The comparison allows changing the entire design at every investment. It does not show that both effects are indispensable at *every individual fractional step*. That stronger local claim is restricted to the separate [whole-link example](WHOLE.md).

## 7. Numerical scope

All decision tests in the scripts use rational arithmetic. For $r\ge1$ put $z=(r-1)/(r+1)$. Truncating $\ln r=2\sum_{k\ge0}z^{2k+1}/(2k+1)$ after $n$ terms leaves between zero and $2z^{2n+1}/((2n+1)(1-z^2))$. For $r<1$ invert and negate. The saved decimals are outward bounds. This checks arithmetic conditional on the mathematical reduction. The proof and code still require independent review.

### A second calculation of the narrow separation

[crosscheck.py](crosscheck.py) uses a separate implementation and the same analytic frontier. Partition $y=1/r$ into 16,384 equal intervals, descending from $1/r(F(0.210514))$ to $20/11$. Compute the corresponding work by $R=1-3h-1/y$, $x=(1-R)/(4R-1)$ and $w=3x/2+3\ln(1+x)-\ln R$. A switch whose work is anywhere in cell $i$ receives credit for that cell's largest starting work and highest rate. A switch into cell $j$ pays only to its smallest end work. For $i<j$ this bounds the time below by

$$
y_{i+1}(w_j^{\rm lo}-w_{i+1}^{\rm hi}).
$$

Repeated switches within one cell may be discarded, since time there is nonnegative and the next step already starts at the most favourable end of that cell. Unlike the main calculation the relaxation can omit a whole cell of work at each switch. This is safe for a lower bound. For each stage count the recurrence minimizes affine functions of the lower end work. The slopes decrease while query positions increase, so a queue of lines suffices. A small version cross-checks each minimum by full enumeration.

For this check alone, expand $-\ln(1-z)$ in powers of $z\le 14/25$ through degree 64. In trillionths, flooring each successive power costs less than $1/(1-z)<3$ and flooring the divided term loses less than one more unit. The geometric remainder is below one unit. Each logarithm therefore loses less than 257 units, and 1,100 units cover all four plus the material term. Everything else uses integers or fractions. The resulting lower bound rounded down is **4.202135791**, again above 4.20. Both methods share the proof reducing physical policies to earning levels. Neither is an independent review of that proof.
