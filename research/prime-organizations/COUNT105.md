# Counting the optimal 105-gons

**Candidate exact count for review.** Under the [congruence convention](ACCESS.md) there are **559,285,120** optimal shapes at $n=105$. Of these **313,766,796** have no nonidentity rotational symmetry. Both programs below compute integers throughout. They share the mathematical correspondence between shapes and words. They are two checks by the same author, without an independent review or a claim of priority.

## What was already known

[Hare and Mossinghoff, *Most Reinhardt polygons are sporadic*](https://arxiv.org/abs/1405.5233), Theorem 1.2 and its proof, give $E_0(105)=245{,}518{,}324$ periodic shapes and $E_1(105)\ge249{,}597{,}286$ sporadic ones. They identify 105 as the first size at which the sporadic ones outnumber the periodic ones. The paper says the exact sporadic count was unknown there. Its estimate above 350 million was a heuristic. We have not established the current priority status of the count here.

[OEIS A103314](https://oeis.org/A103314) records 166,093,023,482 zero-sum subsets at 105 in its program. This counts aligned words, before quotienting by rotations, reflections and complement. The distinction matters because orbit sizes vary.

## Seven layers of fifteen bits

Use the Chinese remainder coordinates $(i,j,k)$ of an exponent modulo 3, 5 and 7. Let $A_k$ be the $3\times5$ binary matrix at $k$. The weight of a cell is $\alpha^i\beta^j\gamma^k$ for suitable primitive roots of orders 3, 5 and 7. The cyclotomic degree argument in [ACCESS.md](ACCESS.md) says that closure is equivalent to all seven matrices having the same sum against $\alpha^i\beta^j$.

Define the eight integers

$$
T(A)_{ij}=A_{ij}-A_{i0}-A_{0j}+A_{00},\qquad i,j>0.
$$

Two matrices have equal weighted sums exactly when their signatures $T$ agree. Indeed, the rows of the difference then have equal weighted sums against the fifth roots, which makes the difference of any two rows constant. Conversely a matrix of row plus column effects has zero weighted sum.

Enumerate the $2^{15}$ matrices. For each signature $t$, count its matrices $c_t$ and the number $f_t$ fixed by inversion $(i,j)\mapsto(-i,-j)$. Grouping by $c_t$ makes a short certificate.

| $c_t$ | Number of signatures | Sum of $f_t$ in group |
|---:|---:|---:|
| 1 | 6,510 | 54 |
| 2 | 4,620 | 36 |
| 3 | 420 | 24 |
| 4 | 1,380 | 24 |
| 5 | 360 | 0 |
| 6 | 360 | 32 |
| 8 | 60 | 0 |
| 9 | 120 | 40 |
| 10 | 180 | 0 |
| 12 | 120 | 0 |
| 14 | 60 | 24 |
| 20 | 30 | 12 |
| 38 | 1 | 10 |

There are 14,221 signatures. For the identity choose seven layers freely within a signature. For reflection $j\mapsto-j$ on the original exponent, layer zero must be inversion invariant and three pairs of layers determine one another. A signature containing an invariant matrix is preserved by inversion, since inversion preserves equality of weighted sums by complex conjugation. Thus the two fixed-point counts are

$$
M=\sum_t c_t^7=166{,}093{,}023{,}482,\qquad
F=\sum_t f_t c_t^3=749{,}174.
$$

## Passing from words to shapes

Burnside's lemma averages fixed-point counts. The action has order $4n$. For odd $n$, no complemented shift or complemented reflection fixes a word, since the number of set bits would have to be $n/2$. All $n$ reflections are conjugate. A nonidentity shift by $a$ fixes every word of period dividing $d=\gcd(n,a)$. All $2^d$ such words close automatically by summing a complete cycle of $n/d$ roots. At $n=105$ this yields

$$
E=\frac{M+\sum_{a=1}^{104}2^{\gcd(105,a)}+105F}{420}
=\frac{166093023482+68728063648+105\cdot749174}{420}
=559285120.
$$

A rotation of an optimal polygon corresponds to a shift, possibly complemented. Only ordinary shifts can fix the word. Thus the periodic shapes are exactly those with a proper period. This also agrees with the repeated arc compositions of [Hare and Mossinghoff](https://arxiv.org/abs/1203.4107). A rotational symmetry preserves the diameter star and repeats its angle list. Conversely a repeated list rotates the star through congruent blocks and carries the arc subdivisions along with it.

Write $B(d)$ for the number of unrestricted length-$d$ words modulo shifts, reflection and complement, for odd $d$. For these words a reflection fixes one bit and pairs the rest, so

$$
B(d)=\frac{\sum_{a=0}^{d-1}2^{\gcd(d,a)}+d\,2^{(d+1)/2}}{4d}.
$$

Repeating a word to length 105 induces precisely the same equivalences as at the shorter length. Intersections of period conditions take the greatest common divisor. Inclusion-exclusion gives

$$
E_0=B(35)+B(21)+B(15)-B(7)-B(5)-B(3)+B(1)=245518324.
$$

Subtracting gives $E_1=313766796$. This is a count of congruence classes. It makes no prediction about how often any shape arises.

## How many are reachable from the regular shape?

Here a step means changing at most the specified number of signs while satisfying closure at both endpoints. Apply the [slice test](ACCESS.md).

| Maximum signs per step | Condition on an aligned word | Reachable shapes |
|---:|---|---:|
| 0–2 | Regular only | 1 |
| 3–4 | Each three-cell line is constant | 245,492,244 |
| 5–6 | Each $3\times5$ layer has signature zero | 436,193,013 |
| 7 or more | All seven signatures agree | 559,285,120 |

For three signs the period divides 35, giving $B(35)$. For five signs all layers have weighted sum zero. There are 38 choices per layer (constant rows or constant columns, with the two uniform matrices counted once), ten of which are inversion invariant. Thus use $38^7$ and $10\cdot38^3$ for the identity and reflection. In the nonidentity shift sum only $d=15$ changes, replacing $2^{15}$ by 38. Every other proper divisor omits a 3 or 5 factor and automatically makes each layer constant along at least one of these axes. These counts include paths of any finite number of steps.

## A second computation

[check105.py](check105.py) instead groups the exponents by their residue modulo **five**, leaving a cyclic coordinate of order 21. Using the ordinary residues modulo 21 only changes the primitive root by a field automorphism. All five sums in $\mathbb Q(\zeta_{21})$ must agree. Each weight is the exact remainder of $X^j$ modulo $\Phi_{21}$. The code packs a vector into one integer in base $2b+2$, with $b$ bounding every subset coefficient by the largest column sum of absolute values. A fixed offset makes all digits nonnegative and below the base, so no collision is possible.

Count the subsets giving each remainder with a recurrence that either includes or omits each weight. Do this again restricted to reflection-invariant subsets, grouping opposite indices in pairs and leaving index zero free. The fifth moment of the first histogram gives $M$. The sum of the second histogram times the square of the first gives $F$. Both agree with the first computation.

This time remove shorter periods before dividing by symmetries. Inclusion-exclusion subtracts the counts of repeated words and reflection-fixed repeated words using $2^d$ and $2^{(d+1)/2}$ respectively. This leaves 131,731,155,360 primitive words, with 484,752 fixed by each reflection. No nonidentity shift fixes a primitive word. The sporadic count is therefore

$$
(131731155360+105\cdot484752)/420=313766796.
$$

The review target is the shared reduction from optimal shapes to binary words and its symmetry action. Agreement between the computations cannot expose a mistake common to that reduction.

## A check against eight published subcounts

[Hare and Mossinghoff, *Sporadic Reinhardt polygons*, §1 and Table 2](https://arxiv.org/abs/1203.4107) use a different description. An odd number of positive parts summing to $n$ gives an optimal polygon precisely when its alternating polynomial, with exponents equal to the partial sums starting at zero, is divisible by $\Phi_{2n}$. Cyclic shifts and reversals of the parts give the same class. A repeated list is periodic.

Here is a direct bridge for odd $n$. Take $z=e^{\pi i/n}$ and let $h_j$ record the choice of direction on the line at angle $\pi j/n$, with signs extended by $h_{j+n}=-h_j$. Then $u_j=(-1)^j h_j$ is periodic and $-z$ is a primitive $n$th root. The binary word $x_j=(1-u_j)/2$ has zero weighted sum at $-z$ exactly when the selected edges close. This indexing permutes the regular reference edges by $j\mapsto ((n+1)/2)j\bmod n$.

The jumps $a_j=(h_j-h_{j-1})/2$ have alternating nonzero signs and an odd number of nonzero terms per half-turn. Since $z^n=-1$,

$$
\sum_{j=0}^{n-1}a_j z^j=
\frac{1-z}{2}\sum_{j=0}^{n-1}h_j z^j.
$$

Starting at a jump and choosing its sign positive gives exactly the polynomial above. Conversely the jump positions determine the signs up to global reversal. The gaps between jumps are the parts. Shifts and reflection of the word shift or reflect the jump set, and complement leaves it unchanged. This recovers the dihedral equivalence used in the paper. An extra period of the jump set would shift $x$ to itself or its complement. Complement is impossible on odd length, so the period tests agree.

[parts105.py](parts105.py) checks the large-part tail by direct construction, without Burnside averaging. A part of length at least 20 gives 20 alternating bits of $x$ starting at a jump. Rotate to that start and complement if needed to begin with zero. Then the preceding bit is also zero. Construct the seven layers using exact residues modulo $\Phi_{15}$, keeping only choices compatible with this prefix. The 107,885 anchored words include repeats and multiple possible anchors. Discard proper periods and canonicalize under reflection and all long-gap starts. This gives 45,713 sporadic shapes with largest part at least 20.

| Largest part | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Direct count and published count | 20,234 | 16,580 | 5,609 | 2,144 | 788 | 242 | 80 | 36 |

All eight entries agree with the exact column of Table 2. This tests the correspondence against an external benchmark for a restricted subset. It does not independently verify the full count. A follow-up search of the literature on sporadic Reinhardt polygons and the exact 105-gon count did not establish priority. See also the [extension to larger sizes](LARGER.md).
