# Who pays the interest, and who can change the rule?

[Back to the service experiment](README.md) · [Proof and reproduction guide](PROOFS.md)

Start with 100 households. The ten initial leaders have just given up half of every claim along with everyone else. All proceeds have been divided equally. Their joint ownership fell from 50% to 30%. What happens next depends on which institutions survived the reset.

![Three synthetic paths after redistribution. A one-time reset leads back toward 77.5%, an ongoing levy toward 10%, and a switching levy cycles between 30% and 50%.](ownership.svg)

The figure uses two internally equal groups. A successful veto at the first 50% trigger follows the reset-alone line. [Yearly values](ownership.csv) come from the analytic solutions below. Time and rates are illustrative.

## The payment network

Household $i$ holds $x_i$ claims at a fixed price of one, in units of initial mean holdings. Total principal is $N$. Gross receipts are $r x_i$ at the same positive rate for everyone. Buyers and owners are the same population. A fraction $1-b$ of the bill is proportional to ownership. The remaining fraction $b$ is split equally up to a payment cap. Set $\kappa>1$ and choose a common assessment $Q$ to clear the pool.

$$
p_i=\min(\kappa x_i,Q),\qquad \sum_i p_i=N,\qquad
B_i=r[(1-b)x_i+bp_i].
$$

The directed gross edge from $i$ to $j$ is $F_{ij}=B_i x_j/N$. Rows sum to bills. Columns sum to gross coupons. The diagonal is a payment that comes back to the same household. A tax $\theta$ on gross interest receipts returns equally to everyone. Households reinvest surpluses and sell claims to cover deficits. This gives

$$
\dot x_i=r x_i-B_i-\theta r x_i+\theta r
=r[b(x_i-p_i)+\theta(1-x_i)].
$$

The fixed stock of claims is conserved and no balance becomes negative. The mechanism reallocates claims. It omits production growth, defaults, changes in asset prices, wages, heterogeneous yields and consumption decisions.

### A change in the stability of equality

Before any cap binds, $p_i=1$ and

$$
x_i(t)-1=(x_i(0)-1)e^{r(b-\theta)t}.
$$

A wealth levy $w$ on principal, rebated equally, adds $w(1-x_i)$ and changes the exponent to $r(b-\theta)-w$. Raising $w$ through this threshold turns amplification of a small gap into contraction. For $r=0.05,b=0.60,\theta=0.20,\kappa=2$ the threshold is 0.02 per year. The switching example uses 0.03 when active. These are parameters of one ledger, with no recommended real tax rate.

- **Above the threshold**, every balance tends to the mean, even if some caps bind initially. This follows by bounding the squared gap between every pair of households.
- **At the threshold**, uncapped differences persist. A claim of general convergence to equality at the boundary would be too strong.
- **Below the threshold**, take $S$ to be the initially largest holders, including all ties. For any differentiable path satisfying the stated rules, strict rankings and ties are preserved. Every other household tends to $\ell$, and the share of the initial leaders tends to the following value, using $\theta_*=\theta+w/r$.

$$
\ell=\frac{\theta_*}{b(\kappa-1)+\theta_*},\qquad
s_\infty=1-\left(1-\frac{|S|}{N}\right)\ell.
$$

The key below-threshold proof bounds the squared ratio $(x_i-\ell)^2/(x_m-x_i)^2$ for a leader $m$ and a nonleader $i$ by a decaying exponential. The denominator is positive and bounded above by $N^2$. The remaining share follows by conservation. The general theorems assume a path satisfying the clearing and differential equations. Lean also constructs a family of actual solutions with one leader and 99 identical followers, arbitrarily close to equality initially.

For the example with no levy, $\ell=1/4$. A unique leader tends to 75.25% and ten tied leaders together tend to 77.5%. Perfect equality persists under exact symmetry. If costs follow ownership exactly and taxes are zero, **all** distributions persist, even at a high coupon rate. A small elite therefore needs an initial asymmetry, relatively few leaders and a rule that amplifies their advantage.

## The institution has a memory

A one-off proportional reset of fraction $a$ maps $x_i$ to $(1-a)x_i+a$. For $0\le a<1$ the leader set survives. Under unchanged low-tax rules the limiting leader share is unchanged. For $a=1$ the system reaches exact equality and stays there in the absence of shocks. A seizure that changes rank, ownership rights or payment rules is a separate intervention.

For the figure, let $s$ be the share of ten tied leaders. Each leader holds $10s$ and each of the other ninety holds $10(1-s)/9$. The low holdings first reach the cap at $s=0.55$. The two group equations reduce to

$$
\dot s=(0.02-w)(s-0.10)\quad(0.10\le s\le0.55),\qquad
\dot s=0.04(0.775-s)\quad(0.55\le s\le1,\ w=0).
$$

Consider a simple rule for political pressure. At 50% switch the levy on. At 30% switch it off. Between those levels keep the current law. This is hysteresis. The current share alone omits which threshold was crossed last.

| Last event | Current share | Annualized instantaneous change |
|---|---:|---:|
| Levy lifted | 40% | +0.6 percentage points |
| Levy adopted | 40% | −0.3 percentage points |

Both histories occur on the same cycle. The rising leg is $0.1+0.2e^{t/50}$ and lasts $50\log 2$ years. The falling leg, with time restarted, is $0.1+0.4e^{-t/100}$ and lasts $100\log 2$ years. The first crossings return the system to exactly the same share and policy after $150\log 2\approx103.97$ years. These are piecewise solutions with corners at the switches. A permanent 3% levy instead gives $0.1+0.2e^{-t/100}$ from the common starting point.

A smoother response is possible. If excess share $D>0$ induces levy $kD$ with $k>0$, then before the cap $\dot D=(a-kD)D$, where $a$ is the uncorrected growth coefficient. The drift points toward $a/k$ on either side when this equilibrium lies inside the region. The proof checks the inward sign. Such a correction can stabilize a positive gap.

### What if the rule itself can be captured?

Give the coalition veto power if its share meets a threshold $c$ when the 50% trigger is reached. The trigger succeeds when $c=1$ and fails when $c=0.5$. These societies have the same current tax law and ownership trajectory until the first vote. Under the veto the share continues to 55% at time $50\log(9/4)$ after the reset, then follows $0.775-0.225 e^{-t/25}$ with time restarted. It tends to 77.5% and the veto remains effective.

This is a stipulated relation between holdings and power. It exposes a distinction between capture of payments and capture of the means of correction. The model uses a share threshold as a proxy for political pressure. It does not derive protest, coalition formation, costs of enforcement or a revolution from individual behaviour. The [service experiment](README.md) adds an optional connection from this vote to a separate financing rule.

## Five linked pools

Each of five groups of twenty invests a fraction $\rho$ through the common pool and the rest locally. A local assessment clears against its group's own total. Rebates remain global. Write $m_g$ for the group mean. Outside the cap, averaging and then subtracting the mean gives

$$
\dot m_g=r(\rho b-\theta)(m_g-1),\qquad
\frac{d}{dt}(x_i-m_g)=r(b-\theta)(x_i-m_g).
$$

For $\rho=0.2$ the two rates are −0.4% and +2% per year. The means approach each other while deviations inside each group grow. The two rates above are the uncapped calculation. Lean checks the decomposition for these parameters and constructs exact capped solutions near a five-leader equilibrium.

In each group start the leader at $15.25+z_g$ and the nineteen others at $0.25+d_{gj}$. Allow arbitrary deviations of absolute size at most 0.01 with total zero. Put $D_g=\sum_j d_{gj}$, $D=\sum_g D_g$, $u=e^{-t/25}$ and $v=e^{-t/250}$. The small balances move to $0.25+d_{gj}u$. The leaders' displacements from 15.25 are

$$
z_g(t)=z_g v + \left(\frac23 D_g+\frac1{15}D\right)(v-u).
$$

Both assessments clear throughout. The small accounts always pay the cap. Every constructed trajectory converges to the stated equilibrium. This establishes a neighbourhood of converging paths. The numerical run from nearly equal balances starts far outside this neighbourhood.

| Structure | Largest holder, year 600 | Top five, year 600 | Limiting largest | Limiting top five |
|---|---:|---:|---:|---:|
| One pool, unique leader | 74.948% | 76.249% | 75.25% | 76.25% |
| Five linked groups, five-leader branch | 15.531% | 76.249% | 15.25% | 76.25% |

The simulations use $x_i(0)=0.9+0.2((37i+17)\bmod 100)/99$ for $i=0,\ldots,99$ and consecutive groups of twenty. The top five first exceed half of ownership in year 314 in the one-pool run. Limiting figures describe the indicated branches. The linked-pool proof does not establish that the dispersed run must enter that branch. Looking only at the top five would conceal the very different concentrations within them.

## Challenges to the mechanism

- Lower $\kappa$ to 1.1 in the one-pool example. A unique leader's limit falls to 23.85%. Instability alone does not imply majority ownership.
- Change the shared assessment to $N x_i^\gamma/\sum_j x_j^\gamma$. Differentiation at equality along zero-sum deviations gives growth rate $r[b(1-\gamma)-\theta]$. For $\gamma=1/2$ the critical tax on interest falls from 60% to 30%. This sensitivity calculation is checked numerically.
- If new equal savings raise mean principal at rate $g$, normalization adds $g(1-x_i)$ to the differential equation. This is a separate accounting extension. Other mechanisms can also offset concentration.

To investigate this account empirically, trace gross coupons back to payers, estimate shared costs and transfers by household, and check whether surpluses actually finance purchases of claims. Separate capital gains, borrowing, wages, consumption, inheritance and debt write-offs. A household that spends all its net interest and buys claims from earnings does not follow this reinvestment mechanism.
