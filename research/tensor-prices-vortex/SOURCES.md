# Sources and verification scope

Read on 8 December 2026. This is a source audit for the brief, not an independent
verification of the upstream preprint or its companion results. No novelty is
claimed for the results in this folder.

## Pinned primary source

OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 November
2026 edition, repository commit
`231fff3d84657fd4e36282e32c099d048bbe6b68`.

- [Paper and source directory](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026).
- [PDF](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf).

The following LaTeX source passages were read directly in a checkout at this
commit, rather than inferred from the README or a search summary. Use the source
labels below to locate statements even if PDF numbering changes.

| Source file | Passages read | What is used here |
|---|---|---|
| [main.tex](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/main.tex) and [intro.tex](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) | Abstract, full introduction and proof outline; `thm:main` | Theorem 1.1's exact scope, compatibility, diagonal and wire evaluations, conditional role of the existence of spectral flats. |
| [prices.tex](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex) | The calculus of prices, through the field-comparison lemma (source lines 1–270) | Restriction direction; tensor product and direct sum; grouping and trivial slots; zero price for nonzero local tensors; contraction bound `eq:span-price`; relocation `eq:move`; ordinary-sum bound; strict comparison requires all spectral points and concerns powers. |
| [ew.tex](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex) | Entire file, including the copying and mean-width arguments | `lem:submod` bounds a **difference of tensor prices**. Its proof supplies an extra diagonal, returns another, and passes to powers/degenerations. `thm:flatlaw` and the final paragraphs give equality on convex hulls and half the planar perimeter. They do not give a free finite restriction to a new party. |
| [hilbert.tex](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/hilbert.tex) | Entire file | `thm:hilbert` and its stated dependency on flats of every finite dimension; homogeneity and isometry invariance of the chosen system. No organizational dynamics follows from these properties. |
| [README.md](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md) | Entire file | The described Lean scope assumes a convex Euclidean chart with jointly convex diagonal prices. This execution does not expand that claim. |

The full existence proof in the remaining sections, the companion papers, and
the Lean development have **not** been audited or compiled here. Accordingly,
the exact Euclidean-price calculations are conditional applications of the
preprint's stated result. The rank obstruction in NOTE.md has its own elementary
proof and does not rely on the preprint's existence proof. No claim is made here
about the truth of the matrix-multiplication headline or its applicability to H5.

## Earlier work checked

- Avi Wigderson and Jeroen Zuiddam, [*Asymptotic spectra: Theory, applications and
  extensions*, author-hosted draft, 24 October 2023](https://www.math.ias.edu/~avi/PUBLICATIONS/WigdersonZu_Final_Draft_Oct2023.pdf):
  Example 3.37 (printed p. 44) identifies flattening ranks as spectral points;
  Remark 12.10 (printed pp. 114–115) states restrictions via local linear maps;
  the duality passage in the proof of Theorem 4.16 (printed p. 57) compares
  **every** spectral point for the asymptotic preorder. These passages were read
  in the original PDF. They support treating one Euclidean price as a necessary
  test, not a complete finite conversion criterion. This is established tensor
  resource accounting, not an EbE novelty claim.
- David Bryant and Paul F. Tupper, *Diversities and the Geometry of Hypergraphs*,
  DMTCS 16:2 (2014), [full publisher PDF](https://dmtcs.episciences.org/en/articles/2080/download):
  section 2.1, example 10, pp. 5–6, defines mean-width diversity normalized to
  induce Euclidean distance on pairs; Proposition 7, p. 9, gives its L1 embedding.
  Both passages were read. The set-valued geometric measure therefore predates
  this preprint. This source is not evidence that shared labels are an adequate
  model of an epistemic commons.

This is a targeted source check, not an exhaustive audit of applications to
agent networks. The absence of such an application has not been established.

## Repository sources read

- The brief at `f81757df0ecae64707d33db4382faf266ffec344` (PR #166).
- [Network-vortex README](../network-vortex-theory/README.md),
  [WORKING_THEORY.md](../network-vortex-theory/WORKING_THEORY.md) sections 1–11,
  and the full [theorem notes](../network-vortex-theory/theorem-notes/README.md).
- [PaidReuseHierarchy.lean](../../formalization/cumulative-accessibility/CumulativeAccessibility/PaidReuseHierarchy.lean),
  especially `retainedReuseCost_lt_inlineCost_iff`: the cost identity is already
  formalized. No duplicate Lean module is added.
- The current front-door documents, D62 and the working agreements in
  [CLAUDE.md](../../CLAUDE.md), plus the
  [response to the learning-verbs audit](../../verification/audits/2026-11-11-learning-verbs/RESPONSE.md).

## Correction to the proposed bridge

The brief's statement that an interior copy has zero additional **price** agrees
with the passages checked. The attempted extra step, treating this increment as
the actual reference cost r, does not. NOTE.md gives a finite counterexample.
This changes the interpretation proposed in H3, not the paper's inequality.
