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
