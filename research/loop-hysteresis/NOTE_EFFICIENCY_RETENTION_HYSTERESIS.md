# Network efficiency, retained complexity and hysteresis

**Exploratory research note — 5 December 2026**

**Question.** Can the EbE vortex connect selection for network efficiency to successive layers of complexity, with transitions that exhibit hysteresis?

**Assessment.** Yes: there is a concrete mathematical programme here, and several of its components already have Lean proofs in the repository. The unproved integration is that a particular network-development mechanism satisfies those components and produces history-dependent transitions between reusable organizational layers.

Repository sources below are pinned to **7911ad0ad8f5a58ebad8d6587a37b537feffbc5b**. This note examines relevant definitions and theorems from the v17, v19, v20 and v21 lines and the current core. It does not claim to audit every historical version, the full uploaded PDF collection, or all existing Lean proofs. No new Lean theorem was compiled in preparing this note.

**1. The existing mathematical pieces**

| Repository component | What its checked statement supplies | What a network application still has to establish |
| --- | --- | --- |
| [PersistenceDrift.lean](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/persistence-drift/PersistenceDrift.lean#L232) | With functionally equivalent implementations, cost-sensitive fitness, both types present and positive reinvestment, cost selection strictly increases slack and the coupled search-rate quantity. | That the competing networks actually deliver equivalent function; that lower cost affects continuation/reproduction; that released resources reach exploration. |
| [PaidReuseHierarchy.lean](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/PaidReuseHierarchy.lean#L12), from the v19 line | Reusing a retained module costs less than repeatedly inlining it exactly above an explicit repetition threshold. Under separable positive gains at every declared level, every global minimum retains the full dictionary. | Physical or computational realizability of sharing, full maintenance costs, interactions between modules, and how the system reaches the minimum. |
| [ModuleGeneratedEvolvability.lean](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/ModuleGeneratedEvolvability.lean#L9), the constructive accessibility route | Preserving old modules and acquiring a newly usable parent set can generate a candidate absent before; with a viable transition this gives a second-order click. | A real composition rule and a witness for the newly available candidate, rather than assigning new capability by label. |
| [TransitionAccessibility.lean](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/TransitionAccessibility.lean#L281), central to v20/v21 | If a retained route saves more than the added upkeep relative to all relevant ablated routes, some common gross-budget window admits the target only with retention. | A justified lower bound on alternative routes, matched budgets and horizon, and an identified retained contribution. |
| [CumulativeReproduction.lean](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/research/cumulative-reproduction/lean/CumulativeReproduction.lean) | Conditional discrete results on gain/loss, critical mass, budget ceilings, collapse and retained scaffolds. | Deriving the production/loss law from network structure. The continuous and stochastic extensions are separate models. |
| [DynamicVortex.lean](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean#L30) | A turn combines increased slack with a viable expansion of future search; the theorem joins a new budget window and a newly available candidate. | Showing that the same network transition causes both effects. The composition theorem does not derive this coupling from arbitrary efficiency improvements. |

The historical progression matters. The [v17 core](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/THEORY_CORE_V17.md) distinguishes a realized configuration, a retained child, and later reuse as parent material. The [v20 core](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/THEORY_CORE_V20.md) makes paid counterfactual accessibility central. The [v21 core](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/THEORY_CORE_V21.md) adds the count-level cumulative reproduction model while explicitly keeping it separate from the identity-sensitive structural programme. These components answer different parts of the present question.

The most direct existing result for “efficiency selects hierarchy” is **PaidReuseHierarchy**, not an unqualified spectral argument. Its threshold is

\[
nc>c+h+nr
\quad\Longleftrightarrow\quad
(n-1)c>nr+h,
\]

where n is reuse count, c the cost of inlining, r the reuse cost, and h the declared retention burden. The theorem about all levels appearing in a minimum assumes that every omitted level brings a positive separable gain. It is not a general theorem that optimization must continually produce deeper organization.

**2. Three events to distinguish experimentally**

A useful integration should measure three things independently:

1. **Efficiency improvement:** the same specified function is delivered with lower full cost.
2. **Cumulative organizational change:** what is retained changes later feasible construction or action after its upkeep is paid.
3. **Hysteresis:** at the same external conditions, the retained organization depends on the route taken to those conditions.

A new local or global minimum establishes none of the other properties by itself. A more efficient design can be simpler. A new loop can improve resilience without becoming a reusable higher-level unit. A retained complex structure can be a costly trap.

For this project, a “new layer” should therefore mean something operational: a maintained subnetwork becomes a reusable unit in subsequent constructions, and removing that unit eliminates or raises the cost of a demonstrated later capability. This is stronger than counting nodes, edges or local minima. A change in the graph's description alone does not establish a causal layer.

**3. A minimal extension with explicit hysteresis**

Extend the paid-reuse idea by separating construction from recurring upkeep. All costs below use the same resource unit and the same decision window. Assume the two implementations deliver the same workload and reliability; ignore congestion and teardown costs initially.

Let:

- n be the number of uses during a window;
- c be cost per use without a retained module;
- r be cost per use with the module, with c > r;
- m be maintenance per window;
- K > 0 be a one-time construction cost.

The alternatives cost

\[
C_{\mathrm{inline}}(n)=nc,\qquad
C_{\mathrm{resident}}(n)=m+nr.
\]

Specify a simple policy: an absent module is built only when construction plus this window's operation is cheaper than inlining; an existing module is removed only when its operation is more expensive. Ties keep the current state.

Then:

\[
\text{build if } n(c-r)>m+K,
\qquad
\text{retain if } n(c-r)\ge m.
\]

The two boundaries are

\[
n_{\mathrm{build}}=\frac{m+K}{c-r},
\qquad
n_{\mathrm{retain}}=\frac{m}{c-r}.
\]

Because K > 0, the construction boundary exceeds the retention boundary. Between them, the same workload supports different states depending on history. This is switching-cost hysteresis under the stated decision policy.

**Illustrative values, checked by direct calculation:** c = 5, r = 1, m = 8, K = 12. Construction becomes worthwhile above five uses per window; maintenance is worthwhile from two uses onward.

At n = 4:

| Starting state | Relevant costs | Decision |
| --- | --- | --- |
| Module absent | Inline: 20; construct and use: 24 | Remain without module |
| Module already present | Inline: 20; maintain and use: 12 | Keep module |

A temporary rise to n = 6 can trigger construction. On returning to n = 4 the module remains useful. Falling below n = 2 makes it uneconomic to retain. The arithmetic and state-dependent decisions were checked in Python; this extension has not been formalized in Lean.

Construction must also be financeable before its benefits arrive. A positive eventual saving is not a supply of construction resources. This is where the existing [assembly-barrier theorem](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/EmergentAssemblyBarrier.lean#L11) matters: costly intermediates may need reserves, other current functions or auxiliary support.

The policy above uses one decision window. A longer planning horizon, discounting, expectations, teardown costs or uncertainty changes the thresholds. For example, with a known constant workload lasting H windows and no discounting, construction is favorable when H[n(c-r)−m] > K. The one-window rule is an explicit modelling choice, not a universal behavior.

**4. Turning this into a vortex rather than just retained efficiency**

At fixed income or resource uptake, lower operating cost increases slack:

\[
S(G)=U(G)-M(G)-C_{\mathrm{operation}}(G),
\qquad
B_{\mathrm{explore}}(G)=\beta\max(S(G),0).
\]

Here M and operating cost are disjoint categories; neither is counted twice. Retained subnetwork construction is charged separately. This is a proposed network instantiation of the ledger.

For a proposed transition G to G′, establish:

- **Affordability and retention:** it can be built and kept with the available resources.
- **Net gain:** S(G′) > S(G) for matched function and external conditions.
- **A witnessed opening:** there is a particular target Y that is reachable or constructible with G′ but not with the matched ablated organization at the same gross budget and horizon.
- **Reuse:** the retained module participates in producing Y; this can be tested by ablation and a matched-budget control.

A surplus increase may make an existing but unaffordable operation possible. A stronger result changes the generator itself: the new module makes a new composition available. The repository has machinery for both cases. Neither follows merely from a lower objective value.

A proposed complexity measure could be the maximum dependency depth of demonstrated, affordable reusable constructions. That makes “layer” testable, although the decomposition must be fixed in advance and cannot be changed afterwards to manufacture a deeper hierarchy.

**5. A close match in published network mathematics**

Kaiser, Ronellenfitsch and Witthaut's [Discontinuous transition to loop formation in optimal supply networks](https://arxiv.org/pdf/2011.11960), Nature Communications 11, 5796 (2020), is especially relevant. It studies resource-constrained flow networks. As costs or fluctuations change, loopy configurations can arise as new local minima through saddle-node bifurcations; multiple minima can coexist. This supplies a concrete mathematical setting for the proposed connection between efficiency and discrete structural transitions.

The EbE integration would add explicit retention, upkeep, construction dynamics and later reuse. An adaptation rule must establish history dependence; coexisting minima alone do not specify which trajectory is followed. Likewise, a new loop is not automatically a new layer of generative capability.

That is a plausible research bridge, not a claim that the paper already proves the vortex, hysteresis of a particular adaptation rule, or universal complexity growth.

**6. Which model to investigate first**

| Candidate | Why it fits | Main missing step |
| --- | --- | --- |
| Reusable computation or production networks | Closest to the paid-reuse Lean threshold; construction and maintenance can be separated cleanly; later use can be observed. | Derive the costs from an actual network and verify that sharing preserves function and throughput. |
| Adaptive transport networks | Existing network mathematics already gives efficiency landscapes and abrupt loop formation. | Derive adaptation/retention dynamics and show a newly retained structure enables subsequent capabilities. |
| Autocatalytic or multi-layer production networks | Closest to cumulative reproduction, critical mass and mutual support between layers. | Derive rates from explicit reactions or interactions; distinguish an organizational layer from a larger population of the same type. |

I would start with a small network of reusable computations or production steps for the exact formal bridge, then test whether the same mechanism survives in a physical flow network. This avoids assigning a complexity jump merely because a loop appeared.

The repository already discusses budget-shock hysteresis and coupled layers in [the CRM theory, Laws 6–7](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/scap-seed/docs/THEORY.md#L129). The inspected Lean file proves the discrete critical-mass and budget components; it does not by itself certify the continuous/stochastic hysteresis model or the spectral-radius result for interacting layers. That distinction should be retained when incorporating this material into Chapter 14.

**7. A small decisive test programme**

Use fixed task definitions, resource accounting and candidate transformations. Run local adaptation from different initial conditions, rather than resetting to a global optimum at every parameter value.

1. Sweep workload, available resources or environmental variability upward and downward. Check whether different states persist at the same parameter value.
2. Make the sweep slower and hold the parameter fixed long enough to distinguish hysteresis from ordinary response delay. With noise, estimate residence and switching times.
3. Measure delivered function, total costs, reserves and affordable later targets separately.
4. Remove the retained module while matching external conditions and gross budget. Test which later capability is lost.
5. Compare against controls: no retention; no reuse; zero construction barrier; no reinvestment; and a fixed generator.
6. Repeat at a second level only after the first level has a concrete causal witness.

The proposed mechanism is weakened if lower cost yields no extra retained capability, if apparent hysteresis disappears with equilibration, if the alleged layer is only a relabelling, or if its advantage disappears after maintenance and lost parallel capacity are charged.

The next useful Lean work would be a small bridge proving the two-threshold retention interval, followed by a concrete graph/module instance satisfying a paid-opening or second-order-click theorem. Unbounded successive layers would require further assumptions about resources and reachable novelty; a finite model can establish a few transitions and their failure conditions without making that stronger claim.

**Proposed Chapter 14 hypothesis**

> Selection for lower full cost can favor reusable network organization. When creating that organization requires more support than maintaining it, acquisition and loss can have different thresholds. If the retained organization also makes later constructions affordable or generable, the transition can act as a history-dependent step in cumulative complexity: a turn of the EbE vortex.

This gives Chapter 14 a concrete extension to investigate. The earlier corrections to its matrix, stability and prime-size claims remain relevant, but they do not dispose of this separate developmental mechanism. Any further connection to prime numbers or the classical Riemann hypothesis needs its own mathematical result.

