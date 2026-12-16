# Source inventory and checks

16 December 2026 · [Research question](README.md) · [Evidence and limits](CONTEXT.md)

## Scope of the review

The snapshot precedes this note. [Main](https://github.com/albertjanvanhoek/Evolution-by-Emergence/tree/7911ad0ad8f5a58ebad8d6587a37b537feffbc5b) had 1,320 tracked files. The scan covered the recursive tree, including the book, essays, dialogue, papers, research, verification material, release files and bundled copies. Of these, 38 files reserved for the reader experiment were inventoried by path only. None was a Lean file. For the other 1,282 files the downloaded content was checked against its Git blob ID. The text search included extracted PDF and office text where available. Four PDFs yielded no substantive text. Images and binary datasets were outside the text search.

We compared all 29 open PR heads with this main snapshot. The review used their descriptions, changed research documents, scripts and Lean sources. It did not rerun every experiment or audit each dataset. For **Lean**, coverage extends to every tracked `.lean` file at every listed branch tip, including older work outside the open PRs. This excludes earlier commits no longer at a tip and external packages such as Mathlib. All versions were scanned programmatically. Close reading focused on statements, definitions, examples and counterexamples bearing on the question.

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
- [index.py](index.py) masks nested block comments, line comments and ordinary strings. It counts line-oriented declarations, commands and literal markers. `other_decl` covers `def`, `abbrev`, `structure`, `inductive`, `class` and `axiom`. No literal `sorry`, `admit`, `sorryAx` or `axiom` marker was found in the masked sources. This scan does not elaborate Lean, prove consistency, determine the dependencies of a theorem or certify the branches. No local Lean toolchain was available.

To regenerate in a Git clone containing the pinned commits, run `python3 research/renewal-audit/index.py` with Python 3.10 or later. This reads Git objects locally and rewrites only the two derived indexes. Keep the original manifest to reproduce the snapshot. The same generator was also tested against reconstructed Git trees containing the Lean paths at the 166 tips. Both indexes matched after substituting the original commit IDs.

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
