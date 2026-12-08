# Tensor prices and the vortex: exact scores, a failed cost substitution

8 December 2026. **Tasks 1 and 2 admit a restricted static model. Task 3 gives a
negative result: a zero increase in Euclidean tensor price does not make copying
to a new site free under local restrictions.** The proposed substitution for the
vortex's reference cost therefore fails in this model. As the brief directs, the
execution stops at this gate. Tasks 4 to 7 of the updated brief are not run
(the brief now numbers them: 4 diversity, 5 the bridge and the gap, 6 dynamics,
7 optional Lean).

This does not rule out using the prices as lower bounds inside a richer vortex
model. It does rule out deriving actual reference and retention costs from these
prices alone. [TRANSLATION.md](TRANSLATION.md) lists the missing structures;
[SOURCES.md](SOURCES.md) gives primary-source locations and reading limits.

## 1. Minimal model and exact prices (task 2)

Fix distinct sites in R^2, the rational field, and a compatible Euclidean price
system H as asserted by the preprint. The inputs are wires and shared-label
diagonals, with different factors carrying independent basis indices. For

\[
T=\bigotimes_e\Delta_{S_e}(q_e),
\]

the exact price, conditional on that system, is

\[
H(T)=\sum_eW(S_e)\log_2q_e.
\tag{1}
\]

For planar sites W is half the convex hull perimeter. For a segment W is its
length, and for a singleton it is zero. These are exact symbolic formulas;
decimal evaluations in the script use floating point. No optimization over
construction routes is implicit in (1).

### A 3–4–5 triangle

Let A=(0,0), B=(4,0), C=(0,3). All factors below have binary labels.

| Resource tensor | Exact H | Interpretation |
|---|---:|---|
| E_AB | 4 | One index shared by A and B. |
| E_AB tensor E_AC tensor E_BC | 12 | Three independently indexed wires. |
| Delta_ABC | 6 | One common index at all three sites. |
| Delta_ABC tensor E_AB | 10 | One common index plus a separate index on AB. |
| Delta_ABCD with D=(1,1) | 6 | An additional common-label site inside the hull. |
| Delta_ABCE with E=(4,3) | 7 | The hull is a 4 by 3 rectangle. |
| Delta_ABC(4) | 12 | One four-valued label, not two copies of a binary value. |

The pairwise and shared-label rows have different information resources. Their
price difference does not establish a saving for an equivalent organizational
task. Equating incident wire labels by local maps can produce a common label,
but it discards independent indices.

### Four sites and a mixture

For a square with corners (0,0), (2,0), (2,2), (0,2):

| Resource tensor | Exact H |
|---|---:|
| All six independent pairwise binary wires | 8 + 4 sqrt(2) |
| One shared binary label | 4 |
| One shared binary label plus two independent diagonal wires | 4 + 4 sqrt(2) |
| One shared binary label also copied to (1,1) | 4 |

This verifies H2 as a distinction between explicitly different tensor resources;
it does not identify a social or epistemic commons with either resource.

### Bounds after contraction

If local maps contract some supplied factors into a nonzero output Y, then
H(Y) is at most the sum in (1). Equality requires its own argument. For example,
binary wires AB and BC on a line at positions 0,1,2 have total price 2;
contracting the middle indices gives wire AC of price 2. Equality holds in this
case. Contracting away all correlations can instead leave a nonzero product
tensor of price zero. The same input price can therefore bound outputs loosely.

## 2. What the copying theorem does say

For S contained in S'=S union {z}, the *score increment* for a pure diagonal is

\[
r_{\rm score}=
H(\Delta_{S'}(q))-H(\Delta_S(q))
=[W(S')-W(S)]\log_2q.
\tag{2}
\]

For a general nonzero tensor T already carrying the common label, and its
extension T', the paper's copying proposition and the map discarding the new
copy give

\[
0\le H(T')-H(T)
\le[W(S')-W(S)]\log_2q.
\tag{3}
\]

Thus the price increment is exactly zero for z inside the hull. The proposition
bounds two **state prices**. Its proof uses additional diagonals, degenerations
and tensor powers. It does not assert a local restriction from T to T' with no
supplied resource.

## 3. Counterexample: zero price increment, nonzero reference cost

**Proposition.** Put a=(0,0), b=(2,0), z=(1,0) and let q>=2. The source

\[
X=\sum_{i=0}^{q-1}e_i^a\otimes e_i^b\otimes e_0^z
\]

and the target

\[
Y=\sum_{i=0}^{q-1}e_i^a\otimes e_i^b\otimes e_i^z
\]

have the same Euclidean price 2 log_2 q, yet no local restriction takes X to Y
at these fixed parties. The padding at z gives both tensors q-dimensional local
spaces; equivalently the source has a trivial slot embedded at z.

**Proof.** The shared-label formula gives equal prices because the two hulls
are the same segment. Flatten either tensor as a matrix with z indexing rows
and the pair (a,b) indexing columns. X has rank 1, whereas Y has rank q: its
nonzero columns at (i,i) are the q different standard basis vectors. Local maps
act on this matrix as left and right multiplication. Matrix rank cannot
increase under such multiplication. Hence no product of local maps, and no
sequence of them, produces Y from X. This rank argument works over every field.

The obstruction also remains for tensor powers: the ranks are 1 and q^m for m
copies. Even adjoining an unchanged nonzero catalyst cannot remove this cut-rank
obstruction, since its cut rank multiplies both sides and cancels. Allowing a
resource with subexponential cut rank cannot supply q^m at a positive rate.
Thus replacing a finite operation by ordinary asymptotic restriction does not
silently repair this example. Additional correlated resources must be specified.

For q=2 the two flattened matrices are particularly small:

\[
M_X=\begin{pmatrix}1&0&0&1\\0&0&0&0\end{pmatrix},
\qquad
M_Y=\begin{pmatrix}1&0&0&0\\0&0&0&1\end{pmatrix}.
\]

**An attainable paid witness.** In a declared procurement model on exactly
{a,b,z}, allow local maps for free and buy binary wires between distinct sites at
their Euclidean lengths. Restrict this paragraph to q=2. At least one purchased
wire must meet z, since otherwise its cut rank remains 1. Every such wire costs
1, so the incremental operational cost is at least 1. Buying E_az attains it:
at a send e_i tensor e_j to e_i when i=j and to zero otherwise; use the identity
at b and the wire's endpoint at z. The resulting tensor is Y. Therefore

\[
K(X,Y)=1>0=H(Y)-H(X)
\tag{4}
\]

in this explicitly stipulated model. The charge convention is an assumption;
the lower and upper bounds in that model match. No external site, arbitrary
pre-shared resource, communication channel or refund is free here.

This is a nontrivial witness for the failed H3 bridge, not a counterexample to the
paper's price inequality. The cut-flattening spectral point distinguishes X and
Y even though the Euclidean price does not. Being geometrically between a and b
does not give z access to their wire: in this model it has endpoints only at a
and b. A physical implementation that lets z tap a passing wire for free would
have different allowed operations or a different initial resource. That can be
investigated, but it does not follow from the price formula.

## 4. The repetition threshold, priced only where justified (task 3)

In the existing additive model, inlining n times costs nc and retaining a
definition once costs c+h+nr. Their comparison is exactly

\[
(n-1)c>nr+h.
\tag{5}
\]

The identity is already machine-checked in
[PaidReuseHierarchy.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PaidReuseHierarchy.lean).
It is not a new tensor result.

For varying users, the corresponding declared-cost identity is

\[
nc>c+h+\sum_{j=1}^n r_j
\quad\Longleftrightarrow\quad
(n-1)c>h+\sum_{j=1}^n r_j.
\tag{6}
\]

If one **defines a score objective** by c_score=W(S_0) log_2 q and by successive
increments r_score,j=[W(S_j)-W(S_{j-1})] log_2 q with
S_j=S_{j-1} union {z_j}, then telescoping gives the valid score comparison

\[
(n-1)W(S_0)\log_2q
>h+[W(S_n)-W(S_0)]\log_2q.
\tag{7}
\]

Here h is still an externally specified penalty. Equation (7) is an identity
for a proposed score, not a derivation of actual costs: equation (4) shows why
its r_score,j can be zero when r_j is positive. Nor has it established an equal
workload: n independent copies of a tensor contain n independent indices,
whereas a single common label with n additional readers still has only one.
Changing that requirement is not compression of the same output task.

**A decision error can occur at the threshold.** As a stress test of the
substitution, set n=2, c=2 and h=1 in the declared additive ledger. Using
r_score=0 gives retained cost 3 versus inline cost 4. Using the witness's actual
per-operation charge r=1 gives retained cost 5 versus inline cost 4. The
recommendation reverses. This is a sensitivity witness for the substitution,
not an end-to-end equivalence of the two workloads. A workload model is exactly
what remains missing.

The score objective also fails to derive h, M or C_t. The same tensor and
placement are compatible with many storage schedules and repair rates. A
static price has no clock from which a maintenance charge could be recovered.

**Task 3 verdict: no to the proposed actual-cost substitution.** A reference
cost cannot be bounded above by (2) or (3) merely because the price difference
is. Tasks 4–7 of the updated brief stop here, following its negative-result rule.

## 5. Hypotheses after this gate

| Hypothesis | Finding in this execution |
|---|---|
| H1: costs from geometry | Exact static scores and conditional lower bounds are available; actual construction and upkeep costs are not identified. |
| H2: commons as shared label | The algebraic distinction from independent pairwise indices is exact. The commons interpretation remains an application assumption. |
| H3: nearly free reuse inside the hull | True for the price increment. False as a general claim of zero operational reference cost under restrictions, by the midpoint witness. |
| H4: monotones as ratchets | Nonincrease under restrictions is a necessary obstruction. Equal price can hide an impossible transition; usefulness, maintenance and cumulative retention do not follow. |
| H6: small steps and leaps (added to the brief after this execution) | Not tested. The brief now states it as a claim about actual costs: after a bridge, each step into the space between two fields costs less than it would have without it. This note's midpoint witness is why it can no longer rest on price increments alone. |
| H5: new layer changes an exponent | Not tested. A fixed tensor under spatial dilation has linear price scaling; an exponent for a family of changing tasks is a different object. No inference from the companion paper's headline is made. |

Task 4 has **no result**, positive or negative. A trade-off between spread and
error detection would require a separately specified benefit and an operational
cost model. Adding one now would bypass the gate rather than repair H3.

## 6. Reproduction and limits

Run from the repository root:

```bash
python research/tensor-prices-vortex/scripts/check_tensor_prices.py
```

The script has no third-party dependencies and uses no randomness. It checks
the planar price examples, invariance controls, exact rational flattening ranks,
the paid construction coefficient by coefficient, cut-rank resource bounds,
and the threshold sensitivity example. Its JSON output is retained in
[results/checks.json](results/checks.json). The script checks finite witnesses;
the general rank obstruction is the proof above. It neither validates the
upstream existence theorem nor measures real organizational costs.

## 7. A concrete route for continuation

An extension should first fix an operational question: one finite workload with
the same output requirement in both arms, a resource catalogue, a charge for
storage over a stated horizon, and whether retained resources are consumed or
returned. Then compute or bound K with and without retention. Keep geometric
prices as lower-bound certificates; do not identify their differences with K.

For the finite wire model above, an endpoint-copying operation can be charged
and attained exactly. That is a possible starting point, but it does not yet
produce the vortex's endogenous retained structure or transfer to novelty.
Task 5 of the updated brief (H6) asks for exactly such a model: the cost of a
step into the space between two fields, with and without a bridge, with prices
used only as lower bounds. If such a model passes those tests, task 4 can add a
declared diversity benefit. Task 6 would still need its own dynamics and the
author's approval before a large run. The first useful outside review is to check the rank witness, the fixed
party convention and whether a different intended operational model repairs H3.

## Where I'm unsure or disagree

The author's expectation that the new mathematics can help is still possible.
The present calculation supports a narrower use: a certificate excluding some
cheap constructions, with exact values on specified shared resources. It does
not yet supply the missing costs or explain the vortex. The midpoint example
is why I would not proceed by treating the price landscape as an operational
cost landscape. This is a targeted negative result, not a rejection of every
tensor-based approach to retained organization.
