# Evidence, antecedents and limits

13 December 2026. Targeted reading of primary results and methods. This is neither a systematic literature audit nor a replication of the source papers. The graph calculation is self-contained. No conclusion in the timing proof depends on the correctness of a recent mathematical preprint.

## What led to the test

| Source and part inspected | Useful distinction |
|---|---|
| [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), Theorem 1.1, Proposition 5.2 and Theorem 5.3 | A shared label has a geometric price. A price increment is a bound on a construction under specified operations. [The starting calculation](TARGET.md) also has a cut proof. |
| [Paths, trees and grids separate Valiant’s hierarchy](https://github.com/openai/math/blob/main/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/intro.tex), introduction and Theorem 1.1 | In its binary-tree example, a circuit can reuse computed subtree contributions. That is reuse within a computation. A lower bound between computation classes does not pay for discovery or retention across problems. |
| [Arithmetic tensor geometry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L303-L334), triangle example | Every bipartition can have matching rank while the shared-index valuations separate. One summary of a state can miss its uses. |
| [Lenski, Ofria, Pennock and Adami (2003)](https://cse.msu.edu/~ofria/pubs/2003LenskiEtAl.pdf), *The evolutionary origin of complex features*, pp. 142–143, [DOI](https://doi.org/10.1038/nature01568) | In the digital experiments, 23 of 50 populations acquired the target logic function with rewards for intermediate functions. Zero of 50 did so with only the target rewarded, despite testing more genotypes on average. No one intermediate function was obligatory. This motivates allowing alternative routes. Rewarding intermediate functions also changes selection. This is not a measurement of the two funding mechanisms here. |
| [Bhattacharyya, Zwicker and Alim (2023)](https://doi.org/10.1103/PhysRevE.107.034407), *Memory capacity of adaptive flow networks*, model and Eq. 4 | In a numerical network with a material constraint, dissipation on reapplying a load at a trained location measures memory. Here there is a paid construction job, no fixed material sum, and a planner. The paper does not supply the commissioning law. |
| [Wang et al. (2024)](https://proceedings.iclr.cc/paper_files/paper/2024/hash/85dca46374dc0f27b4bb5f265b3d17f0-Abstract-Conference.html) and [Berlot-Attwell et al. (2026)](https://aclanthology.org/2026.eacl-long.163/), abstracts and evaluation discussion | A growing stock of verified lemmas and better scores can coexist without evidence of direct reuse, and budgets matter. We compare against competitors allowed to change strategy. This network has no theorem discovery. |

## Existing results to compare before claiming anything new

- [Li, Patterson, Yi and Zhang, *Maximizing the Number of Spanning Trees in a Connected Graph*](https://arxiv.org/pdf/1804.02785), especially §3 and Lemma 3.1. The factor for adding a weighted edge, the effective-resistance identity and submodularity of log tree counts are established mathematics. In that work the tree count is an objective. Here its logarithm appears inside a **chosen** accounting for commissioning work.
- [Spielman, *Spectral and Algebraic Graph Theory*](https://cs-www.cs.yale.edu/homes/spielman/sagt/sagt.pdf), draft, chapter 13, for spanning trees and the matrix-tree theorem. The rank-one inverse identity and quadratic minimization used here can also be verified directly.
- [Lo and Szeto (2009), *Time-dependent transport network design under cost-recovery*](https://hub.hku.hk/handle/10722/91212), institutional abstract. Investment timing, revenue, funding and gradual expansion are established transport design questions. This source alone cannot settle priority for any of the present constructions.
- The inverse-time integral and the upper-sum error comparison in [the theorem](THEOREM.md) use elementary calculus. The general concern about endogenous constraints already appears in [Busseniers and Bergerot, *Autonomous Change*](https://doi.org/10.1002/sres.70010), abstract. Here neither the set of allowable operations nor the controller evolves.

## Relation to the repository

- [The working theory, §§8–11 and 19](../network-vortex-theory/WORKING_THEORY.md) and [the Lean composition](../../formalization/cumulative-accessibility/CumulativeAccessibility/DynamicVortex.lean) set the conceptual target. Paid additional reach is a distinct question from persistent updating. This study does not modify or certify that formalization.
- [#160](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/160) concerns loop formation and hysteresis. The current program optimizes installation and timing. It does not show spontaneous formation or hysteresis.
- [#167](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/167), [#169](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/169), [#170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/170), [#171](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/171) and [#173](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/173) motivate separating an accounting gain, a useful retained resource, the discovery of a new method and reinvestment. This branch neither reruns those studies nor changes their verdicts.

An external reader should check the charging law, the timing theorem, the reduction over cross-links and the numerical lower bound independently. For a priority review, also search staged capital accumulation, time-optimal investment, energy-constrained network design and optimal partitions. No such broad audit has been completed.

## Follow-up prompted by the review

Hiroyuki Tasaki, [*Convergence rates of approximate sums of Riemann integrals*](https://doi.org/10.1016/j.jat.2008.10.005), Journal of Approximation Theory 161 (2009), 477–490. [Theorem 1.2 on page 478](https://tsukuba.repo.nii.ac.jp/record/18653/files/JAT_161-2.pdf#page=2) gives the leading error for optimal lower sums of a continuously differentiable function. Apply it to $-f$, with $f=1/r$ in [the timing calculation](THEOREM.md). Maximizing the lower sum of $-f$ minimizes the upper sum of $f$. Consequently in the smooth example

$$
\lim_{m\to\infty}m(T_m-T_*)=\tfrac12\left(\int_K^W\sqrt{|f'(w)|}\,dw\right)^2.
$$

This places the inverse dependence on the number of stages within an established and sharper mathematical result. It does not derive the graph's cost law, identify its efficient configurations or justify a claim of priority for the financing reduction. This targeted check is separate from the broader literature audit called for above.
