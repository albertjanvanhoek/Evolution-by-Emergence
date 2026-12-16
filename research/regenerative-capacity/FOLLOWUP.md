# Follow-up after the two-role results

16 December 2026 · Exploratory · Before running the three-role calculation

The fixed designs agreed with the output and period prediction in 195
cases. The first run already shows that a constant exchange can support
the pair and that the gain from batching is sensitive to who receives
it. This leaves an objection. **When does the return path actually need
the surplus?** Also, testing loss from full stores may overstate the
protection of a working network.

## A third indispensable function

Add C, the shared service enabling both harvests. It starts working, with
no further grant. A and B have capacities 7 and 12 throughout this test.
Keep their original choices, receipts and fill-first rule. At the end of
each round C receives the work that would leave the pair. It must pay
$d$ then, or the shared service stops and there is no successor.
After paying it can retain up to $hd$ for later bills. Excess beyond the
three stores leaves the system. C's balance cannot pay A or B.

Use $d=0,1/2,2/3,3/4,4/5,5/6,6/7,1$ and $h=0,\ldots,6$.
Represent balances in the exact fractions implied by d. Search for any
indefinitely viable cycle and its shortest period. Also test entry from
full A and B with zero credit for C. Store a witness for each feasible
case. The comparison changes the demand and ability to wait, without
altering the partners' prices, capacities, permitted actions or gradient.

The pair's rate bound predicts that $d>5/6$ is impossible. In a cycle
of length L, at least one A activation costs one setup loss, so
$d\le 1-1/L$ is necessary. A schedule attaining the lower bound on
period is known for $d=1-1/q$ when the stores have the minimal sizes for
q and C can wait q−1 rounds. Larger stores can delay overflow. Test
whether that construction still works here and whether any less
storage in C suffices. A positive d with an indefinitely viable constant
exchange would refute the claim that a real recurring obligation can
force changes of action here. Repeated actions, internal controller
memory and policy evolution remain distinct.

This addition deliberately imposes a shared dependency. It tests a
boundary conditional on that dependency. It does not derive its origin,
show that needs spontaneously increase or test natural selection.

## Protection during production

For every minimal pair design at q = 1 through 12, take the largest
one-store loss that the full design can withstand. At each integer loss
from zero through this bound, restrict the state graph to states from
which either store could take that loss and the pair could still persist
afterwards. Find the best mean export and its shortest cycle on the
restricted graph. Compare with the worst phase of the original witness.
The shock is allowed once at an unknown phase, before a decision. A
recovery may change policy and need only preserve the pair. A recurrent
shock or a requirement to restore the previous output would be stronger.

## Run record

The first follow-up run at `6760a97` completed the service calculation,
then stopped with a missing target on the first protection case. The
restriction filtered source states only. The correction removes edges
whose targets are outside the allowed set before pruning. This leaves
both the unrestricted and service graphs unchanged. No parameters or
hypotheses changed.
