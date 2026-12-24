# Coupled learners: three draft manuscripts

**Status:** drafts, 24 December 2026 (D119 in [DIALOGUE.md](../../DIALOGUE.md)). Not peer-reviewed and not ready to submit. The results are mathematics and simulation. Nothing here is fitted to data, and every parameter value is illustrative.

Two learners depend on each other. One hurts the other and is told so. Repair is one response. Another is to revise the picture of the person who reported it, which makes the next harmful act easier to justify. What happens to such a pair, what is missing when it fails, and what keeps it going?

## The set

| | Manuscript | Question | Main result, with its limit |
|---|---|---|---|
| 1 | [When an explanation enables the next act](when-an-explanation-enables-the-next-act.pdf) (PDF, 20 pages) | Can unresolved acts and the story that covers them reinforce each other? | An exact boundary between decay and growth in a two-state model of one acting person, with a short section on two people with identical rules. In synthetic data an ordinary fading memory is nearly indistinguishable from it. |
| 2 | [What is missing when two learners fail](what-is-missing-when-two-learners-fail.md) | Which behaviour is absent when a pair fails, and how much of it is enough? | In a linear model where harm stays until it is removed, a lasting pair needs acknowledgement, and also revision when accounts sustain themselves. How soon revision is needed depends on whether repaired harm still feeds the account. Each person has a floor that the other cannot supply. |
| 3 | [Alignment lies in the bounds](alignment-lies-in-the-bounds.md) | Can talking restore the behaviour, and what stays aligned in a changing world? | If a pair is stable at the largest incidents and gains, every path below them stays within the same bounds. Talking helps only within a time window. The rules for talking and revising are chosen, not derived. |

Manuscript 1 was written separately, with a different model and different symbols. Its numbers cannot be compared directly with those of 2 and 3, which share one model and call each other parts 1 and 2.

## Corrected after review

The author supplied an adversarial review of manuscripts 1 and 2, with its own check script. Its numerical claims were rerun and agree with ours. It led to these corrections:

- **A prediction contradicted the model.** Manuscript 2 said that repaired harm stops contributing to later acts. In its equations an act feeds the account before it is repaired. The manuscript now compares three versions of that rule. The necessity of acknowledgement survives in all three; the necessity of revision depends strongly on the choice.
- **A wrong number.** The burden 65.6 was the value at step 3,000, not the equilibrium, which is 67.6. Our own check had confirmed the wrong label.
- **An inference from means.** Population means near the boundary do not show that pairs are stable. A control with random replacement was added.
- **Claims that went too far**, about inner experience and about change having to come from both sides.
- **Still open:** which version of the account rule to use as the basis, a warranted response counted as unsupported, and results recomputed for the other versions.

## Reproduce

```bash
cd papers/coupled-learners/code
python reproduce.py            # checks the reported numbers, about a minute
python reproduce.py --figures  # also redraws the figures
```

This needs numpy and a C compiler, and matplotlib for the figures. The script stops with an error if a number it checks is not reproduced. It covers the result tables of manuscripts 2 and 3 and most numbers in their text. The second-order simulation depends on how the compiler rounds: break rates differ by up to 5% from the printed ones between builds, so the check allows 5% there.

**The code of manuscript 1 is not here.** Its text refers to accompanying code, which was not supplied with the PDF. Table 1, the boundary of 61.8% and the growth factor 2.28 were recomputed separately and agree. Its recovery tests and other simulations were not rerun.

## How it connects to the repository

- **Alignment as bounds is not new here.** [Sufficient alignment](../sufficient-alignment/README.md) already defines alignment as a viability region rather than a point, for networks. Manuscript 3 cites it and gives explicit bounds for a pair.
- **Repair.** [`CollectiveAlignment.lean`](../../formalization/collective-alignment/CollectiveAlignment.lean) says when repair is worth its cost. Here the question is how much repair a pair needs to stay bounded.
- **Exit.** [`ExitOption.lean`](../../formalization/cumulative-accessibility/CumulativeAccessibility/ExitOption.lean) shows that a credible exit raises what an agent receives from its partner. In manuscript 2, exit is what keeps costly acknowledgement and revision in a population.
- **Duties to a relationship.** [Relational duties](../../research/relational-duties/README.md) lists "attempt repair" and "keep the other able to correct you". These are close to acknowledgement and revision.
- **Structure.** [Structural epistemic dynamics](../../research/structural-epistemic-dynamics/README.md) asks for a model in which the feedback changes the network itself. The present model is simpler: its rules and gains are set by hand, so it does not meet that request.
- **Ethics as derived (D55).** Manuscript 2 derives two corrective behaviours from the way a pair fails, and only then notes that they are usually called ethical.

**Do not show these manuscripts to the designer of the [incompatible accounts](../../research/incompatible-accounts/BRIEF.md) model before that design is frozen.** They contain a hypothesis about the same kind of phenomenon.

## Before submission

- **Read in full:** five sources in manuscript 2 and four in manuscript 3 are marked "not read in full". The references of manuscript 1 were not checked for this set.
- **Literature audit:** sources were found by targeted search. Nothing should be called new until an audit is done (D47).
- **No Lean proofs.** The proofs are on paper. The boundary in manuscript 2 was also compared with computed eigenvalues in 100,000 random cases. The harm budget and the bounds result are short enough to formalise.
- **Outside readers:** a mathematician and a psychologist.
- **For the author:** the `[AUTHOR: …]` items, and `[AUTEUR: …]` in the PDF: names, funding, ethics, AI-use statement, journal.

No personal records were collected or analysed for these manuscripts.
