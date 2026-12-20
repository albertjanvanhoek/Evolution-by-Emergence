# The tensor theorem shared by ERH and abc

**13 December 2026** · [Original video](https://www.youtube.com/watch?v=R_n7xWQkWdU) · [OpenAI snapshot](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1) · [ERH checks](https://math.mit.edu/~drew/erh/) · [abc checks](https://math.mit.edu/~drew/abc/)

Download the [interactive source map](Riemann-abc-source-map.html) and open it locally to see the sources and select a proof path. The [EbE note](../EbE-retention-and-reinvestment.md) explains the proposed test of reuse. The report contains the ten links from the video. The CSV and JSON files can be read without running code.

## Evidence included

- `paths.csv` lists twelve paths in three exported solutions. Within each path, each theorem refers to the theorem on the next row. Each row links to source lines at the pinned revision.
- `erh.path.json`, `class.path.json` and `eff.path.json` contain the same paths in machine-readable form, with full names and SHA-256 digests of the uncompressed exports.
- `shared.csv` lists 252 shared files and their membership in the classical and effective abc import sets. The component column groups files by the first two segments after OAI.NumberTheory. The newlines column counts line-feed characters.
- `imports.json` contains all 1,414 local modules and their direct local imports. Roots count once. Mathlib and the Comparator challenge files are outside these sets.
- The Python scripts use Python 3.10 or later. Optional pydantic-core speeds up JSON decoding. The original source repository and large proof exports are not bundled.

## Reproduce the results

For the quick offline checks, see the [research folder](../README.md). To repeat the full extraction, start in this evidence directory. The commands copy the inputs into a temporary working directory so the original tables stay available for comparison. An existing Git clone containing the specified commit also works. The scanner reads Git objects directly.

```sh
set -eu
source_dir="$PWD"
work_dir="$(mktemp -d)"
cp *.py *.path.json layout.html.in "$work_dir/"
cd "$work_dir"
git clone --no-checkout https://github.com/openai/math.git openai-math
python3 scan_imports.py openai-math
diff -u "$source_dir/imports.json" imports.json
diff -u "$source_dir/shared.csv" shared.csv
python3 "$source_dir/../check_ebe_tensor.py" openai-math
curl -fL https://alpo.ge/statements_only.tar.gz -o statements_only.tar.gz
python3 check_examples.py statements_only.tar.gz
```

The statistics use ERH FormalConjectures, ABC Main and ABC Effective Main. The corresponding module counts are 1,081, 507 and 569. The two abc modules together reach 585 files. Their intersection with the ERH set has 252 files, with 116 under Transcendence/Tensor. The classical branch alone shares 243. For the 7 December archive the script checks the exact digest before reading the 41 main declarations. Run the example script without an argument to check the arithmetic alone.

The following commands require curl and Zstandard. The three downloads total about 407 MiB compressed and 3.28 GB after decompression. The pipeline reads a single export at a time and verifies the published SHA-256 digest on the decompressed bytes. Keep the sample JSON files for comparison.

```sh
curl -fL https://math.mit.edu/~drew/erh/exports/ExtendedRiemannHypothesis.solution.ndjson.zst -o erh.zst
curl -fL https://math.mit.edu/~drew/abc/exports/ClassicalABC.solution.ndjson.zst -o class.zst
curl -fL https://math.mit.edu/~drew/abc/exports/EffectiveABC.solution.ndjson.zst -o eff.zst
for name in erh class eff
do
  zstd -dc < "$name.zst" | python3 trace_proofs.py - > "$name.reproduced.json"
  diff -u "$name.path.json" "$name.reproduced.json"
done
python3 check_evidence.py
python3 make_report.py openai-math
diff -u "$source_dir/paths.csv" paths.csv
diff -u "$source_dir/Riemann-abc-source-map.html" Riemann-abc-source-map.html
cd "$source_dir"
```

## Interpretation

The report generator checks the listed theorem locations against the pinned source when given a Git clone. The table and HTML are generated from the same three path files.

The code follows explicit constant references from the proof values of theorem declarations to other theorem declarations in lean4export 3.1.0 data. It traverses applications, lambda bodies, projections, and let values and bodies. It skips binder types, declaration types, definition bodies and recursor internals. Breadth-first search finds one path to the specified target. An absent path under this rule would not establish independence.

All twelve paths reach [heightObstruction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Price/TensorHeight.lean#L47-L52). The endpoints are three Riemann-family results, three classical abc variants and six effective abc results. Several endpoints are variants of the same result. A reference can occur in a subsidiary case. For example, the path from the Dirichlet GRH theorem goes through its modulus-one case. Other paths can coexist.

This analysis identifies explicit reuse. It does not show that the shared theorem is indispensable or that every imported file contributes to the final conclusions. The hashes check correspondence to Andrew Sutherland’s published exports. No Lean compilation or kernel replay was performed for this analysis. The review does not certify every line in a manuscript or establish priority.
