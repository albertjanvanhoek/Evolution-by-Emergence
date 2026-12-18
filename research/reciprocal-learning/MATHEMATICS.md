# Reciprocal learning — derivation and proof guide

[Example and controls](README.md) · [Lean source](../../formalization/cumulative-accessibility/CumulativeAccessibility/ReciprocalLearning.lean)

## A general round

A and B may have different state spaces. Write $a,b$ for their retained states. One exchange has the form

$$
m=S_A(a),\qquad b'=U_B(b,m),\qquad
n=S_B(b'),\qquad a'=U_A(a,n).
$$

The round maps $(a,b)$ to $(a',b')$. The roles recur in time. No state has to recur. An observer can replace the state used to produce $n$ by the old $b$, while keeping $b'$ for B. If $S_B(b')=S_B(b)$ this intervention has no effect on the round. The converse needs care because A can ignore a changed reply. See `Protocol.roundWith` and `Protocol.hidden_update`.

If a record is available on later rounds, it belongs in the state of the enlarged system. The example below uses an explicit locally retained relation. It does not silently store past messages.

## A concrete rule

Let $A$ be a directed relation from the ports of A to those of B. Let $B$ go the other way. A port label can be reused in the other bank. Juxtaposition means relational composition in reading order. If $xAy$, $yBz$ and $zAw$, the three legs witness $x(ABA)w$.

$$
L(A,B)=A\cup ABA,\qquad
B'=L(B,A),\qquad A'=L(A,B').
$$

Both updates are simultaneous within a bank. A and B may be implemented as two sets of ports of a single network. The rule stores a response after a signal goes through the partner and comes back. It assumes all such triples are available during training. It is an idealisation of a complete set of trials.

For the simultaneous control, $B'$ has the same definition and $A'=L(A,B)$. For the intervention, a subrelation of $B'$ is sent back. Deleting a route from a message leaves the sender's own route intact.

### Exactly which routes become direct?

Let $W_A(k)$ contain the pairs joined by an alternating walk of length $2k+1$ starting in A, using only the initial relations. Write

$$
P_A(m)=\bigcup_{0\le k\le m}W_A(k)
$$

and similarly for B. For arbitrary directed relations, including graphs with cycles,

$$
L(P_A(m),P_B(n))=P_A(2m+n+1).
$$

Indeed concatenating three odd walks with indices $i,j,k$ produces index $i+j+k+1$. Every index from 1 to $2m+n+1$ can be split this way with $i,k\le m$ and $j\le n$. Index zero is retained. Cutting an actual path at the corresponding places gives the reverse inclusion. See `cut_odd`, `three_parts` and `learn_within`.

With A sending first, the index bounds $(m,n)$ start at $(0,0)$ and satisfy

$$
n'=2n+m+1,\qquad m'=2m+n'+1.
$$

Thus $m=2n$ after every full round. Write $h_t=(4^t-1)/3$. Then $A_t=P_A(2h_t)$ and $B_t=P_B(h_t)$. With simultaneous reads both indices are $(3^t-1)/2$. The entries below are **original path lengths** realisable in a single response, up to the stated maximum and restricted to odd lengths.

| Updates per bank | A reads B's new routes | B reads A's old routes | Both read old routes |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 5 | 3 | 3 |
| 2 | 21 | 11 | 9 |
| 3 | 85 | 43 | 27 |

These maxima are attained on a line with a single forward successor at each step. They count the span of a route, not independent capabilities or speed of learning. A graph may exhaust its possible direct routes well before these bounds become relevant. Each full round only adds edges. On finite banks every strictly changing round consumes at least one missing directed edge, so the route process must stabilise.

Lean checks `depth_closed`, `round_characterization`, `parallel_closed`, `parallel_characterization` and `line_sharp`. By `eventual_route`, a direct response appears at some round exactly when an original odd walk exists. By `eventual_write`, any two distinct individually reachable B ports can eventually be reached on the same first tick. `creates_coincidence` covers the case of previously disjoint arrival times.

## When two signals can meet

Signals propagate one edge per tick. There is one pulse and no waiting. Suppose the current routes are $P_A(m)$ and $P_B(n)$. An observed walk of length $2r+1$ contains $r+1$ A steps and $r$ B steps. Expanding it back into the original graph gives **exactly** the original indices in the interval

$$
r\le i\le r+(r+1)m+rn=m+(m+n+1)r.
$$

For any given original walk in that interval, distribute its extra pairs of steps across the available A and B slots, then cut the walk there. This is `compressed_pulse`.

For a pair of original path indices $i,j$, the largest admissible observation index is $r=\min(i,j)$. The upper endpoint increases with $r$. Consequently two targets can fire together if and only if **some** pair of original indices to the respective targets satisfies

$$
\max(i,j)\le m+(m+n+1)\min(i,j).
$$

This is `timing_criterion`. With multiple paths the shortest two distances may give a wrong answer. Longer paths can already coincide.

For unique odd arrival lengths $d\le e$, the simultaneous control has $m=n=1$ after one round and therefore needs $e\le 3d$. A fresh reply gives $m=2,n=1$ and needs $e\le 4d+1$. Subtraction gives the exact window $3d<e\le 4d+1$ in `return_window`. Freezing A gives $m=0,n=1$, a stricter condition than the simultaneous control.

## The retained effect

One can observe a coincidence without retaining it. Here retention is a separate, fixed rule. With input $x$, link distinct output ports $y,z$ if both are reached on the same tick. The local memory is initially empty and cannot influence the episode that writes it.

In the seven-port [example](README.md#one-exchange), the arrival at port 6 is possible only on tick 1. This follows because A0 is its sole possible source and nothing returns to A0. Port 5 can be reached in one tick precisely when 1 → 4 was sent back. In turn, B can acquire 1 → 4 precisely when 2 → 3 was sent. The result holds under arbitrary deletions on both messages. `Fork.before`, `Fork.first_product`, `Fork.second_product`, `Fork.six_once`, `Fork.coincidence_iff_returned`, `Fork.fork_witness` and `Fork.round_trip` check these implications and concrete cases.

For a memory $M$ and cue $x$, introduce a fresh local port $\star$ with just one incoming edge from $x$. Give one pulse at $x$. A different port $y$ fires alongside $\star$ exactly when $M(x,y)$ holds. The direct link from $y$ to $\star$ is absent initially and is installed exactly in this case. This is `reuse_iff`. `Fork.second_generation` composes it with the two transmissions. The fresh port is labelled 7 in the example and `none` in Lean.

The last probe reads a single direct edge from 6 to 7, so deleting port 5 cannot mediate the answer. The finite replay explicitly removes it. Reusing the first association is a causal condition for creating the second. Maintaining the first is unnecessary for that direct readout once the second exists.

## Counting the 18 cases

The [finite scan](check.py) is executable evidence. The following count is a separate hand derivation, outside Lean.

Only arrival lengths 1, 3 and 5 are possible at B. For two reachable ports to require the fresh reply, one must have exactly the arrival set {1} and the other exactly {5}. Any time 3 on either side would allow the simultaneous control to align the pair.

Choose the late port $z$ as 5 or 6. The length-five chain 0 → 1 → 2 → 3 → 4 → $z$ is forced. To prevent earlier arrivals at $z$ the four shortcuts 0 → 3, 0 → $z$, 1 → 4 and 2 → $z$ must be absent. This leaves three free incoming arrows to the other terminal port. Their eight settings all allow port 1 as the early partner. Exactly one setting also gives the other terminal port only the direct arrival from 0. Port 3 is always reached at tick 3.

Thus there are $2(8+1)=18$ graph–target pairs and $2\cdot8-1=15$ graphs, since one graph has both terminals late. This calculation depends on the specified orientation. It says nothing about typical large networks.

## A separate control on shared conventions

A sender encodes a fair binary task value $x$ as $x\oplus a$. A receiver decodes with bit $b$. The answer equals $x$ exactly when $a=b$. Mismatches are reported by a reliable external test. If each side may flip on error, exactly one must flip for that mismatch to be repaired in one turn. Two synchronous flips preserve the error and can give a two-cycle. See `Convention.correct_iff`, `Convention.repair_iff` and `Convention.simultaneous_cycle`.

With independent flip probabilities $p,q$ at each mismatch, one-turn repair has probability $s=p(1-q)+(1-p)q$. For independent repeated choices and no further flips after agreement, an initial mismatch persists for $t$ turns with probability $(1-s)^t$. This probability calculation is by hand.

Start with uniform independent convention bits. With A alone correcting, the four initial cases are mapped twice each to (0,0) and (1,1). Each marginal remains uniform and each bit determines the other. The mutual information rises from 0 to 1 bit. Uniformly opposite conventions also carry 1 bit, yet all answers fail. Randomly re-pairing independent members of the aligned population gives half correct in expectation. The finite script enumerates the counts. Correctness requires a task criterion beyond correlation.

## Relation to the existing work

[GenerativeClosure](../../formalization/cumulative-accessibility/CumulativeAccessibility/GenerativeClosure.lean) and [RecursiveEmergence](../../formalization/cumulative-accessibility/CumulativeAccessibility/RecursiveEmergence.lean) already address retained intermediates and later use. [GeneratorRuleEvolution](../../formalization/cumulative-accessibility/CumulativeAccessibility/GeneratorRuleEvolution.lean) separates a repertoire from its generator. Here a fixed microscopic rule changes the effective response relations through reciprocal interaction. The example supplies no resource, validation or minimal-realisation bridge to those stronger definitions. It is an independent research module outside the core.
