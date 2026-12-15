# The coupled R: results

*D85 · 15 December 2026 · pre-registered study, open for independent review*

**Status.** The [plan](PLAN.md) was pushed before any code (`e3b8231`). [study.py](study.py) was pushed before the fetch (`7e9482e`), and one toy check was corrected before the fetch (`83b4c1f`); the rule it tests is unchanged. On 15 December 2026, 22:24 to 22:40 UTC, 1,491 counts were fetched from PubMed Central and saved with their hash ([data/k.json](data/k.json)). No human reader has checked this.

**In one paragraph.** The pre-registered estimate says the coupled loop amplifies itself ($R_c$ = 2.9). It does not survive a look at what drives it. Seven science-born tools whose names are ordinary words ("particle", "derivative", "implicit", "lda", "crystals", "scholarly", "tonic") supply 85% of all paper counts for science-born tools, because a body search for the word finds papers that never used the tool. Leaving out 22 such names, judged after seeing the counts, gives $R_c$ ≈ 0.26 (0.16 to 0.39). A science-born tool would need about 42 papers within four years to replace itself; the ones with distinctive names average about 12, and the median is 1. One finding holds either way: tools whose PyPI text cites a paper are named in papers more often than other new tools (55% against 30% named in at least one paper). The best reading is that the coupled loop runs below one, perhaps by a factor of two to four once lifetime use is counted. That rests on an exploratory step, not on the pre-registered verdict.

![Papers naming each tool, and the coupled R of science-born tools](coupled_r.png)

*Figure.* **a**, share of tools named, together with "python", in at least $k$ PubMed Central papers within four years of their first conda-forge build, for new packages whose PyPI text cites a paper (n = 235) and for those that do not (n = 1,256); 2018–2022 cohorts of D84's sample. Tools with no paper are not drawn. **b**, for science-born tools, mean $k$ in each cohort times $q$, the PMC papers presenting a Python tool per paper naming one of 18 packages in that year (D84). Grey keeps all names, as pre-registered. Blue leaves out 22 names judged after the fact to be ordinary words or abbreviations ([word_names.txt](word_names.txt)).

## The predictions

| | Test | Result | Verdict |
|---|---|---|---|
| C1 | Science-born tools are used more by papers | effect on ln(1 + $k$) 0.67 (0.40 to 0.94); named in at least one paper: 55% against 30% | **Held** |
| C1, distinct names | same, 1,073 tools | 0.42 (0.17 to 0.68); 44% against 21% | **Held** |
| C2 | The coupled loop amplifies itself ($R_c$ > 1) | $R_c$ = 2.9 (1.1 to 5.2), 235 science-born tools | **Held, but not credible** (see below) |
| C2, distinct names | same, 143 tools | 1.4 (0.12 to 3.7) | **Unresolved** |

Source: [results/report.txt](results/report.txt), [results/results.json](results/results.json), counts per tool in [results/k_by_package.csv](results/k_by_package.csv). $q$ was 0.035 in 2018 and fell to 0.018 in 2022.

## Why the C2 verdict does not stand

The mean of $k$ is set by a few tools. Among science-born tools, "particle" alone (9,481 papers) gives 29% of the total. With "derivative" and "implicit" it gives two-thirds. These are words any physics or chemistry paper uses next to "python". The pre-registered guard, a distinct-name rule, did not catch them, because "derivative", "scholarly" and similar words are long enough to pass. The same holds for other tools, where "evaluate" (94,292 papers) and "access" (83,417) lead.

**Exploratory, not in the plan.** I wrote down 22 names that are ordinary words, abbreviations or terms of a field ([word_names.txt](word_names.txt)). I judged them from the names alone, for science-born tools with 10 or more papers, after seeing the counts. Leaving them out gives:
- $R_c$ = 0.26, bootstrap interval 0.16 to 0.39, from 213 tools;
- mean $k$ 11.6, median 1, largest 348 (goatools; scvi-tools has 347);
- $R_c$ per cohort between 0.09 and 0.55.

To reach $R_c$ = 1, a science-born tool would need about 42 papers in its first four years.

## What this says

1. **Science-born tools do reach papers.** More than half are named in at least one paper within four years, against under a third of other new tools. This holds on all names and on distinct names. Together with D84's finding that they gain fewer dependents in the channel, it says science-born tools feed the commons through people and papers rather than through other packages.
2. **The coupled loop probably runs below one.** On the cleaned counts, one science-born tool leads to about a quarter of a new tool a generation later. If lifetime use is two to three times four-year use (a guess, not measured), that would put $R_c$ near 0.5 to 0.8. That is still below one, but within the errors of $q$.
3. **So the commons does not grow by the loop alone.** Growth needs steady input from outside the loop: new people, new problems, new fields taking up Python. This is the same shape as inside conda-forge (D74, D78), one level up.

## Where I'm unsure or disagree

- **The headline rests on a step I chose after seeing the data.** The pre-registered verdict is "holds". I report "probably below one" because I can see that the verdict comes from word matches. But the list of 22 names is my own judgment. A reader should check it, and ideally repeat the count with a name test fixed in advance, for example the tool's own paper DOI cited in the reference list.
- **Four years is short.** It biases $R_c$ down, by an unknown factor.
- **$q$ is rough.** Its numerator misses tools presented in other words, and its denominator stands in for all Python-using papers with 18 packages. These errors pull in opposite directions and could each be a factor of two.
- **The cohorts mix births.** A conda-forge first build is not a tool's birth. Some sampled tools existed elsewhere for years before conda-forge built them.
- **Some PyPI names occur more than once** in the sample, because several conda-forge packages build from one PyPI project (aiida-core three times, apache-airflow nine times). None is among the largest counts.
- **One assistant, no outside reader.** Working agreement 7 applies.

## Reproduce

From `research/package-vortex`:

```sh
python3 coupled-r/study.py --check
(cd coupled-r/data && sha256sum -c k.sha256)
python3 coupled-r/study.py --analyse
python3 coupled-r/figure.py coupled-r/coupled_r.png   # needs matplotlib; includes the exploratory word list
python3 coupled-r/study.py --fetch                    # new fetch, about 17 minutes; counts will differ somewhat
```
