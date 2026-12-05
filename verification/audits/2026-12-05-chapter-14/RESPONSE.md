# Response to the adversarial review of Chapter 14 (PR #159)

- **Review:** [REVIEW.md](REVIEW.md), by a reader from another model family, 5 December 2026. The author passed it on with the words: "hierbij een review van het nieuwe hoofdstuk".
- **Reviewed head:** `0d923d6`. **Recommendation:** request changes before merging.
- **Checks by the assistant:** every counterexample in R1, R2, R4, R5, R6 and R8 was recomputed with [check_counterexamples.py](check_counterexamples.py). All hold. This includes the gcd component count and the isomorphism of coprime rings with the ordinary cycle for all 2 ≤ n ≤ 40. The three new sources in R9 (S7, S9, S10) were read as pages and say what the review reports.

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
