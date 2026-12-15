# Which optimal shapes can reach each other?

This note gives proofs for the [research overview](README.md). The extremal geometry is classical. The discrete operation below is a modelling choice. The reachability statements are deductions for that operation and need outside review.

## 1. What price measures

Let $S$ consist of $n$ distinct points in the Euclidean plane with diameter one. For a single shared binary index define

$$
H(S)=\tfrac12 L(P), \qquad P=\operatorname{conv}(S),
$$

where $L$ denotes perimeter. For a segment use twice its length as perimeter. We **maximize** this price over placements. A collinear placement has price one for every $n$. High price alone gives no reason for a system to adopt a placement.

The [December preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) uses this functional for the diagonal tensor with the same index at each site. A dimension-$d$ index contributes $H(S)\log_2 d$. Its theorem on planar spectral functionals also gives a lower bound for a sum of wire products under its simultaneous error and precision assumptions. The unit triangle gives $3/2$ per bit. The preprint fixes the sites. Here we add an optimization over placements at each site count. Primality concerns the **number of sites**. The preprint also uses primes as arithmetic moduli, a different role.

## 2. Why all the optima look identical in projection

We recall the difference-body argument. See [Mulansky and Potschka, §§2–3](https://doi.org/10.1007/s10107-025-02244-x) for the construction and signed edge description, and [Hare and Mossinghoff, §1](https://arxiv.org/abs/1203.4107) for the classical classification.

Let $D=P-P$ be the convex hull of all point differences. It is centrally symmetric, lies in the unit disk, and has at most $2n$ edges. To add two convex polygons, merge their edges in angular order, adding parallel edges with the same direction. This follows by adding the exposed faces in each outward direction. Thus $L(D)=2L(P)=4H$.

For a nondegenerate polygon, project the vertices of $D$ radially onto the unit circle. The projected hull contains the original hull because it still contains the origin. Perimeter is strictly monotone under proper inclusion of convex bodies in the plane. Indeed, integrating the width over a half-turn gives the perimeter. To see the identity, the sum of absolute projections of the edges is twice the width, and each unit edge contributes two to the integral. Proper inclusion enlarges the support function on an open set of directions.

For $m$ projected vertices with angular gaps $\alpha_i$, concavity of sine gives

$$
4H\le \sum_i 2\sin(\alpha_i/2)\le 2m\sin(\pi/m)
\le 4n\sin(\pi/(2n)).
$$

The last bound increases strictly with $m$ (differentiate). Equality requires $D$ to be a regular $2n$-gon of circumradius one. Conversely that difference body suffices. Every point must then be a vertex of $P$. There can be no merged parallel edges in the construction of $D$.

For odd $n$, the diameter-one regular $n$-gon attains equality. Its longest diagonal spans $\pi-\pi/n$ at the centre, so its side is $s=2\sin(\pi/(2n))$. Hence

$$
H_{\max}(n)=n\sin(\pi/(2n))\longrightarrow\pi/2.
$$

**A stronger tie than a common perimeter.** Align the difference bodies by rotation. In each direction the width of $P$ is the support function of $D$, so all these shapes have the same width in every direction. This concerns projection lengths. The projected point sets can differ.

## 3. From shapes to a binary word

Assume $n$ odd throughout the rest of the note. With $\zeta=e^{2\pi i/n}$, choose the edge directions of a regular reference polygon to be $\zeta^j$ for $0\le j<n$. Since $n$ is odd, these represent distinct **unoriented** lines. The $2n$ directed edges of the aligned $D$ are exactly $\pm s\zeta^j$.

A maximizing polygon takes one edge from each opposite pair. Write $x_j=1$ when it takes the reversed direction. Closure is exactly

$$
0=\sum_j (1-2x_j)\zeta^j
\quad\Longleftrightarrow\quad
\sum_j x_j\zeta^j=0
\quad\Longleftrightarrow\quad
\Phi_n(X)\mid\sum_j x_j X^j.
$$

Here $\Phi_n$ is the minimal polynomial of $\zeta$ over the rationals. Conversely, sort any such signed selection by direction and concatenate. It is a convex closed polygon. In fact, for any edge the subsequent displacements perpendicular to it have first positive and then negative increments, returning to zero. Every other vertex lies strictly on the inner side of its line. The difference body has exactly the prescribed $2n$ edges and is centred at the origin, proving the diameter and optimality.

Two words describe congruent unlabelled shapes exactly when related by shifts, reversal and/or bitwise complement. Shifts rotate by multiples of $2\pi/n$, complement rotates by $\pi$, and together these generate rotations by $\pi/n$. Reflection reverses angular order up to a global sign. These exhaust the possible alignments because an isometry must also preserve the aligned regular difference body.

For prime $n$, $\Phi_n=1+X+\cdots+X^{n-1}$. Only the two constant words work, and they represent one shape. For composite $n$, setting bits $0,n/p,\ldots,(p-1)n/p$ for a proper prime divisor $p$ reverses a closed regular $p$-gon of vectors. This nonconstant word gives another shape. This proves the odd-size dichotomy without enumeration.

## 4. A graph of optimal shapes

Fix a nonnegative integer $k$. Join distinct shapes if some aligned words differ in at most $k$ bits. Equivalently, minimize Hamming distance over the symmetries above. Every step must end at another optimum. Intermediate physical motion is unspecified. A reversal can change the order of many sites. The operation counts changes in the set of directed edges. Physical rewiring, work and time are unspecified.

**Claim for this graph.** For odd composite $n$, let $p$ and $q$ denote its smallest and largest prime divisors.

- The least distance between distinct shapes is $p$.
- Connecting every shape by sequences of steps requires $k\ge q$. Equality suffices when $n$ has at most three distinct prime factors, including arbitrary powers of them.
- More precisely, for any $n$ under consideration, if at most three distinct prime factors are at most $k$, the following slice test characterizes the component of the regular shape. For four or more active primes we prove only necessity.

A path of shapes can be lifted to a path of words starting at the all-zero word. At each step apply the same symmetry to both endpoints to match the representative already reached. Conversely, a path of words projects to one of shapes after deleting repetitions.

### Split into independent blocks

Put $r=\prod_{\ell\mid n,\ \ell\ {\rm prime}}\ell$ and $m=n/r$. Since $\Phi_n(X)=\Phi_r(X^m)$, closure holds separately for each residue of the exponent modulo $m$. The identity follows by comparing primitive roots and degrees. Polynomial division separates the residues because the divisor uses only powers of $X^m$. See also [Lam and Leung, Theorems 3.1 and 3.3](https://arxiv.org/abs/math/9511209).

Index each block of $r$ bits by the Chinese remainder coordinates, one axis of length $\ell$ per prime. In these coordinates the weight of a cell is a product of primitive roots, one per axis, each raised to its coordinate. A constant factor for the block can be dropped. A **line** varies one coordinate across its full range. Toggling a constant line preserves closure by the geometric series identity.

### Necessary slice test

Call an axis active if its length is at most $k$. In each block fix every inactive coordinate. Regard the remaining array as a slice and sum its bits against the product of the active roots. For no active coordinates this means the bit itself.

**Starting from zero, every such slice must have sum zero.** To see why, subtract the endpoint words of a move. Along an inactive axis of prime length $\ell>k$ at least one layer of the difference is empty. The $\ell$ layer sums are equal, since the minimal polynomial of a primitive $\ell$th root over the field of the other roots is $1+\cdots+X^{\ell-1}$. Its degree is $\ell-1$ by the cyclotomic degree formula and coprimality. With one layer empty all layer sums vanish. Repeat inside each layer for the next inactive axis. This proves the invariant even for moves involving several blocks.

Below $p$ no bit can move. A single $p$-line from zero gives a nonconstant word at budget $p$. Below $q$ a single $q$-line cannot be reached. Fixing the inactive coordinates through that line leaves just one set bit in the relevant slice. Shifts and reflection permute the slices. Complement preserves the zero test whenever an active axis exists, since the full slice sums to zero. With no active axes the regular shape is isolated anyway. These arguments prove both lower bounds on the quotient graph.

### Sufficiency for one or two active axes

Reduce each zero-sum slice to zero independently. With one prime axis all bits are equal. With two axes, the row sums against the column roots are all equal by the same minimal polynomial argument. Two rows therefore differ by a constant. If some row is mixed, every row must be identical and one can clear whole columns. Otherwise clear whole rows. Every step toggles a constant line.

### Sufficiency for three active axes

Write a slice as binary matrices $A_k(i,j)$ stacked along the third axis, using $k$ here only as the layer index. All matrices have the same weighted sum over the first two axes. Subtract layer zero. As in the two-axis argument, any two rows of the **difference matrix** differ by a constant. Thus there are integer vectors $u_i,v_j$ with

$$
A_k(i,j)=A_0(i,j)+u_i(k)-v_j(k).
$$

For example take $u_i(k)$ from the first column of the difference and recover $v_j(k)$ from its first row. Subtract the same minimum from all heights in each layer to make them nonnegative. At layer zero all heights are zero.

For every pair $i,j$ the vectors $u_i$ and $v_j$ are comparable coordinatewise. If $A_0(i,j)=0$, then $u_i\ge v_j$ in every coordinate. If $A_0(i,j)=1$, the opposite holds. Equal vectors mean a constant vertical line that can be toggled freely without changing the heights.

Choose a layer with a positive maximum height. Among row and column vectors attaining that maximum there, take one with **smallest sum of heights over all layers**.

- If it is $u_i$, every column with lower height in this layer gives entry one. For a column tied here, comparability and the smallest-sum choice force $v_j\ge u_i$ everywhere. Strict inequality somewhere forces $A_0(i,j)=1$, hence the tied entry is one. In the equal-vector case toggle the vertical line to ones if needed. The chosen row is now all ones. Clear it by a row toggle and decrease $u_i(k)$ by one.
- If it is $v_j$, the reversed inequalities give zeros, with equal vectors handled by vertical toggles to zeros. Toggle the whole column to ones and decrease $v_j(k)$ by one.

Only one positive height decreases. The displayed representation stays valid, including when a vertical toggle changes the base layer. The sum of the nonnegative heights therefore reaches zero after finitely many steps. All layers are then identical and vertical lines clear the array. Reversing this path proves sufficiency. An executable version is in [reconfigure.py](reconfigure.py).

### Why an intermediate increase can matter

In a $3\times5\times7$ block, set the eight cells with $i,j\ne0$ in layer zero and the six cells with $i=j=0$ in the other layers. Each layer has the same weighted sum, one. No line consists entirely of ones. To clear this example by line moves, first **add** the two seven-cell lines at $i\ne0,j=0$. Now remove the two full five-cell rows in layer zero, then the six three-cell columns in the other layers. This gives a path from 14 to 28 to 18 to 0 set bits, with each individual step changing at most seven bits. The increase concerns this representation and line moves only. It gives no physical energy barrier.

## 5. A control for finite precision

Fix a diameter of an optimal polygon as the horizontal axis. Multiply all vertical coordinates by $t$ with $0<t<1$. The diameter stays one, because distances can only contract and the selected diameter is unchanged. Every side retains at least a fraction $t$ of its length. At least one side has a nonzero vertical component, so the resulting price is strictly increasing with $t$ and satisfies

$$
t H_{\max}\le H_t < H_{\max}.
$$

Thus any positive tolerance admits a continuum of incongruent near-optimal shapes, even at prime sizes. A meaningful count with finite precision needs another criterion, such as a minimum separation between shapes. The discrete reversal graph has only exact optima as vertices.

## 6. Scope

For even $n$ with an odd divisor, the same perimeter bound is attained but the regular shape is suboptimal. In particular $n=6$ and $10$ are composite with a unique maximizer. Powers of two require a different analysis. See [Bingane and Audet, introduction and Theorem 2](https://optimization-online.org/wp-content/uploads/2021/05/8408-1.pdf) and [Hare and Mossinghoff, §1](https://arxiv.org/abs/1203.4107). The sign convention using the regular $n$-gon above depends on oddness. Higher dimensions, several overlapping labels and changes in physical location present separate questions.
