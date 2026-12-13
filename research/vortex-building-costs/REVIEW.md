# What changes when the paid link can be strengthened?

**Under the same prices, grant and deadline, allowing one extra unit on 04 reduces the minimum number of earning stages from eight to one.** A surviving design can leave 12 completely unaffected. Allowing 1.25 units permits immediate solvency with no improvement on any of the three other pairs.

The author forwarded a review of [the original PR](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/51f494ea946500453ac9a54e5c0f05dd6a92c3f0/research/vortex-building-costs). The reviewer reproduced the calculations, challenged the interpretation and explicitly disclaimed independence. The earlier headline overstated what the example tells us about a network acquiring new abilities. This note checks the objections and then asks a different question about operating the same network on a second load.

## A more basic objection about self-production

The author later pointed to [the rebuilding robot](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/Individual_essays/The%20artihmetic%20of%20staying%20alive.tex). This model inherits a durable star and a planner with advance knowledge. Even the newest link remains in place if its fee goes unpaid. Accounting failure rules out a policy without causing any physical component to disappear. Work delivered over the network helps buy upgrades, but the network need never assemble a replacement for the collector, controls, boundary or transport system itself.

Making a per-link fee larger would still leave those objects standing. A credible test should remove every old component, allow only what the predecessor made to act next cycle, and check whether an additional copy can do so independently. The [brief](../self-rebuilding-network/BRIEF.md) asks for that test. The [accounting note](../self-rebuilding-network/README.md) gives a counterexample to using total slack alone as its endpoint. The original timing calculation supplies no evidence of autopoiesis.

## 1. One change to the model

The [original follow-up](FRACTIONAL.md) fixed all four inherited links. Allow extra conductance $d$ on the paid link 04, up to a cap $D$. Charge for it by the same incremental law and charge one extra upkeep fee $h$ if $d>0$. Retain $h=1/400$, future price $p=0.45$, grant $K=1/2+\ln 3$ and deadline 4.20. All other rules stay fixed.

With three equal added spokes $x$ from 4 to leaves 1, 2 and 3, put $u=x/(1+x)$. Direct calculation gives

$$
R_{04}=\frac{1}{1+d+3u},\qquad R_{12}=2(1-u),
$$

$$
C=\frac{d+3x}{2}+3\ln(1+x)+\ln(1+d+3u).
$$

Set $R_{04}=p-(3+\mathbf{1}_{d>0})h$. [The replay](review.py) checks the reviewer's table using weighted Laplacian minors. The costs are for these particular networks. They are upper bounds on minimum cost.

| Extra conductance $d$ | Outlay | Resistance on 12 | One possible financing route |
|---:|---:|---:|---|
| 0 | 3.535340 | 1.160075 | [Eight stages at 4.20](FRACTIONAL.md) |
| 0.5 | 2.484892 | 1.484848 | Buy 04 first, earn for less than 2.679, then buy the rest |
| 1 | 1.756911 | 1.818182 | Buy 04 first, earn for less than 0.319, then buy the rest |

In the last row the [0.11 construction trial](TRANSFER.md) still fits the 0.25 budget, barely. Its cost is $5h+0.055+\ln(1.2)\approx0.249822$. The table alone therefore does not defeat the yes-or-no comparison. A different design does.

## 2. A route that leaves 12 unchanged

Strengthen 04 by one. Keep the unspent grant, $\ln(3/2)$. The service margin is now $1/2-h$. Build only one additional spoke, 34, of size $1/3$. Its endpoints have resistance $3/2$ before that purchase, so its bill is $1/6+\ln(3/2)$. The entire gap is $1/6$. Earn for

$$
\frac{1/6}{1/2-h}=\frac{200}{597}\approx0.33501.
$$

Now $R_{04}=4/9$ and the running bill is $4/9+2h<0.45$. Stop. Throughout this route 1 and 2 are dead ends off the hub, so $R_{12}=2$ exactly. The cost of the old trial on 12 has increased by two upkeep fees relative to the base. Relabeling can leave any **specified** pair unchanged. The other two pairs do benefit.

**Why one stage is the minimum for $0.5\le D\le1$.** Denote the extra conductance of the indirect paths by $q=1/R_{04}-1-d$. With spokes $x_i$ and lateral Laplacian $L_y$, the grounded determinant is $(1+d+q)\det(I+\operatorname{diag}(x)+L_y)$. Trial voltage zero at all interior sites gives $q\le\sum_i x_i$. The interior determinant is at least $\prod_i(1+x_i)\ge1+q$. Meeting even the gross price requires $d+q\ge11/9$ and $q\ge2/9$. Thus construction work is at least

$$
11/18+\ln(20/9)+\ln(11/9)>K.
$$

This also rules out approaching the required resistance on the grant alone, by continuity and compactness. Waiting after the cut cannot fund the shortfall. The design for $d=0.5$ works for every cap in this interval. At $d=1.25$, however, direct reinforcement alone costs $5/8+\ln(9/4)<K$, has running bill $4/9+h<p$ and leaves **all** lateral resistances at 2.

### A fragile feature of the fixed-budget trial

At cap one even all three **selected** construction targets can be kept outside the 0.25 trial budget if retention is charged before removal. This is a deliberately wasteful example. After strengthening 04 by one, earn for less than 0.375, add 0.0001 on 12 and then jointly increase all three spokes to $2/19$. The tiny link costs one full fee and helps no paid service. The final bill is $7/16+5h=0.45$.

The [trial rule](TRANSFER.md) charges for the retained graph for one period before allowing changes. For current lateral conductance $y_e<0.11$ and current resistance $R_e$, the exact trial cost is

$$
6h+(0.11-y_e)/2+\ln(1+R_e(0.11-y_e)).
$$

The three costs are about 0.25130, 0.25152 and 0.25152. At earlier positive equal spoke sizes the fee is unchanged and resistances are no smaller. Before any positive spoke size, even at the full tiny piece the missing amount costs at least $0.1099/2+\ln(1+2(0.1099)/1.0002)>0.25$ before fees. The tiny piece counts as a partial experiment. Removing it **before** paying retention makes all three final trials affordable. This exposes sensitivity to the timing of fees. The cleaner two-link counterexample above needs no waste.

## 3. Which upkeep threshold?

The primary census charged 0.1 per interval and its primary interval lasted one service unit. The selected follow-up charged 0.0025 per unit, forty times lower at that duration. The goal and the clock also changed. Holding the final displayed design $u=0.4202$ and the base fixed, the review's threshold near 0.026 concerns a difference between two bills.

| Question about the fixed designs | Boundary for $h$, approximately |
|---|---:|
| Does the final design cover its ongoing bill at 0.45? | 0.002547 |
| Does the final design still afford the 0.11 trial at 0.25? | 0.018737 |
| Are the largest affordable trial sizes equal at 0.25? | 0.023627 |
| Are the bills for the fixed 0.11 target equal? | 0.026266 |

For $c_u(t)=t/2+\ln(1+2(1-u)t)$, compare $h+c_0(t)$ with $4h+c_u(t)$. The second row solves the latter equal to 0.25. The third solves both equal to 0.25 for a common $t$. The fourth equates the bills at $t=0.11$. By then neither trial fits the budget.

With 04 fixed, even a redesigned survivor needs at least three new links and $R_{04}\ge 0.4$, hence $h\le1/60$. At 0.1 lasting service is impossible under the follow-up price. These fixed-design calculations do not estimate the largest fee at which a reoptimized route finishes before the deadline.

## 4. What the timing and construction assumptions buy

The [timing argument](THEOREM.md) is a form of compounding. Faster reinvestment increases the time spent earning at better rates. The count eight records a selected deadline on one continuous curve. The rate need not be proportional to capital. [Tasaki's Theorem 1.2](SOURCES.md) gives a stronger known asymptotic result for the underlying optimal sums. The financing reduction requires its own assumptions. Priority for that reduction has not been investigated systematically.

The [construction law](NETWORK.md) ensures that adding conductance weakly lowers the resistance component of future bills. Strict improvement depends on a nonzero voltage difference. The example above shows equality can persist. Crossing a fixed threshold **after upkeep** also needs a sufficiently large effect. The original task uses existing connections to build a specified target and then discards the scaffolding for free. This is a test of the price of reaching a configuration. It does not demonstrate a new operation, method or function.

The stricter two-decision criterion in the first census passed on [zero of 125](CENSUS.md) starting trees. The plan was committed before the code, by the same investigator who already knew the motivating algebra. The reviewer's separate searches are reported observations. Their inputs and code were not supplied here. The included checks reproduce the analytic examples.

## 5. A different test that needs no construction law

**For this star with direct reinforcement capped at one, any configuration with $R_{04}\le0.45$ carries at least two of the three other unit loads for less than 1.95 each, including upkeep.** Each costs 2 on the base. Run each load separately in place of the usual service. Keep the entire network. No construction, removal, deadlines, reinvestment or trial construction budgets enter this comparison. It is an operational consequence of limited direct capacity. This is a new post-review question.

There is a simple bound for $m$ interior leaves. The unit base links, the spoke cap of one and the lateral additions are as before. Let $Q=1/p-1-D>0$ be the minimum conductance that routes through the interior must provide for $R_{04}\le p$. Let $x$ be the largest spoke size. Increasing every spoke to $x$ can only help service. All interior voltages are then equal, so lateral connections carry no current. Thus

$$
Q\le m\frac{x}{1+x}.
$$

Retain only that largest spoke and the original star for an upper bound on the resistance from its leaf to any of the other $m-1$ leaves. Adding back any conductance can only lower this resistance. The saving relative to 2 on each of those pairs is at least

$$
\frac{x}{1+2x}\ge\frac{Q}{m+Q}.
$$

For $m=3$, $p=0.45$, $D=1$, this is $2/29$. Even charging all seven possible extra fees gives $2-2/29+7h<1.95$. Which two loads benefit depends on the network. The survivor in section 2 proves the guarantee of two cannot be raised to three. A permanently solvent path with finite reserves and no other funding must eventually meet $R_{04}\le p$, since otherwise a positive fee or the unimproved base loss would drain its reserves.

### Exactly when can another load escape any improvement?

Count strict reductions in gross resistance on 12, 13 and 23 among states covering the paid service **including** fees. The counts below refer to the same five vertices and $p,h$ as above.

| Maximum extra on 04 | Fewest pairs with a strict resistance decrease |
|---|---:|
| $0\le D<133/178$ | 3 |
| $133/178\le D<221/179$ | 2 |
| $D\ge221/179$ | 0 |

For 12 to retain resistance 2, no addition can touch 1 or 2. Each such addition alone would strictly lower that resistance by the voltage formula. Only 04 and 34 remain. With 34 full and both fees, the smallest sufficient direct addition is $1/(p-2h)-3/2=133/178$. If all three pairs are to stay unchanged only 04 may grow, requiring $1/(p-h)-1=221/179$. A lone spoke cannot meet the price. Any spoke helps at least two pairs. The stated endpoint designs and the original star with three full added spokes attain all rows. [The check](review.py) also verifies that the two boundary designs fit the original financing and deadline.

This distinction narrows the interpretation. The price and available direct capacity can force the same infrastructure to help some other loads. The operational effect can occur in a static design with no learning at all. It cannot establish a general necessity to keep innovating.
