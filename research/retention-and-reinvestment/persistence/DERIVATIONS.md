# Cost of guaranteed service with and without dependence on prior learning

These arguments use the [declared information interface](PLAN.md). A policy has to work on every sequence, including sequences that change unpredictably. No probability distribution is assumed. The control schedule cannot carry hidden information, and the task leaves no accessible output trace. The proof would have to change for noisy sensors, tolerated mistakes, free rereading or unknown prices.

## 1. Four long-run prices

Let $r,p,q$ be the positive costs of covering both channels, reading an absolute answer and reading an adjacent change. Let $h\ge 0$ be upkeep per carried bit per boundary. Write $b=\min(r,p)$ and $d=q+h$. Denote the minimum sustainable average work of arm $i$ by $c_i$. We give a lower bound for every finite horizon and a repeating or eventually repeating policy attaining the limiting rate.

$$
\begin{aligned}
c_A &= r, & c_B &= b,\\
c_C &= \min\left(r,\min_{m\ge1}\frac{P_m}{m}\right),
& P_m &= p+(m-1)h+q\frac{m(m-1)}{2},\\
c_D &= \min(b,d).
\end{aligned}
$$

**A and B.** With no readings and all sequences possible, both channels must be covered. With an empty memory, even the full history of change readings cannot distinguish an input sequence from its bitwise complement. One absolute reading of the current answer suffices. This proves both minima.

**C.** Each round with an absolute reading starts a block. It costs at least $p$. Before the first such reading, only covering both channels can guarantee service.

Suppose the last absolute reading was at round $j$. Consider round $j+k$ before the next absolute reading. The retained bit can still be a function of observations up to $j$. If it has been overwritten since then, it is a function of relative readings alone. A fresh function of changes carries no absolute orientation, by the complement argument.

With a bit from $j$ or earlier, every edge from $j$ to $j+k$ must be read in the current round to identify the current channel. Otherwise flip every state after a missing edge. The earlier bit and all readings in this round are unchanged but the answer is reversed. An exact response therefore costs at least $h+kq$ in that round. The alternative is to cover both for $r$. This argument permits arbitrary fresh Boolean encodings, including choices that turn out to be useless.

The lower bound for a block is $p$ followed by the increasing costs $h+kq$ capped at $r$. Split off any tail at the cap as single rounds of covering both. The remaining block of length $m$ costs at least $P_m$. It is attainable by reading the current absolute state once and carrying it unchanged, reconstructing later answers from the required changes. No optimal block needs a last step above $p$, since one can recalibrate. Thus testing $1\le m\le 1+\lfloor p/q\rfloor$ suffices. Repeating an optimal block or covering both achieves the stated minimum.

**D.** Each round either pays at least $b$ or uses at least one carried bit and one new reading for at least $d$. A retained bit alone cannot predict a free new bit. Starting with an absolute reading and carrying the updated answer attains cost $p+(T-1)d$ over $T$ rounds. The update is the same at every step.

$$
\widehat x_t=\widehat x_{t-1}\mathbin{\mathrm{xor}}(x_t\mathbin{\mathrm{xor}}x_{t-1}).
$$

Starting with the correct $x_1$, this gives the correct $x_t$ by induction.

**When is the permission to build on memory valuable?** Precisely when $d<b$ in this one-bit task. In that case the first cost in every C block is greater than $d$ and each subsequent cost is at least $d$. The minimizing interval is finite. Thus $c_C>d=c_D$. When $d\ge b$, B already attains D's minimum and C ties it.

## 2. Finite budgets and the cost of foregoing learning

For delivered service through round $T$ let $K_i(T)$ be minimum total work. The previous partition argument gives $K_A(T)=rT$, $K_B(T)=bT$, $K_C(0)=0$ and

$$
K_C(T)=\min\left(r+K_C(T-1),\ \min_{1\le m\le T}\{P_m+K_C(T-m)\}\right).
$$

For $T\ge1$, $K_D(T)=\min\{rT,\ p+(T-1)c_D\}$. In the absence of an absolute reading, all evidence remains complement-invariant. If the first absolute reading comes later than round one, the preceding rounds cost $r$ each, at least $c_D$. Delaying it cannot improve the minimum. When $c_D=r$ or $c_D=p$, simply repeat that cheaper option.

At constant earned income $w$, a finite initial reserve cannot suffice if $w<c_i$, because every prefix costs at least $Tc_i$. When $w\ge c_i$ the following opening balances suffice and are minimal.

- If $w\ge r$ for A, or $w\ge b$ for B, C or D, start at zero and use a fully funded option.
- If $c_i\le w<b$ for C or D, start with $p-w$. Without it, covering both depletes the balance and calibration remains unaffordable. For D the later costs are at most $w$. For C choose a minimizing block of length $m>1$. Its last marginal cost $P_m-P_{m-1}$ is at most $P_m/m$ by optimality. All its earlier reuse costs are no greater. The entire block recovers the first deficit by its end.

With $w<b$ and $R_0<p-w$, the number of initial rounds that can be served is exactly $\lfloor R_0/(r-w)\rfloor$. This explains the [startup test correction](README.md#deviations-and-review).

Hence for sufficient startup funds, dependence on earlier learning is necessary for ongoing service exactly in the interval $c_D\le w<c_C$. In $c_C\le w<c_B$, retained information is necessary but independent retention suffices. In $c_B\le w<c_A$, reacting within a round suffices. Empty intervals occur at ties. For $w<c_D$ no policy in these classes persists. These statements compare the same service with the same income and no other funding.

## 3. More memory for the independent learner

Now allow as many slots as desired. Each costs $h$ per boundary. C can keep, copy or drop old bits, or write new functions of freshly purchased readings alone. A jointly updated encoding of past and present information would change this class. Input bits, their positioning and memory operations follow the same public schedule restriction as in the one-slot task.

Every C policy in this expanded class has average work at least

$$
L=\min\{r,p,h+2q,2h+q,(p+h+q)/2\}.
$$

To see this, a round costing less than $L$ must use exactly one entering bit, exactly one change reading and no absolute reading. That reading must be the newest change, since the current bit is otherwise unconstrained. The entering bit must identify yesterday's answer up to a fixed flip. In particular consider the histories with today's change equal to zero. Every past can be continued this way, so one incoming bit has to distinguish the two possible previous answers.

That bit could not have been copied from before yesterday, when yesterday's state was still unconstrained. It could not have been freshly calculated from changes alone. Hence C had to purchase an absolute reading yesterday. Pair each such cheap round with its predecessor. The pairs are disjoint, since no cheap round contains an absolute reading. Each pair costs at least $p+h+q$, and every unpaired round costs at least $L$. There is no cheap first round. This proves the bound for every prefix.

At the example prices $L=3$. Thus extra independently updated slots cannot rescue C at income 2.5. If $h=0$ and storage is unlimited, C can keep the first answer and all individual changes and compute the current answer from them on demand. D then loses its advantage over this expanded C. Free local computation is essential to that control.

## 4. How often must a result build on a result?

**Additional deductions after the initial sweep.** Fix $(r,p,q,h)=(12,8,1,1)$. The following counting argument permits several paid slots. In the first $T$ rounds let

- $X$ count rounds with an absolute reading,
- $Y$ count rounds of cost exactly 2,
- $N$ count boundaries before the final delivery at which an answer is carried forward using both prior memory and fresh evidence. Count a boundary once. A direct calibration or simply copying a bit need not count.

By the argument in section 3, each cost-2 round needs yesterday's answer in a single incoming bit. Its predecessor must either contain a direct reading or have written the answer, up to a fixed flip, by combining prior memory with new evidence. This proves $Y\le X+N$. Absolute rounds cost at least 8, and all other rounds outside $Y$ cost at least 3. Total work satisfies

$$
K(T)\ge8X+2Y+3(T-X-Y)=3T+5X-Y\ge3T+4X-N.
$$

Solvency gives $K(T)\le R_0+wT$. For $w=5/2$ this forces

$$
N\ge T/2+4X-R_0.
$$

With any finite opening reserve the lower limiting fraction of such updates is at least one half. This is sharp. Calibrate once. On the first subsequent round use the anchor and one change, retaining the old anchor. On the next use the same anchor and two changes, retaining the new answer. Repeat. The pair costs 2 then 3 and earns 5. With 5.5 initially, the balance never goes negative. This is a fixed routine.

**Shortest viable chain at this income.** Count dependent writes between successive absolute calibrations. If the cap is $k$, each block starting with an absolute reading contains at most $k+1$ cheap rounds. The calibration loses at least 5.5, a cheap round earns 0.5 net, and any other round loses at least 0.5. A cap of nine leaves every completed block at least 0.5 short. Infinitely many such blocks exhaust any finite reserve. A final infinite block with finitely many cheap rounds also fails. A cap of ten works. Calibrate once, update for ten rounds and use the eleventh cheap answer without saving it. The 12-round block costs 30 and earns 30. The minimum frequency and shortest chain are attained by different policies.

**At income 2** every round costs at least its earnings. Each round costing more than 2 spends at least one unit of reserve. Thus from some point on, every round must cost exactly 2. Two adjacent cost-2 rounds force a dependent update between them. An uninterrupted sequence of such updates is eventually necessary. A starting reserve of 6 buys the first calibration and one bit suffices thereafter.

**Above 2** a finite chain suffices when startup is funded. For $2<w<8$ choose any block length $m\ge\lceil 6/(w-2)\rceil$. One calibration followed by $m-1$ rolling uses costs $2m+6\le mw$. For $w\ge8$, direct readings suffice. This construction guarantees feasibility. The minimality proof for ten writes applies specifically at 2.5.

## 5. Interpretation for EbE

[ListeningCost](../../../formalization/cumulative-accessibility/CumulativeAccessibility/ListeningCost.lean) asks when responding to feedback pays. [PaidReuseHierarchy](../../../formalization/cumulative-accessibility/CumulativeAccessibility/PaidReuseHierarchy.lean) compares inline construction and retained references. [PersistenceRequiresVortex](../../../formalization/cumulative-accessibility/CumulativeAccessibility/PersistenceRequiresVortex.lean) assumes simultaneous readiness for an unbounded range of situations. Here a single repeated service has two possible answers and there is time to sense the world.

The case at income 2 separates ongoing dependence on past learning from expanding the repertoire. It also separates **paying to maintain a loop** from **financing more exploration**. There is no steady net gain at that boundary, and this device never invents or improves an operation. None of the three linked Lean files verifies these deductions. An application to science or biological systems would need its own evidence that observations, storage, reliability and alternative strategies are represented adequately.
