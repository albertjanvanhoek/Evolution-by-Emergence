# One network performs two jobs

The network delivers a service for a fixed payment. It can also carry a separate flow that commissions an additional link. **The service is paid by a customer. The commissioning flow is paid by the network.** Both consume work. Better organization can change both bills.

The [review response](REVIEW.md) separates an operating consequence of limited direct capacity from reductions in construction costs that follow from the pricing rule. Strengthening the paid link itself was excluded from the first example. Allowing it can leave an entire test pair unaffected.

## A pricing rule and its limits

We use a connected undirected graph with positive conductance on present edges. Fix a ground vertex, write $b_e$ for the oriented incidence vector of a pair with the ground coordinate removed, and let $L$ be the grounded conductance Laplacian. For a balanced unit source and sink at pair $d$, the potential solves $Lv=b_d$. Total dissipated power is

$$
P_d=v^\top L v=b_d^\top L^{-1}b_d=R_d.
$$

This is ordinary linear transport. We stipulate that installing conductance $dx_e$ requires material work $dx_e/2$ and a separate unit flow between its endpoints for $dx_e$ units of commissioning time. As each increment becomes usable, further work can use it. Count the resulting work in the operating account. For clarity, service time excludes commissioning time. Physically this would require a service pause, separate work periods or buffering. Time and capacity for that are not priced. The construction law is a modelling choice. It does not follow from Kirchhoff's laws. It would be inappropriate for materials that must be hauled from a different site without such a flow.

## What one link changes

Adding conductance $x$ on $e$ replaces $L$ by $L+x b_e b_e^\top$. Direct multiplication verifies the rank-one inverse formula. In particular, for either a service pair or another construction pair $d$,

$$
R_d(G)-R_d(G+xe)=
\frac{x(b_d^\top L^{-1}b_e)^2}{1+xR_e(G)}.
$$

Thus geometric proximity is not the test. The potential difference across the candidate link under a unit demand at $d$ predicts how much that link will help $d$. It can be zero. In the initial star, joining leaves 1 and 2 gives no benefit for joining 3 and 4. Joining 1 and 4 helps both service 04 and future construction 24. A retained change costs upkeep even if a given future demand does not use it.

Measured at a time when the new link is already installed, its effect on the cost of constructing a future unit link $f$ is

$$
\ln\!\frac{1+R_f(G)}{1+R_f(G+xe)}.
$$

This saving and the operating margin have different units, work and work per service time. They enter different sides of the funding calculation.

## A conservation check

During a build, $R_e(G+xe)=R_e(G)/(1+xR_e(G))$. Integration gives

$$
C(e,x\mid G)=x/2+\ln(1+xR_e(G)).
$$

The matrix determinant lemma gives the same factor $1+xR_e(G)$ for the ratio of grounded determinants. By the matrix-tree theorem the determinant equals the weighted spanning-tree sum $\tau$. Hence for a monotone build from $G_0$ to $G$,

$$
D(G)=\tfrac12\sum_e x_e+\ln\frac{\tau(G)}{\tau(G_0)}.
$$

For simultaneous smooth growth the differential is the same, since $d\ln\det L=\operatorname{tr}(L^{-1}dL)$. Deleting a link lowers the potential but brings no refund. Thus any sequence including deletion spends at least $D(G)$ to reach $G$.

**Consequences.** Two orders reaching the same graph spend the same total construction work under this law. One upgrade can reduce a later bill, yet the order alone creates no additional work credit. A saving relative to buying each upgrade on the base network must never be added again as income. Orders can still differ greatly in operating earnings and required opening capital. In the [whole-link alternative](WHOLE.md) without access to partially built links, the cost is $1/2+R_e(G)$ for a unit link. The determinant argument no longer makes the sum independent of order.

This is an application of standard identities. See [the source notes](SOURCES.md) for prior results on log spanning-tree counts, transport investments and adaptive networks.
