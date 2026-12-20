# What the model implies

## 1. Who pays whom?

At the start of a round the two roles hold integer reserves $x,y$ with
capacities $U,V\ge2$. Each must pay one unit to make its successor. A
chooses integer effort $0\le a\le\min(x-1,12)$. B chooses
$0\le b\le\min(y-1,1)$. If either store is empty there is no replacement.
The restrictions on effort are part of the design. Both roles act before
receiving. Neither can borrow against what the other is about to do.

Effort k enables capture of $3k$ external units **for the partner**.
Setup consumes one of these units when k is positive. Write
$g(k)=3k-\mathbf1_{k>0}$. Raw next holdings are

$$
X=x-1-a+g(b),\qquad Y=y-1-b+g(a).
$$

Store $\min(U,X)$ and $\min(V,Y)$. The excesses $o_A=(X-U)_+$ and
$o_B=(Y-V)_+$ are available for other work. Each round balances exactly.
Starting stores plus the external capture equal replacement, effort,
setup loss, ending stores and exports. Reserves have no decay. There is
no internal conversion of one unit of energy into three. The external
flow is available every round, as if from a continually renewed source.
The ability to tap it depends on a working partner.

The fixed-design calculation measures the maximum sustainable mean
export $W$ after both replacements and their service efforts. It is an
upper bound on work that could be useful. No demand or welfare weight
has been fitted. Later calculations spend this output on an actual bill.

## 2. A sharp bound on production

Consider any cycle of L rounds. Let A and B here denote **total** efforts,
n the number of positive A activations, $D=L-B$ the number of rounds
when B rests, and $E_A,E_B$ the sums of the excesses. Returning to the
same stores implies

$$
A=2B-L-E_A=L-2D-E_A,\qquad
E=E_A+E_B=L-5D-n-2E_A.
$$

B must receive at least once. Thus $n\ge1$ and $E/L\le1-1/L$.
There are two further constraints.

* Each A activation spends at most $m=\min(U-1,12)$, so
  $n\ge (L-2D-E_A)/m$.
* Between consecutive A receipts, B has at most V units. Each active
  round costs B two. Count the round ending at the next receipt inside
  the interval because payment precedes receipt. Thus
  $n\ge (L-D)/\lfloor V/2\rfloor$.

Substitution into E gives both upper bounds. The coefficients on D
and $E_A$ remain nonpositive. Write
$q=\min(U-1,\lfloor V/2\rfloor,12)$. Then

$$
\boxed{W=1-\frac1q,\qquad L_{\min,\mathrm{optimal}}=q.}
$$

For attainment, choose any $1\le k\le q$. Start at
$(U,V-2(k-1))$. B works every round. A spends k at the start and
zero on the next $k-1$ rounds. B's first receipt fills its store
and releases $k-1$ units. A ends that round at $U-k+1$. The remaining
rounds refill A and bring B back to the start. Taking $k=q$ reaches
the upper bound. No shorter cycle can attain it since $E/L\le1-1/L$.
From full stores the first burst gives extra initial overflow and leads
to the same repeating orbit. We exclude that windfall from W.

At fixed total storage S the largest achievable q is
$\min(12,\lfloor(S-1)/3\rfloor)$ because level q needs at least
$q+1$ cells for A and $2q$ for B. There can be several best allocations.

**What became more complex?** A clock that emits the optimal repeating
action word without observations must visit at least q states. A
deterministic clock with fewer states eventually repeats sooner. Yet A
can just spend q when full, otherwise wait. B always serves on this
orbit. This needs one internal controller state if reading the local
stock and the configured threshold is free. The physical stores carry
the phase. For a fixed repeating action word, the update over a whole
word is coordinatewise monotone and separable. Starting from full stores,
repeating a viable word descends to a fixed point of that word on this
finite grid. A shorter action word therefore cannot evade the period bound.
None of this measures cognition, learning or the complexity of an organism.

## 3. When the surplus becomes necessary

A third function C enables both harvests. At the end of each round its
ledger receives $o_A+o_B$ and must pay d. If it succeeds it may carry
at most $hd$ into the next round, where h is a nonnegative integer.
Neither partner can draw on this account. The price is fixed and
rational. Empty credit is allowed at entry.

For any funded cycle $Ld\le E$. When $d>0$, any $h+1$ consecutive
rounds must contain a positive export. Let r count such rounds in a
cycle. Then $r\ge L/(h+1)$. B can overflow only on A activations.
A's exports are whole units, so it overflows on at most $E_A$ rounds.
Consequently

$$
\frac{L}{h+1}\le r\le n+E_A,\qquad
E=L-5D-n-2E_A\le L-r.
$$

The resulting **maximum recurring bill** is

$$
\boxed{d_{\max}=1-\frac1{\min(q,h+1)}.}
$$

For an affordable bill, take $k=\lceil 1/(1-d)\rceil$. The cycle in
section 2 releases $k-1\ge kd$ on the first round, enough for that round
and the following $k-1\le h$ bills. It starts even from full stores with
zero credit. No shorter cycle pays the bill because $d\le1-1/L$.
For $d=0$ the one-round exchange suffices. For $d\ge1$ no finite
design here suffices. The inequalities include exact equality.

A fixed-price account with unbounded storage has no waiting constraint.
The same period bound applies to periodic production with nondecreasing
credit across periods. A finite initial balance cannot cover an ongoing
deficit. A store is a way of moving a receipt through time. These bounds
rely on whole effort units, the setup loss, timing and filling the two
stores first. Earlier transfers, borrowing or divisible effort can
change them.

## 4. Equality depends on the question

In the earlier one-period example let $c_i>0$ be fixed needs, R a
divisible resource and $r_i$ allocations summing to R. The weighted mean
of $r_i/c_i$ with weights $c_i/\sum_j c_j$ is $R/\sum_j c_j$.
The minimum cannot exceed that mean and attains it precisely when the
ratios coincide. For needs 6 and 3 out of 12 this gives 8 and 4.
That solves a common proportional-loss problem. Equal storage against
a loss of **absolute units** in the network is a different question.

### Which pair states admit indefinite survival?

For mutual routing the viable set is exactly

$$
\{x,y\ge2\}\ \cup\ \{\min(x,y)=1,\ \max(x,y)\ge4\}.
$$

With both stores at least two the constant one-unit exchange restores
both. If one has one and the other at least four, the latter serves
and the former rests. They reach the first set in one step. If one has
one and the other three or less, some store must reach zero or the next
state is among $(1,1),(1,2),(2,1)$. These three fail in one more step.
The capacities never prevent the two constructive rescues.

At full stores no one can withstand a loss of $\min(U,V)$ from the
smaller store. At equal capacities at least four, losing all but one
unit of either store is survivable, attaining that upper bound minus one.
The cases of two and three cells are in [allocation.csv](data/allocation.csv).
This test allows one loss and any subsequent recovery. It says nothing
about equality of social status, rights, prices, influence or income.

### What changes when the shock can come during production?

Fix $U=q+1,V=2q$ and an integer loss $\ell$ within the full-store
tolerance. Before the loss every visited state must allow either
$(x-\ell,y)$ or $(x,y-\ell)$ to continue, whichever is realised. After
the shock only the pair must survive. No second loss or shared bill is
imposed in this test.

Each protected state has $x,y\ge\ell+1$. Since
$x_{\rm next}\le U+1-a$, every action on a protected cycle satisfies
$a\le q+1-\ell$. The argument in section 2 now bounds the rate by
$1-1/k$ with $k=\min(q,q+1-\ell)$. For $q\ge3$ the k-round witness
attains it. For $\ell\ge2$ its minimum A and B stocks are respectively
$\ell+1$ and $2\ell$. When A is down to one after the loss, B has at
least four. For $\ell=1$ the ordinary cycle has a store of two only
when the other is at least four. The case $\ell=0$ is unrestricted.

There is one exception. At $q=2,\ell=1$, the state $(3,2)$ fails the
shock test. Spending two at A while retaining protection leads to
$(2,4)$, whose only protected successor is itself. No protected cycle
can keep batching. The best export is zero. At $q=1$ only zero loss
is possible. The [full frontier](data/protection.csv) uses the graph
search before applying these post-run observations.

## 5. Endogenous investment

The initial design and reserves are inherited. A higher level adds
three cells and requires one extra unit in A. At the return to
$(q+1,2)$ the account must pay all four units before an upgrade. Only
three leave the system. One moves into A. Every round the pair transfers
all exports to savings and then owes $3\lambda(q-1)$ for maintaining
cells beyond the original four. The account cannot lend to the stores.
There is no depreciation of the baseline beyond the replacement unit
per role. Prices and the maximum batch size are fixed.

The sustainable rate after that bill, for the supplied schedule, is

$$
S(q)=1-\frac1q-3\lambda(q-1),\qquad
S(q+1)-S(q)=\frac1{q(q+1)}-3\lambda.
$$

An expansion can be affordable at purchase and lower the later rate.
At a cycle boundary the first harvest pays before the intervening bills.
For $S(q)\ge0$ this routine renews without drawing down its initial
savings. The program also checks the actual cash at every round. For
$S(q)<0$ no schedule supports the unchanged design indefinitely, even
if past savings postpone the first missed payment.

At $\lambda=1/24$ the successive recurring obligations are
$(q-1)/8$. The [commitment table](data/commitments.csv) reports the
minimum period for each frozen obligation from suitable reserves.
It is an existence result across starting states. The realised investment
history runs q-round routines and may have different reserves.
[The critical case](BOUNDARY.md) uses the actual round-94 balance.

## 6. Reproducibility and lineage

A viable state has some continuation forever. On the finite graph remove
states without successors repeatedly. Every remaining state reaches a
cycle. This is the finite version of a viability kernel, related to
[Quincampoix and Saint-Pierre (1993)](https://pure.iiasa.ac.at/id/eprint/3757/7/WP-93-057.pdf).
[optimizer.py](optimizer.py) uses a maximum-reward version of
[Karp's cycle-mean calculation](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1977/29121.html).
The candidate rate $p/d$ is checked independently of the formula. For
every surviving edge $i\to j$ paying w, the solver verifies
$dw-p\le H(j)-H(i)$. Summation around any cycle proves the upper bound.
A shortest cycle using only equality edges certifies attainment and
minimum period. We compare to direct enumeration on tiny graphs.
For the three-role question simple cycle existence and shortest length
suffice. C's balances are stored as integers in units of the reciprocal
denominator of d. No timeout or simulation horizon is used to infer
infinite survival.

In EbE, [Reciprocity](../../formalization/cumulative-accessibility/CumulativeAccessibility/Reciprocity.lean)
already proves conditional mutual survival and the defector's decline.
[NetworkVortexLedger](../../formalization/cumulative-accessibility/CumulativeAccessibility/NetworkVortexLedger.lean)
accounts for transfers, and [CommonsInterest](../../formalization/cumulative-accessibility/CumulativeAccessibility/CommonsInterest.lean)
separates taking regeneration from drawing down reserves.
[PersistenceRequiresVortex](../../formalization/cumulative-accessibility/CumulativeAccessibility/PersistenceRequiresVortex.lean)
makes its strong readiness premise explicit. Here we allow a fixed
environment, state-dependent reserves and endogenous spending on future
obligations. The deductions are on paper with executable checks. No
new Lean theorem is claimed.
