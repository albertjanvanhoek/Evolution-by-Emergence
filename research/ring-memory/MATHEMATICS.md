# Why one site can restore another

This note separates the propositions proved in Lean from finite simulations and the interpretation of a binary memory. The [example](README.md) fixes the clock, wiring and two possible switches.

## The clock and the ring

Let $G$ have unit-delay directed edges. At tick 0 only $s$ fires. At tick $t+1$ a site fires if any of its incoming neighbours fired at $t$. Thus a site $j$ fires at $t$ exactly when there is a walk of length $t$ from $s$ to $j$. Repeated vertices are allowed. There is no implicit self-loop. A write requires a pulse at a multiple of the gate period $k>0$.

On the directed $n$-ring from 0, the position when the gate opens for sample $r\ge 0$ is $kr\bmod n$. Reducing $r$ modulo $n$ proves that [D97's finite check](../../formalization/cumulative-accessibility/CumulativeAccessibility/PrimeRing.lean) covers the infinite future. For $0\le j<n$,

$$
\exists r\ge 0,\quad kr\bmod n=j
\quad\Longleftrightarrow\quad
\gcd(n,k)\mid j.
$$

Every sampled label is divisible by the common divisor. For the converse, the generated residues include $n$ and $k$ modulo $n$. They are closed under addition and multiplication by natural numbers. They also include the remainder of two generated numbers. Given $a=(a\bmod b)+d$ with $d=b\lfloor a/b\rfloor$, add $n-1$ copies of $d$ to $a$ to obtain $a\bmod b$ modulo $n$. Induction through the Euclidean algorithm gives the gcd and then all its multiples.

It follows by counting multiples starting at zero that $n/\gcd(n,k)$ sites are eligible. For $n\ge 2$ every period $1\le k<n$ works for all sites exactly when $n$ has no positive proper divisor other than 1. This is the elementary prime criterion. The separate theorem for $k=2$ says site 1 is eligible exactly when $n$ is odd.

**First decomposition.** Keep the $n$ labels, clock, source and detector fixed. A configuration is a mask on the $n$ unit arrows. A proper part deletes one or more arrows and does no rewiring. The capacity is a coincident arrival at 1. For $k\ge2$ an arrival at tick 1 misses the gate. Every possible success traverses all $n$ arrows before returning to 1. Thus the full ring realizes this capacity and no proper part does exactly when $\gcd(n,k)=1$. This instantiates [`EmergentUnder`](../../formalization/cumulative-accessibility/CumulativeAccessibility/EmergentCapacity.lean). A smaller, reclosed ring can also succeed. The local observation in D97 concerns in-degree. A history of arrival times can reveal more.

## Two switches

Let $a,b\in\{0,1\}$ enable $1\to3$ and $7\to1$ on the ordinary eight-ring. The pulse follows the ordinary arrow too. Let $E_d(j)$ denote an arrival on an even tick in $[0,d]$ with the current weights fixed. The next episode starts from

$$
(a',b')=(a\lor E_d(1),\ b\lor E_d(7)).
$$

Only the two specified sites can change routing. Each pulse episode starts anew at 0, with the signal phase reset. A loss turns a weight off, leaving the slot available for writing. That distinction matters for repair.

| Active at start | Earliest tick yielding both | Effective walk to the missing source |
|---|---:|---|
| Neither | Never | Every step flips parity |
| A | 6 | $0,1,3,4,5,6,7$ |
| B | 8 | $0,1,2,3,4,5,6,7,1$ |
| Both | 0 | Both weights are already on |

The two positive bounds are exact. Lean checks the walks through those ticks and exclusion through the previous ticks, then proves monotonicity in the deadline. The ordinary ring case holds for every deadline. A pair of active shortcuts repairs either single loss exactly when $d\ge8$. Induction gives recovery after each loss in any finite list, with one full episode before the next loss. If both go before a pulse can act, no such recovery occurs.

**Second decomposition.** A proper part is a strict subset of the active weights, holding the ordinary ring and writable slots fixed. The capacity is to have both weights on after any one of the two weights is set to zero and one pulse episode runs. A singleton can recruit the other **if it survives**. An adversary can instead erase the singleton itself. This separates acquisition from fault tolerance. `successive_emergence` proves the two instances in sequence for the chosen growth protocol.

### Information and usefulness

At a matched boundary the control is at eight throughout. The treatment has just grown from seven. Both preparations can run for 56 ticks, a multiple of 7, 8 and 2, with writes held out of propagation until that boundary. A shorter comparison uses 14 ticks at seven and a fresh eight. Reading A or B means testing the direct response one tick after exciting its source alone. Writing is disabled during each such probe.

Let $H$ be the choice of these two preparations. In the equal mixture, the readouts after transfer satisfy $A=B=H$. Thus $I(H;A)=I(H;B)=I(H;A,B)=1$ bit and $I(H;B\mid A)=0$. This follows from the truth table, without an entropy library. Under a different prior the recoverable information is the entropy of $H$. Holding the preparation fixed supplies no variation to measure. A forced pair in both histories would also repair either loss but would say nothing about history. No inference about fitness or usefulness on an unrelated task follows from these numbers.

## Beyond the ring

For a strongly connected directed graph with at least one edge into $s$, every site can receive a pulse on an even tick **if and only if** an odd-length walk returns to $s$. For necessity, reach a predecessor of $s$ at an even tick and take its last edge. For sufficiency, prepend the odd return to each odd walk. The clock stays fixed.

A sharper test applies when all old edges cross between two colours. Keep a strongly connected backbone and add any set of unit edges. A given site of colour opposite $s$ becomes eligible exactly when one added edge joins equal colours. If none does, every arrival there is still odd. Otherwise walk in the old graph to the tail of such an edge, take it once, then walk in the old graph from its head to the target. The two old portions together have odd length, so the complete walk is even. This argument also works for a single directed addition. The result is about eventual access. Detours can be too long for a deadline.

### Grid coordinates and controls

Coordinates are zero-based (row, column). The $5\times5$ grid has 40 undirected unit edges between horizontal or vertical neighbours. The source is $(2,0)$. X is $(2,1)$, Y is $(0,1)$ and Z is $(0,3)$. The two possible switches point from X to Y and Y to Z. The temporary diagonal joins $(3,3)$ to $(4,4)$ in both directions. The first even arrivals are 10 at X and 12 at Y. End the episode at 10 to isolate X. With the diagonal removed and activity cleared, X's link opens Y at tick 2. Y's link alone opens X at tick 8. At a preparation deadline of 9 neither switch writes. At 12 both write directly.

There are $\binom{25}{2}-40=260$ possible new undirected edges. Colour classes contain 13 and 12 sites. Exactly $\binom{13}{2}+\binom{12}{2}=144$ edges join equal colours. The remaining 116 preserve the exclusion. The simulation compares a breadth-first search on (site, phase) with a tick-by-tick simulation to tick 49. Any reachable state has a simple path in the 50-state phase graph.

### How selected are the shortcuts?

Keep the two sources fixed on the eight-ring. A's target must be among sites present at seven. Excluding self and ordinary arrows leaves $\{0,3,4,5,6\}$ for A and $\{1,2,3,4,5,6\}$ for B. Each surviving link must join equal colours to permit repair of the other. Hence $2\times3$ of the 30 pairs work eventually. Two have minimum common deadline 8, two have 12 and two have 14. These counts describe the declared search space only.

If every site can instead add a two-step shortcut, the even sites write in the first ordinary eight-site episode. Their shortcuts enable the odd sites in the second. Both episodes can use deadline 8. Alternatively, a one-tick buffer lets the original odd arrivals at 1 and 7 meet the next gate at ticks 2 and 8. Either change destroys the dependence on growing through seven for eventual acquisition.

## Graded weights

This is a separate deterministic calculation using exact fractions. Put a 1 at each ordinary entry $W_{v,u}$ for $u\to v$, put the surviving strengths at the designated shortcut entries, and set the rest to zero. Starting at $x_0=e_0$, use arithmetic propagation $x_{t+1}=W x_t$. At the end update each permitted weight from its **source** $u$ using

$$
w'=\max\left(w,\ g\min\left(1,\max_{0\le 2r\le d} x_{2r}(u)\right)\right),
\qquad 0\le g\le1 .
$$

Prepare A at seven for 14 ticks. Copy to B on eight over eight ticks. Erase the old weight after each copy and repeat in the opposite direction. With A alone the unique even walk to 7 by tick 8 uses A once. With B alone the unique even walk to 1 by tick 8 uses B once. So the strength written on copy $m$, counting the first write as 1, is $g^m$. At $g=4/5$ a read threshold of $1/2$ first rejects the fourth write. The threshold is applied to reading, never to updating. In exact arithmetic a positive weight still distinguishes the prepared and blank histories at every finite step. The reader can lose access to that distinction.

This example assumes nonnegative linear transmission and a local peak rule. It supplies neither attention nor gradient training, a tissue model, a model of timing noise, nor an account of where the writable slots came from.

## Verification

[Renewal without automatic retention](RENEWAL.md) also derives the directed repair deadline, the order-of-loss interval, the lower bound on writable positions and the example that attains it. [Prior work](PRIOR-WORK.md) distinguishes this construction from the earlier literature.

| Claim | Checked by |
|---|---|
| All periods and sizes, unbounded time, masked transport, matched preparations, propagation, deletion and exact repair deadline | [RingMemory.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/RingMemory.lean) |
| Odd return and colour criterion for directed graphs | [PulseAccess.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PulseAccess.lean) |
| All three decompositions using the repository definition | [RingEmergence.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/RingEmergence.lean) |
| Exact order test, deadline from directed distances, original ring with expiry | [RepairWindow.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/RepairWindow.lean) |
| Three positions necessary under two premises, and a clocked network attaining the bound | [PulseRenewal.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PulseRenewal.lean) |
| Checks on 487 directed backbones, slot masks, deadlines and 125 placements | [renewal.py](renewal.py) with [renewal.json](renewal.json) |
| 1,225 size/period pairs, all 30 target pairs, 260 grid additions, buffering, dense slots and 12 writes at each of four gains | [check.py](check.py) with [results.json](results.json) |
| The three graphics and their pulse labels | [figures.py](figures.py) |

The equal-prior information calculation, counting formulas and general graded recurrence are derivations in this note. Lean checks the binary readout identity. The Python experiments check finite cases. No simulation estimates prevalence in a population.

With the package's dependencies installed, from `formalization/cumulative-accessibility/` run

```sh
lake build CumulativeAccessibility.RingEmergence CumulativeAccessibility.VerificationSurface
lake env lean CumulativeAccessibility/VerificationSurface.lean
```

The workflow imports the five modules through the package audit, checks their advertised declarations for `sorryAx` and reproduces the Python results and figures. The module names and proofs are independent of the open triangle and reciprocal learning branches.
