# D89 · Methods, limits and reproduction

[Findings](README.md) · [Primary design](PLAN.md) · [First follow-up](FOLLOWUP.md) · [Allocation design](ALLOCATION.md)

## Order of work

1. The [primary plan](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/cced610dcd212e1e9588b3a0ebc5e67ac6d9ddc8)
   preceded the [first implementation](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/3956cebd7d90ccdb5d94699c0647ff24e952fd22).
2. After seeing that run, I posted the [state, barrier and copying plan](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/372d082cc4bcfa0bee74b1e5ddb5b29937508935)
   before running the follow-ups. Its text records which patterns I had
   already noticed. The [primary CSV files](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/fdfc6f1f1472cc314d82e4073523fd8a2db25d3e)
   were uploaded after that note. Re-running after enabling fixed B and
   alternative starting states reproduced those four files byte for byte.
3. The [allocation plan](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/5f92e29e5b122934f99e7a838f235945b0ee1fe9)
   came after both of those analyses. The contrast 4–6 versus 5–5 and
   the paired robustness check were chosen after seeing all splits of
   ten. They illustrate a counterexample. No frequency of such reversals
   across networks is estimated.

The same investigator designed and ran the study. Separate code paths
are useful fault checks. Outside replication and review remain open.
This is a finite computation with a short mathematical bound. There is
no claim of a new general theorem, a fitted model or a Lean proof.

## What is inherited

At size $q$ the stores hold at most $U=q+1$ and $V=2q$.
Before the action, the weather removes one from A, one from B, or
nothing, with weights $1,1,d-2$ out of $d$ respectively. The primary
die has $d=8$. In [the comparisons](data/comparisons.csv) `die=1` is
a special flag for no losses. A zero stock after weather is immediately
fatal. Let $x,y$ denote the remaining positive stocks.

A spends $a\in\{0,\ldots,x-1\}$ and B spends
$b\in\{0,\ldots,\min(1,y-1)\}$. Both spend one on replacement.
Effort $k$ enables the partner to harvest $g(k)=3k-\mathbf{1}_{k>0}$
from the environment. The next stores are

$$
x'=\min(U,x-1-a+2b),\qquad y'=\min(V,y-1-b+g(a)).
$$

A zero after updating also kills the pair. A partner can spend the
last unit if that round's receipts restore it. Excess above capacity
is recorded as surplus and discarded. There is no investment or bill.
[The ledger check](check_ledger.py) verifies the hash of
[the original file](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/4f38065eecded06b8780303362a49491d64d5370/research/regenerative-capacity/renewal.py)
and compares all 1,131 state–action combinations at sizes 2 through 4
under mutual, proportional and own returns. Proportional returns set
$g(k)=2k$. Under own returns each partner receives the yield it enabled.

The inherited object is a pair of deterministic tables. A sees only
$x$ and B only $y$. Stocks of one force zero effort. Omitting these
entries leaves $U!\,2^{V-1}$ pairs. In CSV files read digits as text.
For example `0211/1111111` means A works zero, two, one or one at
stocks 2 to 5 and B works once at stocks 2 to 8. In tables that only
give A's digits, B has its ancestral table. An action word such as
`0/1 2/1` instead lists successive efforts of both partners.

### Survival and timing

Let $T_\pi(s,e)$ be the successor of state $s$ under weather $e$ and
rule $\pi$. The dead state is absorbing. Initialise $N_0$ to one for
living states and zero for death. For positive $s$ use

$$
N_{h+1}(s)=\sum_e w_e N_h(T_\pi(s,e)),\qquad
S_h(s,\pi)=N_h(s)/d^h .
$$

[The evaluator](pair.py) keeps integer counts on reachable states.
The planner maximises the **next** count over feasible actions after
seeing each current loss, inside the weather sum. This is an upper
bound for all local rules with the given ledger. Its advantage combines
access to both stores, coordinated actions and the time remaining.

For the timing test, turn off losses and follow the finite state graph
until a repeat or death. Remove the transient, find the least repeating
**action** period and average overflow across the whole state cycle.
Period zero denotes failure. Timing is one behavioural measure. It is
neither table length nor a measure of cognitive complexity.

### Access by edits

All legal one-entry alternatives have equal weight. At the primary
size there are $1+2+3+4+7=17$ neighbours per pair. For each accepted
edge, one of these 17 outcomes moves the resident. The other outcomes
that propose rejected edits leave it unchanged. [The walk](walk.py)
propagates integer histories over $17^t$ proposal sequences. Multiplying
by survival counts gives the expected score of the rule held after $t$
proposals. Each proposed rule is evaluated afresh. No pair has to live
through 64 successive lifetimes. In particular selection assumes exact
knowledge of true survival probabilities.

Breadth-first search finds all attainable rules and shortest paths to
the best attainable score. [The barrier search](follow.py) permits
downhill moves. For start $r$ and edge $i\to j$ use one of two costs

$$
c_1=\max(0,N(r)-N(j)),\qquad c_2=\max(0,N(i)-N(j)).
$$

Minimise the largest edge cost on a path. Extending a path cannot
decrease this maximum, so the usual minimum-first queue works with
a maximum in place of addition. The first cost measures the fall from
the starting score to the worst point. The second measures the largest
single downward step. The path `0211 → 0212 → 0202` attains both bounds.

I initially guessed the intermediate was the best first neighbour.
It is `0221` that has the best first score, 47.55%. The [test](test_pair.py)
now forbids **every** step violating a strictly better candidate bound
and counts what remains reachable. There are three nodes under the
first criterion and four under the second. Neither set contains the
target. Another draft test incorrectly treated copying `11` over `02`
as illegal. It returns to the ancestor and is rejected on survival.
Neither correction changed the analysis code or outcomes.

[Block proposals](proposals.py) keep the same number of trials, including
invalid draws. In a role with $m$ entries there are $(m-2)(m-3)$ ordered
pairs of disjoint consecutive two-entry blocks. With both roles mutable,
a forward copy from `0211` to `0202` thus has probability
$(1/4)(1/2)(1/2)=1/16$ per proposal. A fresh edit hits those values with
another factor $1/(3\cdot4)$, giving $1/192$. It can also explore other
routes. The script uses a common multiple of the proposal denominators
and checks every transition row. Larger sizes vary A alone. Fresh changes
always alter both entries, whereas invalid copies cost one trial. This
compares equal proposal budgets. The number of accepted moves can differ.

Two relevant precedents are the study of
[neutral intermediate changes](https://pubmed.ncbi.nlm.nih.gov/20937293/)
and work on [the dependence of accessibility on the allowed changes](https://pmc.ncbi.nlm.nih.gov/articles/PMC5147777/).
They motivate checking ties and different edit rules. Their numerical
results do not transfer to this model.

## Measuring the change

For a fixed challenge, one candidate joint capacity is $S_h(s,\pi)$.
When comparing organisations, keep the same state and loss law. When
comparing allocations, keep the rule and total fixed. Let

$$
D(\pi)=S_{48}((5,5),\pi)-S_{48}((4,6),\pi).
$$

Then $D(0211)=-0.045513514191$ and $D(0202)=0.030295283190$ to the
displayed precision. The difference $D(0202)-D(0211)$ is about **7.58 percentage points**. An additive account with separate effects for the
rule and the allocation would give zero. This finite contrast does not
estimate a time trend. To measure a change per unit time, one would need
dated observations under a common challenge and fixed reference states.

[The paired check](matched.py) uses a separate coordinate update and
propagates joint counts for both allocations, including histories where
one is already dead. It gives each branch exactly the same future weather.
The proportion saved minus the proportion lost equals the difference of
the two marginal survival probabilities. The tests compare these marginals
with the separate backward calculation for all four focal rules.

[The population calculation](allocation.py) first computes integer counts
$M_{48}(s)$ of histories ending in $s$. For each living state choose
uniformly among the allocations $K(s)$ selected by the policy. Total
stock and capacities must be respected and both stocks must stay
positive. Equal units minimise $|x-y|$. Equal fractions minimise
$|Vx-Uy|$. The best split maximises the count $N_{48}$ given the rule.
A random split uses every feasible allocation of the same total. Some
splits in [the state table](data/splits.csv) require a transfer to reach.

Conditional survival for the next 48 rounds is

$$
\frac{\sum_{s\ \mathrm{alive}} M_{48}(s)
  \frac{1}{|K(s)|}\sum_{z\in K(s)} S_{48}(z,\pi)}
{\sum_{s\ \mathrm{alive}} M_{48}(s)}.
$$

Multiply by the fraction alive at the split for the unconditional
96-round probability. For no intervention, this agrees exactly with
direct evaluation over 96 rounds. In [the state forks](data/forks.csv)
the full refill adds resources and is never a fixed-total policy.
Longer routines are assessed after suppressing future losses. The risky
continuations are separate branches. The unconditional work column counts
dead starts and delayed failures as zero.

## Why the pair cannot last forever under this weather

This bound applies to the original mutual ledger with no inter-round
redistribution or outside replenishment beyond the specified harvests.
Take $x,y$ **before** the loss and use $P=3x+y$. A loss at A leaves,
for any surviving action,

$$
x'\le x-2-a+2b,\qquad
y'\le y-1-b+3a-\mathbf{1}_{a>0}.
$$

Thus $P'-P\le -7+5b-\mathbf{1}_{a>0}\le -2$ because $b\le1$.
Overflow can only decrease this quantity. A living state needs
$P\ge4$ and starts with at most $3U+V$. Therefore

$$
L=\left\lfloor(3U+V-4)/2\right\rfloor+1
$$

consecutive losses at A are fatal even to a planner with advance
knowledge. At $U=5,V=8$ this bound gives ten. [Enumeration](data/stress.csv)
from full retains every living successor at each step. Some path survives
seven such losses and none survives eight. Full stores dominate every
other start for a planner, because any feasible sequence stays feasible
from greater stocks, and each capped update is monotone for a fixed action.
Hence eight suffice from every start at this size. A fixed local rule
need not itself be monotone.

For independent rounds with A-loss probability $p>0$, divide time into
disjoint blocks of length $L$. Survival through $n$ blocks is at most
$(1-p^L)^n$, which tends to zero. At the primary size one may replace
$L$ by eight. This upper bound says little about typical lifetimes. It
explains why high finite survival cannot settle a claim about indefinite
persistence. Bounded runs of bad weather, maintenance by other networks
or replacement of failed partners would require separate calculations.

## Reproduction

Python 3.12 or 3.13, standard library. From `research/evolving-cooperation/`
run the following. All committed results are deterministic. Integer
comparisons precede rounding to 12 significant digits in the CSV files.

```sh
python3 -B -m unittest -v
work="$(mktemp -d)"
python3 -B run.py "$work/data"
python3 -B follow.py "$work/data"
python3 -B proposals.py "$work/data"
python3 -B allocation.py "$work/data"
python3 -B matched.py "$work/data"
python3 -B figure.py "$work/data" > "$work/transfer.svg"
diff -ru data "$work/data"
diff -u transfer.svg "$work/transfer.svg"
```

Use `python3 -B run.py "$work/full" --full` for every primary rule
with its integer count. If the pinned #185 file is available, also run
`python3 -B check_ledger.py /path/to/renewal.py`. The [workflow](../../.github/workflows/evolving-cooperation-check.yml)
fetches and checks that single file separately. No other input is needed.

| Question | Outputs |
|---|---|
| Best possible and accessible scores | [All settings](data/comparisons.csv), [paths](data/paths.csv) |
| What spreads and what transfers? | [Proposal walks](data/walks.csv), [primary winner under other conditions](data/winners.csv) |
| Does history matter under the same rule? | [All calm basins](data/basins.csv), [two losses](data/impulses.csv), [state forks](data/forks.csv) |
| What changes accessibility? | [Path barriers](data/barriers.csv), [block proposals](data/proposals.csv) |
| What does sharing change? | [State scores](data/splits.csv), [survivors](data/allocation.csv), [paired futures](data/matched.csv) |
| Can a planner survive repeated losses at A? | [Finite storage bounds](data/stress.csv) |
