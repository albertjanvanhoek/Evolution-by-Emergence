# The return direction: results

*D84 · 15 December 2026 · pre-registered study, open for independent review*

**Status.** The [plan](PLAN.md) was pushed to GitHub before any code (`1549cd1`), and [study.py](study.py) before the fetches (`683f4b3`). Between 22:00 and 22:12 UTC, 168 counts were fetched from PubMed Central and 2,100 package records from PyPI. Both are saved with their hashes in [data/](data/). The analysis rerun from a clean copy of the code gives identical files. No human reader has checked this.

**In one paragraph.** Science gives tools back, and more each year, but much less than it takes, and what it gives sits at the edge of the commons rather than at its base. Papers in PubMed Central that present a Python tool grew from 40 in 2014 to 572 in 2025, about 31% a year (A1 held). Papers that use the tools grew faster still, so the return per use fell from about 74 to 15 per 1,000, in every field (A4: "science mostly takes"). Among new conda-forge packages, the share whose PyPI text cites a paper rose from 12% in 2018 to about 18–21% (B1 held). But those packages gained fewer dependents in the channel than other packages of the same year (B2 against). The loop of D81 is closed, but it is not balanced. Science returns application tools, and the foundations that others build on come mostly from elsewhere.

![Return per use in PMC, share of new packages citing a paper, and their dependents](return_flow.png)

*Figure.* **a**, PubMed Central papers whose title or abstract presents a Python tool, per 1,000 papers whose text names one of the 18 packages of D83, 2014–2025. **b**, share of new conda-forge packages whose PyPI description, summary or project links cite a paper (blue), or cite a paper and ask to be cited (grey). The sample is 300 a year at random from packages with a PyPI source, 2018–2024, with 95% Wilson intervals. **c**, mean number of later conda-forge packages that list the package as a parent within two years, for packages that cite a paper and those that do not. The 2018 point for packages that cite a paper rests on one package with 62 dependents; the median is 0 in every group.

## The predictions

| | Test | Result | Verdict |
|---|---|---|---|
| A1 | Return papers grow | slope of ln(count) 0.27 a year (0.25 to 0.29); 40 papers in 2014, 572 in 2025 | **Held** |
| A2 | Return keeps pace with use | slope of ln(return/use) −0.14 a year (−0.17 to −0.10); not inside ±0.05 | **Not shown** |
| A3 | Return speeds up | same slope | **Not shown** |
| A4 | Science mostly takes | same slope, interval below 0; falls in all six fields (slopes −0.10 to −0.15) | **Held** |
| B1 | More new packages come from science | logit slope 0.064 a year (0.006 to 0.121) | **Held** |
| B2 | What science gives back feeds the commons | effect on ln(1 + dependents) −0.068 (−0.131 to −0.006) | **Against** |

The strict flag (cites a paper and asks to be cited) gives the same verdicts: B1 0.089 (0.019 to 0.159), B2 −0.096 (−0.161 to −0.032). Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json), yearly counts in [results/test_a_by_year.csv](results/test_a_by_year.csv).

## How good is the flag?

I read the text around the first match for 40 flagged packages drawn at random ([results/hand_check.csv](results/hand_check.csv)):

| Class | Count |
|---|---|
| (a) the package's own paper | 14 |
| (b) another paper: a method it implements, or a library it builds on | 7 |
| (c) not a paper: mostly a Zenodo software record, once a dataset | 19 |

So by the planned reading, about a third of flagged packages point first to their own paper. Read across the whole text, 20 of the 40 cite their own paper somewhere, 6 are unclear and 14 do not. Zenodo badges are the main source of noise.

An exploratory flag not in the plan leaves out Zenodo records. It gives the same verdicts: B1 0.085 (0.021 to 0.149), B2 −0.099 (−0.160 to −0.038). This is the assistant's own reading, and an outside reader should repeat it.

## What this says

1. **The loop of D81 is closed.** Science gives back tools, and in absolute terms more each year, both as papers that present tools and as a growing share of new packages that come with a paper.
2. **It is not balanced.** Use grows faster than return, about 50% a year against 31%. That fits a maturing commons, where each tool serves more users. But "science feeds the commons as much as it draws from it" is not what the data show.
3. **What science returns sits at the edge.** Packages that cite a paper are depended on less, not more, in the two years after they arrive. They look like end tools for a field (a solver, a pipeline, an analysis method) rather than layers others build on. In EbE's terms, the coupling with science adds leaves faster than it adds roots. The roots that later packages use come mostly from packages without a paper.

## Where I'm unsure or disagree

- **The flag is noisy.** Only a third to a half of flagged packages cite their own paper. Noise of this kind would weaken a real difference, not create one. But the noise is not random: Zenodo badges are common in well-kept general tools. The exploratory flag without Zenodo gives the same direction.
- **PyPI text is today's, not the text at first release.** A paper written later can raise the flag. That would make B1 look weaker for recent cohorts, not stronger.
- **Being depended on is one kind of feeding.** Science tools are mostly used by people, in scripts and papers, not by other packages, so B2 measures only the in-channel route. A tool that is cited by thousands of papers but imported by no package counts as a leaf here.
- **The PMC ratio mixes users.** Its denominator counts any paper that names one of 18 packages. As Python spreads, many of those papers only use a tool. A falling ratio is what any maturing tool ecosystem would show, so A4 does not single out science.
- **Phrases miss tools.** The title and abstract phrases miss tools presented in other words, and journals for software papers outside PMC (such as JOSS) are not counted on the PMC side.
- **One assistant, no outside reader.** Working agreement 7 applies.

## Reproduce

From `research/package-vortex`:

```sh
python3 return-flow/study.py --check
(cd return-flow/data && sha256sum -c pmc.sha256 pypi.sha256)
python3 return-flow/study.py --analyse                 # from the saved data
python3 return-flow/figure.py return-flow/return_flow.png   # needs matplotlib
# new fetches (counts and texts will differ somewhat):
python3 return-flow/study.py --fetch-pmc
EBE_DOWNLOAD_TS=1797340577 python3 return-flow/study.py --fetch-pypi --data DIR
```
