**Adversarial review of Evolution-by-Emergence PR #159**

**Recommendation: request changes before merging.** The chapter assembles several valid mathematical results, but the proposed synthesis is stronger than those results. Some statements labelled “Known” fail on small counterexamples. Correcting the qualifications would materially change the chapter's central sentence, its interpretation of reciprocity, and its proposed experiments.

| Review detail | Value |
| --- | --- |
| PR | [#159 — Book: Chapter 14, primes, reciprocity and the Riemann hypothesis](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/159) |
| Reviewed head | `0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7` |
| Base | `7911ad0ad8f5a58ebad8d6587a37b537feffbc5b` |
| Review date | 5 December 2026 |
| Scope | The complete four-file diff, the chapter's mathematical and empirical claims, relevant repository context, selected primary sources, and small reproducible counterexamples |
| Findings | Three high-priority findings (P1), seven medium-priority findings (P2) |
| Repository action | Read-only review; no review comment, commit, or merge submitted |

P1 means a central inference needs correction before this chapter can be presented as a mathematical foundation. P2 means a substantive claim, source statement, or proposed test needs correction. These priorities concern this manuscript; no new Lean theorem is introduced by this PR.

| ID | Priority | Finding | Main chapter lines |
| --- | --- | --- | --- |
| R1 | P1 | Symmetry plus self-limitation does not guarantee stability | 64–72, 162–174 |
| R2 | P1 | Two-way links, symmetric weights, and non-oscillatory dynamics are different conditions | 44–54, 66, 116 |
| R3 | P1 | The empirical programme treats agreement and information spread as evidence of learning | 168, 187–192 |
| R4 | P2 | Stability and efficiency are not automatically inherited across scale | 93–100, 170 |
| R5 | P2 | The prime-size comparison does not isolate a prime effect beyond coprimality and size | 183–189 |
| R6 | P2 | Ramanujan graphs are given unqualified mixing and resilience guarantees | 50, 77–81, 169 |
| R7 | P2 | The random-matrix examples do not establish reciprocity as a universality mechanism | 121–130, 171 |
| R8 | P2 | The prediction about the proof lacks a discriminating success criterion | 145–149, 201 |
| R9 | P2 | The dated account of the RH proof omits available exposition and later verification | 137–139; DIALOGUE 1481 |
| R10 | P2 | The epidemic threshold loses the model assumptions and the transmission/recovery ratio | 49, 166 |

**R1. [P1] Replace the qualitative stability rule with an actual stability condition.**

Location: [Chapter_14.tex, lines 64–72](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L64-L72), repeated as mathematics in [lines 162–174](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L162-L174).

The chapter corrects “reciprocity alone” by adding self-limitation, but this correction is still insufficient. Consider the continuous-time linear system

$$
\dot x=Jx,\qquad J=\begin{pmatrix}-1&2\\2&-1\end{pmatrix}.
$$

Interactions are exactly symmetric and positive. Each variable has a negative self-effect. Nevertheless, the eigenvalues are $1$ and $-3$. Starting at $(1,1)$ gives $x(t)=e^t(1,1)$: the mutual feedback overwhelms the brake. The coupling coefficients themselves are constant and bounded.

Even interpreting self-limitation as bounded trajectories does not establish a stable equilibrium: $\dot x=-x+2\tanh(y)$, $\dot y=-y+2\tanh(x)$ has an invariant square $[-2,2]^2$, yet its equilibrium at the origin has this same unstable Jacobian. The manuscript needs to distinguish boundedness, equilibrium stability, convergence, and persistence.

For $J=A-D$ with real symmetric $A$ and diagonal damping $D$, the relevant strict condition is $D-A\succ0$. With uniform damping $D=dI$, it is $d>\lambda_{\max}(A)$. Merely requiring $d>0$ does not suffice. The cited ecology paper already models negative diagonal entries and makes stability depend on interaction strength relative to damping; it does not supply the chapter's qualitative guarantee [S1].

Pairwise symmetry is also unnecessary for agreement under suitable dynamics: a directed three-cycle with an update $W=(I+P)/2$, where $P$ cyclically permutes the nodes, converges to the average. Its two disagreement eigenvalues have magnitude $1/2$. This challenges necessity of *pairwise symmetric coupling*, not the broader EbE idea that a process depends on maintained return paths.

**Required correction:** specify the dynamical model and a quantitative damping condition. Remove the claim that these two qualitative properties are “the structural condition” for stability, connectivity, and efficiency. Symmetry and damping also allow disconnected networks; connectivity needs its own assumption.

**R2. [P1] Define the matrix before transferring the symmetry theorem to people and ecosystems.**

Location: [lines 44–54](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L44-L54), [line 66](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L66), and [line 116](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L116).

The opening statement is correct for an unweighted adjacency matrix. For weighted influence or ecological interaction matrices, two-way support means only that a nonzero entry has a nonzero reverse entry. Symmetry requires equality of those entries, including their signs and magnitudes.

For example,

$$
B=\begin{pmatrix}0&2&1\\1&0&2\\2&1&0\end{pmatrix}
$$

has a positive link in both directions between every pair. Its eigenvalues are $3$ and $-3/2\pm i\sqrt3/2$. Hence ordinary two-way communication does not imply the real spectrum used in the argument. Subtracting $4I$ gives a stable system with decaying oscillatory modes.

There is a second missing condition: real eigenvalues do not rule out oscillation in discrete time. The symmetric stochastic matrix

$$W=\begin{pmatrix}0&1\\1&0\end{pmatrix}$$

alternates $(1,0)$ and $(0,1)$ forever. This example does not refute sufficiently small, positive averaging steps; it shows why that qualification must be stated rather than replacing it with a general claim that symmetry prevents oscillation.

An appropriate positive result is: fixed, connected, nonnegative undirected coupling with $\dot x=-Lx$ converges to consensus. For the discrete update $I-hL$, disagreement contracts when $0<h<2/\lambda_{\max}(L)$; preserving convex averaging requires additional bounds on the weights. Directed consensus results also exist [S2].

**Required correction:** distinguish adjacency $A$, transition/update matrix $W$, Laplacian $L$, and Jacobian $J$. State which one governs each result. A binary ecological interaction dataset cannot, by itself, reveal the self-regulation strengths and local derivatives needed for stability analysis; those need measurement or a fitted dynamical model.

**R3. [P1] Measure accuracy and correction separately from consensus.**

Location: [line 168](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L168) and [lines 187–192](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L187-L192).

The proposed measurements primarily concern information reaching everyone, shared estimates, convergence, and subgroup formation. These can establish transmission or agreement, but they cannot establish that the group learns about an external reality. The organizational claim at line 192 calls its outcome learning without specifying how correctness is measured.

A complete, symmetric averaging network starting with every belief equal to 1 stays at 1 forever. If the true answer is 0, disagreement is zero and squared error is one. Faster mixing can spread a shared mistake more quickly. This limitation also applies to a prime-sized, connected network.

This is especially consequential within this repository. [CORE.md, line 9](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/CORE.md#L9) requires tests against evidence not fixed by the claims being tested. [CORE.md, line 81](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/CORE.md#L81) explicitly distinguishes correction from conformity and preserves independent correction routes. The new chapter should carry those distinctions into its experiments.

**Required correction:** retain consensus speed as a transmission outcome, and add an independently determined target, accuracy/calibration, and recovery after misleading evidence. Include trials where an initially correct minority must resist a mistaken majority. Match communication time, message volume, opportunity to respond, and task information between conditions; counting one two-way tie and one one-way tie as the same resource does not achieve that control. Predefine what observations would count against each prediction. No critique of the repository's ethical derivation is required to make these corrections.

**R4. [P2] Product identities do not establish a general rule of stability across scale.**

Location: [lines 93–100](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L93-L100) and [line 170](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L170).

The adjacency-spectrum sum for a Cartesian product is correct. It preserves symmetry, but it does not determine what happens to damping or to interaction budgets.

Take $A=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. Each component with generator $A-1.5I$ is stable, with eigenvalues $-0.5,-2.5$. The Cartesian-product adjacency is $A\otimes I+I\otimes A$. Keeping the same per-node damping of 1.5 gives a largest eigenvalue of $+0.5$, so the combined system is unstable.

There is a valid inheritance theorem if the *full generators* are combined as a Kronecker sum. That construction adds the damping contributions too: in this example the product damping becomes 3 and the largest eigenvalue becomes $-1$. These are different assembly rules.

Efficiency also requires a normalization. For the $m$-dimensional hypercube, a Cartesian power of a reciprocal two-node graph, the normalized Laplacian gap is $2/m$. It decreases with scale despite complete symmetry and connectivity. Zig-zag products and selected 2-lifts provide useful special constructions [S3, S4]; they do not prove that arbitrary nested departments inherit their properties.

**Required correction:** state what assembly operation, damping scaling, and communication budget are assumed. Separate preservation of symmetry, stability of a full generator, and bounds on normalized mixing rates. Present liaison rotation as an experimental design proposal with a specified schedule.

**R5. [P2] The proposed prime-size test confounds the theorem, group size, and efficiency.**

Location: [lines 183–189](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L183-L189), with the practical extension at [line 98](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L98).

The component count $\gcd(n,k)$ is correct. But when $\gcd(n,k)=1$, every single-step undirected ring is isomorphic to the ordinary cycle $C_n$: relabel node $j$ as $jk\bmod n$. All coprime steps therefore have exactly the same unweighted spectrum, including when $n$ is composite.

The continuous-time consensus rate for this cycle is governed by

$$\lambda_2(L)=2-2\cos(2\pi/n).$$

| Network | Components | Laplacian gap |
| --- | ---: | ---: |
| $n=12,k=1$ | 1 | 0.2679491924 |
| $n=12,k=5$ | 1 | 0.2679491924 |
| $n=12,k=4$ | 4 | 0 |
| $n=13,k=1$ | 1 | 0.2290879487 |
| $n=13,k=4$ | 1 | 0.2290879487 |

Thus, at step 1 the composite group converges faster in this model. At step 4, the prime group wins connectivity by the already-stated gcd theorem. Neither comparison establishes an additional prime-specific efficiency mechanism.

There is a defensible prime advantage: robustness to an *unspecified nonzero step*. Every such step is coprime for prime $n$. For a uniformly sampled step on a composite ring, the probability of connectivity is $\varphi(n)/(n-1)$. Once the designer deliberately chooses a coprime step, primality is unnecessary for that guarantee.

**Required correction:** define whether the estimand is robustness to step selection, robustness to missed meetings, or learning under a controlled topology. Include composite/coprime controls and multiple sizes. Compare noisy outcomes with the exact no-noise prediction for each topology. Specify whether the rotation moves people or information: a static edge $i\leftrightarrow i+k$ does not itself rotate a person's partners.

**R6. [P2] Qualify the efficiency and failure-resilience claims for Ramanujan graphs.**

Location: [line 50](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L50), [lines 77–81](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L77-L81), and [line 169](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L169).

The Ramanujan eigenvalue condition is meaningful and worth retaining. Its optimality concerns an asymptotic spectral benchmark for fixed-degree families, rather than a universal optimum for every finite communication task [S4].

An important omitted case is bipartiteness, which the chapter explicitly invokes in its construction examples. $K_{3,3}$ is Ramanujan: its adjacency eigenvalues are $3,-3,0,0,0,0$, with both $\pm3$ classified as trivial. Nevertheless, an ordinary discrete-time random walk alternates between its two sides and never converges to stationarity. Starting at a vertex, total-variation distance from uniform is $1/2$ at every time after the first step. A lazy walk or continuous-time diffusion repairs this particular problem.

Likewise, an unqualified largest-minus-second-largest adjacency gap is not the general mixing criterion. For reversible discrete-time chains, negative eigenvalues matter; after excluding the stationary mode one normally needs an absolute-eigenvalue condition, with the transition matrix and periodicity specified.

Edge-failure resilience needs a failure model and a bound. Removing all three edges incident to a vertex disconnects $K_{3,3}$ despite its Ramanujan property.

**Required correction:** name the process, normalization, degree range, and treatment of the bipartite eigenvalue. Replace the unbounded failure guarantee with an appropriate cut/expansion statement. Keep the Ihara equivalence, but define primitive cycles up to cyclic shift with no backtracking, including across the closing point, and identify the nontrivial poles [S5].

**R7. [P2] The universality examples do not identify reciprocity as their cause.**

Location: [lines 121–130](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L121-L130) and [line 171](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L171).

Similar spacing distributions across selected systems are evidence for a statistical analogy. They do not prove that chaos plus reciprocity necessarily produces those distributions, or that observing the distributions identifies symmetric interpersonal influence.

The bus paper itself distinguishes orthogonal and unitary ensembles according to symmetry assumptions. Its described feedback is that a driver learns when the preceding bus passed a checkpoint and adjusts speed. It does not demonstrate a symmetric pairwise interaction matrix [S6]. More generally, symmetry alone does not determine spectral spacing: a diagonal random real matrix is symmetric but its eigenvalues can simply be independent draws. The further claim about chaos needs its own specified dynamical class and assumptions.

**Required correction:** describe the bus and zeta examples as particular statistical correspondences, with their evidential status. Remove the universal rule from the “Known” list. Do not equate GUE statistics, Hermiticity, real symmetric coupling, and behavioral reciprocity. A real-symmetric random-matrix model is ordinarily associated with the orthogonal class, not automatically the unitary class.

**R8. [P2] Make the proof prediction discriminate between possible explanations.**

Location: [lines 145–149](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L145-L149) and [line 201](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L201).

The proposed success criterion accepts a self-adjoint structure, a unitary structure, or a symmetry at the core of the proof. These are different mathematical conditions, and “at the core” has no decision rule. An estimate can itself be proved using symmetry, so the proposed alternative of a technical estimate is not disjoint.

Self-adjoint matrices have real spectra; unitary matrices generally have eigenvalues on the unit circle. The unitary real matrix $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ has eigenvalues $\pm i$. A proof using a unitary group therefore does not, by that fact alone, give the self-adjoint spectral correspondence proposed in the chapter.

Nor does reflection symmetry force zeros onto its fixed line. The polynomial $f(s)=(s-1/2)^2-1/16$ satisfies $f(1-s)=f(s)$ but has zeros at $1/4$ and $3/4$.

**Required correction:** specify an observable mathematical object and its required role, and define a failure case in advance. A stronger, discriminating prediction might require an independently constructed self-adjoint operator together with a proved correspondence between its spectrum and zeta-zero ordinates. Merely encountering symmetry, a Gram matrix, or a unitary group should not automatically count as confirmation. Because exposition already exists (R9), describe a revised criterion honestly as a test developed with that information available.

**R9. [P2] Update the account explicitly dated 5 December 2026.**

Location: [lines 137–139](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L137-L139) and [DIALOGUE.md, line 1481](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/DIALOGUE.md#L1481).

The announcement itself is supported by primary sources: the Lean FRO/Mathlib statement dated 21 November certifies RH, and Clay's 4 December statement discusses the announcement [S7, S8]. This review does not dispute those reports or independently re-verify the large formal proof.

However, the categorical claim that no human-readable account has been published is inaccurate. Michael Rubinstein hosts expository guides that explicitly acknowledge unproved or outlined inputs. The outline PDF retrieved for this review is version 1.5.7, dated 29 November. Its existence does not imply a complete, independently checked prose proof, but it is enough to require more precise wording [S9].

Also distinguish the historical scope of the 21 November joint statement from later verification. Andrew Sutherland's dated verification page reports checks of both RH and GRH for Dirichlet L-functions [S10]. D56's unqualified description of the generalised claim as uncertified is therefore outdated. Do not expand this to every possible meaning of generalised or extended RH.

**Required correction:** cite the joint statement directly, acknowledge the available incomplete exposition, and update the status of the specifically verified Dirichlet claims. Use explicit dates and scope throughout.

**R10. [P2] Restore the assumptions behind the epidemic threshold.**

Location: [line 49](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L49) and the generalization at [line 166](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/0d923d63e1ccd2d15f3bd00fbb90d0ba61a5a2d7/Chapters/Chapter_14.tex#L166).

Chakrabarti et al. specify a susceptible–infected–susceptible process on a connected undirected network, uniform transmission and recovery parameters, and a nonlinear dynamical approximation. Their threshold compares the effective rate $\beta/\delta$ with $1/\lambda_1(A)$. The paper explicitly distinguishes its point-estimate approach from exact bounds [S11].

An adjacency matrix alone cannot decide invasion without the disease process and rates. In a continuous-time node-level SIS approximation the disease-free linearization is $\beta A-\delta I$; its leading eigenvalue is $\beta\lambda_1(A)-\delta$. Different recovery rates can give opposite predictions on the same contact graph.

**Required correction:** introduce the example as a result for the specified SIS approximation, define $\beta/\delta$, and avoid presenting it as a universal threshold for epidemics on contact networks.

**What survives the review.**

The gcd component theorem is correct. Its prime-order consequence under the specified cyclic rule is correct. Real symmetric matrices have real spectra. The Cartesian adjacency spectrum identity is correct. The Ramanujan/Ihara relationship is a real and useful bridge. Special expander constructions show how particular spectral properties can be maintained as size increases. The chapter also rightly separates the classical RH announcement from a new theorem about human networks.

The conceptual bridge remains worth developing. Its current form bundles results about different objects: integer primes, Cartesian-prime graphs, primitive cycles, adjacency spectra, dynamical stability, agreement, and statistical universality. Each bridge needs an explicit mapping and preserved assumptions. Common vocabulary cannot do that work by itself.

A defensible replacement for the central sentence would be:

> In specified network models, symmetry constrains spectra, damping controls instability, and topology constrains communication. Coprimality can prevent fragmentation under a uniform cyclic rule, while selected graph constructions preserve useful spectral properties at larger sizes. Whether these properties improve collective learning depends additionally on evidence quality, independent correction, dynamics, and resource constraints.

**Minimum revision before merge.**

1. Replace the central sufficient/necessary stability claim and carry its assumptions into D56 and the release-note description.
2. Add a short table identifying the operator and model used for each spectral claim.
3. Separate consensus, accuracy, persistence, robustness, and efficiency in the proposed tests.
4. Reframe the prime comparison around coprimality and a predefined noise mechanism.
5. Narrow the universality and RH prediction passages, and update the dated sources.
6. Recheck every “Known” sentence against a precise theorem statement or an explicitly scoped observation.

**Verification and limits.**

The included `pr159_counterexamples.py` uses Python and NumPy, makes no network requests, and prints its results as JSON. It passed all assertions. It covers ten witness families, including all 780 choices of $2\le n\le40$ and $1\le k<n$ for the gcd component count and the coprime-cycle isomorphism. The numerical results corroborate the explicit algebra above; they are not empirical tests of organizations or ecosystems.

All ten GitHub check runs returned for the reviewed head were successful. The two workflows inspected run existing formal surfaces, simulations, and metadata checks; they do not validate the new prose theorems. No new Lean module is part of this diff. The head was checked again and remained unchanged during the review.

An independent standalone chapter compilation was attempted using the repository preamble. It stopped before processing the chapter because this environment's TeX installation lacks `pdflatex.fmt`. Therefore this review does not independently confirm the PR's compilation claim. The PR reports that the full book already fails on an undefined `principle` environment; the preamble and existing Chapter 8.5 are consistent with that report. This was not treated as a newly introduced defect.

The source checks below concern the claims challenged here. This is not a full literature audit of every bibliography item, a formal audit of the announced RH proof, or a review of the entire EbE theory. In particular, the original Turner paper was not accessible for full-text verification through the available route. The cyclic arithmetic used in this review is independently checkable.

**Primary sources consulted for these findings.**

- **S1.** Allesina and Tang, *Stability Criteria for Complex Ecosystems*, [full preprint](https://arxiv.org/pdf/1105.2071). Checked the community-matrix definition, negative diagonal, and stability criterion on pages 1–2. Used for R1–R2.
- **S2.** Olfati-Saber and Murray, *Consensus Problems in Networks of Agents with Switching Topology and Time-Delays*, [author-hosted preprint](https://www.cds.caltech.edu/~murray/preprints/om04-tac.pdf). Checked the directed average-consensus theorem and its conditions, especially Theorem 4. Used for R1–R2.
- **S3.** Reingold, Vadhan and Wigderson, *Entropy Waves, the Zig-Zag Graph Product, and New Constant-Degree Expanders and Extractors*, [author-hosted preprint](https://www.math.ias.edu/~avi/PUBLICATIONS/ReingoldVaWi2000.pdf). Checked the construction scope and conditions around Theorem 3.2; mathematical text extraction is imperfect. Used only for the restricted construction claim in R4.
- **S4.** Marcus, Spielman and Srivastava, *Interlacing Families I: Bipartite Ramanujan Graphs of All Degrees*, [full preprint](https://arxiv.org/pdf/1304.4132). Checked Sections 2.1–2.2: trivial eigenvalues, asymptotic bound, and selected 2-lifts. Used for R4 and R6.
- **S5.** Huang, *Ihara Zeta Function, Coefficients of Maclaurin Series, and Ramanujan Graphs*, [full paper](https://arxiv.org/pdf/1905.13485). Checked the definitions and determinant formula in Sections 1–2. This verifies the equivalence as used in later research; it is not an independent audit of the historical attribution to Sunada.
- **S6.** Krbalek and Seba, *The Statistical Properties of the City Transport in Cuernavaca (Mexico) and Random Matrix Ensembles*, [full paper](https://arxiv.org/pdf/nlin/0001015). Checked pages 1–2, including ensemble distinctions and the driver's feedback mechanism. Used for R7.
- **S7.** Lean FRO and Mathlib Initiative, [joint statement, 21 November 2026](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/). Read directly. Used for R9.
- **S8.** Clay Mathematics Institute, [Millennium Prize Problems Update, 4 December 2026](https://www.claymath.org/news/millennium-prize-problems-update/). Read directly. Used for R9. Alpoge's [announcement note](https://alpo.ge/remark.pdf) was also inspected for the stated method and planned exposition.
- **S9.** Michael Rubinstein, [exposition and verification page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) and [outline PDF](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf). Read the status descriptions and opening outline; PDF version 1.5.7 dated 29 November was retrieved. The landing page's version/page-count description lags the PDF. Used for the existence and limited completeness of exposition in R9, not as a claim to have audited its mathematical proof.
- **S10.** Andrew Sutherland, [verification of the shorter RH and Dirichlet-GRH development](https://math.mit.edu/~drew/shortgrh/), page dated 27 November 2026. Checked the summary, theorem scope, and verification table. Used for R9; these are reported checks, not checks rerun in this review.
- **S11.** Chakrabarti et al., *Epidemic Thresholds in Real Networks*, [full published paper](https://www.cs.upc.edu/~csn/bib/EpidemicthresholdsRealNetworks.pdf). Checked Sections 2.3–3 and 4, including parameters, approximation assumptions, and threshold definition. Used for R10.
