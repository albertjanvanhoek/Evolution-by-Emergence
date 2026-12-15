# A shared ceiling and the cost of a shared choice: results

*D75 · 15 December 2026 · model calculations, open for independent review*

**Status.** The [design](DESIGN.md) and predictions were committed before any calculation; the code was committed before the run. Addendum 1 in the design records two fixes made before any result was read. A second run from a clean folder gave identical output files on the same machine; on the CI machine the last digits differ, within 10⁻⁵. No human reader has checked this.

**In one paragraph.** PR #178 found that swapping one equally priced layout at 15 sites turns certain extinction into a small chance of surviving forever, in a world where every daughter gets a fresh resource patch. Under one shared resource flow, that contrast disappears. Every arm settles where each network has on average one daughter, and the swap changes how many networks the same flow carries by only 0.08%. When the two layouts compete in one population, the one that is cheaper on average holds 0.7 points more of the 15-site networks. Having all 51 exact layouts available for free adds at most 0.14% capacity, and at large caps it costs a little instead. A charge for holding a choice in common, priced by the rule from the reading note, erases that gain already at the smallest price tried. Kept as a standing index, it costs 2% to 7% of capacity and, at the highest price, leaves no network at a composite size. These are results of one model with an unmeasured price factor λ; they show what a ceiling and a price on shared choice do here, not what they do in nature.

![Capacity and composite share against the price of a shared choice](ceiling.png)

*Figure.* Cap 9, primary ceiling (one flow, shared in proportion to harvesting capacity). **a**, networks carried by the same flow with all 51 exact layouts, relative to regular rings only, in per cent. **b**, share of networks at the five composite sizes (9, 15, 21, 25, 27). The price of a choice among *m* layouts is λ × (half the hull perimeter of the producers who must hold it) × log₂ *m*, paid once per parent and cycle. Circles: paid only when the layout changes, by three producers. Squares: paid only when the layout changes, by all surviving producers. Triangles: paid every cycle by all surviving producers. Equilibrium mixes are exact (expected counts), so there are no error bars.

## The four predictions

| | Prediction (DESIGN.md) | Primary (cap 9) | Caps holding (of 19) | Equal-share ceiling | Verdict |
|---|---|---|---|---|---|
| C1 | Swapping A for B changes capacity by under 1% | 0.081% | 19 | 0.069% | **Held, robust** |
| C2 | In competition, B holds more 15-site networks than A | +0.73 points | 19 | +0.73 points | **Held, robust** |
| C3a | Free alternatives do not lower capacity ($N^*_X\ge N^*_R$) | +0.143% | 8 (caps 8–15) | +0.155% | **Held at cap 9, not robust** |
| C3b | A standing choice lowers capacity and composite share, strictly with λ | yes | 18 (not cap 17) | yes | **Held, robust** |

Sources: [data/report.txt](data/report.txt), [data/results.json](data/results.json).

## Details at cap 9, without a charge

| Arm | Critical harvest $H_c$ | Networks carried, vs rings | Share at composite sizes |
|---|---|---|---|
| R, rings only | 12.2662 | — | 34.8% |
| A, rings + A | 12.2586 | +0.055% | 35.1% |
| B, rings + B | 12.2478 | +0.136% | 35.4% |
| AB, both | 12.2495 | +0.123% | 35.4% |
| X, all 51 layouts | 12.2474 | +0.143% | 35.5% |

The critical harvests agree with PR #178's certificate: at harvest 12.250 to 12.255, B lies above its critical value and A and the rings below theirs. In AB the 15-site networks split 34.2% B, 33.4% A and 32.4% ring. In X, among 15-site networks, B holds 20.3%, A 20.0% and the ring 19.3%. Source: [data/primary.csv](data/primary.csv), mix by size in [data/sizes.csv](data/sizes.csv).

**Over caps.** C3a holds for caps 8 to 15 (+0.003% to +0.19%) and fails for caps 16 to 26 (−0.015% to −0.076%). So free alternatives are close to neutral, and their sign depends on the cap. Source: [data/caps.csv](data/caps.csv).

## The price of a shared choice (cap 9, all 51 layouts)

Networks carried relative to rings only:

| λ | three producers, on change | all producers, on change | all producers, every cycle |
|---|---|---|---|
| 0 | +0.14% | +0.14% | +0.14% |
| 0.25 | +0.04% | −0.23% | −2.1% |
| 0.5 | −0.07% | −0.61% | −3.3% |
| 1 | −0.28% | −1.4% | −4.4% |
| 2 | −0.71% | −2.8% | −5.4% |
| 4 | −1.6% | −6.4% | −7.0% |

Share at composite sizes falls from 35.5% (λ = 0) to 27.5% (three producers), 0% (all producers, on change) and 0% (every cycle) at λ = 4. At λ = 4 with all producers paying, no 15-site network is left in the mix, so the shares within 15 are undefined.

For scale: at λ = 0.25 a choice between two layouts at 15 sites costs about 1.8 work units when all twelve survivors must hold it, against about 36 for one daughter. Even that removes the gain from having alternatives, unless only a few producers must know.

**Checks.** Charging three producers never cost more capacity than charging all, and charging only on change never more than every cycle, at every λ. A direct iteration of the ceiling dynamics from one 17-site founder over 4,000 generations settled at the critical harvest to eleven digits (rings: 12.266155856501 against 12.266155856504; B: 12.247793219191 against 12.247793219194). The 40 tests of this folder and of PR #178 pass.

## What this says

1. **A ceiling turns a knife-edge into a small difference.** Without a ceiling, a tiny change in mean offspring decides between extinction and growth without limit. With one, every arm persists at mean offspring one, and the same change moves capacity by a tenth of a percent. That is the author's point about the package data: R per unit near one is what a lasting network should show, and what then varies is how much the shared capacity carries.
2. **Selection under a ceiling acts on share, and weakly.** B, cheaper on average to rebuild, wins a few tenths of a point of the 15-site networks from A and the ring.
3. **Alternatives at equal price buy almost nothing here.** Free, they add at most a tenth of a percent, and their sign flips with the cap.
4. **Holding a choice in common costs more than the alternatives give.** With this price rule, the benefit of having alternatives survives only if few producers need to know the choice. A choice held by all, every cycle, costs several per cent of capacity and pushes the population out of composite sizes. In EbE terms: what an alternative is worth depends on the upkeep of the shared knowledge it needs, and that upkeep scales with how many must carry it.

## Where I'm unsure or disagree

- **λ has no measured value.** The whole price axis is a sweep. If the physical price of holding a choice is far below 0.25 work per unit, the gain from free alternatives (≤ 0.15%) could survive. If it is above, it cannot.
- **The price rule is from a note, not a checked source.** $W(S)\log_2 m$ comes from the reading note the author shared, which cites an external preprint I could not open here. I used it as a modelling choice.
- **C1 was close to decided in advance.** PR #178's certificate already showed A and B within about 0.03% of the critical point, so a capacity difference far below 1% was expected. Its value is in showing the contrast, not in surprise.
- **One pool rule, one equal-share alternative.** Competition for space, correlated losses or a growing flow are not modelled. A growing flow (the author's "growing overall capacity") would raise $N^*$ for every arm alike in this model; it would not change the mix.
- **Recipes are still given.** Discovering an alternative is not priced, only holding or sharing a choice. That keeps the cost of learning itself outside this model.
- **Expected counts only.** With few networks, chance extinction would matter again.
- **One assistant, one model family.** A reader from outside should check the reduction to the critical harvest and the charge rule before anything here is cited (working agreement 7).

## Reproduce

From `research/prime-organizations`, standard library only:

```sh
python3 -B -m unittest ceiling.test_ceiling
python3 -B -m ceiling.run /tmp/ceiling && python3 -B -m ceiling.compare ceiling/data /tmp/ceiling
python3 -B -m ceiling.figure /tmp/ceiling.png      # needs matplotlib
```

The run takes about a minute. The equilibrium mixes come from nearly singular linear systems, so their last digits differ between machines; `ceiling.compare` checks agreement to a relative 10⁻⁵, and the verdicts exactly.
