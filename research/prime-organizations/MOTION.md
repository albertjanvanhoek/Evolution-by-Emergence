# Does an edge reversal measure the work of changing shape?

**No, under this transport rule.** From the regular 15-gon, the least expensive target by squared travel needs five reversals. The nearest target by reversals needs only three, yet costs almost three times as much to reach directly. Both measures hold the geometric price of the endpoints fixed.

## One generation of relocation

Use the [full rebuilding budget](REBUILD.md) without a shock. Each old producer makes one successor. Allow a new shape by the deadline, with cyclic order preserved. Permit either handedness and any starting role of the target. Its location and orientation are free. All layouts cost the same to manufacture and wire. We minimize only the extra transport work, in units of $a s^2$. No service is required between endpoints. This assumes unconstrained point travel and a schedule that realizes the minimum.

For a fixed correspondence take positions in side units and subtract the two centroids. This minimizes over translations, by expanding the sum of squares. Write the centred positions as complex numbers $u_j,v_j$. For a rotation $\rho$ of modulus one define $c=\sum_j u_j\overline{v_j}$. Then

$$
\min_{|\rho|=1}\sum_j|u_j-\rho v_j|^2
=\sum_j (|u_j|^2+|v_j|^2)-2|c|.
$$

Choose $\rho=c/|c|$ unless $c=0$, when any rotation suffices. This is the planar least-squares rigid alignment problem (see [Lawrence, Bernal and Witzgall](https://arxiv.org/abs/1902.03138)). For a reflected target, conjugate its coordinates and reverse their cyclic order. [The program](rebuild.py) checks both hands and every cyclic starting point. Arbitrary permutations could give a different minimum.

| Shape masks | Reversals | Minimum transport work |
|---|---:|---:|
| 0 ↔ 4681 | 5 | 0.181196 |
| 1057 ↔ 5285 | 3 | 0.218395 |
| 0 ↔ 5285 | 6 | 0.218524 |
| 1057 ↔ 3171 | 3 | 0.218524 |
| 4681 ↔ 5285 | 7 | 0.377626 |
| 0 ↔ 1057 | 3 | 0.535174 |
| 1057 ↔ 4681 | 6 | 0.672182 |
| 3171 ↔ 5285 | 3 | 0.720193 |
| 0 ↔ 3171 | 6 | 1.320717 |
| 3171 ↔ 4681 | 7 | 1.392409 |

Mask 0 is the regular polygon. The first four links connect all five shapes at a per-generation transport allowance of about 0.218524. The first three alone cannot reach 3171. This ordering differs from the [reversal graph](fifteen.svg). In particular, at 0.22 per step the sequence 0 → 5285 → 1057 is feasible over two shock-free generations. Direct transfer from 0 to 1057 fails that limit.

## Does changing shape ever repay its transport cost?

This is a further accounting comparison after the planned tests. Suppose the switch occurs once during a generation without failures. Compare it with replacing the same generation in place. Assume enough energy for **both** layouts to meet every subsequent deadline. This allows comparison of work spent on matched successes without conditioning on survivors.

The direct move to 1057 costs 0.535174. It saves $5.827091-5.338261\approx0.488830$ on exactly six three-site shocks. It saves nothing on the other triples. With a uniformly placed contiguous block the expected saving is 0.195532 per shock. Expected cumulative spending first favours the switch after **three** shocks. With a uniformly chosen three-element subset it takes **84** shocks, because only 6 of 455 subsets help.

This compares aggregate spending. The model discards unused resources each cycle. An expected saving cannot fund a move the system cannot afford now. With two production slots these savings disappear. No optimization of a learned policy is assumed.

## A separate obstruction when service must be continuous

Even with a positive tolerance in the price, the shapes are not automatically connected. Let $f(n)=n\sin(\pi/(2n))$. Move $n$ points continuously in the plane, keeping their diameter at most one. For a path between distinct exact maximizers at odd $n$, at some time

$$
H\le f(n-1).
$$

**Proof.** When every point is an extreme vertex and the difference body has $2n$ edges, each directed edge of that body comes either from the polygon or its negative. The circular sequence of these origins is locally constant up to cyclic shift. A change requires losing a vertex or coincident edge directions in the angular merge. At an optimum the difference body is regular, so its ordered edge origins recover the shape up to congruence by [the signed-edge construction](ACCESS.md). Distinct endpoint shapes force a loss of edges at some time. The difference body is centrally symmetric, so the count falls to at most $2n-2$. Applying the perimeter bound to that body gives the result. Degenerate collinear configurations have price at most one and also satisfy the bound.

At 15 sites this forces a drop of at least $f(15)-f(14)\approx0.00042428$. This lower bound does not certify a path attaining it. It concerns a requirement to keep the **geometric price** high during motion. If that price is only a cost to pay, a drop is no operational penalty. A physical obstruction requires a service requirement that justifies the lower limit.
