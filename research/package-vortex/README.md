# Package vortex

**What.** A pre-registered test of whether a real reuse ecosystem shows the vortex of [#177](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/177): does each kept thing yield more than one kept thing (R > 1), and does that rate fall as the network grows (dilution)? The ecosystem is conda-forge. A package's "offspring" are later packages that depend on it, with each new package splitting one unit of credit over its parents.

**Status.** Done once, on 15 December 2026. Plan and code were committed before the run; exploratory follow-ups are marked. No human reader has checked it. Dialogue entry: D74.

**Result, with its limits.** Under the main measure, every 2019–2023 cohort gained 0.20 to 0.39 reuse offspring per package within three years, all well below 1 (V1 failed). The per-capita rate fell as the stock grew (V2 held, ρ = −0.95). Being reused went with being maintained (V4 held, correlation only). The depth test was inconclusive (V3). This measures reuse attribution in one packaging channel, not what causes a package to exist, and V1 was close to decided by the design (see RESULTS.md). The channel persists and grows on steady input from outside it, not by self-amplification.

**The vortex (D82).** [vortex/](vortex/RESULTS.md) tests whether the growing commons makes building faster, more efficient, more possible and better. At package level it does not, except that later cohorts last longer.

**The literature (D83).** [literature/](literature/RESULTS.md) looks at the coupled system: Python tools named in PubMed Central papers. Their share rose in every life-science field, and using papers combine more of them; new tools did not spread faster than old ones.

**The return direction (D84).** [return-flow/](return-flow/RESULTS.md) asks whether science gives tools back. It does, more each year, but less than it draws, and packages that cite a paper are depended on less than others.

**The coupled R (D85).** [coupled-r/](coupled-r/RESULTS.md) puts the loop between the commons and science in one unit. The pre-registered estimate is above one, but it rests on tools named after ordinary words; without them it is about 0.26.

**Reach (D86).** [reach/](reach/RESULTS.md) looks for the delta in the network. Links grow faster than packages, and what a typical package can use grows about 19% a year.

**Synthesis (D81, rewritten for D85, extended for D86).** [SYNTHESIS.md](SYNTHESIS.md) is the overall account of all the studies, with the models in #178, #180, #181 and #182.

**Follow-up (D78).** [rsi/](rsi/RESULTS.md) fits the idea-production form of a working paper on recursive self-improvement to the same data. The feedback ratio is about 0.47, the steady regime, and the share of builds spent on keeping existing packages rose from 74% to about 90%.

**Follow-up (D79).** [upkeep/](upkeep/RESULTS.md) tests whether upkeep and new versions go to what others depend on. They do, beyond age and past activity: about 10% more builds and 8% more new versions per doubling of dependents.

**Follow-up (D80).** [emergence/](emergence/RESULTS.md) asks whether new layers emerge, fade into ordinary attachment and lock in. New hubs first attract about twice what their size predicts, then settle; fading packages with many dependents are more often kept alive; absorption into Python did not show as a pre-registered result.

**Read.**
1. [PLAN.md](PLAN.md): the frozen plan, definitions, predictions and limits.
2. [RESULTS.md](RESULTS.md): results, sensitivities, exploratory follow-ups, and where the assistant is unsure.

**Run.** `python3 analyse.py --check` runs the toy-channel tests. The full run needs the two conda-forge index files; RESULTS.md says how.
