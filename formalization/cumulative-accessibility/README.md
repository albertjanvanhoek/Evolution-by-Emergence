# Cumulative Accessibility

> **v20 peer-review surface:** this package contains the canonical machine-checked
> retained-organization, transition-accessibility, emergence-barrier, resource,
> and generative-leverage results offered for independent review.

## Retained-organization verification spine

The current substrate-agnostic centre is expressed as

[
S_t=(G_t,R_t,Gamma_t,B_t^{\mathrm{gross}}),
qquad
B_t^{\mathrm{free}}=B_t^{\mathrm{gross}}-M(R_t),
]

with abstract transition machinery (mathcal K), graded finite-horizon
accessibility (mathcal A_T), explicit retain/ablate counterfactuals for one
retained item (X), paid maintenance, later ablation-based reuse, and transfer
to an unvisited target.

### Resource-constrained recursive loop

The retained-organization core should be read as a recursive loop rather than
only as the one-way relation `R -> K -> A`. Retained history has two
simultaneous effects:

1. **causal leverage:** retained organization can change transition machinery
   and therefore future accessibility;
2. **maintenance burden:** retained organization consumes part of the resource
   budget needed for later maintenance, response, search, and change.

A compact schematic is:

```text
generated organization
        ↓
budget-constrained retention
        ↓
R_t ─────────────→ K_t ─────────────→ A_t
 │                                      │
 └─ maintenance M(R_t)                  │
        ↓                               │
B_free = B_gross - M(R_t) ─────────────┘
        ↑
        └──────── next retained organization ────────
```

The finite-budget theorem in `GenerativeLeverage.lean` makes one implication
explicit. If every member of a candidate retained set costs at least
`mu > 0` to maintain and

[
B < |C| mu,
]

then the whole candidate set cannot satisfy the maintenance budget. Finite
resources therefore force a **retention trade-off**. The theorem deliberately
does not specify which structure is forgotten, replaced, compressed, made
cheaper, or retained; those mechanisms remain application-specific.

This recursive architecture motivates a scale-free **learning-like** reading.
At different nested levels, prior interaction can leave retained organization
that alters subsequent transition possibilities while finite resources prevent
indiscriminate retention. Neural learning is one instance, but the universal
claim under investigation is not that cells, organisms, people, and societies
all literally learn in the same psychological sense. It is that they may
instantiate the same abstract history-retention-accessibility dynamic. Whether
that mapping is non-arbitrary is an empirical challenge for each domain.

The current Lean files include:

- `RetainedOrganizationCore.lean` — item-specific retained/ablated arms,
  positive marginal upkeep, monotone budget semantics, causal reuse, paid
  transfer to unvisited targets, and regression guards against two false
  certificates found during adversarial review;
- `PaidRetentionTransfer.lean` — lower-is-better cost specialization and
  single-entry upkeep bookkeeping;
- `PaidReuseHierarchy.lean` — one-level repetition threshold and single-use
  no-go;
- `RepetitionDepth.lean` — nonseparable arbitrary-objective RD0–RD2 theorem:
  if actual marginal objective changes obey the declared repeated-use formula
  and worst-case structural bounds, any global minimizer retains every level;
- `EmergentPaidTransfer.lean` — optional Law-D feedback in which the same
  retained item is also the configuration tested for compositional emergence;
- `TransitionAccessibility.lean` — canonical publication-facing transition semantics: kernel-induced accessibility, necessary kernel advantage for paid opening, quantitative route-saving sufficiency, and the bridge back into the abstract core accessibility interface;
- `EmergentAssemblyBarrier.lean` — abstract emergence barrier and auxiliary-support theorem;
- `TransitionMediatedEmergence.lean` — mechanistic specialization deriving the emergence barrier through transition machinery, with non-vacuity and drop-one-premise countermodels;
- `GenerativeLeverage.lean` — bounded-reuse and resource-normalized leverage constraints, including a finite-budget no-go for retaining an overfull positive-cost candidate set;
- `V17Compatibility.lean` — reuses compatible v17 lemmas without making v17
  recurrence/successor premises the new core;
- `LearningConstitutionSpecialization.lean` — downstream intelligent-network
  specialization only.

### Compression / reuse test

A retained representational scaffold is not explanatory merely because a free
"saving" parameter is assigned to it. A mechanism must produce a paid
advantage. Repetition/shared use supplies one checked mechanism:

[
(n-1)c>nr+h.
]

For the deeper theorem, the global objective is no longer assumed separable:
the actual marginal effect of adding an omitted module may depend on the rest of
the retained dictionary. The theorem still requires an application to justify
the structural lower bounds on exposed occurrence count and inline cost.

### Pre-statability boundary

The current formalization uses fixed ambient Lean types for states,
organizations, candidates, and targets. It can represent an expanding set of
visited/accessible values inside those types. It does **not** prove strong
creation of previously unstatable observables, type systems, or ontologies in
the Kauffman/Longo sense.

Claims about vocabulary emergence or changing phase spaces must therefore be
phrased as representational/model extensions unless a stronger formal layer is
introduced.

Lean Verification

Machine-checked formalization for the cumulative-accessibility and formal-core results in **Evolution by Emergence**.

The package separates five questions that are easy to collapse informally:

1. **Can an organization persist?**
2. **Can it generate an internally usable response budget from an external gradient?**
3. **Can new organization continue to be realized, validated, and retained?**
4. **Can retained organizational change alter what becomes accessible next?**
5. **What capacity conditions are necessary for that recursive process to remain open-ended?**

For the candidate v17 recursive-organization theory, start with [`../../THEORY_CORE_V17.md`](../../THEORY_CORE_V17.md) and [`../../FORMAL_THEORY_MAP.md`](../../FORMAL_THEORY_MAP.md). [`../../DYNAMIC_OVERVIEW.md`](../../DYNAMIC_OVERVIEW.md) documents the complementary v16 maintenance/resource-response integration.

The candidate v17 recursive spine is:

```text
generated / constructed candidate
    -> compositional emergence
    -> resource + validation + retention filters
    -> operational primitive
    -> later parent reuse / changed generability
    -> finite admission to local search
    -> full recursive successor
    -> operational or historical cumulative novelty
```

The package also retains the v16 maintenance/resource-response route as a complementary supporting layer. That route keeps maintenance support, opportunity, internally generated resource slack, response delay, retention, and representation separate:

```text
external gradient G_t
        +
organization-dependent uptake U(s_t,G_t)
        -
maintenance demand M(s_t)
                ↓
internal slack L_t
                ↓  reinvestment beta_t
endogenous response budget B_t^resp

nonnegative three-cycle dynamics + positive canonical support vector
+ non-strict closed-loop replacement threshold
                ↓
persistent quantitative support
                +
declared support → opportunity connection
                ↓
recurring opportunity Q

Q + internally financed validated response within lag Δ
                ↓
recurrent validated response within lag Δ
                ↓
validated generative uptake G

retention R + G
                ↓
open-ended cumulative retained novelty N

representation P + retention R + N
                ↓
unbounded effective distinguishability capacity C
```

The external gradient remains a boundary condition; the **usable response budget is endogenous to organization**. At fixed gradient, increasing uptake and/or reducing maintenance demand cannot reduce internal slack, and a nonnegative reinvestment coupling therefore cannot reduce response budget.

The earlier same-time predicate `W` remains exactly the `Δ = 0` special case. The exact shared-budget cumulative-accessibility margin `M=B/c*-1` is also connected to the response interface as a separate mechanism-level specialization; it is not identified with physical free-energy slack.

This supporting resource chain is conditional mathematics. It is **not** the v17 recursive-emergence master theorem, and it does not claim that persistence or resource slack automatically creates a validated recursive successor.


## Candidate universal theorem layer

See [UNIVERSAL_LAW_CANDIDATE.md](UNIVERSAL_LAW_CANDIDATE.md) for the current
scientific interpretation, prior-art guardrails, failure modes, and criteria
for eventually using the word "universal".


The post-v19 branch now separates the paid-transfer instrument from three
candidate substrate-agnostic consequences.

### 1. Transition machinery induces accessibility

`TransitionAccessibility.lean` defines a weighted transition kernel and derives
finite-horizon budget accessibility from actual kernel-generated routes.

The central theorem is:

[
mathcal K^+ preceq mathcal K^-
quadLongrightarrowquad
mathcal A_T^{mathcal K^-}(B)
subseteq
mathcal A_T^{mathcal K^+}(B),
]

where dominance means every old transition remains available and no old
transition becomes more costly.

Maintenance is then subtracted from the same gross budget. A regression theorem
proves that if retained and ablated organization induce the same kernel while
retention costs at least as much, retention cannot create a paid opening.

A fully constructive retained-kernel witness is included as well: without the
retained item the toy kernel has no route to the target; retaining the item adds
a one-step route of cost one, itself costs one unit to maintain, and at gross
budget two Lean derives a positive item-specific paid opening.

### 2. Emergent assembly barrier

`EmergentAssemblyBarrier.lean` gives strict compositional emergence an actual
role. If whole (X) realizes target function (phi), no proper
subconfiguration does, target-specific benefit is zero before (phi) is
realized, and retention has positive upkeep, then every proper intermediate has
negative target-financed net value.

Hence a gradual retained path cannot be financed by the future emergent
function alone. If such an intermediate remains viable, Lean proves that some
strictly positive auxiliary support is required. This can represent another
function, reuse/exaptation, subsidy/drift, or another application-specific
source.

### 2b. Transition-mediated emergence specialization

`TransitionMediatedEmergence.lean` connects strict compositional emergence to
the same transition-induced accessibility semantics. If the emergent function
is what opens a transition, a proper subconfiguration does not receive that
function-mediated transition. With non-decreasing upkeep relative to the
ablated arm, it therefore cannot show positive paid opening through that
mechanism.

The module includes permanent QC witnesses: a whole emergent configuration that
does transfer, a non-emergent single-part countermodel, a negative-upkeep
countermodel, and a stepping-stone model in which a proper part pays for itself
through a different transition.

### 3. Bounded-memory generative leverage

`GenerativeLeverage.lean` operationalizes bounded reuse using an injective
encoding of accessible targets by one retained unit and one of at most (d)
support slots.

It proves

[
|mathcal A| le |R|d.
]

Therefore a uniform retained-cardinality bound (N) and a uniform per-unit
reuse bound (d) rule out unbounded accessible repertoire. If accessibility
exceeds (Nd), then at least one of those restrictions fails: retained
repertoire grows, per-unit leverage grows, or accessibility depends on
compositional support that cannot be reduced to one retained unit/slot pair.

The same resource accounting now also gives a direct retention constraint. If
every member of a candidate retained set C costs at least mu > 0 and

[
B < |C| mu,
]

then Lean proves that retaining all of C is budget-infeasible. This is the
minimal formal sense in which finite resources make retention selective: the
constraint forces a trade-off, but it does not impose a universal optimization
rule or identify which candidate should persist.

These are candidate general constraints. They do not yet establish empirical
universality across biological, neural, linguistic, and technological systems.

## Main modules

### Canonical v17 recursive-emergence surface

- `EvolutionByEmergenceV17Core.lean` — canonical v17 operational and historical theorem surface; moving-envelope operational certificate, promotion-driven strengthening, constructive projection, turnover-history endpoint, and fixed-finite boundary.
- `EmergentCapacity.lean` — relative compositional emergence, distinct from historical novelty and surprise.
- `VocabularyEmergence.lean` — operational versus representational vocabulary expansion.
- `EmergencePersistenceBridge.lean` — emergence kept separate from resource feasibility, external validation, and actual retention.
- `RecursiveEmergence.lean` — explicit retained-parent reuse in later generation.
- `ConstructiveRecursiveEmergence.lean` — stronger optional bridge requiring parents to construct the same configuration that witnesses the child's emergent realization.
- `ActiveHistory.lean` — separates current operational repertoire from cumulative historical trace and proves open-ended history under complete active turnover.
- `RecursiveEmergenceOpenEnded.lean` — recurrent recursive events to cumulative retained novelty.
- `EmergenceReproduction.lean` — finite deterministic successor-count specialization and mechanism-ledger calibration seam.
- `LocalEmergenceReproduction.lean` — fixed-global no-go, finite moving local envelopes, corrected locally certified certificate, and non-vacuity witness.
- `EndogenousEnvelopePromotion.lean` — operational promotion, essential-parent generated-access expansion, finite admission, and promotion-driven local successors.

The older `EvolutionByEmergenceCore.lean` remains imported for finite-specialization, calibration, and separation results. Its globally finite master certificate is explicitly proved unsuitable as the canonical indefinitely open-ended universe; use `EvolutionByEmergenceV17Core.lean` for v17 review.

### Accessibility and retained search
- `CumulativeAccessibility.lean` — basic accessibility, preservation, strict expansion, costs, margins, and route-level results.
- `RecursiveAccessibility.lean` — finite search opportunity, retained stepping stones, second-order clicks, and separation of reachable depth from search-operator expansion.
- `QuantitativeAccessibility.lean` — directed accessibility-cost geometry, plasticity/viscosity order, and recovery of a binary second-order click from strict quantitative improvement at a suitable budget.
- `FunctionalRatchetVelocity.lean` — separates organizational states from functional targets, defines functional repertoire, target-wise functional gain and duration/resource-normalized ratchet rates, and connects strict functional cost improvement to thresholded repertoire expansion.
- `RatchetVelocityLedger.lean` — optional mechanism ledger separating opportunity rate, generation, resource feasibility, validation, retention, and mean retained gain; its match to an empirical rate remains an explicit modelling assumption.
- `BoundedUpdateRate.lean` — first derived speed bridge: bounded opportunity gaps plus bounded validated-response lag imply bounded successful-update gaps; maintained three-cycle support yields the zero-opportunity-gap specialization and, with a minimum-gain seam, a functional-gain guarantee in every finite response window.
- `SearchValidationTradeoff.lean` — exact unit-budget search/validation trade-off showing an interior optimum rather than monotonic benefit from more search.
- `StateDependentAllocation.lean` — retained validation infrastructure changes the velocity-maximizing allocation of the next resource unit.
- `BottleneckAllocation.lean` — symmetric inherited search/validation capacities, interior bottleneck equalization, and boundary all-to-bottleneck allocation regimes.
- `IntelligentLearningMaintenance.lean` — separate inside specialization mapping intelligent learning-maintenance process states into the outside geometry, including a matched held-out rate-grounded definition of recursive self-improvement.
- `EvolvabilityStructure.lean` — candidate-set ordering, functional projection, and recombination.
- `GenerativeArity.lean` — finite-parent generators and unary versus multi-parent generation.
- `ModuleGeneratedEvolvability.lean` — search expansion from retained parent material.
- `GeneratorRuleEvolution.lean` — search expansion from changes in the generative rule.
- `GenerativeClosure.lean` — generated intermediates can be retained and reused as future parent material.

A minimal checked example is:

```text
a → b → c
```

where c is unavailable after one retained generative round but becomes available after two once b has been generated and retained.

### Quantitative accessibility and viscosity

QuantitativeAccessibility.lean lifts binary accessibility to a declared
directed cost geometry:

    AccessibilityCost x z = cost of future transition x -> z
    AccessibleWithin Cost B x z := Cost x z <= B

A new condition is **no more viscous** than an old one on a target set when all
declared future costs weakly decrease. It is **strictly less viscous** when at
least one declared target becomes strictly cheaper.

Lean checks:

    strict quantitative cost improvement
            ↓
    some target becomes affordable at a budget where it was previously unaffordable
            ↓
    strict expansion of the budget-thresholded search family

For a single state-dependent cost geometry this yields:

    QuantitativeSecondOrderClick
            ↓
    exists B, SecondOrderClick at budget B

Thus the weighted geometry strictly generalizes the existing binary
second-order-accessibility interface.

FunctionalRatchetVelocity.lean then separates the organizational-state type
from the functional-target type:

    FunctionalCost sigma phi := sigma -> phi -> Real

This allows a network state to be distinguished from what the network can do.
The primitive outside object is a target-indexed functional cost profile rather
than a universal scalar complexity measure. Lean checks:

    strict retained functional cost improvement
            ↓
    positive target-wise functional gain
            ↓
    strict functional-repertoire expansion at some budget

For positive declared duration/resource interval Δ, the gain is normalized into
a functional rate. Matched episodes can therefore be compared even when their
durations differ.

The allocation modules then make one source of non-monotonicity and
state-dependence explicit. Under a shared unit resource, search and validation
cannot both be increased independently. The symmetric reduced model has
`v(x)=x(1-x)`; inherited stage capacities shift the optimizer, and the
two-baseline model proves a classical bottleneck-equalization rule. These are
toy mechanism models, not universal optimization laws.

RatchetVelocityLedger.lean adds the conditional specialization

    v_ledger = opportunityRate
               * pGenerate
               * pResource
               * pValidate
               * pRetain
               * meanGain

with an explicit `VelocityLedgerMatches` predicate separating the measured rate
from the ledger. Lean checks zero-bottleneck and ceteris-paribus monotonicity
results; it does not infer that this product is the correct empirical model in
every domain.

IntelligentLearningMaintenance.lean is deliberately separate. It introduces an
internal process state P, a map from process state to accessibility geometry,
labelled learning verbs, endogenous self-improvement, and recursive
self-improvement. The labels do not carry universal monotonic effects: an
application must justify how its process state changes the external cost
geometry.

The stronger rate-grounded recursive interface starts old and self-modified
learning episodes from the same organization, preserves declared prior
functions, and requires the new process's normalized held-out functional-rate
profile to weakly dominate the old one with at least one strict improvement.

### Finite saturation

`FiniteGenerativeSaturation.lean` proves that a monotonically retained repertoire inside a fixed finite declared distinguishability set cannot strictly expand forever.

For every horizon `N`,

```text
|S_0| + strictExpansionCount(S,N) ≤ |S_N|
```

and therefore, if `S_n ⊆ U` for fixed finite `U`,

```text
strictExpansionCount(S,N) ≤ |U| - |S_0|.
```

Idle periods and changing update rules do not evade this counting bound while the effective distinguishable set remains fixed and finite.

For a fixed deterministic inflationary update closed inside `U`, the retained trajectory reaches a genuine fixed point.

### Open-ended capacity

`OpenEndedCapacity.lean` replaces the fixed finite set by a moving finite envelope `U_t` and defines:

- `OpenEndedCumulativeNovelty`;
- `UnboundedEnvelopeCapacity`.

For retained organization `M_t` represented inside `U_t`, Lean proves:

```text
|M_0| + strictExpansionCount(M,N) ≤ |U_N|.
```

Hence:

```text
open-ended cumulative retained novelty
                ↓
unbounded effective distinguishability capacity
```

The converse is false. The package includes a checked counterexample with an indefinitely growing envelope and a static retained repertoire.

So:

```text
capacity for novelty ≠ realized novelty
```

### Uptake and validation

- `CapacityUptake.lean` — explicit coupling from available capacity and the current generator to retained novelty.
- `CapacitySlack.lean` — a sufficient decomposition using recurring unused capacity plus local generative realization.
- `ValidatedUptake.lean` — adds a declared external acceptance predicate `E_t`.
- `ResponseDynamics.lean` — adds explicit response cost/budget, bounded response delay, and the theorem that recurrent opportunity plus bounded resource-feasible response implies validated uptake.
- `BoundedResponseWitness.lean` — lag-1 even/odd witness and resource-independence counterexamples.
- `EndogenousBudgetBridge.lean` — maps organization-dependent gradient uptake minus maintenance into internally generated response budget; separately maps cumulative-accessibility margin into the same interface within its own units.
- `EndogenousBudgetWitness.lean` — fixed-gradient uptake-improvement witness and exact `2/3 → 97/99` margin-funded response witness.
- `DynamicVortex.lean` — explicit composition interface joining internally funded validated response to second-order organizational/search updates.
- `DynamicVortexWitness.lean` — concrete full-dynamic construction with open-ended retained novelty, unbounded envelope capacity, and recurring second-order updates.
- The separate [three-node calculation in EbEModel](../../research/three-node-vortex/README.md) studies circulation in connection weights. Its return map makes no claim about the resource and search conditions of `DynamicVortexTurn`.
- [Returning strength in EbEModel](../../research/returning-strength/README.md) gives a criterion for nonperiodic activity. Its two-network example keeps the response rules fixed. It makes no claim of open-ended adaptive novelty.
- `NetworkVortexLedger.lean` — splits the vortex slack ledger over the parts of a network and separates creation (more uptake or less maintenance) from transfer (internal flows that sum to zero): transfers cancel in the whole's slack and response budget, decide which parts can cover their maintenance but not the size of the vortex, creation in any part raises the response budget, and a non-viable vortex cannot afford any positive-cost response.
- `PersistenceRequiresVortex.lean` — persistence requires the vortex but does not produce it: in an open-ended world, being ready for every possible kind of situation forces an unbounded retained repertoire, and with positive upkeep per kind and viability at every time, uptake from the gradient must exceed every bound. The existing countermodels show the vortex can still stop. Scope: readiness for every possibility at once is a strong premise that the core does not assume; see `AdaptivePersistence.lean` for what persistence requires in a changing world.
- `CommonsVortex.lean` — the commons as the vortex of the whole. A node creates `c` for the commons, takes back `a` through a return path and spends `m` on upkeep. It lasts and grows while the commons does not lose exactly inside the window `m < a ≤ c` (`grows_with_commons_iff`), which exists exactly when `m < c`; below it a creator starves although the whole gains, above it the node captures. Inside the window a reinvesting node at least doubles each step and the commons gains at least as fast (`positive_loop`); if the return per unit falls with size, growth stops at the capacity where it meets upkeep (`saturation_bounds_growth`). A commons whose regeneration rises with its stock never shrinks while nodes take back no more than they create (`commons_grows_in_window`); if a node takes back more than it creates plus what the commons regenerates, and an empty commons regenerates nothing, the commons is gone by step `s0` for good and the capturer is left with its own creation (`capture_collapses_commons`, `capture_pays_then_fails`). Core Lean only, in whole units, with a witness.
- `Reciprocity.lean` — reciprocal dependence. Two nodes that keep each other going exchange what costs the giver less than it is worth to the receiver. If exchange covers both, both last forever (`exchange_lasts`). If one defects, it is better off in the first step by exactly what it no longer gives (`defection_pays_at_first`), its partner dies if it cannot live alone (`partner_falls`), while its partner still gives, a defector whose receipts cover its shortfall holds its reserve (`defector_holds_while_partner_lives`); and if the defector cannot live alone either, it dies too, within its own reserve after its partner's deadline (`defector_falls_after_partner`). Not covered: partial defection, more than two nodes. Core Lean only, with a witness.
- [`RuleReciprocity.lean`](CumulativeAccessibility/RuleReciprocity.lean) (D113). For a specified binary rule, `Review.possible_iff` characterises when I can reliably apply it to myself and `Review.self_audit_iff` relates detecting my error to knowing the verdict. The Friday example tests when a colleague’s report is necessary. `Commons.everyone_or_nobody` assumes common access, dependence on continuity and a calibrated workload. `Delay.cover_iff` gives the deadline when two finite reserves are interchangeable. [Note and checks](../../research/rule-reciprocity/README.md).
- `ListeningCost.lean` — the cost of listening. `AdaptivePersistence` assumes reliable, costless feedback. Here a listener pays `ℓ` per step and misfits where its feedback misleads; a sealed configuration misfits where the world is outside its fit. Listening does better exactly when the misfits it avoids are worth more than it costs (`listening_pays_iff`); feedback that misleads as often as the world moves never pays (`misleading_feedback_does_not_pay`); a stable world favours sealing (`stable_world_favours_sealing`); listening that costs more than fit gains exhausts any reserve (`unaffordable_listening_fails`). Core Lean only, with a witness.
- `GradedBelief.lean` — corrigible in degrees. A credence weights each world, and evidence multiplies each weight by its likelihood. A zero credence stays zero after any evidence (`zero_credence_is_sealed`, Cromwell's rule); a positive one survives evidence that is possible in its world (`positive_credence_survives`); mixing two credences keeps open what either keeps open (`mix_support`) and keeps the ranking both agree on (`mix_keeps_agreed_ranking`); evidence ranks worlds held equally likely (`evidence_ranks`). Core Lean only, with a witness.
- `WorldModel.lean` — evidential fit, a narrow formal core for functional world models (`research/world-model/`, D34; revised after an independent review). A model's support is the set of worlds it keeps possible; a background and the evidence leave a live set. Evidential fit is covering plus lying within the live set, i.e. equality (`fit_iff_matches_evidence`), a set-level analogue of evidence-relative sharpness, not a calibration result; with an adequate background and reliable evidence a covering model keeps the actual world and its entailments hold of it (`reliable_evidence_keeps_actual`, `covering_model_keeps_actual`, `covering_entailment_is_sound`). Fit is not enough: an empty live set makes a fitting model entail everything (`empty_fit_entails_everything`), and signals that the background or some evidence is false of the actual world (`inconsistency_flags_background_or_evidence`). Recovery depends on the update rule: monotone update never restores an excluded world (`monotone_update_cannot_recover`, `monotone_update_never_recovers_actual`), while re-deriving from background and kept evidence recovers it under an adequate background and true evidence (`rederiving_recovers_what_following_cannot`); re-derivation is not revision, since recomputing from a false piece of evidence keeps the actual world out (`rederiving_with_false_evidence_does_not_recover`), while retracting it, or revising the background, recovers it (`retracting_false_evidence_recovers`, `revising_background_recovers`). Upkeep and agreement: `following_evidence_keeps_fit`, `fixed_support_fits_only_if_nothing_learned`, `same_live_set_same_fit`. Pooling: under hard pooling (intersection) one contribution that excludes the actual world makes the pool deny it (`hard_pool_one_excluding_contribution_denies_actual`) and an unconstrained one changes nothing (`unconstrained_contribution_leaves_hard_pool_unchanged`), with `hard_pool_is_narrower`, `hard_pool_entails_more`, `hard_pool_keeps_actual`, `hard_pool_one_excluding_source_excludes_actual`, `hard_pool_many_keeps_actual_iff_each_does`, `covering_contribution_keeps_actual`, `hard_pool_sound_when_each_keeps_actual`; on nonnegative unnormalized scores, under linear pooling what one positively weighted source keeps stays possible (`linear_pool_keeps_what_one_source_keeps`), under product pooling one zero is a veto (`product_pool_zero_is_a_veto`). Evidence premises cover only the evidence received so far. Close to definitions, several restating one; 30 results and a witness. Core Lean only.
- `CooperativeCorrection.lean` — error identification between agents with different world models (`research/cooperative-correction/`, D35; conjectures under investigation, revised after reviews A and B). An agent has a support and its own model of what each operation yields. Under an operational compatibility assumption (shared types of worlds, operations and outcomes), an available bridge is a shared operation on which both agents commit, with nonempty allowed sets, and whose allowed outcomes are disjoint, so it excludes an empty support (`available_bridge_has_nonempty_supports`); it shows bridge discovery among available operations, not their construction. Logical layer: a discriminating operation exposes at least one agent (`discrimination_exposes_one`) but not, in advance, which (`exposure_does_not_say_who`); after a true record, the failing model is identified, though not its failing component (`true_record_identifies_failing_model`); an exposure locates an error in the support or the operation model, without saying which (`failure_is_support_or_mechanism`); a faithful agent is never exposed by a true record (`faithful_agent_accommodates`); an uncommitted agent is never exposed (`uncommitted_agent_is_never_exposed`, `discrimination_requires_commitment`); an empty support discriminates trivially and is not committed (`empty_support_discriminates_trivially`, `empty_support_is_not_committed`); for fixed models, bridges accumulate (`bridges_grow_with_shared_operations`). Behavioural layer, separate: `Responsive` (the agent changes) and `Corrective` (the next model allows what was recorded); corrective revision can be bought by vagueness, which gives up commitment (`accommodation_can_be_bought_by_vagueness`, `vague_revision_gives_up_commitment`). Close to definitions; 14 results and 2 witnesses. Core Lean only.
- [`ReflectiveDoubt.lean`](CumulativeAccessibility/ReflectiveDoubt.lean) and [the bridge](CumulativeAccessibility/ReflectiveDoubtBridge.lean) · [D103](../../research/reflective-doubt/README.md). A network can compare its old answer with either possible binary outcome if and only if its record determines the answer. Conflict can survive anonymising two sources even when the ability to check the chosen answer is lost. A two-route network gives exact conditions for a check to change its next answer. The emergence results refer only to the two input channels of each comparator.
- `ActingUnderTime.lean` — acting under time, conjecture 5 of the cooperative-correction investigation (`research/cooperative-correction/ACTING_UNDER_TIME.md`, D35; under investigation). Two states, two actions (intervene or not, so not acting is an action with payoffs of its own), a delay cost and a reversal cost. Information never hurts (`information_never_hurts`); waiting beats acting now exactly when the value of the information exceeds the cost of the delay (`waiting_pays_iff`), which is the decision boundary; if the decision does not depend on the unknown, the information is worthless and any delay cost makes acting now strictly better (`no_dependence_no_value`); free reversal recovers the full value of information without the delay, and reversibility never hurts (`free_reversal_recovers_information`, `reversal_never_hurts`), the irreversibility effect; an intervention whose outcome is the same in both states cannot tell them apart (`prevention_hides_the_counterfactual`); cheaper delay never makes waiting less attractive (`cheaper_delay_favours_waiting`); and a regress of checks whose values strictly fall, against a positive cost, stops at finite depth (`regress_has_finite_depth`, proved by contradiction). The payoffs are inputs: the module says when to stop investigating given what is valued, not what to value. Close to arithmetic; 11 results (two helper lemmas) and a witness. Core Lean only; `waiting_pays_iff` and `regress_has_finite_depth` use `Classical.choice`, the others at most `propext` and `Quot.sound`.
- `ModelsForActing.lean` — models for acting in a changing world (`research/world-model/MODELS_FOR_ACTING.md`, D36; a proposed decomposition). Worlds, actions and outcomes; an objective scores outcomes; a representation maps worlds to the holder's states and may lose information. A representation suffices for an objective exactly when every set of worlds it conflates shares an optimal action (`suffices_iff`), so the distinctions needed are the ones the decision depends on; conflating two worlds with no common optimal action leaves no optimal policy (`conflating_without_common_optimum_fails`): a world model is needed. A representation that separates worlds whenever some action yields a different outcome, defined without any objective, suffices for every objective (`outcome_tracking_serves_every_objective`): an aimless world model serves any purpose, while one scoped by a purpose can fail when the purpose changes (witness). Even exact knowledge of the world is not optimal for every objective once two actions differ in outcome (`knowledge_does_not_choose`): an objective is needed. An assessment read off a signal can be right in every state exactly when the signal separates the states that differ (`certifiable_iff_separates`); a lossy internal state cannot (`lossy_self_assessment_fails`), and any separating outside channel can, whatever its source (`outside_channel_can_certify`). Two collapses: a measure aligned with a target on every reachable state is a safe target (`aligned_measure_is_safe_target`), and fails once an action reaches an unchecked state (witness); a belief fixed by an objective is wrong on one of two occasions on which the world differs (`wishful_belief_is_wrong_somewhere`). Good enough: the same condition with a tolerance (`near_suffices_iff`, `optimal_iff_near_zero`); a larger tolerance never needs more distinctions (`tolerance_monotone`) and a finer representation is never worse (`finer_never_worse`). The price of a distinction, for two worlds and two actions: it never hurts before upkeep (`distinction_never_hurts`), it pays exactly when the decision it improves is worth more than its upkeep (`keeping_distinction_pays_iff`, the arithmetic of `waiting_pays_iff`), and one the decision does not depend on is worth nothing (`irrelevant_distinction_worthless`); with a witness. Belief within a state, for two conflated worlds: where they share an optimal action belief does not matter (`common_optimum_ignores_belief`), where they do not it decides (`belief_decides_without_common_optimum`); evidence equally likely in both, as through the holder's own lens, changes neither odds nor choice (`same_lens_evidence_keeps_odds`, `same_lens_evidence_keeps_decision`); separating evidence moves the odds (`separating_evidence_moves_odds`), and a copy counted as new evidence moves them again (`copy_counted_again_moves_further`); with a witness. Tested in seeded simulations (`research/world-model/simulation/`). Close to definitions; 23 results (one a helper lemma) and 4 witnesses. Core Lean only; `suffices_iff` and the results using it use `Classical.choice`.
- `ConnectionIndependence.lean` — connection against independence. Correcting a shared blind spot needs a node that is independent and reaches the rest; links spread corrections but pull nodes into line. Neither isolation (`isolation_cannot_correct`) nor conformity (`full_conformity_cannot_correct`) corrects, and the levels of connection that do form an interval (`correcting_levels_form_interval`). Core Lean only, with a witness.
- [`ReciprocalLearning.lean`](CumulativeAccessibility/ReciprocalLearning.lean) — [D96](../../research/reciprocal-learning/README.md). Two banks of routes learn from each other. Under the shortcut rule, a fresh reply can align arrivals that would miss each other after simultaneous updates (`return_window`). In a seven-port example a local association made possible by the reply can help form another after disconnection (`Fork.second_generation`). The timing rule and memory are supplied.
- `PartnerSwitching.lean` — partner switching. A serial defector stops giving, receives until it is found out after `L` steps, then pays `S` and waits `τ` steps to find a new partner. Over any number of cycles, it does better than a cooperator exactly when `S + τ * e < L * g` (`switching_defection_pays_iff`), and never otherwise (`switching_defection_does_not_pay`); if each known defection makes the next search longer, serial defection does worse from an explicit number of cycles on (`reputation_ends_serial_defection`). Core Lean only, with a witness.
- `CareTransfer.lean` — care as a transfer. A cared-for that cannot cover its upkeep alone is kept going by a carer with slack `s` who gives care `c` and receives respite `r` from the commons. Care moves slack between the two and leaves their sum unchanged (`care_covers_need`); from any reserve it can be kept up at every step exactly when `c ≤ s + r` (`care_lasts_iff`); beyond that the carer is exhausted by step `R + 1` (`carer_burns_out`); respite that covers the gap keeps the carer's reserve from falling (`respite_sustains_care`); the cared-for holds while care lasts and falls within its own reserve once it stops (`cared_for_holds_while_cared_for`, `cared_for_falls_after_carer`). A carer's reserve has several dimensions (time, sleep, money, health): care lasts exactly when it fits on every one of them (`care_lasts_iff_every_dimension`), and a positive total margin does not keep care going when one dimension runs out (`surplus_does_not_cover_deficit`), so the ledger is a vector, not a sum. Whether care lasts is decided by the carer's margin and what the commons returns to the carer. The formal side of [`HEALTH_OF_THE_COMMONS.md`](../../research/health-of-intelligence/HEALTH_OF_THE_COMMONS.md). Core Lean only, with a witness.
- `PowerDistribution.lean` — power and distribution. An arrangement lasts exactly when every part's slack is nonnegative, whatever the total (`arrangement_lasts_iff_every_part_holds`), and two arrangements with the same total can last or drain a part to failure (`aggregate_does_not_decide_persistence`): the total decides whether a fair arrangement exists, the sharing whether it lasts. Whoever chooses the transfer chooses who fails (`chooser_decides_who_fails`); counting only the parts that hold always gives a nonnegative total (`excluding_failing_parts_looks_viable`), so the accounting boundary must be fixed in advance; a uniform sanction deters every taker exactly when it deters the least-detected one (`deters_all_iff_deters_least_detected`), and a taker never detected is deterred by no sanction (`exempt_taker_not_deterred`). About persistence, not about what is owed: a part the whole does not depend on gets no protection here. Core Lean only, importing `CareTransfer`, with a witness.
- `HealthProfile.lean` — why a health profile comes before a single score. A product of stage scores is zero exactly when some stage is zero (`stage_product_zero_iff`); a sum lets a high score hide a failed stage (`sum_compensates_failed_stage`); an order-preserving relabelling of ordinal levels can reverse the ranking of two profiles under a sum (`relabelling_reverses_sum`) and under a product (`relabelling_reverses_product`); dominance on every domain survives any such relabelling (`dominance_survives_relabelling`). Supports [`HEALTH_OF_INTELLIGENCE.md`](../../research/health-of-intelligence/HEALTH_OF_INTELLIGENCE.md). Core Lean only; close to arithmetic.
- `CuriosityValue.lean` — when exploring pays, in the slack ledger. An exploration that costs `K` once and, through a retained model improvement, saves `s` per period raises the reserve after `n` periods exactly when `n·s > K` (`exploration_raises_reserve_iff`); against the same exploration without model improvement, the whole difference is `n·s` (`gain_attributable_to_learning`); with no retained saving, as for mastered material or irreducible noise, a costly exploration lowers the reserve (`no_model_gain_lowers_reserve`); any positive saving pays over a long enough horizon (`long_enough_horizon_pays`) and not over a short one (`short_horizon_does_not_pay`); an exploration can pay and still be unaffordable now (`pays_but_unaffordable`). That a better model saves upkeep is a premise, not a result. Supports [`research/curiosity/`](../../research/curiosity/README.md). Core Lean only; close to arithmetic.
- `ExitOption.lean` — agency that works through its possibility. A partner who needs an agent to stay offers the least that keeps it, its floor (`best_offer_is_floor`); at that offer the agent stays, so the exit is never used (`exit_unused_at_best_offer`); yet a credible exit raises the floor by `o - m` (`exit_raises_floor`), and a worthless one changes nothing (`worthless_exit_adds_nothing`). Reconsidering pays exactly when the misfit it removes over the horizon exceeds its cost (`deliberation_pays_iff`); with no shift in the world the predictable habit is optimal (`habit_optimal_without_shift`). Supports entry D15 of [`DIALOGUE.md`](../../DIALOGUE.md). Core Lean only; close to arithmetic.
- `ProcessIdentity.lean` — continuity without sameness: identity as a process (D17). A process holds `k` numbered parts at a time and each step drops the oldest and takes in one new part, so each step keeps all but one (`step_keeps_all_but_one`, `step_adds_one`), yet after `k` steps no part is left from the start (`ends_share_nothing`). Overlap is not transitive (`overlap_not_transitive`), so "the same process" has to mean a chain of steps, not shared parts. A commitment that each step renews holds throughout (`renewed_commitment_holds`); if one step does not renew it, it can change (`lapsed_commitment_can_change`). Close to its definitions; branching into copies and how an agent chooses what to renew are not covered.
- `LinkedRevision.lean` — revision against replacement: the capacity to link (D18). A course of states is linked when each new state is computed from the old state and the evidence. Two linked courses with the same start and evidence agree throughout, so a partner can follow (`linked_courses_agree`); without linking the start and evidence do not determine the state (`unlinked_not_determined`); a stated link gives a partner something to check (`mismatch_reveals_unlinked_step`). Under multiplicative updating a weight of zero stays zero (`zero_weight_stays_zero`), so a move from full certainty in one view to belief in another is a replacement, not a revision (`certainty_change_is_replacement`). Close to its definitions; the clinical reading in D18 is an analogy.
- [The speed of access to new functions](../../research/capacity-clock/README.md) (D110). `CapacityClock.lean` relates acceleration to distinct new offers and spare work slots. `CapacityGeometry.lean` gives matched graphs with opposite acceleration. `CapacityTransfer.lean` prices a remembered signal and shows what an entire history of available functions can miss. `CapacityGrowth.lean` bounds sustained acceleration and constructs it with an unbounded grid and growing supply. [Proofs and checks](../../research/capacity-clock/PROOFS.md).
- `PrimeRing.lean` — a quality of the whole that no node can see (D97). In a ring where every node passes a fixed number of places onward, every rhythm reaches every node in a ring of 7 (`ring7_every_rhythm_reaches_all`), while rhythm 2 misses a node in rings of 6 and 8 (`ring6_rhythm2_misses_node1`, `ring8_rhythm2_misses_node1`). In all three rings every node receives from exactly one node (`same_local_view`). Three checked cases by computation (`prime_ring_witness`), not the general theorem about primes.
- [Pulse timing and repair](../../research/ring-memory/README.md) (D98). `PulseAccess.lean` characterises access at even ticks by an odd return or, on an enlarged bipartite backbone, a same-colour edge. `RingMemory.lean` extends the D97 clock calculation to arbitrary ring sizes and proves when two specified connections can restore one another. `RingEmergence.lean` applies `EmergentUnder` to deleting transport edges and to single-weight repair with both slots still writable. A fresh pulse and at least eight ticks per repair are required in this example.
- [Order of losses and renewal without retention](../../research/ring-memory/RENEWAL.md) (D98). `RepairWindow.lean` derives latched repair times from directed paths and checks the original ring with weight expiry. `PulseRenewal.lean` proves a three-position lower bound for full recovery from a proper subset when zero stays fixed and singletons cannot rewrite themselves. A four-tick network attains it. `RingEmergence.lean` checks the additional capacity relative to available slots.
- `LearningVerbs.lean` — the verbs of learning (D40). One turn of a learning loop over possible worlds: seven verbs (leave open, try, test, record, update, retain, afford) together give learning in that turn (`seven_verbs_learn`), and with the others in place a failure blocks it (`sealed_blocks`, `no_try_blocks`, `untested_blocks`, `distorted_blocks`, `no_update_blocks`, `no_retain_blocks`, `unpaid_blocks`); each failure can occur with the other six in place (`sealed_possible` to `unpaid_possible`), so those results are not empty. A wrong world that no own operation tells from the actual one survives any set of own honest turns (`blind_spot_survives`); seven verbs between two learners remove it (`seven_verbs_correct`), each named failure blocks, two learners with the same view cannot correct each other (`same_view_cannot_correct`), and over any number of turns the error survives exactly when the link held in no turn (`error_survives_iff_never_linked`). Core Lean, no Mathlib. The results are close to their definitions; the model is learning as ruling out. Saturation of a fixed finite space is not ported (checked with Z3 for small sizes in `research/discovarianism/z3/`). The part between learners mostly restates `inside_view_cannot_settle`, `forgiveness_turns_split_into_delay` and the shared-layer result in one small model; the solo loop is what is new. Accepting a correction is not safe in general: a false signal that is accepted rules out the truth (`accepting_false_signal_loses_truth`), and for a blind spot the receiver's own evidence cannot tell a true correction from a false one (`own_evidence_cannot_evaluate_blind_correction`). "Learning" means ruling out; afford is needed by construction. Being told and being taught (D44): honest own testing never rules out the truth whatever the operation (`own_test_keeps_truth`), an acquired operation ends a blind spot (`acquired_operation_opens_blind_spot`), and teaching removes a difference in methods (`after_acquiring_other_adds_nothing`) but not the value of a second, independent execution: with the same method, honest records agree, so a disagreement reveals a failure (`same_method_disagreement_reveals_failure`), while agreement proves nothing if both failed alike (`agreement_is_not_proof`). The same verbs one level up (D45): a wrong account of a method loses the truth (`wrong_account_of_method_loses_truth`); checking a method on a known case is a learning turn over candidate accounts (`method_check_filters_accounts`); and a wrong account that agrees on the known case survives (`validated_method_can_still_be_wrong`). After the assistant's own review (D46): "test" and "leave open" cannot be checked from inside (`tested_and_untested_look_alike`, `open_and_sealed_look_alike`); a retained result can go stale when the world moves (`retained_record_goes_stale`); and on the joint space of world and method a surprise does not say which is wrong (`surprise_does_not_say_which`). After an independent literature audit (D47): the seven are jointly sufficient and not each individually necessary. For update and retain the blocking results use one way of failing, and a turn can depart from either and still learn (`update_not_necessary_in_general`, `retain_not_necessary_in_general`). The audit's verdicts for this module are restatement or special case of candidate elimination, identification and related work; see `verification/audits/2026-11-11-learning-verbs/`.
- `LongCollaboration.lean` — which verbs a long collaboration needs (D41). Two learners, each corrected in a turn exactly when the seven verbs between learners hold in its direction; staying in costs one unit per turn and being corrected pays for it. If both do all seven verbs the collaboration lasts for any number of turns (`all_verbs_last`); if either lacks any one verb throughout, both are out after their two reserves together (`ends_within_reserves`); so it lasts exactly when both do all seven (`lasts_iff_all_verbs`). A learner who takes and does not pass on is itself corrected only for as many turns as the other's reserve (`taker_corrected_only_while_other_lasts`). With a reserve of two each, one lapse of any kind does not end it (`one_lapse_survivable`). Core Lean, no Mathlib. The budget rule is strong: a closed pair in which being corrected by the other is each learner's only income. Largely `Reciprocity` with the exchanged good named as correction; `Reciprocity` is the richer model, since giving costs there. The results sit on a knife-edge, gain equal to cost: below it the collaboration ends even with all verbs (`gain_below_cost_ends`), at or above it it lasts with all verbs (`gain_at_least_cost_lasts`).
- `LearningRatchet.lean` — the learning loop on the vortex ledger (D42). A learner pays one unit per turn for each wrong world it keeps possible, takes up `u` and pays `t` for a try. (1) A learning turn lowers the cost of every later turn: a learning turn raises slack by one for good (`learning_turn_raises_slack`), a learner whose reserve covers the way down is viable in every turn (`loop_closes`), and a sealed one with misfit above uptake is not (`sealed_fails`, `efficiency_buys_duration`). (2) The speed has a sign: a retained false record cannot be told from progress from inside, changes slack by what it happened to remove minus what the lost world costs (`false_turn_slack`), lowers it when the second is larger (`false_turn_lowers_slack`), excludes the actual world so that later tries learn nothing without revision (`after_false_turn_no_learning`), ends in an empty reserve if the misfit it leaves exceeds the uptake (`retained_false_record_fails`), and is recovered from once a retraction succeeds (`revision_restores_learning`; how a false record is recognised is not modelled). (3) The speed has two terms: alone the blind errors stay (`solo_keeps_blind`, `solo_fails_on_blind_spot`), a link to the same view adds nothing (`same_view_is_solo`), and a link to a different view decides (`errors_removed_two_terms`, `link_decides`). Core Lean, no Mathlib. Close to arithmetic once the setting is fixed; the space is fixed, so this is a ratchet toward fit and not yet a vortex, which needs widening. First named `LearningVortex`; renamed after an outside review (D43). (4) Being told and being taught (D44): acquiring an operation removes no error (`acquire_no_first_order_gain`) and widens what the learner can find by itself (`acquire_widens`); after it the learner clears its errors and lasts without a link (`taught_clears_all_alone`, `taught_lasts_alone`), while one that was only told and is cut off keeps what it was not yet told (`cut_off_after_telling_fails`). An instance of the second-order click, not a new principle. Corrected after the assistant's own review (D46): the two terms can be active in one turn (`both_terms_in_one_turn`), and acquiring needs a source with a different view (`acquire_from_same_view_gains_nothing`). After the audit (D47): ruling out the actual world always leaves a mark, whatever the costs (`false_turn_excludes_truth`, `false_turn_blocks_later_learning`); before, a zero cost let a false record pass without trace. The audit found no exact antecedent for the ledger and judged that its conclusions follow largely from its stipulated prices.
- `RetentionHysteresis.lean` — building costs more than keeping: a two-threshold retention band (D57). A module lowers the cost per use from `c` to `r`, costs `m` per period to keep and `K` once to build; a one-period rule builds when `K + m + n·r < n·c` and keeps while `m + n·r ≤ n·c`. (1) Whenever building pays, keeping pays. (2) In the band where keeping pays and building does not, the next state equals the current one, so the same workload supports both states. (3) Without a building cost the states differ only at an exact tie. (4) Witness `c = 5, r = 1, m = 8, K = 12`: a peak of 6 leaves a lasting module at workload 4, a constant 4 never builds it, and 1 removes it. Close to arithmetic; switching-cost hysteresis is known in economics, and the band depends on the one-period horizon. It says nothing about whether a retained module opens later capabilities.
- `ExistenceLemmas.lean` — two first steps toward the existence conjecture (D16). The deficit window: if the net flow is at most `-μ` per step before a response lag `d`, the buffer after `d` steps is at most `R - d·μ` (`buffer_drop_before_response`); if `d·μ > R` it is below zero at the lag, whatever happens afterwards (`late_response_cannot_save`), and flows that agree before the lag give the same buffer up to it (`after_lag_irrelevant`). Indistinguishability: courses that look the same up to `t` get the same action from an observation-based policy (`same_observations_same_action`), so if they need disjoint actions no such policy is safe on both (`no_policy_safe_for_both`). Close to arithmetic; one resource, deterministic flows.
- `LearningNecessity.lean` — when retaining feedback is necessary (D117, #230). A stock, two needs, and reports only of a need that was not met. Exact conditions for continuing for ever on both histories: for a fixed rule (`blind_viable_iff`), feedback with no state (`noState_viable_iff`, the same condition), feedback and a clock (`forgetful_viable_iff`) and any rule (`viable_iff`; one bit is enough). Retention is necessary and affordable exactly when covering both does not pay, being right pays for the memory, a mistake costs more than three successes earn, and one mistake is affordable (`learning_window_iff`). The necessity goes when the need is known (`known_need_needs_no_feedback`) or success is reported too (`audible_noState_viable`); if the need may change in every episode no rule works (`open_world_defeats_all`). Two needs, deterministic, close to arithmetic; the learner's own rule is fixed in advance.
- `PowerLayers.lean` — power in two speeds (D19). With at least one removal route a ruler keeps power exactly while his extraction is tolerated (`removal_caps_extraction`); with none he keeps it at any extraction (`sealed_ruler_unbounded`). A ruler who can amend the rules alone can reach rules with no removal route (`controls_amendment_can_seal`, `capture_by_amendment`); if amendment needs more parties than he controls, he can reach only the present rules (`entrenched_rules_hold`), so his extraction stays capped (`entrenched_routes_cap_extraction`). Rules that never change fall behind a changing requirement (`frozen_rules_fall_behind`). Close to its definitions; which interests count is not settled here (D7).
- `PowerAndCorrection.lean` — [power and correction](../../research/power-and-correction/README.md) (D124). `Network.lean` takes a blind channel as given; here the price of speaking makes it blind. (1) Once fear is at least what speaking is worth and silence is free, silence says nothing (`fear_blinds`); without care, honesty or a check, no mix of costs gives a true signal (`force_alone_never`); an open door without a check can be drowned by false alarms (`unchecked_door_drowns`). (2) If two possibilities answer every permitted test alike and differ once speaking is safe, a listener who waits for certainty never makes it safe (`Counterfactual.certainty_trap`); for finitely many possibilities the exit is a separating test for each pair that differs (`Counterfactual.release_iff`). (3) If everyone is truthful once it is safe, protection above power minus the known margin is needed and enough (`Architecture.feasible_iff`); without that promise only full protection is, and one such opening is enough (`Anyone.anyone_iff`). (4) If tests can be recognised, waiting never ends (`Counterfactual.recognised_tests_trap`). That fear acts as a price on speaking is an assumption; the check is free and never fails; replies are fixed and without noise. Release means removing the price of speaking, not giving up control over actions. No literature audit. Core Lean only, 84 theorems, with witnesses.
- `CollectiveCapacity.lean` — [can success make us harder to correct?](../../research/power-and-correction/README.md#part-ii-can-success-make-us-harder-to-correct) (D125). Builds on `PowerAndCorrection` and treats two powerful parties, which `PowerDistribution` leaves open. Two parties each hold a fact the joint task needs, and what they build gives each something to withhold. Unlimited progress is guaranteed exactly when at every stage neither can silence the other (`sustainable_iff`). If the weaker side keeps taking the lead, each change of leader raises the largest threat while the lead stays one unit (`Contest.reversal_criterion`). With a bounded willingness to speak the protected share must approach the whole (`secure_share`); without protection the race stays safe exactly when both sides can withstand the largest threat at every stage (`Contest.willingness_must_keep_up`). Hearing one side at a time needs the larger need instead of the sum (`Interviews.repeated_price`), also when nothing is promised about truthfulness (`Interviews.anyone_in_stages`, `Interviews.anyone_at_once`). In a separate one-shot game a visible first contribution ends mutual withholding (`Participation.visible_first_move`). The guarantee is a worst case; the prize for leading and the protection for the interviews are assumed; two parties only. No literature audit. Core Lean only, 81 theorems, with examples.
- `IndependentCollaborators.lean` — [independent collaborators](../../research/power-and-correction/README.md#part-iii-independent-collaborators) (D126). Third part after `PowerAndCorrection` and `CollectiveCapacity`. An answer survives `r` missing and `f` false reports exactly when more than `r + 2f` separately controlled reports differ between any two worlds with different answers (`Evidence.recovery_iff`); this is the classical condition from coding theory, applied to a task. Two sources under one owner count as one (`Evidence.merge_exact`), and one gate can cancel many sources (`Routes.common_gate`). Fear only turns an alarm into silence, and nobody knows that a report is missing; the exact condition for surviving `f` frightened witnesses (`Fear.survives_fear_iff`, known for one-way errors in codes) lies between those for missing and for false reports, and for a plain alarm `f + 1` witnesses are enough (`Fear.alarm_survives_iff`). With a fixed gain from misuse, more members can make misuse pay unless others help respond (`Incentives.constrained_optimum`); if a correction can also set off that response, it has to be strong enough to deter and weak enough not to silence (`Incentives.response_window`). Independence means separate control, not independent errors. Verification of misuse and willingness to respond are assumed. No literature audit. Core Lean only, 80 theorems, with examples.
- `Verification.lean` — [the need for verification](../../research/power-and-correction/README.md#can-we-be-wrong-together) (D127). Opens part III, before `IndependentCollaborators`. A report lowers the expected squared error of a group's estimate exactly when, given all the group knows, it is more likely under one answer than under the other (`gain_iff`). If every report is possible under either answer, doubt never disappears (`finite_uncertainty`), but one question can only pay for so many checks (`budget`). These assume that the group knows what a report is worth. If it moves its estimate `k` times as far as warranted, whatever the answer, a useful report helps exactly when `0 < k < 2` (`helps_iff`); an echo taken for a fresh look always does harm on average (`echo_harms`). One yes-or-no question, squared error, and fallibility as a premise. That correctly used free information cannot hurt is known (Savage, Good). No literature audit. Core Lean only, 54 theorems, with examples.
- `EmbeddedObservers.lean` — [inside the world](../../research/power-and-correction/README.md#part-iv-inside-the-world) (D128), exact part. Being finite does not by itself make an observer fallible; what matters is what can change while its record stays the same (`Capacity.perfect_finite_observer`, `Capacity.free_external_bit`). With `N` possible situations and fixed checks, `N - 1` checks do all that the whole pool can (`Catalogue.compression`). In an unbounded world some questions survive every finite investigation (`Inspection.persistent`). Yes-or-no reports leave the truth open exactly when the reversed pattern of mistakes is possible (`Reports.mirror_iff`). Comparisons settle a state exactly when they lead to a direct reading (`Network.reach_iff`). To know means here that every other answer is ruled out. No literature audit. Core Lean only, 57 theorems.
- `VerificationBridge.lean` — [what if they do not know that they share a source?](../../research/power-and-correction/README.md#what-if-they-do-not-know-that-they-share-a-source) (D128), in numbers. All further study of one shared source can add only so much (`ceiling_bound`, close to the data processing inequality). Once the source is known well enough, one direct look is worth more than everything left in it (`near_certainty`, `near_certainty_any`). Whoever is nearly certain sees almost no value in any check, whether the certainty is deserved or not (`certainty_sees_no_value`). In the example, a group that does not know that its readers share a source ends up turning down the direct look at any price below its lasting worth (`Unaware.stops_listening`). One yes-or-no question, squared error, invented rates, every reader says yes. No literature audit. Core Lean only, 45 theorems, with examples.
- `Cooperation.lean` — [a constitution for cooperation](../../research/power-and-correction/README.md#part-v-a-constitution-for-cooperation) (D130). After a dispute only fresh assent from both restores a joint claim (`Record.renew_iff`); a hidden objection cannot be found from the edited record (`Witness.cannot_audit`); when someone with power has a reason to comply, and that the same rule can be ignored just as stably (`Incentive.possible_iff`, `Incentive.coexist`). Added: if the review starts only when someone speaks, what speaking brings that person limits what the rule can achieve, however accurate the review is (`Incentive.Speaking.voice_bound`, `Incentive.Speaking.careful_iff`), and a check that is always done removes that limit (`Incentive.Speaking.check_first`). A small game with known payoffs; it proves no duty.
- `CrossScaleLedger.lean` — coupling between scales (D21). Two scales, each with its own slack, a coupling effect in each direction, and an upkeep for the coupling itself. The whole is the separable slack plus the net coupling minus its upkeep (`whole_eq_separable_add_net`); with no coupling the additive ledger returns (`separable_recovers_additive_ledger`), and a coupling that only moves slack and costs nothing recovers transfer cancellation (`free_redistribution_recovers_transfer_cancel`). A coupling that only moves slack never pays (`redistribution_never_pays`); coupling creates exactly when its net effect exceeds its upkeep (`coupling_creates_iff`, `coupling_not_free`), and scale-by-scale bookkeeping is right only when the two balance (`separable_accounting_exact_iff`). A whole can be viable only while coupled (`viable_only_coupled`); cutting the coupling breaks it exactly when its separable slack is negative (`cut_breaks_iff`). A gradient maintained at another scale looks external while that scale holds and fails with it (`nested_upper_sees_external`, `nested_upper_falls_with_lower`). Core Lean only; close to its definitions; whether any real coupling creates is empirical.
- `ModelOfLargerReality.lean` — what follows from being a model of a larger reality (D20). A model that distinguishes nothing gives every reality the same state, so learning is making a distinction (`nondistinguishing_iff_constant`). If two realities share a model state, any claim read off the state is wrong somewhere (`larger_reality_forces_error`); the inside view cannot settle the difference (`inside_view_cannot_settle`), outside evidence can (`outside_evidence_can_settle`). The model exists while its substrate, a condition of reality, holds: an action keeps it exactly when it stays in the corridor (`persists_iff_in_corridor`), a model lossy about its own substrate cannot certify its own continuation (`cannot_certify_own_substrate`), and models on one substrate share one corridor (`shared_substrate_shared_corridor`). Along any course of choices, the model has persisted exactly when every choice stayed in the corridor (`persisted_iff_corridor_throughout`): choices are free, reality enforces the corridor. Whether staying also pays the chooser is a separate question: it beats a one-off gain over a long enough horizon (`long_horizon_favours_corridor`), not over a short one (`short_horizon_can_favour_leaving`). Core Lean only; close to its definitions.
- `ForeseenFuture.lean` — taking into account what you can foresee (D24). A model predicts a payoff for each action at each future step, up to the horizon its capacity allows. Actions whose predictions agree within that horizon have the same value as far as the model can see, so nothing beyond it binds the model (`capacity_sets_the_boundary`). If the model's own predictions over its full horizon favour one action, choosing the other is not best by its own lights: it overlooks part of what the model contains (`overlooking_contradicts_own_model`). A choice that looks best over a shorter horizon than the model can see can be worse over the full one (`shorter_horizon_can_mislead`); the witness is a source used without return, which pays now and declines later (`overlooking_witness`). Payoffs are undiscounted and taken as given: that the future counts at all is a value, not derived (D25). Core Lean only; close to its definitions; which futures a given system can foresee, and how far, is a matter of fact.
- [`MakingTime.lean`](CumulativeAccessibility/MakingTime.lean) — [making a future, making a past](../../research/making-time/README.md) (D104). Two chains change different parts of a scene. With the unaided dynamics fixed, `defence_iff_no_handover` characterises when a result needs repeated intervention. Under cumulative filtering, a claim requires repeated defence exactly when every cutoff starts some finite block of evidence that rules it out (`defence_iff`). In the ferry example one departure per two images suffices and is necessary. A permanent filter can do this. Core Lean only, 27 public theorems.
- [Ownership and shared progress](../../research/ownership-and-shared-progress/PROOFS.md) (D109). [InterestCapture](CumulativeAccessibility/InterestCapture.lean) proves conditional concentration and equalization for one billed pool. [LinkedPools](CumulativeAccessibility/LinkedPools.lean) constructs paths converging to five leaders near a particular equilibrium. [SharedProgress](CumulativeAccessibility/SharedProgress.lean) characterizes when a markup delays or accelerates a shared option. [InstitutionalMemory](CumulativeAccessibility/InstitutionalMemory.lean) checks a switching levy and a veto, with an optional link to the service contract.
- `CommonsInterest.lean` — what not cheating gains. A node's interest is its own creation plus what the commons regenerates. Taking up to the interest keeps the commons level and the take lasts forever, so a node can take more than it creates and still last (`living_off_interest`, `take_more_than_create_and_last`); taking more eats the principal. A capturer's windfall beyond its own creation is bounded by the stock and what it regenerated on the way down (`capture_windfall_bounded`); capture pays at first (`capture_pays_at_first`), but past a horizon set by the stock and the regeneration, living off the interest has yielded at least as much in total (`not_cheating_wins_over_time`). Specialists, who cost more than they create alone, can all be covered forever on the interest (`specialists_last_on_interest`), and at least one fails at every step after a collapse, however the take is shared (`specialists_fail_after_collapse`). A sanction at least as large as the largest windfall makes capture yield no more than the interest at every horizon (`sanction_makes_capture_unprofitable`). Core Lean only, importing `CommonsVortex`, with a witness.
- `CommonsDiscount.lean` — discounting. The undiscounted comparison in `CommonsInterest` says nothing about a taker that values the present more than the future. With a discount factor `p/(p+d)`, a windfall `W` now against a regeneration `r` every step: if the commons regenerates more slowly than the taker discounts (`r * (p + d) < W * d`), capture is worth more at every horizon (`capture_wins_under_steep_discount`); if it regenerates faster (`W * d < r * (p + d)`), living off the interest is worth more from an explicit horizon on (`not_cheating_wins_under_mild_discount`), and `d = 0` gives the undiscounted case. This is the classical result of renewable-resource economics (Gordon, Schaefer, Clark). Core Lean only, with a witness.
- `CommonsTakers.lean` — several takers. `n` takers each live off a share `i` of the interest; one defector eats the principal and takes the windfall `W` alone, after which every share is gone. The defector weighs `W` against its own share, the whole against all `n` shares, so defecting can pay the defector at every horizon while the whole loses from an explicit horizon on (`tragedy_of_the_commons`); for a fixed interest, once there are more than `I * (p + d)` takers, defecting pays each of them under any discount (`enough_takers_make_defection_pay`). A sanction at least as large as the windfall deters any number of takers (`sanction_deters_any_number_of_takers`); one detected `k` times out of `m` must be `m / k` times as large (`detected_sanction_deters`). Not covered: several defectors at once, partial over-taking, takers who respond to one another, captured rules. Core Lean only, importing `CommonsDiscount`, with a witness.
- `TamedCapture.lean` — tamed capture: the regulator inside the ledger. Monitoring and repair are paid from the same interest as the take: the commons keeps its level when take, monitoring and repair fit in the interest (`regulation_within_interest_lasts`) and is gone within `s0` steps when they do not (`costly_regulation_drains_commons`). Some monitoring level within a budget deters exactly when the whole budget does (`affordable_deterrence_iff`). A fixed sanction fails against every capturer whose windfall grows past it (`fixed_sanction_fails_for_large_capturer`); a sanction that is a share of the capturer's size deters at every size exactly when it deters per unit (`scaled_sanction_iff`). Policing spread over `n` monitors survives the silencing of any `j` within its margin (`deters_despite_silenced`), so capturing the regulators costs at least `j + 1` bribes (`capturing_regulators_does_not_pay`), while one central regulator falls to one (`central_falls_to_one_capture`). Policing that wrongly accuses `f` members a round empties the network within `n` rounds without repair (`policing_without_repair_empties`) and keeps all but `f` with it (`policing_with_repair_keeps`). `tamed_capture_lasts` combines the three conditions. Mostly close to arithmetic; not covered: how the collective sets `μ`, `s` and `ρ`, monitors that respond to offers, repair that is abused, discounting, and domestication into a higher-level unit. Core Lean only, with a witness.
- `LearnedIdentity.lean` — identity as a learned path, and the question "Where, when, why and from whom did you learn that?". Identity is the imprint of a training path (`imprint_eq`, `path_dependence`); every kept lesson carries its place, time, reason and source (`every_lesson_has_provenance`); a shared place does not determine identity (`category_does_not_determine_identity`); one lesson can be revised without losing the rest (`revision_keeps_the_rest`); the past is kept and the future is chosen (`past_then_future`, `past_is_kept`, `future_is_chosen`); learning needs living sources, and with none left identity cannot grow (`new_lessons_from_living_sources`, `no_living_sources_no_growth`). Close to definitions; the substance is in the setting. Core Lean only, with a witness.
- `CommonsCapture.lean` — the fixed-regeneration case; capture undermines its own ground: a node that draws its uptake from a commons regenerating `r` per step and takes `e > r` gains while the stock lasts, exhausts the stock by step `s0`, and is then left with `r`; if its upkeep exceeds `r`, it fails, and no rate of taking lasts (`capture_undermines_own_ground`, `no_take_lasts_above_regeneration`). A node lasts exactly when its upkeep fits within both its take and the regeneration (`lasts_iff`), so taking more than the commons regenerates never changes whether it lasts (`capture_buys_no_lasting`). Core Lean only, in whole units; a commons whose regeneration depends on its stock, and moving on to another commons, are not covered.
- `AdaptivePersistence.lean` — the bridge from fit to the ledger, in domain-free terms and without a reciprocity premise: under open change with dwell, a sealed configuration (its fit fixed in advance and ruling something out) exhausts its reserve in some possible future when misfit is costly, while a configuration that follows reliable feedback keeps a nonnegative reserve when fit pays. Both are also stated on the vortex ledger's internal slack, with a witness.

The external predicate is intentionally uninterpreted. It is **not** defined to mean objective truth, fitness, utility, morality, or correctness.

With retention, repeated validated generative uptake implies open-ended cumulative retained novelty. With representation inside the moving envelope, it also implies unbounded envelope capacity.

### Maintenance bridge

`MaintenanceDynamics.lean` now preserves the quantitative information that the earlier Boolean interface discarded. It defines a state `x` as supported by a lower-bound vector `b` only when `b` is itself strictly positive and `x ≥ b` componentwise.

For the canonical three-cycle witness, Lean proves under nonnegative coefficients, positivity of the canonical witness, and the **non-strict** product threshold:

```text
∀ n, Supported(canonicalVector, trajectory n).
```

The scalar

```text
ε = min(canonicalVector.a, canonicalVector.b, canonicalVector.c)
```

is therefore positive and lower-bounds every trajectory component at every time. The vector remains the primary object; the scalar floor is only a summary. This is a mathematical reference level inside the construction, not by itself an empirically calibrated operational threshold.

`MaintenanceOpportunityBridge.lean` then requires an explicit declared connection

```text
SupportImpliesOpportunity Support Opportunity
```

before persistent support can imply recurring opportunity. Persistent support cannot establish recurrence of an arbitrary external opportunity predicate.

The response layer now distinguishes:

```text
Q      = recurring opportunity
W      = recurring same-time opportunity + successful validated uptake
D_Δ    = recurring opportunity answered by validated success within lag Δ
B_Δ    = every opportunity receives a resource-feasible validated response within lag Δ
G      = recurring successful validated uptake
```

Response resource feasibility is quantitative:

```text
ResourceFeasibleAt(Cost, Budget, t, z)
    := Cost(t,z) ≤ Budget(t)
```

and a resource-validated success additionally requires the same envelope, novelty, generation, external-validation, and next-step-retention conditions used by ordinary validated uptake.

Lean checks:

```text
W ↔ D_0
Q ∧ B_Δ → D_Δ
D_Δ → G
R ∧ G → N
P ∧ R ∧ N → C
```

The existing same-time results remain available, including `Q ∧ V → W`, `W → Q`, and `W → G`.

The new regression witnesses establish:

```text
D_1 ∧ ¬W
validated success ∧ ¬resource-feasible validated success
resource feasibility ∧ ¬validated success
```

The first uses opportunities at even times and successful uptake at odd times, so every opportunity is answered exactly one step later. The other two show that the resource inequality is an independent constraint: abstract validated success does not determine an arbitrary cost/budget model, and sufficient budget alone does not create generation or success.

### Endogenous budget bridge

`EndogenousBudgetBridge.lean` closes the resource seam left by the bounded-response layer.

For organizational state `s_t`, external gradient `G_t`, uptake function `U`, maintenance demand `M`, and reinvestment fraction `beta_t`, it defines

```text
InternalSlackAt(t) = U(s_t,G_t) - M(s_t)

EndogenousResponseBudget(t)
    = beta_t * InternalSlackAt(t).
```

Lean checks that viability is equivalent to nonnegative internal slack, and that at fixed external gradient

```text
higher uptake + no larger maintenance
        → no lower internal slack
        → no lower response budget        (beta >= 0).
```

A strict response-budget increase opens a nonempty interval of response costs that were unaffordable before and affordable afterward.

The concrete fixed-gradient witness keeps `G=10` and maintenance `=6`, changes organizational uptake from `10` to `11`, and therefore raises slack/budget from `4` to `5`. A response cost `9/2` crosses that window and finances the existing lag-1 even/odd response architecture. With recurrent opportunity this yields `G`; with retention it yields `N`.

The same interface is also instantiated by the existing cumulative-accessibility margin without equating it to physical energy:

```text
M_0 = 2/3
M_1 = 97/99
response/load cost = 9/10
```

so the exact first retained click makes the same `9/10` second-click load infeasible before and feasible afterward.


### Two complementary witnesses

`FormalCoreWitness.lean` is the original **logical non-vacuity witness**. It shows that the premise set of the cross-stack theorem can be inhabited simultaneously. Its progressive architecture is deliberately stronger than necessary and realizes novelty at every time step; therefore it does not make maintenance opportunity load-bearing in that particular construction.

`MaintenanceGatedWitness.lean` is a stronger **within-model dependency / ablation witness**. It defines one architecture family parameterized by an opportunity stream:

```text
opportunity present
    → generator enabled
    → repertoire expands

opportunity absent
    → generator disabled
    → repertoire unchanged
```

For the concrete recurrent maintenance opportunity stream, the gated architecture has open-ended cumulative retained novelty. Replacing the opportunity stream by `False` leaves the same architecture family static and not open-ended.

This demonstrates a genuine dependency inside the formal model. It does **not** establish empirical causality in biological, social, cognitive, or technological systems.

## Verification contract

Compilation coverage and proof-dependency auditing are now separate explicit checks.

`CumulativeAccessibility.AuditAll` imports every module advertised in this README. CI builds that aggregate target so an auxiliary advertised module cannot remain outside the verification surface merely because the central witness import graph does not reach it.

`CumulativeAccessibility.VerificationSurface` contains an explicit reviewed list of advertised declarations and prints their axiom dependencies. CI fails if any printed dependency contains:

```text
sorryAx
```

CI explicitly builds the aggregate, axiom-audit, and witness targets:

```text
CumulativeAccessibility.AuditAll
CumulativeAccessibility.VerificationSurface
CumulativeAccessibility.FormalCoreWitness
CumulativeAccessibility.MaintenanceGatedWitness
CumulativeAccessibility.BoundedResponseWitness
CumulativeAccessibility.EndogenousBudgetWitness
CumulativeAccessibility.DynamicVortexWitness
```

Changes under `formalization/collective-alignment/**` now trigger the downstream cumulative-accessibility workflow because that package is a local dependency.

The checked theorems may use standard Lean/Mathlib axioms such as `propext`, `Classical.choice`, and `Quot.sound`; the verification criterion is that no selected advertised result depends on an unproved `sorry` placeholder. Adding a result to the advertised verification surface therefore requires both importing its module through `AuditAll` and adding its declaration to the explicit axiom-audit list.

## Reproduce locally

From the repository root:

```bash
cd formalization/cumulative-accessibility
lake update
lake exe cache get
lake build
lake build \
  CumulativeAccessibility.AuditAll \
  CumulativeAccessibility.VerificationSurface \
  CumulativeAccessibility.FormalCoreWitness \
  CumulativeAccessibility.MaintenanceGatedWitness \
  CumulativeAccessibility.BoundedResponseWitness \
  CumulativeAccessibility.EndogenousBudgetWitness \
  CumulativeAccessibility.DynamicVortexWitness \
  CumulativeAccessibility.QuantitativeAccessibility \
  CumulativeAccessibility.IntelligentLearningMaintenance
```

To inspect the printed axioms directly:

```bash
lake env lean CumulativeAccessibility/VerificationSurface.lean
lake env lean CumulativeAccessibility/EvolutionByEmergenceV17Core.lean
lake env lean CumulativeAccessibility/ConstructiveRecursiveEmergence.lean
lake env lean CumulativeAccessibility/ActiveHistory.lean
lake env lean CumulativeAccessibility/FormalCoreWitness.lean
lake env lean CumulativeAccessibility/MaintenanceGatedWitness.lean
lake env lean CumulativeAccessibility/BoundedResponseWitness.lean
lake env lean CumulativeAccessibility/EndogenousBudgetWitness.lean
lake env lean CumulativeAccessibility/DynamicVortex.lean
lake env lean CumulativeAccessibility/DynamicVortexWitness.lean
lake env lean CumulativeAccessibility/QuantitativeAccessibility.lean
lake env lean CumulativeAccessibility/IntelligentLearningMaintenance.lean
```

A formal-core verification should fail review if any audited output contains `sorryAx`.

Pinned toolchain:

```text
Lean 4.33.0
```

Mathlib is pinned in `lakefile.toml`.


Additional v17 boundaries:

- **Operational accumulation and historical accumulation are distinct.** Open-ended history does not imply a growing active repertoire.
- **Constructive generation is optional and stronger.** Capacity-level generation does not automatically identify the configuration that realizes the emergent capacity.
- **Essential-parent use is not sole causation.** Other simultaneous additions can also be necessary.
- **Finite admission is an application interface.** The theory does not universally derive which newly generable possibilities receive search effort.
- **Moving envelopes do not prove strong ontology creation.** The corrected recursive theorem still uses one ambient `Capacity` type.
- **Deterministic local `R_E` is not a stochastic branching theorem.**
## Scope boundaries

Machine checking establishes that the stated conclusions follow from the stated formal assumptions. It does not establish that:

- persistence is fitness or function;
- maintenance is learning;
- novelty is improvement;
- every recurrent maintenance network learns;
- unbounded capacity guarantees realized novelty;
- the external acceptance predicate is objectively correct;
- the strict three-cycle result already generalizes to arbitrary networks;
- physical reality has a fixed finite state space;
- or empirical systems satisfy the model assumptions.

The response budget is endogenous to a declared organization/gradient ledger, and the package contains recursive structural results in which retained products become later parent material and organizational changes expand future search. `DynamicVortex.lean` now packages those routes into a typed composition theorem, while `DynamicVortexWitness.lean` supplies a concrete non-vacuity witness.

The key remaining modelling seam is narrower: an application must justify why a particular retained validated response produces a particular physical organizational state update, and whether that update changes measured uptake, maintenance, or future search. The generic theorem keeps that integration premise explicit. External-gradient dynamics, stochastic generation/validation, turnover/memory, and empirical identification remain separate modelling questions.

Those are separate modelling, empirical, and interpretive questions.
