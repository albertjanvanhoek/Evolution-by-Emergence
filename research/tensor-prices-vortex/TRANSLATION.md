# Task 1 — what translates, and what is missing

8 December 2026. **A partial translation into a static tensor resource model is
possible; a derivation of the vortex's operating and keeping costs is not supplied
by the price theorem.** Sources and the scope of the reading are in
[SOURCES.md](SOURCES.md). The original [brief](BRIEF.md) is kept unchanged.

## The model being translated

Fix the field to the rationals. A *site* is a party at which arbitrary local
linear maps are allowed. A chosen injective placement assigns each party a point
of the Euclidean plane. A site is not automatically an agent, neuron, or physical
location: that identification is an application assumption.

For a finite nonempty set of sites S, define

\[
\Delta_S(q)=\sum_{j=0}^{q-1}\bigotimes_{s\in S}e_j,
\qquad q\ge1.
\]

This is one shared *basis index*: all its marked indices agree in every nonzero
coefficient. It is not a model of belief, truth, independent evidence, or
regeneration. It need not be interpreted as a quantum state or a probability
distribution. A wire is the two-site case. Different factors in a tensor product
have independent algebraic indices, even if they involve the same parties.

A typed hypergraph with one independently indexed factor per hyperedge has

\[
T_G=\bigotimes_{e\in E}\Delta_{x(e)}(q_e),
\qquad
P_x(G)=\sum_{e\in E}W(x(e))\log_2q_e.
\]

Here x is the chosen placement, q_e is the label size of edge e, and W is the
paper's segment-normalized mean width. Group all incident factors at each site.
Conditional on the paper's compatible Euclidean price system, **P_x(G) is the
exact price of this product tensor; it is not its minimum construction cost.**
All statements below about H use one fixed compatible system and nonzero tensors.

## Translation table

| Vortex object | Candidate tensor counterpart | Status and missing information |
|---|---|---|
| Organization G=(V,E,theta) | T_G as above, with parties V, placements x and label sizes q_e | Exact encoding for this restricted, typed hypergraph. General weights, rates, meanings and behaviour in theta have no automatic counterpart. |
| Component / agent | One party with a local vector space | Modelling choice. The choice of local operations depends on the boundary of the party. |
| Placement / difference between components | x:V -> R^2, distance ||x(u)-x(v)|| | Chosen externally. General dissimilarities need not be Hilbert distances. The theorem supplies neither an embedding nor its scale. |
| Multi-party shared organization | One diagonal Delta_S(q) | Exact for a shared index; interpreting this as a commons requires an additional account of what is shared and how it is maintained. |
| Pairwise organization | Product of independently indexed wires | Exact for that tensor. It is a different output resource from one common label, not a second implementation of an equivalent task. |
| Free reorganization rho | Restriction T'=(tensor product of A_v)T | Formal if the declared free operations really are these local linear maps. General rewiring, learning, communication and creating new correlations are not automatically restrictions. |
| Contraction | Sum over paired local indices at the same site | A local linear map on the grouped factors. Moving an index between distinct sites first needs a supplied wire; calling that nonlocal operation free would change the model. |
| Retained repertoire R | An additional tensor R available to later transformations | Can represent a resource. Whether it is consumed or returned must be specified. This alone gives no endogenous generation, lifetime or upkeep. |
| Keeping cost M(R), marginal burden mu_R(X) | **No counterpart in the static price axioms** | H(R) is a resource monotone, not a cost per period. A storage, repair or reconstruction rule and horizon must be added. |
| Accessibility A_T(Y given G,R,Gamma,q,B) | Feasibility of a restriction with purchased resources of total charge at most B | At most a budgeted reachability specialization after procurement is defined. The price alone gives no finite-time probabilities, search mechanism or transition rates. The vortex's q (mechanism) is distinct from label size q here. |
| Route cost ell_c(pi), K_G(Y;c) | Infimum of charges for resources used along a declared tensor-construction route | An operational model must define permitted resources and their charges. H supplies a necessary lower bound if the charges dominate their H values. |
| Later construction/use burden K_R(Y) | Same route optimization with R present | Potentially useful. The actual output must be fixed in both arms, and consumed resources cannot silently be called reusable. |
| Inline cost c | H(A) as a candidate lower bound, or an explicitly stipulated procurement charge | Not an equality with actual construction cost without an attaining construction. Local tensors can have price zero despite expensive local computation in an application. |
| Reference cost r | Increment H(T')-H(T) when extending a label | Exact score increment for a pure diagonal; bounded for a tensor carrying a common label. It is **not** an upper bound on the resources required to perform that extension. Task 3 tests this gap. |
| Retention burden h | **No counterpart** | Must be separately supplied. Setting h=0, or h=alpha H(R), is a new assumption. |
| Repetition count n | Number of uses, independent factors, or added users | These are different operations. Tensor powers create independent labels; adding users copies the same label. The workload must say which is intended. |
| Context Gamma, history H_t, horizon T | **No native counterpart** | Need a state space, a history record, an environment and a clock. Static placement is not trajectory. |
| Income I_t and maintenance C_t | **No counterpart** | No model of capture, benefit, repair or resource conversion follows from H. |
| Slack L_t=I_t-C_t and allocation beta_t | **No counterpart** | These are dynamic ledger variables. A geometric price is not income or a flow. |
| Reorganization kernel K and trial rate lambda_t | **No counterpart** | Need explicit dynamics. A seminorm on placements does not determine motion along cheapest paths. |
| Paid transfer to an unvisited Y | Compare actual route costs with/without retained R, including upkeep, at equal gross budget | H is one obstruction to routes. It does not show strict transfer, or that Y is unvisited. |
| New layer / hierarchy | A declared decomposition or an explicit sequence of workloads | Tensor-product grouping alone changes no price. A changed scaling exponent needs a size parameter, equivalent tasks and operational complexity bounds. |

## The bound we can actually use

Suppose a route supplies resource tensors Q_1,...,Q_m and applies only local
restrictions, so that X tensor Q_1 tensor ... tensor Q_m restricts to Y. Suppose
each supplied resource has nonnegative charge k_j >= H(Q_j). Additivity and
monotonicity then give

\[
\sum_jk_j\ge\max\{0,H(Y)-H(X)\}.
\]

This is a necessary cost bound in that declared model; it provides no route and
no equality. For a costed reachability function K_x(X,Y), it implies

\[
K_x(X,Y)\ge\max\{0,H(Y)-H(X)\}.
\]

If the same nonzero retained tensor R must be returned unchanged, apply the bound
to X tensor R and Y tensor R. The H(R) terms cancel. Thus this single additive
price cannot, by itself, certify a lower bound improvement from an unchanged
catalyst. Catalytic help in actual attainability is not ruled out by this
cancellation. Upkeep still has to be counted separately.

H4 therefore has a precise limited form: free restrictions cannot increase H.
It supplies an obstruction to some transitions, not a direction of progress, a
sufficient reachability test, or a mechanism that retains useful changes.

## Arbitrary choices that remain

1. The application, party boundary, field, local spaces and label semantics.
2. The embedding, its scale, and whether it is held fixed across counterfactuals.
3. The allowed free maps and purchased resources. Declaring a wire charge equal
   to its geometric price is an operational convention, not a theorem about money
   or energy.
4. The time horizon, storage rule, failure model, income and benefit of a task.
5. The criterion for equivalent outputs and whether retained resources must be
   returned. A common index cannot replace several independent ones for free.

**Gate after task 1:** proceed only with the explicit static model above, to test
whether its exact prices support the proposed cost substitution. The missing
counterparts are retained as gaps, as task 1 requests. This is not a pass for a
complete vortex translation. [NOTE.md](NOTE.md) records the first decisive
negative gate at task 3.

## Where I'm unsure or disagree

The paper can add a geometric obstruction to a chosen tensor resource model.
I do not yet see a derivation of the vortex's keeping costs or causal transition
machinery. In particular, identifying r with a price difference assumes the very
operational claim that needs testing. This is a narrower assessment than the
author's expectation recorded in D62; it does not rule out a useful bridge after
the missing operational structure is specified.
