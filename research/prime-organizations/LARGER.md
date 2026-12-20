# Reaching almost all of the optima can cost much less than reaching all

Under the [edge reversal rule](ACCESS.md), take three distinct odd primes $p<q<r$, hold $p,q$ fixed and increase $r$ through primes. Start at the regular shape. Each step must end at an optimum. There is no bound on the number of steps.

- Allow $p$ reversals per step and the fraction of all optimal shapes reachable tends to **zero**.
- Allow $q$ and this fraction tends to **one**.
- Reaching **every** shape still requires $r$.

A fraction here gives each congruence class equal weight. It says nothing about the time to find the shape, its probability under any physical process or the expense of [actual travel](MOTION.md).

## Example with $p=3$, $q=5$

| Sites | Largest prime | Reachable with 3 | Reachable with 5 |
|---:|---:|---:|---:|
| 105 | 7 | 43.89393% | 77.99117% |
| 165 | 11 | 34.08286% | 97.95081% |
| 195 | 13 | 26.30207% | 99.40110% |
| 255 | 17 | 14.57833% | 99.95034% |
| 345 | 23 | 5.54848% | 99.99888% |
| 465 | 31 | 1.44305% | 99.99999% |

These are integer counts from [count105.py](count105.py), rounded only for display. At 195 sites five reversals reach over 99% of the optima, while 3,231,032,697,907,279 remain unreachable. [Full counts](family.csv).

## Proof

Use the [105-site argument](COUNT105.md) with $r$ layers, each a $p\times q$ binary matrix. All layers have the same mixed differences $T_{ij}=A_{ij}-A_{i0}-A_{0j}+A_{00}$. Let $c_t$ count matrices with signature $t$. The signature zero class consists of matrices constant along rows or along columns. Its size is

$$
C=2^p+2^q-2.
$$

It is the **unique largest class**. To see this, subtract the first bit of each row from the entire row, producing its profile. There are $2^q-1$ possible profiles, since only the two constant rows coincide. For a fixed signature, each row profile is the first row profile plus a prescribed offset. A choice of the first profile leaves at most one realization, except that each row whose profile becomes zero has two possibilities.

Group equal offsets with multiplicities $k_1,\ldots,k_\ell$. For each group only one choice of first profile can make it zero. Thus

$$
c_t\le 2^q-1+\sum_{j=1}^{\ell}(2^{k_j}-1).
$$

For $t\ne0$ there are at least two groups. Their sizes sum to $p$. Merging positive sizes increases the sum, and among two groups the split $1,p-1$ maximizes it. Thus the sum is at most $2^{p-1}$, proving $c_t<C$.

The total aligned count $\sum_t c_t^r$ is therefore asymptotic to $C^r$. Exactly $C^r$ aligned words are reachable at budget $q$, because each layer must close independently, and the two-axis construction suffices. At budget $p$ the bits are constant on lines of length $p$, giving $2^{qr}$ choices.

Passing to shapes preserves both limits. Each orbit has size at most $4pqr$, and the aligned fraction missed at $q$ or reached at $p$ is exponentially small. Multiplication by a linear factor leaves it vanishing. The [inactive-axis proof](ACCESS.md) still requires $r$ to reach a single reversed $r$-line, while the three-axis construction connects everything at that budget.

For the table the Burnside counts in [COUNT105.md](COUNT105.md) apply with $n=15r$ and $(r-1)/2$ reflection-paired layers. Only the shifts with greatest common divisor 15 need a changed fixed count at budget five. For this family the largest nonzero signature class has size 20, with 30 such signatures. The number of shapes still inaccessible at budget five is asymptotic to $20^r/(2r)$. Indeed the identity contributes $30\cdot20^r$ to leading order in the difference, reflection terms grow at most as $O(r\,20^{(r-1)/2})$ and the remaining shift difference is $O(r)$. Divide by $60r$.

Thus even when the accessible fraction is almost one, the missed set can itself grow exponentially. The statement concerns the chosen operation on exact optima. It is not a scaling law for survival.
