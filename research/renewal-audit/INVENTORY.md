# Source inventory and checks

16 December 2026 · [Research question](README.md) · [Evidence and limits](CONTEXT.md)

## Scope of the review

The snapshot precedes this note. [Main](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b) had 1,320 tracked files. The scan covered the recursive tree, including the book, essays, dialogue, papers, research, verification material, release files and bundled copies. Of these, 38 files reserved for the reader experiment were inventoried by path only. None was a Lean file. For the other 1,282 files the downloaded content was checked against its Git blob ID. The text search included extracted PDF and office text where available. Four PDFs yielded no substantive text. Images and binary datasets were outside the text search.

We compared all 29 open PR heads with this main snapshot. The review used their descriptions, changed research documents, scripts and Lean sources. It did not rerun every experiment or audit each dataset. For **Lean**, coverage extends to every tracked `.lean` file at every listed branch tip, including older work outside the open PRs. The initial index excludes earlier commits no longer at a tip and external packages such as Mathlib. The [follow-up](#looking-behind-the-branches) also searches earlier revisions. All versions were scanned programmatically. Close reading focused on statements, definitions, examples and counterexamples bearing on the question.

| Location on main | Lean paths | In the local import graph of EbECore, including the root | Named core checks located here |
|---|---:|---:|---:|
| Cumulative accessibility | 99 | 47 | 70 |
| Anchored correctability | 35 | 20 | 18 |
| SCAP seed, both directories | 19 | 0 | 0 |
| Organizational depth verification | 7 | 0 | 0 |
| Persistence drift | 6 | 4 | 5 |
| Yang–Mills research | 5 | 0 | 0 |
| Collective alignment | 3 | 3 | 3 |
| Transparent pricing | 3 | 0 | 0 |
| Affinity, core, Room paper, cumulative reproduction and existence sketch, one each | 5 | 1 | 0 |
| **Total** | **182** | **75** | **96** |

Some files repeat byte for byte. Main has 167 distinct Lean blobs and 52,722 lines counting all paths. The 96 distinct names checked and printed in [EbECore](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/ebe-core/EbECore.lean) resolve to declarations in 43 files. Its own file imports 42 local modules directly, with 32 more reached through them. Another 107 paths sit outside that import graph. The separate [VerificationSurface](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b/formalization/cumulative-accessibility/CumulativeAccessibility/VerificationSurface.lean) has 834 distinct `#print axioms` targets. These lists overlap. A module can be checked elsewhere even when absent from the core.

## How to use the indexes

- [HEADS.csv](HEADS.csv) records 167 branch references at 166 distinct commits. Two branches pointed to the same commit. The first row is main. The next 29 pin the open PRs.
- [LEAN.csv](LEAN.csv) has one row per path and Git blob across those commits, 301 rows covering 192 distinct paths and 286 distinct blobs. Filter `scope` to `main` for 182 rows. `open` adds five rows. [#160](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/160) contributes one new module and two changed audit files. [#188](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/188) contributes the network version at `b43ecbf` and its audit. The [access comparison](REACH.md) also examines its superseded draft at `90e38ce`. Earlier revisions are outside the branch-tip totals. `other` adds 114 rows, including earlier revisions, a moved path and six files unique by path to the older work represented by [#62](https://github.com/albertjanvanhoek/Evolution-by-Emergence/pull/62). This ordering counts any shared version only once per path. Use `sample_commit` with `path` to locate a version. `branch_count` counts all branch tips carrying that combination.
- [CORE.csv](CORE.csv) follows the reading order of `EbECore.lean` and gives the declaration path and line on the pinned main. The index checks that the names in `#check` and `#print axioms` match and requires a unique match for the final component of each name within the local import graph.
- [index.py](index.py) masks nested block comments, line comments and ordinary strings. It counts line-oriented declarations, commands and literal markers. `other_decl` covers `def`, `abbrev`, `structure`, `inductive`, `class` and `axiom`. No literal `sorry`, `admit`, `sorryAx` or `axiom` marker was found in the masked sources. This scan does not elaborate Lean, prove consistency, determine the dependencies of a theorem or certify the branches. The initial survey ran without a local Lean toolchain.

To regenerate in a Git clone containing the pinned commits, run `python3 research/renewal-audit/index.py` with Python 3.10 or later. This reads Git objects locally and rewrites only the two derived indexes. Keep the original manifest to reproduce the snapshot. The same generator was also tested against reconstructed Git trees containing the Lean paths at the 166 tips. Both indexes matched after substituting the original commit IDs.

## Looking behind the branches

The follow-up reproduced both indexes byte for byte in a full Git checkout. It included the audit branch itself at [340632c](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/340632cb724eb2c539f1bf871aa0a7bba77b6624), bringing the checkout to 168 remote branches and 30 open pull requests. That commit added no Lean source. All 186 pull request heads advertised by Git at the time were reachable in the checkout. The histories behind the 166 distinct commits in [HEADS.csv](HEADS.csv) contained 2,844 commits. The extra audit commit brought the total to 2,845. These are counts at the start of the follow-up. They exclude the work it added here.

[history.py](history.py) reads every distinct tracked Lean source in the pinned histories, verifies its Git blob identity and searches declarations. There are **206 paths, 740 path and content combinations, and 723 distinct source texts**. Of the 723, 286 occur at branch tips and **437** survive only in the history of this snapshot. Identical copies count once per blob. A changed comment can produce a new blob. The numbers count texts, not independent proofs. The history includes sources later removed or corrected. The checks for literal proof placeholders above apply only to the original branch-tip survey.

Run from the root of a full clone. The optional pattern searches declaration names. Each hit gives a revision, path and line. The same declaration can appear in several versions.

```sh
python3 -B research/renewal-audit/history.py
python3 -B research/renewal-audit/history.py 'generatedPromotion_fixedGeneratorClosure_iff' --retired
python3 -B research/renewal-audit/history.py 'new_rule_event|emergentUnder|opportunity_alone'
```

Two historical attempts help locate the question. Neither is part of the current Lean core.

- A [retired proof](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/97da01e1435960360c3338be1a19071a009ef2d3/formalization/cumulative-accessibility/CumulativeAccessibility/EmergenceDrivenRecursion.lean#L86-L143) says that making an already generable child available at the start cannot expand the full closure under the same fixed generator. Any construction that uses that child can start by making it. It may still miss a deadline. The [route was removed](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/2e4e26896eb256117e909d3ef8035ef3440d6b38). On main, [GenerativeClosure](../../formalization/cumulative-accessibility/CumulativeAccessibility/GenerativeClosure.lean#L92-L154) demonstrates the narrower gain from having a second round.
- A [different retired approach](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/1e85ef73c99b6dc8770361c411ce9ba730507c83/formalization/cumulative-accessibility/CumulativeAccessibility/EmergenceDrivenOperatorEvolution.lean#L43-L66) activated an operator when a capacity was active and certified. Its [removal](https://github.com/albertjanvanhoek/Evolution-by-Emergence/commit/e9dcda44f92058a48cb0e7173860e4b76ecd7561) matters. The current [GeneratorRuleEvolution](../../formalization/cumulative-accessibility/CumulativeAccessibility/GeneratorRuleEvolution.lean#L8-L68) compares what two rules can generate at fixed availability. [PolicyLearning](../../formalization/cumulative-accessibility/CumulativeAccessibility/PolicyLearning.lean#L29-L57) shows how the action can change while the policy stays fixed.

Apply this distinction to [the new example](SUPPORT.md). On a copy with only A active and no outside input, A cannot activate B directly at step 8 but can at step 9. On a copy with both active, the pair fails after losing the other two nodes at step 8 and survives the same loss at step 9. The effective relation changed. A complete four-node trajectory governed by one fixed law already allowed that change. Nothing here proves that the law itself evolved or that a new task outside the original set of possibilities was invented.

The follow-up rebuilt [the pinned #188 source](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/b43ecbf49ed855dfb8f369bd4977b8039a1d68d6/formalization/ebe-model/EbEModel.lean) and [the new standalone proof](Support.lean) with Lean 4.33.0. It did not rebuild the Mathlib packages or historical proof trees. It also reran both Python replays below and the 14 timing tests from #187. [Reproduction commands](SUPPORT.md#verification).

## Replay the example

Use [the recorded #187 directory](https://github.com/albertjanvanhoek/Evolution-by-Emergence/blob/30ae3bd86d681248eb8c182850721d5ad41043ed/research/renewal-timing/README.md) at commit `30ae3bd86d681248eb8c182850721d5ad41043ed`. From that directory, `python3 -B -m unittest -q test_timing` passed 14 tests. Run this additional snippet there to reproduce the three rows in the [comparison](README.md). Role masks are A = 1, B = 2 and C = 4. The full state 7 is fixed in both maps, so a return to 7 is equivalent to reaching its singleton cycle. A complete orbit decides continuation because the map is deterministic on eight states.

```python
from hidden import ABC, DORMANT
from renewal import contains, orbit, persists, roles, table, without

for rules in (ABC, DORMANT):
    f = table(rules)
    print("next states", [roles(y) for y in f])
    for name, succeeds in [
        ("next B", lambda x: f[x] & 2),
        ("continues", lambda x: persists(f, x)),
        ("all together again", lambda x: 7 in orbit(f, f[x])[1]),
    ]:
        good = {x for x in range(8) if succeeds(x)}
        print(name, [roles(x) for x in sorted(good)
                     if not any(y != x and contains(x, y) for y in good)])
    for i in range(3):
        assert not persists(without(rules, i), 7)
    print("block AC making B", [persists(without(rules, 1, 5), x) for x in (5, 7)])
```

The last print for each network asks about the same permanent loss starting from AC or ABC. The first network gives `[False, False]` and the second gives `[False, True]`. Suppressing all production of any one role always fails from ABC in both. The replay uses the existing code with its supplied rule tables. It adds no data about how those rules arose.
