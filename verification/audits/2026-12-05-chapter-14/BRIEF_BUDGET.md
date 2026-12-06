# Brief for an adversarial review of the budget section in Chapter 14

6 December 2026. This file is a prompt. Give it, whole, to a reviewer who did not write the section: an assistant from another model family, or a human reader, ideally a number theorist. The assistant that wrote the section should not carry out this review (working agreement 7 in [CLAUDE.md](../../../CLAUDE.md)).

---

## Your task

You are asked to review one new section of a book chapter in the repository *Evolution by Emergence* (EbE). Your job is adversarial. Find where the section says more than its sources, where it gets the mathematics wrong, and where its proposed tests cannot actually fail. Do not look for reasons it is right.

The chapter as a whole has already had two review rounds. The section you review was added afterwards and has not been reviewed. Do not review the rest of the chapter, the EbE theory as a whole, or the correctness of the announced proof of the Riemann hypothesis.

## Background in three sentences

On 20 November 2026 Levent Alpöge released a formal (Lean) proof of the Riemann hypothesis and of the generalised Riemann hypothesis for Dirichlet L-functions, found while working with an AI system; there is no complete human-readable proof yet, only partial exposition. The author of EbE asked for the proof to be read in terms of his theory: adding efficiency creates slack, and slack pays for new complexity. The assistant wrote this up as a section that reads the proof's square root as the balance point of a budget, applies three tests to that reading, and proposes three further tests that could fail.

## What to read

Repository: `albertjanvanhoek/Evolution-by-Emergence`, pull request #159, at commit `02c6ead`.

1. `Chapters/Chapter_14.tex`, section "A second reading: the proof as a budget" (label `sec:budget`). This is what you review.
2. `DIALOGUE.md`, entry D58: how the section came about, the author's own words, and what the assistant already says it is unsure about.
3. `verification/audits/2026-12-05-chapter-14/check_budget_reading.py`: recomputes two finite claims.
4. The primary source the section rests on: Michael Rubinstein's *An outline of the shortened proof of the Riemann Hypothesis*, version 1.5 (27 November 2026) or later, on his exposition page at the University of Waterloo. The page's address is in the chapter's source list. The same page has a longer guide to the proof for the zeta function (version 2, 22 November). **Read the outline in full.** The assistant read only the first 100,000 of about 192,000 characters of its LaTeX source, and only through a tool that returns summaries and short quotes.
5. For context only: `REVIEW.md`, `REVIEW_2.md` and `RESPONSE.md` in the same folder, to see the form of the earlier reviews and what was already corrected.

If you cannot reach a source, say so. Do not fill the gap from memory.

## Questions

**1. Fidelity to the source.** The subsection "What the exposition says" makes four points. For each, compare it with the outline:
- (a) the reduction to a one-sided bound for a sum over primes inert in an imaginary quadratic field, and Landau's lemma in a version localised to a box;
- (b) the product formula, applied to a Gram determinant, as the floor that plays the role of "a nonzero integer is at least 1";
- (c) the divisibility formula for derivatives of the lemniscate sine, and its attribution to earlier work;
- (d) the chain of m theta lifts: a gain linear in m, accumulated costs quadratic in m, "taking m ≍ √x keeps these within the error budget", and the exponent ½ from dividing by m.

Point (d) carries the whole section. Is it a fair account of where the ½ comes from? Or does the summary hide another source of the ½, for example the localisation, the density of inert primes, the functional equation, or how x and m are tied together?

**2. Original and shortened proof.** The section describes the shortened development. Does the longer zeta guide, or Alpöge's own note, get the ½ in the same way? If they do it differently, does the reading still hold?

**3. The table.** The subsection "The reading" maps seven EbE terms onto parts of the proof. For each row, say whether the match is supported by the source, stretched, or wrong. Look hard at "capture", at "local closure inside global closure", and at the sentence "the primes are the accounts where the gains are booked".

**4. The three tests applied.** The section answers three questions about its own reading (covers every step; says why look-alikes fail; predicts anything). Are the answers right and honestly scoped? Check in particular what it says about the Davenport–Heilbronn functions.

**5. The three proposed tests.** For each, can it actually fail, and is it well posed?
- **Test 1**, whether the trade-off survives simplification. What would count as "no such trade-off"? Is the toy model (gain linear in m, cost growing like m^k, exponent 1/k) a fair simplification of the outline's mechanism, or does it misdescribe it?
- **Test 2**, Stepanov's method. **Please do this literature check yourself.** In Stepanov's method for curves over finite fields (Stepanov 1969; Bombieri's 1974 Bourbaki exposition; W. M. Schmidt's book on equations over finite fields), where does the √q come from? Is it a balance of parameters, such as the degree of the auxiliary polynomial against its order of vanishing? Give the sources you read and how you read them. Say whether the "budget" view of such auxiliary-polynomial arguments is already standard in the literature, so that the section is not presenting a familiar idea as new.
- **Test 3**, layers in networks. Is it a real test, or only a restatement of marginal analysis (add a layer while its marginal gain exceeds its marginal cost)? If it is only that, say what would make it say more.

**6. Labels.** The chapter labels every claim as *known*, *from the partial exposition*, *the author's reading*, or *conjecture*. Is anything labelled more strongly than it should be?

**7. Overall.** Does the section say more than its sources (working agreement 7)? Should it be kept as it is, corrected, shortened, or removed?

## How to report

- Write `REVIEW_BUDGET.md` in the form of the earlier reviews: date, pull request, reviewed commit (`02c6ead`), and an overall advice (approve; targeted corrections before merging; request changes; remove the section).
- Number your findings B1, B2, and so on. Give each a priority: **P1**, a mathematical error or a claim the sources contradict; **P2**, to be corrected before publication; **P3**, a minor point of precision.
- For each finding: where in the section it is, what the section says, what the source says (with the source and how you read it: in full, a page, an abstract), and a proposed correction.
- Keep your answer to question 5's literature check as a separate part, with its sources.
- End with what the section gets right, if anything, so the author can see what to keep.
- You may write in Dutch or in English.
