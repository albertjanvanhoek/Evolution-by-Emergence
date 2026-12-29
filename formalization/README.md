# Formalization map

[Current proof map](../CORE.md#where-each-step-is-proved) · [Research by question](../RESEARCH_MAP.md) · [Paper-specific checks](../verification/README.md)

This directory contains the machine-checked components that support the current
**Evolution by Emergence** theory.

Start with:

- [../CORE.md](../CORE.md) — the current theory, checked in one file: [ebe-core/EbECore.lean](ebe-core/EbECore.lean).
- [../THEORY_CORE_V20.md](../THEORY_CORE_V20.md) — historical v20 review core.
- [../PEER_REVIEW_PROMPT.md](../PEER_REVIEW_PROMPT.md) — adversarial review protocol.
- [../FORMAL_THEORY_ENDPOINT.md](../FORMAL_THEORY_ENDPOINT.md) — review-readiness target.
- [../FORMAL_THEORY_MAP.md](../FORMAL_THEORY_MAP.md) — historical v21 claim-to-theorem map.
- [../THEORY.md](../THEORY.md) — broader synthesis around the formal core.
- [../DYNAMIC_OVERVIEW.md](../DYNAMIC_OVERVIEW.md) — complementary v16 resource/dynamic-vortex layer.

## Packages

| Package | Role in the theory | Primary entry point |
|---|---|---|
| `ebe-core` | **front door:** imports and audits the results that carry the eight steps of the core (ledger, connections, selection, adaptive persistence, the learning loop and vortex, the commons and capture, boundaries, the intelligence domain); adds no mathematics | `EbECore.lean` |
| \`affinity-layer\` | encounter/association layer before productive coupling | \`AffinityLayer.lean\` |
| \`collective-alignment\` | recurrent maintenance, correction, protocol inheritance, sufficient alignment | \`CollectiveAlignment.lean\`, \`MaintenanceReproduction.lean\`, \`MaintenanceDynamics.lean\` |
| \`persistence-drift\` | persistence/function separation, regulation, implementation competition, slack/search drift, return-path effects | \`PersistenceDrift.lean\`, \`FunctionalCompetition.lean\`, \`ReturnPathPrice.lean\` |
| `cumulative-accessibility` | v20 retained-organization core, transition-induced accessibility, emergence barrier, bounded generative leverage, recursive support layers | `CumulativeAccessibility/RetainedOrganizationCore.lean`, `TransitionAccessibility.lean`, `EmergentAssemblyBarrier.lean`, `TransitionMediatedEmergence.lean`, `GenerativeLeverage.lean` |
| `transparent-pricing` | application to economics: traceable at-cost prices in supply networks, separate bounty, scarcity, the other jobs of profit; core Lean only, own CI | `TransparentPricing.lean`, `StackedTariffs.lean`, `Audit.lean` |
| \`../verification/organizational-depth\` | finite-time/fixed-resolution physical boundary and maintenance-debt end-to-end model | \`OrganizationalDepth.lean\`, \`OperationalBridge.lean\`, \`PackingDepth.lean\`, \`MaintenanceDynamicsEndToEnd.lean\` |

## Evidence hierarchy

A green Lean build means:

> the stated theorem follows from the stated formal assumptions in the pinned
> Lean/Mathlib environment.

It does **not** mean:

- the assumptions are empirically true;
- the model is universal;
- the theorem is novel;
- a philosophical interpretation follows automatically.

The formal-theory map marks these boundaries explicitly.

---

## Reproduce package checks locally

### Affinity layer

\`\`\`bash
cd formalization/affinity-layer
lake update
lake exe cache get
lake build
lake env lean AffinityLayer.lean
\`\`\`

### Collective alignment

\`\`\`bash
cd formalization/collective-alignment
lake update
lake exe cache get
lake build
lake env lean CollectiveAlignment.lean
lake env lean MaintenanceReproduction.lean
lake env lean MaintenanceDynamics.lean
\`\`\`

### Persistence drift

\`\`\`bash
cd formalization/persistence-drift
lake update
lake exe cache get
lake build
lake env lean PersistenceDrift.lean
lake env lean FunctionalCompetition.lean
lake env lean ReturnPathPrice.lean
lake env lean RegulatoryReturn.lean
lake env lean EquilibriumExposure.lean
lake env lean FunctionalThresholds.lean
\`\`\`

### Cumulative accessibility / v20 peer-review core

\`\`\`bash
cd formalization/cumulative-accessibility
lake update
lake exe cache get
lake build
lake build \
  CumulativeAccessibility.AuditAll \
  CumulativeAccessibility.VerificationSurface \
  CumulativeAccessibility.DynamicVortexWitness
lake env lean CumulativeAccessibility/VerificationSurface.lean
lake env lean CumulativeAccessibility/EvolutionByEmergenceV17Core.lean
lake env lean CumulativeAccessibility/ConstructiveRecursiveEmergence.lean
lake env lean CumulativeAccessibility/ActiveHistory.lean
lake env lean CumulativeAccessibility/DynamicVortex.lean
lake env lean CumulativeAccessibility/DynamicVortexWitness.lean
\`\`\`

### Organizational depth

\`\`\`bash
cd verification/organizational-depth
lake update
lake exe cache get
lake build
lake env lean OrganizationalDepth.lean
lake env lean OperationalBridge.lean
lake env lean PackingDepth.lean
lake env lean MaintenanceDynamicsEndToEnd.lean
\`\`\`

For each theory-surface source, inspect the printed axiom dependencies and reject
a result if it depends on \`sorryAx\`.

---

## Full repository verification

The workflow

\`\`\`text
.github/workflows/full-theory-proof-check.yml
\`\`\`

is the meta-verification surface for the current theory. It builds the major
Lean packages and runs selected source-level axiom audits.

Package-specific workflows remain authoritative for their additional numerical
and paper-specific reproducibility checks.

---

## Where to review first

For the v20 peer-review theory:

1. `CumulativeAccessibility/RetainedOrganizationCore.lean` — matched retain/ablate paid-transfer core.
2. `CumulativeAccessibility/TransitionAccessibility.lean` — weighted kernels, induced accessibility, necessary kernel advantage, sufficient route-saving condition, and core bridge.
3. `CumulativeAccessibility/EmergentAssemblyBarrier.lean` — abstract emergence financing barrier.
4. `CumulativeAccessibility/TransitionMediatedEmergence.lean` — mechanistic emergence specialization and countermodels.
5. `CumulativeAccessibility/GenerativeLeverage.lean` — bounded reuse, resource-normalized leverage, and finite-budget retention no-go.
6. `CumulativeAccessibility/VerificationSurface.lean` — explicit advertised-result axiom audit.

The v17 recursive-emergence modules remain historical/supporting layers and compatibility libraries.
4. `CumulativeAccessibility/LocalEmergenceReproduction.lean` — moving-envelope correction and calibrated local certificate.
5. `CumulativeAccessibility/EndogenousEnvelopePromotion.lean` — essential-parent, finite-admission, promotion-driven successor route.
6. `CumulativeAccessibility/VerificationSurface.lean` — advertised axiom audit.

For the broader v16 resource/maintenance integration, then inspect `DynamicVortex.lean`, `DynamicVortexWitness.lean`, and the supporting maintenance/response modules.

The globally finite `EvolutionByEmergenceCore.lean` remains part of the dependency history and finite diagnostic surface; it is not the canonical v17 open-ended certificate.

## Reproduce the checks

The principal packages use **`leanprover/lean4:v4.33.0`**. Start each check from the repository root.

**EbE core**

The commands below print the statements and axioms of the 96 results behind [CORE.md](../CORE.md). The [package guide](../formalization/ebe-core/README.md) also explains how to use them as a Lean dependency.

```bash
cd formalization/ebe-core
lake update
lake exe cache get
lake build EbECore
lake env lean EbECore.lean
```

**Cumulative accessibility**

```bash
cd formalization/cumulative-accessibility
lake update
lake exe cache get
lake build CumulativeAccessibility.AuditAll CumulativeAccessibility.VerificationSurface
lake env lean CumulativeAccessibility/VerificationSurface.lean
```

**Anchored Correctability**

```bash
cd research/anchored-correctability/lean
lake build
```

The audit files in `lean/AnchoredEvolution/` list the declarations checked for each topic. CI verifies the counts and rejects `sorryAx`.

| Audit | Declarations checked |
|---|---:|
| `Audit.lean` | 227 |
| `AnchorSafetyAudit.lean` | 16 |
| `SelfModelAudit.lean` | 11 |
| `GlobalLayerAudit.lean` | 4 |
| `SharedLayerDynamicsAudit.lean` | 11 |
| `CorrectionTransitionAudit.lean` | 16 |
| [`SCAPTransmissionAudit.lean`](../research/anchored-correctability/lean/AnchoredEvolution/SCAPTransmissionAudit.lean) · [Handover checks](../research/anchored-correctability/SCAP_CHECKS.md) | 82 |

Within the 16-result **Anchor-Safety** audit, 15 results are axiom-free; `anchorSafe_iff_cuts_separated` uses classical logic in one direction. Other older formal surfaces have their own explicit axiom reports; machine checking proves implications under stated premises, not empirical truth.

Two further packages have their own checks. Each command runs in a Bash subshell.

| Package | Command |
| --- | --- |
| [Cumulative Reproduction Model](../research/cumulative-reproduction/) | `(cd research/cumulative-reproduction/lean && lean CumulativeReproduction.lean)` |
| [SCAP Seed](../scap-seed/) | `(cd scap-seed && scripts/verify.sh)` |

The seed audits **184 headline results**. The integrated release matrix is [.github/workflows/v21-integration-check.yml](../.github/workflows/v21-integration-check.yml); the deep package has its own [anchored-correctability workflow](../.github/workflows/anchored-correctability-check.yml).
