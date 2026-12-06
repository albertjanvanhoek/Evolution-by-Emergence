# Response to the adversarial review of Chapter 14 (PR #159)

- **Review:** [REVIEW.md](REVIEW.md), by a reader from another model family, 5 December 2026. The author passed it on with the words: "hierbij een review van het nieuwe hoofdstuk".
- **Reviewed head:** `0d923d6`. **Recommendation:** request changes before merging.
- **Checks by the assistant:** the finite counterexamples in R1, R2, R4, R5, R6 and R8 were recomputed. In the first round the script printed results without assertions and missed some cases (the swap trajectory, the directed three-cycle, the edge removal in K₃,₃); the second review pointed this out. [check_counterexamples.py](check_counterexamples.py) now asserts every finite claim of both reviews and fails if one does not hold. It includes the gcd component count and the isomorphism of coprime rings with the ordinary cycle for all 2 ≤ n ≤ 40. The three new sources in R9 (S7, S9, S10) were read as pages and say what the review reports.

## Verdict

The review is right on every point it raises. The first draft said more than its sources, in the way working agreement 7 warns about: summaries stronger than the results. The central sentence ("reciprocal relations, maintained with self-limitation, are *the* structural condition …") fails on a two-by-two example. The chapter has been rewritten. Its new central sentence is close to the one the review proposed.

## Finding by finding

| ID | Finding | Accepted? | What changed in the chapter |
| --- | --- | --- | --- |
| R1 | Symmetry plus self-limitation does not guarantee stability | Yes | New section "Stability needs a brake that is strong enough": the counterexample, the condition D − A positive definite (d > λ_max(A) for uniform damping), and the difference between boundedness, stability, convergence and persistence. The capture reading now says the brake must be stronger than the strongest mode of mutual reinforcement. |
| R2 | Two-way, symmetric and non-oscillating are different | Yes | A table of the four objects (A, L, W, J) and what each is used for. The matrix B and the swap matrix W are in the text. Consensus is stated for ẋ = −Lx and for I − hL with its step bound; directed consensus is mentioned. The reading now says *return paths* matter, not pairwise symmetry. Binary ecological data are said not to give stability. |
| R3 | Tests measure agreement, not learning | Yes | The tests now separate transmission, agreement, accuracy (against a target fixed in advance), correction (including a correct minority against a mistaken majority) and robustness under a noise mechanism fixed in advance. Conditions are matched on time, messages, chances to reply and starting information. Each test says what would count against it. |
| R4 | Stability and efficiency are not inherited across scale | Yes | The product example with the same damping (unstable) and the Kronecker sum (stable), and the hypercube gap 2/m. Zig-zag and 2-lifts are described as specific constructions. Liaison rotation is a conjecture with a stated schedule. |
| R5 | The 12-versus-13 test confounds primality with coprimality and size | Yes | The isomorphism of coprime rings with the cycle is in the text. Primality is said to add only robustness to an unspecified step, with probability φ(n)/(n−1) for a random step on a composite ring. The test now compares prime and composite rings with coprime and with random steps. |
| R6 | Ramanujan graphs given unqualified guarantees | Yes | Asymptotic benchmark (Alon–Boppana, not checked); the bipartite caveat with K₃,₃; mixing needs a named process; resilience is an edge-expansion bound, not immunity. Primitive cycles are defined with no backtracking across the closing point and up to cyclic shift. |
| R7 | Universality examples do not identify reciprocity as a cause | Yes | Section renamed "Statistical correspondences". The universal rule is removed from the known list. GUE, real symmetry and behavioural reciprocity are separated; the bus feedback is described as in the paper. |
| R8 | The proof prediction cannot fail | Yes | A criterion with confirmed, not confirmed and refuted cases. The text says it was written after partial exposition appeared, and that the outline so far leans towards refutation. |
| R9 | Dated account of the proof is out of date | Yes | Dated list: 20 Nov release; 21 Nov Lean FRO and Mathlib statement (RH), quoted from the page; 25–27 Nov shorter development and Sutherland's page (RH and GRH for Dirichlet L-functions, machine checks only); Rubinstein's partial exposition; 4 Dec Clay. D56's line on GRH is corrected. |
| R10 | Epidemic threshold without its assumptions | Yes | Stated for the SIS approximation with uniform β and δ: dies out when β/δ < 1/λ₁(A). |

## Where the assistant is unsure or disagrees

- **No disagreement with the review's findings.** The one place where the chapter goes slightly beyond the review is the capture reading in R1: the review asks for a quantitative condition; the chapter also uses that condition to sharpen the author's capture idea. That is labelled as the author's reading.
- **The prediction about the proof.** The new criterion is stricter than the author's original intuition ("de wiskunde van deze punten"). The author's view on the criterion is not recorded. He may prefer a broader version, but then it has to say what would count against it.
- **Some sources are still thin.** Several facts in the chapter (the outline PDF, Olfati-Saber and Murray, the full Chakrabarti paper) were read by the reviewer and not by the assistant. The source list says so per item.
- **One source URL contains a model name** (Rubinstein's page). Working agreement 5 asks for no model names in files. The URL is kept because a reader needs it to check the source; the author may decide otherwise.
- **The reviewer's own script** (`pr159_counterexamples.py`) was not shared. The script here is the assistant's own, written from the review's text.
- **The review was of one draft.** The rewritten chapter has not been reviewed. A second pass by the same or another reader would be the check that agreement 7 asks for.

# Second round: response to REVIEW_2.md

- **Review:** [REVIEW_2.md](REVIEW_2.md), the same reviewer, on head `e794478`. **Advice:** targeted corrections before merging. Seven of the ten first-round findings closed; R1, R5 and R8 partly open; four P2 findings (H1–H4) and two P3 points. The author passed it on without words of his own.
- **Reviewer, on the revision:** "De herziening is wezenlijk beter." And on its own earlier advice: "Ik had nadrukkelijker moeten zeggen dat dit een aanvullende hypothese is, geen equivalente vertaling van jouw oorspronkelijke intuïtie."
- **Checks:** the finite claims (H2 zero eigenvalue, H3 cycle gaps for 11, 12 and 13, H4 off-line zeros with self-adjoint ordinates, K₅ versus C₅) are now asserted in the script. The nonlinear stability claims in H2 are analytic and not checked by the script. The new sources (Boyd, Endres and Steiner, Leighton, the outline PDF) were not read by the assistant; the chapter marks them as read by the reviewer.

| ID | Finding | Accepted? | What changed |
| --- | --- | --- | --- |
| H1 | The Hilbert–Pólya criterion is a stronger, separate hypothesis, not the author's | Yes | Two labelled conjectures: the author's expectation (open; not yet made into a test) and the reviewer's stronger hypothesis. Status: "not shown" in the partial exposition consulted; not refuted. A failure of the stronger hypothesis does not refute the author's. |
| H2 | "Stable exactly when" is too strong outside the linear case | Yes | The reviewer's wording: exact for the linear system, sufficient for local asymptotic stability of a smooth nonlinear system; a zero eigenvalue needs more analysis, with the boundary example. |
| H3 | "Same coprime step" does not control for size | Yes | Size effects stated with the cycle gaps for 11, 12 and 13; outcomes compared with an expectation fixed in advance per size, protocol, budget and noise model; fragmentation compared with φ(n)/(n−1). |
| H4 | Matching ordinates does not force the critical line | Yes | The Hilbert–Pólya relation is stated in full (ρ = ½ + iλ for every non-trivial zero, λ in the spectrum of a self-adjoint H, and the converse), with the reviewer's off-line counterexample. |
| P3 | A circulant need not be a single-step ring | Yes | Turner's result restated for a fixed set of steps, with K₅ as example and Leighton (1983) as source. |
| P3 | The response overstated the script's coverage | Yes | Script rewritten with assertions and the missing cases; the coverage line above corrected. |

## Where the assistant is unsure (second round)

- **No disagreement with the findings.** The worst one is mine to own: in the first revision I wrote the reviewer's proposal under the heading "the author's prediction" and then reported that the evidence leans against it. That put a test in the author's mouth that he had not stated, which working agreement 3 forbids.
- **The author's expectation is now explicitly untested.** Someone has to turn it into a test that can fail, ideally the author himself.
- **The chapter has had two rounds from the same reviewer.** A reader from a third family, or a human mathematician, would be the next independent check.

# Third round: response to REVIEW_BUDGET.md

- **Review:** [REVIEW_BUDGET.md](REVIEW_BUDGET.md), by a reader from another model family, on head `02c6ead`, answering [BRIEF_BUDGET.md](BRIEF_BUDGET.md). It covers only the section "A second reading: the proof as a budget". **Advice:** request changes; keep a shorter, corrected section. Two P1, eight P2 and one P3 findings. The author passed it on with the words: "And the review is here".
- **Reviewer, in its own words:** "an admissible choice becomes a maximum capacity, arithmetic amplification becomes efficiency, and a particular error estimate becomes a general law for networks." And: "a proof can manage amplification and accumulated error in a way that is intelligible as a budget."
- **Checks by the assistant:** B1, B3 and B7 are elementary and are now asserted in [check_budget_reading.py](check_budget_reading.py). For B2 and B5, the assistant read parts of the outline again through the summarising tool: the outline's one-sided criterion assumes that no twisted L-function vanishes in a box, and its main comparison uses a family that fills all but a share 4/b² of the target space, bounds on both sides, denominators, and a cofactor bounded from both sides. Bombieri (S4), Bombieri and Ghosh (S7), the longer guide's section I.8 and Theorem Le18 were read by the reviewer, not by the assistant; the chapter says so.

| ID | Finding | Accepted? | What changed in the section |
| --- | --- | --- | --- |
| B1 (P1) | Linear gain against quadratic cost does not give a square root by itself | Yes | The false sentence is named and corrected: net gain gives m = A/(2B); only a separate budget gives √(X/B). The network test is now a hypothesis comparing the two models (B⁻¹ against B⁻¹ᐟ²), with what must be fixed in advance. |
| B2 (P1) | Weights of one sign do not stop zeros from cancelling | Yes | Point 1 now states the condition: a twist whose L-functions have no zeros in a box, supplied by a zero-density result. The capture row, which used the same shortcut, is removed. |
| B3 (P2) | The toy model mixes chain length, decay exponent and zero-free line | Yes | The toy names all three: m ≍ x^{1/k}, raw error x^{1−1/k}, normalised error x^{−1/k}; they coincide only for k = 2. Asserted in the script. |
| B4 (P2) | An admissible chain length is called the longest | Yes | "A chain length at which the estimates fit the allowance; not shown to be a maximum." |
| B5 (P2) | The product-formula floor is one ingredient, not the comparison | Yes | Point 2 names the completed Gram determinant, the almost-full family, the shared baseline and denominators; \|n\| ≥ 1; all archimedean embeddings. The analogy no longer claims to cover points 2–4 in an explanatory sense. |
| B6 (P2) | Capture and nested closure are not established | Yes | Both rows removed, with the reason. "Primes as accounts" kept only as bookkeeping; "where efficiency is earned" and "½ is the efficiency point" withdrawn. |
| B7 (P2) | No Euler product does not mean no prime accounts | Yes | Davenport–Heilbronn now described as a combination of two L-functions with non-multiplicative coefficients; the stronger claim is named as withdrawn. |
| B8 (P2) | Test 1 has no fixed criterion | Yes | Moved to "Hypotheses for later" with what must be fixed first; survival in a case is not necessity. |
| B9 (P2) | Test 2 retrieves a known method | Yes | Replaced by "Known background: Stepanov's method", from the reviewer's reading of Bombieri; no longer a prediction. |
| B10 (P2) | "Windows" mixes the two developments | Yes | The sentence is gone; point 1 places the box in the complex plane, in the shortened proof. |
| B11 (P3) | Provenance, integer floor, scope of the finite check | Yes | Formula cited to the longer guide (Theorem Le18); \|n\| ≥ 1; the check described as exact and finite, with no bearing on the theta estimates; versions read recorded for both readers. |

## Where the assistant is unsure or disagrees (third round)

- **No disagreement with the findings.** Two P1 errors were the assistant's own. B1 was also said to the author in conversation, before the section was written: that a square root follows from a linear gain against a quadratic cost "in any setting", and that network layers should scale with the square root of size. Both were wrong.
- **The section is now much weaker than the author's proposal.** What survives is that the proof, like Stepanov's method, can be read as a budget. The author's line "de priemen - efficientie punten zijn" is not supported by this proof in that form. His view on that is not recorded.
- **The revision has not been reviewed.** Three rounds have now come from readers of other model families; none from a human number theorist.
