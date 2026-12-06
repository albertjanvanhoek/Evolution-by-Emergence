# Adversarial review of the Chapter 14 budget section

**Date:** 6 December 2026  
**Repository:** [Evolution-by-Emergence](https://github.com/albertjanvanhoek/Evolution-by-Emergence)  
**Pull request:** [#159](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/159)  
**Reviewed commit:** `02c6ead` — `02c6eadef445e4e011b74c4ba8c3b8de119e7ec2`  
**Scope:** Chapter 14, “A second reading: the proof as a budget”, label `sec:budget`, lines 189–249.  
**Overall advice: REQUEST CHANGES.** Retain a shorter, corrected comparison with a proof budget; substantially revise the proposed tests.

This review finds two P1 errors, eight P2 findings, and one P3 finding. P1 denotes a mathematical error or a statement contradicted by the source; P2 requires correction before publication; P3 concerns precision or documentation. These priorities concern this section, not the validity of the announced Riemann-hypothesis proof.

The central account of the shortened proof's parameter choice is supported by its exposition. The problem is what the chapter builds on it: an admissible choice becomes a maximum capacity, arithmetic amplification becomes efficiency, and a particular error estimate becomes a general law for networks. The three proposed tests do not presently establish those extensions. The literature comparison is informative but largely retrieves an established mathematical method.

## Reading and verification

I read the **entire LaTeX source of the shortened outline**, including its later sections, appendix and bibliography, directly as text rather than through a summarising service. The downloaded document identifies itself as **version 1.5.7, 29 November 2026**, with a 49-page PDF. The Waterloo landing page still describes version 1.5 of 27 November. This review therefore uses the later version expressly permitted by the brief. I did not reconstruct the earlier version or audit the Lean development.

| ID | Source and extent of reading |
| --- | --- |
| R | The reviewed section, D58 in `DIALOGUE.md`, the budget script, and the earlier review/response documents at the specified commit. The earlier reviews supplied context, not evidence for the new mathematics. |
| S1 | Michael O. Rubinstein, *An outline of the shortened proof of the Riemann Hypothesis*, v1.5.7. [PDF](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.pdf), [LaTeX](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/rh-outline.tex), [landing page](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/). **Complete LaTeX source read**, with PDF text cross-checks. |
| S2 | Rubinstein, longer guide to the original proof for the zeta function, v2, 22 November 2026. [PDF](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf), [LaTeX](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.tex). **Selected passages**, especially the initial strategy and analytic reduction, the end of §I.7, all of §I.8, the relevant announcement dictionary, and Theorem Le18 with its proof and attribution remarks. **Not the whole 265-page guide.** |
| S3 | Levent Alpöge, [announcement note](https://alpo.ge/remark.pdf). **All four pages read** through the web tool's extracted PDF text. Direct local download failed; the extracted text was available. |
| S4 | Enrico Bombieri, *Counting points on curves over finite fields (d'après S. A. Stepanov)*, Séminaire Bourbaki, exposé 430, delivered June 1973, published 1974, pp. 234–241. [Record and PDF](https://www.numdam.org/item/SB_1972-1973__15__234_0/). **All eight article pages read as page images**, because the extracted text lost important equations. |
| S5 | S. A. Stepanov, *On the number of points of a hyperelliptic curve over a finite prime field*, Math. USSR-Izv. 3(5), 1969, 1103–1114; Russian original 33(5), 1171–1181. [Record](https://www.mathnet.ru/eng/im2197), [DOI](https://doi.org/10.1070/IM1969v003n05ABEH000834). Bibliographic record and **partial Russian PDF extraction, opening pages**, including Lemma 1. English full-text requests failed or redirected; subsequent Russian page retrieval was unreliable. **Not read in full; no exact final parameter choice attributed to this paper below.** |
| S6 | W. M. Schmidt, *Equations over Finite Fields: An Elementary Approach*, LNM 536, 1976; second edition, 2004. [Springer](https://doi.org/10.1007/BFb0080437), [second-edition publisher](https://kendrick.press/Wolfgang-M-Schmidt-Equations-Over-Finite-Fields-An-Elementary-Approach.htm). **Publisher descriptions, contents and chapter access pages only.** Full chapter PDFs were not accessible. I do not claim to have checked Schmidt's actual proof. |
| S7 | E. Bombieri and A. Ghosh, *Around the Davenport–Heilbronn function*, Russian Math. Surveys 66(2), 2011, 221–270. [DOI](https://doi.org/10.1070/RM2011v066n02ABEH004740), [full-text endpoint](https://www.mathnet.ru/php/getFT.phtml?jrnid=rm&paperid=9410&what=fullteng&option_lang=eng). **Selected PDF text**, especially pp. 238–241, equations (5.1)–(5.3), the prime-sum representation following (5.3), and §10, p. 268. Not the entire paper. |

I reran `check_budget_reading.py` successfully. Its first part uses exact rational arithmetic, checking 40 nonzero derivatives against nine primes; the omitted zero derivatives are trivially divisible. Its second part verifies its stipulated toy constraint. Neither calculation checks the theta-lift estimates, their optimality, or the proposed network law.

For reproducibility, the S1 LaTeX file read was 191,844 bytes, SHA-256 `6579266bc0626e2f9335274e5ca7630673100618ac49e16e1936f16025ecdb18`. The S2 LaTeX SHA-256 was `1a600e616557f49db9e52472287518df865b1e42b8cfdf3ee00911054e429d41`.

## Findings

### B1 — P1: linear gain and quadratic cost do not imply the proposed network square-root law

**Where:** [line 236][L236], and especially Test 3, [line 246][L246].

**Claim:** the section says that linear gain against quadratic cost produces a square root in any setting, and applies this to the number of organisational layers chosen by comparing marginal gain and marginal cost.

**Evidence and calculation:** no source is needed for the following counterexample. Let total gain and cost be

$$
G(m)=A m,\qquad C(m)=B m^2,\qquad A,B>0.
$$

Maximising net gain gives

$$
G'(m)=C'(m)\quad\Longrightarrow\quad m_* = \frac{A}{2B}.
$$

This is not a square-root law. If the measured curves are **total** gain and cost, their positive crossing is instead at $A/B$, which is not the optimum. If they are **marginal** curves, their crossing gives the optimum under appropriate assumptions, but still does not give a square root. For integer layers, the relevant comparison is $A-B(2m+1)$ for adding the next layer, not an exact derivative equality.

A different question, maximising feasible $m$ subject to an independent budget $Bm^2\le X$, does give $m\le\sqrt{X/B}$. Test 3 conflates this constraint problem with maximisation of $G-C$. S1, read in full, supplies a proof-error allowance; it does not supply a theorem about network optimisation or adaptation.

**Correction:** delete the unconditional square-root claim and specify the independent variable, objective and constraint before asserting any scaling law. Label the marginal rule as a standard optimisation condition, not an additional EbE prediction. It is not automatically a law of how actual networks grow.

For an empirical test, fix the meaning of a layer, the units and time horizon of gain and cost, the feasible interventions and the predicted quantity. Estimate the curves independently of the observed stopping point, then test a specified prediction on new conditions. For example, changing a coordination-cost coefficient predicts different scaling under the two models above: $B^{-1}$ for net-payoff optimisation versus $B^{-1/2}$ under a fixed quadratic-cost budget. These are possible competing models, not results already supplied by EbE. To say more than marginal analysis, EbE would have to select or derive a constraint, cost shape or behavioural response in advance.

### B2 — P1: positivity of the prime weights does not by itself prevent cancellation of zeros

**Where:** point 1, [line 204][L204], repeated in the capture row, [line 224][L224].

**Claim:** a sum with weights of one sign cannot conceal a zero to the right of the line.

**Source:** S1, read in full, especially its discussion of the zeros and the sections on the localised criterion and choosing the quadratic twist. Its pole coefficient involves the **difference** between untwisted and twisted zero multiplicities. Twist zeros can therefore cancel the contribution in question. The construction excludes them in a suitable box using a separate zero-density result.

The chapter confuses positivity on the prime side with the signs of zero contributions in a transform. The actual Landau step uses an eventually nonnegative function constructed from the proposed upper envelope and the remainder. Neither nonnegative prime coefficients nor the phrase “one sign” alone supplies the missing zero-exclusion condition.

**Correction:** state that the one-sided estimate is sufficient **after choosing a twist whose zeros do not obstruct the localised Landau argument**. Mention both the target zero and the real interval needed in the box. Remove the unconditional no-hiding explanation. This is a missing mathematical condition, not simply optional technical detail.

### B3 — P2: the toy model fails to distinguish chain length, decay exponent and zero-free boundary

**Where:** Test 1, [line 244][L244], and the script's second calculation.

**Claim:** cost $m^k$ permits length $x^{1/k}$ and gives exponent $1/k$.

**Evidence:** the script's claim is internally correct for its explicitly assumed model

$$
m^k\le x,\qquad E(x)\le 1/m.
$$

It yields a decay rate $x^{-1/k}$. It does not derive these assumptions from the proof. S2 §I.8, read in full, makes the normalisation issue particularly clear: it compares $x/m$ and $m$ and explicitly discusses the alternative cost $m^2$ **after** division.

Here is the distinction that the chapter needs. In a schematic unnormalised error bound with cost $m^k$ before division,

$$
E_{\rm raw}(x,m)\lesssim \frac{x}{m}+m^{k-1},
$$

balancing terms gives

$$
m\asymp x^{1/k},\qquad
E_{\rm raw}\lesssim x^{1-1/k},\qquad
\frac{E_{\rm raw}}x\lesssim x^{-1/k}.
$$

Thus a corresponding Mellin-transform argument would target the boundary $\Re s=1-1/k$, subject to its other hypotheses. With $k=3$, this is $2/3$, not $1/3$. Only at $k=2$ do the chain-length exponent and the unnormalised error exponent coincide. This is an analysis of the toy model, not a claim that arbitrary $k$ can be implemented in the arithmetic construction.

**Correction:** name all three quantities and their normalisations. Keep the script as an elementary consistency check, with an explicit statement that it does not test the mechanism or prove a different zero-free region. As written, “gives the exponent” is materially ambiguous in a discussion of the critical line.

### B4 — P2: an admissible chain length is presented as the longest possible chain

**Where:** table rows at [lines 221–223][L221] and the interpretation at [line 230][L230].

**Claim:** the chosen scale is the maximum complexity the budget permits, and the critical line is where that budget closes.

**Source:** S1, complete reading, “Iteration and the square root” and the later cost estimates. These are **upper bounds on costs** which fit the stated allowances at the chosen scale. They are not lower bounds proving an unavoidable cost, nor a converse excluding every longer chain. Other parameters also depend on $x$ and $m$.

An upper bound that ceases to be useful does not show that the underlying construction becomes impossible. Nor is the error allowance a separately measured physical resource. This logical distinction survives even if the estimates happen to be optimal: optimality would require another argument.

**Correction:** replace “longest chain” with “a chain length for which the stated estimates fit the error allowance”. Call the exponent the outcome of this parameter choice and normalisation. A stronger necessity claim would require a lower bound or an optimality theorem over a specified class of constructions. Do not infer it from big-O estimates.

### B5 — P2: the product-formula floor alone does not account for the decisive comparison

**Where:** point 2, [line 205][L205]; ledger row, [line 219][L219]; claimed coverage of points 2–4, [line 234][L234].

**Claim:** the determinant/product-formula floor is presented as the main closing constraint, with the difficult construction largely deferred as something the reading does not cover.

**Source:** S1, complete reading, the determinant discussion, Theorems A–C and the appendix's warning about the uncontrolled cofactor. The decisive comparison requires a family filling almost the entire target space, a completed determinant, and lower and upper estimates relative to the **same large baseline**, with denominators controlled. Product-formula reasoning is one ingredient in that comparison.

This is consequential for the interpretation. A nonzero algebraic number need not be large in a chosen embedding; even a unit can be small there. A large contribution from some valuations does not give the required estimate without controlling the other places and denominators. Likewise, taking a power amplifies an error along with the intended gain. The proof needs a construction that improves the relevant ratio, not simply repeated divisibility.

**Correction:** add a short account of why the matching baseline and the almost-full family matter. Say that the metaphor organises selected estimates but does not explain the arithmetic mechanism producing them. Use “all archimedean embeddings” rather than implying that a single absolute value supplies the general floor. Do not claim that points 2–4 are covered in an explanatory sense merely because they have budget names.

### B6 — P2: capture and nested closure are not established correspondences

**Where:** [lines 224–230][L224].

**Claim:** an off-line zero is a capturing mode, and the Euler product together with the product formula exemplifies local closure within global closure. Prime accounts are then treated as places where efficiency is earned.

**Evidence:** S1, read in full, provides arithmetic identities and bounds. It supplies no dynamics of appropriation, feedback, retained slack or organisational capture. A nonreal zero's familiar explicit-formula contribution is oscillatory. In the shortened outline's normalised remainder its scale would be $y^{\beta-1}$, whereas an unnormalised prime statistic can have envelope $y^\beta$. A literal mode growing past $\sqrt{x}$ silently chooses the latter normalisation; it also imports a dynamical meaning not established here. S1 itself treats its explicit-formula discussion as motivation rather than the proof of its criterion.

The Euler product and the product formula are different identities for different objects. A local Euler factor is not, merely by being a factor, an independently closed budget. The product formula constrains an aggregate over places; it does not require each local contribution to balance separately. Thus it does not instantiate a hierarchy of locally self-sustaining subsystems without additional definitions.

**Correction:** remove the capture row, or call it only an analogy with a contribution exceeding an allowed error envelope. Replace the nested-closure row with the narrower statement that local valuation data enter a global arithmetic constraint. Retain prime “accounts”, if desired, solely as a bookkeeping metaphor for valuations. No efficiency measure has been defined at individual primes or at $1/2$.

### B7 — P2: the Davenport–Heilbronn comparison does not imply the absence of prime accounts

**Where:** second applied test, [line 235][L235], and the look-alike criterion at [line 199][L199].

**Claim:** the lack of an Euler product removes the prime accounts and therefore the ledger needed for a bound.

**Source:** S7, selected full-text passages listed above. The standard Davenport–Heilbronn function has a reflection equation and off-line zeros. It is a linear combination of two Dirichlet $L$-functions. The combination lacks the usual multiplicative Euler product, but its constituents retain theirs. Indeed, S7 studies zeros in $\Re s>1$ by a prime-sum representation of the logarithm of their ratio.

There is a direct algebraic check of the distinction. In S7's coefficient notation, $a(2)=\xi$, $a(3)=-\xi$, and $a(6)=1$. For the real Davenport–Heilbronn parameter, $a(2)a(3)=-\xi^2\ne1=a(6)$. Thus the coefficients are not multiplicative, although arithmetic at primes plainly remains available.

**Correction:** say that reflection symmetry alone is insufficient, and that this function does not supply the same multiplicative structure and associated prime-side argument as the proof under discussion. Delete the implication from no Euler product to no prime description or no possible arithmetic ledger. The chapter's admission that this is not an independent explanation of the off-line zeros should remain. “Same reflection symmetry” is acceptable; do not strengthen it to identical zeta functional equation, since the completion factors differ.

### B8 — P2: Test 1 has no fixed criterion for detecting the proposed trade-off

**Where:** [line 244][L244], with the inference at [line 249][L249].

**Claim:** a future accepted proof without the trade-off would count against the reading.

**Evidence:** comparison of the proposed test with S1 and S2, read to the extents specified. The two expositions already organise the arithmetic differently. Nothing defines when two reorganisations instantiate the same budget, which parameters must be adjustable, or what counts as an accumulated cost. With sufficiently elastic definitions, virtually any bound can be redescribed as a budget. A reparametrisation can also change the apparent power of a parameter.

The proposal has a possible counterexample in principle, but it is not operationally well posed. Moreover, a different proof would not falsify the historical claim that this particular proof uses a balance. It would falsify the **stronger necessity claim** that every proof of the result must do so. Those are different hypotheses.

**Correction:** restrict the test to a defined family of simplifications and specify the independent parameter, its mathematical meaning, the two estimates that vary oppositely with it, and the rule for judging whether optimisation is essential. For example, require an independently identifiable chain length and a derived inequality whose exponent changes when a specified estimate changes. A proof with no such construction then fails that specified structural criterion; no retrospective renaming of a different bound is allowed. Report survival through particular simplifications as survival through those cases, not confirmation of necessity for all proofs.

### B9 — P2: Test 2 retrieves a known method and should become a literature comparison

**Where:** [line 245][L245].

**Claim:** finding the same balance in Stepanov's method is presented as a prediction that might fail.

**Sources:** S4, all article pages read as images; S3, all four pages read. The separate literature check below establishes a degree/multiplicity and dimension-constraint mechanism in Bombieri's version. The announcement already identifies Stepanov as an antecedent of the arithmetic approach.

**Correction:** replace the prediction with a documented comparison to an established auxiliary-function method. A sufficiently precise correspondence could have failed as a reading of that method, but a successful match is not an independent prediction made before the relevant mechanism was known. Nor is it evidence that EbE uniquely explains the square root. Be explicit that the mathematical trade-off is familiar; the proposed EbE vocabulary is an interpretation of it.

### B10 — P2: the reference to windows mixes the two developments

**Where:** first applied test, [line 234][L234].

**Claim:** the budget reading does not explain why the bound is needed only on windows.

**Sources:** S1, full text, its one-sided bound and localised criterion; S2, selected analytic-reduction passages. In S1 the bound holds for every sufficiently large real argument once the auxiliary field is fixed. The box is a region of the **complex zero variable** used in selecting the twist. The original guide has a different reduction involving long intervals of the real scale parameter.

**Correction:** specify which development and variable are meant. In this account of the shortened proof, replace the sentence with the actual limitation: the budget analogy does not explain the zero-density choice of a twist or the localised analytic criterion. Do not describe the shortened bound as if it were only a real-window estimate.

### B11 — P3: tighten provenance, the integer floor and the finite-check description

**Where:** [lines 202–206][L202] and the associated source-list entry.

**Sources:** S1 in full; S2 Theorem Le18 and its proof/remarks; the script, inspected and rerun.

The lemniscate divisibility formula is transcribed correctly. In the outline, its citation to earlier work points to Rubinstein's longer exposition. The longer guide proves the displayed special-case statement in Theorem Le18; its remarks distinguish that proof from historical attributions it has not compared in detail. It would be unjustified to silently promote the exact displayed formula to a checked theorem of Hurwitz or Katz on this basis.

**Corrections:**

1. Cite the longer guide and theorem for the exact formula. Keep classical historical attribution separate unless the original statement is checked.
2. Write $|n|\ge1$ for a nonzero integer $n$, not $n\ge1$.
3. Describe the computation as an exact finite verification, with zero derivatives understood, not evidence for the actual theta-kernel estimate. The chapter already distinguishes the functions; preserve that distinction.
4. Record the version actually read in any revision. Preserve the historical account of the section author's limited reading, but add this review's fuller source coverage instead of silently rewriting what was originally checked.

## Answers to questions 1 and 2: source fidelity and the two proofs

| Point | Assessment |
| --- | --- |
| (a) One-sided inert-prime bound and localised Landau argument | Broad architecture supported. The no-cancellation explanation omits a necessary twist condition: B2. Strictly, the smoothed von Mangoldt sum includes prime powers and the appropriate ramified contribution, not just a bare prime count. |
| (b) Product formula applied to a Gram determinant | Supported as an ingredient. Insufficient as a complete explanation of the lower bound without the completed determinant, all places, denominator control and matching baseline: B5. |
| (c) Lemniscate derivatives and earlier work | Formula supported, finite computation passes, and the distinction from the theta function is correct. The exact attribution needs sharpening: B11. |
| (d) Linear amplification, quadratic cost bounds, square-root choice | **A fair account of the exposition's final parameter balance**, conditional on its major inputs. The quoted choice is genuinely present in S1. It does not establish a universal maximum chain length or a universal law of complexity: B3–B4. |

The square root is not inferred solely from the fact that inert primes have density one half. That density enters the main-term arithmetic; the functional equation supplies the symmetry centre; and the localised analytic reduction requires a zero-density choice available on the right of that centre. These are different roles. The chapter may identify the final optimisation as the source of the **quality of the error estimate**, but should not imply that one generic budget independently derives every occurrence of $1/2$ in the argument.

The relation between $x$ and $m$ is a construction choice subject to simultaneous estimates, not an observed ecological capacity. The final bound also uses a second scale, control of its remainder and small-exponent losses. Division by $m$ is not the entire deduction.

**Original versus shortened development:** the relevant passage in S2 is unusually explicit. In §I.8, PDF p. 21, the dominant schematic terms are $x/m$ and $m$, with further auxiliary-parameter terms controlled separately. Thus the original guide supports the same broad balancing explanation. Its lattice/slope formulation and analytic reduction differ from S1's completed-Gram-determinant presentation. S3 supports the repeated-lift/multiplicity motivation, but is too compressed to independently establish the full quadratic-cost calculation; its discussion of the naive $2/3$ barrier also shows that precise arithmetic improvements matter. The analogy survives at the level of error management, not as an invariant structural explanation of every version of the proof.

## Answer to question 3: all seven table rows

“Supported” here means supported as a mathematical correspondence at the stated level. It does not mean evidence for EbE as a general theory.

| EbE term | Verdict | What can safely remain |
| --- | --- | --- |
| Ledger that must close | **Supported, with conditions** | The global arithmetic constraint, including all relevant places and denominator losses. See B5. |
| Efficiency creates slack | **Stretched** | Amplification improves a particular error comparison. No independent efficiency or retained-slack measure is supplied. |
| New complexity has a cost | **Supported as an upper-bound analogy** | The construction incurs bounds with quadratic dependence on chain length. Do not turn the bounds into unavoidable actual costs. |
| How much complexity a budget carries | **Wrong as stated** | Replace the asserted longest chain with an admissible choice. See B4. |
| Balance point | **Stretched** | The parameter choice yields an exponent in an estimate; it does not identify a general efficiency threshold. |
| Capture | **Stretched; its no-hiding justification is wrong** | At most an analogy with an error contribution of excessive scale. No capture dynamics have been established. |
| Local closure inside global closure | **Stretched** | Local valuation information contributes to a global identity. Separate local closure is not proved by factorisation. |

The sentence about primes as accounts is reasonable only in the narrow valuation-bookkeeping sense. The further claim that this is where efficiency is earned adds a quantity and a mechanism that have not been defined.

## Answers to question 4: the three applied tests

| Applied test | Review |
| --- | --- |
| Covers every step | The answer “partly” is candid, but this means the section does not pass its own stated requirement to cover every step. Even coverage of points 2–4 is organisational rather than explanatory unless B5 is addressed. Correct the windows statement. |
| Explains why look-alikes fail | The chapter correctly admits that it has no independent explanation. The particular no-prime-accounts rationale is too strong and must be replaced: B7. This test is not passed merely by identifying an unavailable input. |
| Predicts anything | The answer “not yet” is appropriate. The following claim about generic square roots is false without an additional constraint: B1. Proposed future tests do not retrospectively supply predictive evidence. |

These are useful questions for evaluating an analogy, but are not three completed validation tests. Covering every proof step is also a much stronger demand than is normally reasonable for a pedagogical metaphor; either narrow the ambition or record the failure plainly.

## Separate literature check: Stepanov and the source of the square root

### What was established directly

The complete primary exposition I could read reliably was Bombieri's Bourbaki article, S4. Its elementary starting constraint is that a nonzero rational function cannot have more zero multiplicity than its pole divisor permits. The difficult work is arranging high multiplicity at rational points while proving the auxiliary function is nonzero and controlling its poles. Calling that a budget is defensible, but does not add a mathematical mechanism.

Here is a compact reconstruction of the parameter calculation from S4, printed pp. 236–239. Write $q=p^\alpha$, $P=p^\mu$, and let $g$ be the genus. Bombieri's dimension argument produces a nonzero function when, among the other stated conditions,

$$
\ell P<q,\qquad
(\ell+1-g)(m+1-g)>\ell P+m+1-g.
$$

Its vanishing and pole bounds imply

$$
P(\nu_1-1)\le \ell P+mq,
\qquad
\nu_1\le 1+\ell+\frac{mq}{P}.
$$

These formulas display both constraints: there must be enough independent coefficients to satisfy the vanishing conditions, and the degree divided by multiplicity must be small. For even $\alpha$ and sufficiently large $q$, S4 chooses

$$
P=\sqrt q,\qquad
m=P+2g,\qquad
\ell=\left\lfloor\frac{g}{g+1}P\right\rfloor+g+1.
$$

The resulting upper error is of order $\sqrt q$ for fixed genus. A useful way to understand the choice is that, when $m=P+O_g(1)$ and $\ell$ is proportional to $P$, the excess terms have scales $P$ and $q/P$. This last balance is my interpretation of the displayed inequalities, not a quotation or a claim that all details reduce to two terms. The constraints ensuring non-vanishing are indispensable.

Bombieri then needs further work, involving covers and twists, to obtain the complementary bound and the full conclusion; the one-sided auxiliary-function estimate alone is not the whole argument. His version also avoids the repeated differentiations used in earlier presentations. Thus the broad degree/multiplicity comparison survives a substantial change in implementation, while a literal story about adding successive derivative layers would not.

### What I could and could not verify in the other named sources

Stepanov's 1969 opening pages, available in a partial Russian extraction, explicitly introduce a nonzero auxiliary polynomial with a degree bound and a prescribed multiplicity. This is consistent with the mechanism above. I could not reliably retrieve the whole original or its English translation and therefore do **not** quote its final optimisation or claim a complete independent check of it.

Schmidt's publisher materials identify the book as a systematic treatment of these methods and distinguish the second edition's added account of Bombieri. They do not let me verify Schmidt's formulas. Full-text access to that book remains a stated gap. It would be inappropriate to cite a chapter number as if its argument had been read.

### Verdict on Test 2 and novelty

**Yes:** the source I read in full shows a parameter-controlled degree/multiplicity mechanism that admits a budget description and yields square-root quality. **No:** this is not a new mechanism discovered by the EbE reading. The auxiliary-function method, dimension count and management of vanishing order against degree are explicit in the historical literature. I have not established that the literal word “budget” was standard terminology, and no such lexical claim is necessary.

This comparison can improve the exposition by identifying its mathematical ancestry. It cannot distinguish EbE from the already familiar explanation. A more discriminating test would predict a specific bound, failure condition or parameter response that the standard auxiliary-function account does not already determine. None is supplied here.

## Answer to question 5: can the proposed tests fail?

| Proposal | Can it fail as written? | Required repair |
| --- | --- | --- |
| 1. Survival under simplification | In principle, but the absence of a budget is not operationally defined. An alternative proof tests universal necessity, not the descriptive claim about this proof. | Define the proof family, independent parameter, estimates and exclusion criterion before examining a candidate. Correct the exponent normalisation. B3 and B8. |
| 2. Finite-field comparison | A precise correspondence could fail, but the broad mechanism is already known and the connection was already given by the announcement. | Present the result of the literature check as a known precedent. Specify a genuinely additional prediction before calling it a new test. B9. |
| 3. Network layers | A specified behavioural or optimisation model could fail; the present version mixes different objectives and leaves measurement and constraints open. | Resolve the mathematical error, distinguish marginal from total curves, and compare predetermined models under independent interventions. B1. |

Stopping before a marginal crossing is not automatically a refutation if the proposed model never specified feasible actions, time horizon or the objective. Conversely, those omissions must not become unlimited post hoc excuses. They need to be fixed before observations are interpreted.

## Answer to question 6: claim labels

The section does several things correctly: it labels the exposition as partial, says it has not checked the Lean source, identifies the interpretation as a reading, and records that the author has not adopted the assistant's detailed proposals. Those qualifications should stay.

The remaining problems are within the labels. “From the partial exposition” currently covers the faulty positivity shortcut and an overcompressed floor. “The author's reading” contains an unsupported necessity claim about maximum chain length. “Conjecture” does not turn the erroneous network calculation into a legitimate open mathematical possibility. These require corrected content, not merely weaker labels.

I recommend four explicit statuses for a revision:

1. **Reported from the exposition, conditional on its named inputs:** the actual lift estimates and their parameter choice.
2. **Elementary calculation:** the finite divisibility check and a fully specified toy optimisation.
3. **Proposed interpretive analogy:** efficiency, complexity and bookkeeping vocabulary, developed at the author's request but not yet endorsed in detail.
4. **Unvalidated additional hypothesis:** a precisely stated claim about other proofs or networks.

The completed Stepanov comparison belongs with established mathematical background, with the access limitations above, rather than among new predictions.

## Answer to question 7: publication advice

The section says more than its sources when it turns sufficient bounds into a maximum capacity, supplies a general square-root rule for networks, and treats arithmetic factorisation as nested organisational closure. The stated caveats do not neutralise those particular claims.

**Request changes, rather than remove the entire section.** Keep a shorter worked analogy tied to the actual inequalities. Correct B1–B7 and B10, replace Test 2 with the literature comparison, and move Tests 1 and 3 to a clearly provisional research agenda only after their criteria are specified. The lemniscate example can remain as an illustration, with precise attribution and limited claims for its computation. This review is of the identified commit; it does not approve any subsequent revision.

## What the section gets right and should keep

The square-root choice is not invented by the chapter: both expositions support an error-balancing account at the relevant stage. The distinction between the lemniscate illustration and the actual theta construction is correct. The finite derivative check is reproducible and honestly limited in the script. The section also correctly separates scale from time, declines to claim a persistence ratchet, recognises that a retrospective fit is not a prediction, and distinguishes this reading from the stronger spectral proposal.

Those elements support a useful modest conclusion: a proof can manage amplification and accumulated error in a way that is intelligible as a budget. They do not yet establish a general quantitative law connecting efficiency, available slack and organisational complexity.

[L199]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L199
[L202]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L202
[L204]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L204
[L205]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L205
[L219]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L219
[L221]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L221
[L224]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L224
[L230]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L230
[L234]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L234
[L235]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L235
[L236]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L236
[L244]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L244
[L245]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L245
[L246]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L246
[L249]: https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/02c6eadef445e4e011b74c4ba8c3b8de119e7ec2/Chapters/Chapter_14.tex#L249
