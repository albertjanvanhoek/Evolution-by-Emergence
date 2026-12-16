# Can the last upgrade make every phase fragile?

Exploratory deduction on 16 December 2026 after the main and follow-up
results. The price and round below were selected because the savings
account hits zero at a critical operating point. The argument preceded
its computational checks. No independent review yet.

At a storage price of $1/24$, starting at level 2, the rule that buys
whenever affordable reaches level 8 at round 94. Stores are $(9,2)$,
savings zero. The recurring bill is $7/8$ per round. That is the most
the pair can supply in the long run. A mean balance of zero is not by
itself proof of fragility. Could rescheduling rescue a damaged pair?

## A bound for any future schedule

Take a minimal design $(U,V)=(q+1,2q)$ at any level $2\le q\le12$.
Keep the design fixed. The account s pays $d=1-1/q$ each round after
receipt. It can hold any nonnegative balance. No money enters except
through exported work. Let $O_A$ denote the excess over A's capacity
before exporting. Define

$$
P=(2+d)x+y+s.
$$

This is a weighted reserve, not physical energy. Using the two update
equations and crediting both exports before the bill gives

$$
P'-P=\frac{a}{q}-{\bf1}_{a>0}-(3+2d)(1-b)-(1+d)O_A\le0.
$$

A can spend at most q. B can spend at most one. Every term after combining
the first two is nonpositive. This bound applies even if a controller
knows the future. If excess cash must be discarded the inequality still
holds. A grant or retiring cells would change the argument.

Every infinite funded path eventually needs a full A activation. To see
why, any strictly negative change costs at least $1/q$ with these integer
actions and stores. Since P is nonnegative, only finitely many such changes
are possible. Thereafter $b=1$ and $a$ is zero or q. Perpetual zeros
would empty B. At a full A activation the pre-payment stocks must be
$x=q+1$, $y\ge2$ and $s\ge0$. Therefore every viable path starts with

$$
P\ge P_*=(2+d)(q+1)+2.
$$

The ordinary q-round cycle starting at $(q+1,2,0)$ keeps $P=P_*$ at
**every phase**. It first exports $q-1$, then pays the intervening bills.
Any positive loss of an available stock at a phase boundary drops P
below the necessary bound. No subsequent schedule can maintain both
roles and the fixed bill indefinitely. The bound is necessary. We do
not use it as a general sufficient condition.

## Matched counterfactual at round 94

Remove one unit from A, giving $(8,2,0)$. Keeping level 8 fixes the
bill at $7/8$. The bound rules out recovery. Now allow retirement of the
last three cells at zero cost and without a refund. The identical damaged
state fits level 7, with bill $6/8$. Its repeating seven-round cycle earns
$6-7(6/8)=3/4$ per cycle. The first receipt covers the intervening bills.
The smaller design can therefore sustain the pair indefinitely.

This particular rescue assumes costless retirement of an empty layer.
It cannot be read as a general prescription for reducing complexity.
The result makes retained obligations explicit. The pair considered
alone could even have survived on the constant one-for-one exchange.

## Planned checks of this deduction

Use exact arithmetic to check the identity on every allowed state and
action at each minimal level 2 through 12. Check all phase balances and
each possible one-unit physical loss. At level 8 also exhaust reachable
states with alternative scheduling after each loss. Use the resulting
longest funded horizon to distinguish eventual failure from immediate
failure. Replay retirement without credit. If a funded cycle remains
after any of the specified losses, the argument needs correction.

## Additional control after observing the terminal reserves

An independent forward calculation of the longest path left A at zero
and B at 16 after round 15. This exposed the importance of the ban on
direct transfers. Test one costless integer transfer, in either direction
at any pre-payment boundary, with limits 0, 1, 2 and 3. The infrastructure,
the recurring bill, the starting damage and the two store capacities
stay fixed. An empty store may receive assistance before its replacement
comes due. No work is imported or credited for the transfer.

A three-unit rescue was worked out by hand before this check. Try all
smaller interventions as well. A transfer of one can raise P by at most
$1+d$, less than the initial loss of $2+d$. Two units clear that
necessary bound on paper. This is a test of whether timing prevents
the apparent rescue. The standing reserve inequality continues to apply
between transfers. It cannot be applied across a change in routing.


### Correction and result

The initial enumeration found that a transfer of **two** suffices. The
first attempted hand witness for three then failed on its fifth payment.
It spent seven at A in the first round and counted five units of overflow.
B receives 20, holds 16 and releases **four**. After the first bill only
25/8 remain. There is too little to wait four further rounds. This was
an error in that proposed witness. The enumeration used the actual
balances. No model parameters changed.

The corrected [nine-round witness](data/rescue.csv) came from the
search. Start at $(8,2,0)$. A spends six and B spends one. The state
becomes $(3,16,1/8)$. Move two units from B to A, leaving $(5,14,1/8)$.
Each partner remains alive. A spends four and B spends one. They enter
$(2,16,50/8)$. Seven rounds of B serving alone bring them to
$(9,2,1/8)$. The ordinary eight-round cycle can now repeat with a small
spare balance. Neither the gross resources at transfer nor the fixed
bill changed.

A single unit can delay failure for at most 44 rounds, compared with
15 without assistance. The [search](transfer.py) enumerates a transfer
before any one round, including immediately before an empty store would
fail. Its states contain the two reserves, savings in eighths and whether
the intervention remains available. It stops upon reaching reserves
dominating the known surviving cycle, exact repetition of a nonempty
set of reachable states, or exhaustion of all funded moves. P bounds
the unbounded account because it is nonincreasing except for one transfer
of bounded size. An additional forward check without transfers takes
the largest balance at each reserve pair per round and recovers the
same maximum horizons as the recursive search for all 16 losses.

**What the counterexample changes.** The impossibility proof assumes
that the usual activation channels are the only way to help. One direct
transfer makes some previously unreachable states available. A free,
timely, lossless transfer and enough knowledge to coordinate the schedule
are extra capabilities. The calculation does not explain how they arise
or establish their price.
