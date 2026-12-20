"""Exploratory replay using the PubMed Central counts saved in EbE PR #179.

Python 3.10+ standard library only. Inputs are read-only.
  python search_order.py path/to/research/package-vortex
  python search_order.py --download
The second command fetches only the four pinned public input files from GitHub.
No PMC queries, package installation, or local file writes.
"""
import argparse
import csv
import io
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
from statistics import median
from urllib.request import urlopen

REV = "e714cae4548dbc850cb74fc0058b1b020160576f"
URL = ("https://raw.githubusercontent.com/albertjanvanhoek/Evolution-by-Emergence/"
       + REV + "/research/package-vortex/")
HASHES = {
    "literature/data/counts.json": "df2fb7d4df1526f7606788beebf6b2878e83e0fdbfa7e08e38ee518f4a8e6cde",
    "return-flow/data/pmc.json": "29677057c74543e40925411bbfc78fd63361d758fda9c00df9ca18b7ccd4ca52",
    "coupled-r/results/k_by_package.csv": "2a55628f72fda41538f59f95dad729f89adfb35a8196c65a571540750020bd44",
    "coupled-r/word_names.txt": "265dba75099b3cbe82c58168bf7c6d1ed0688f7a6c572680c1bc3bd1ad2810e1",
}


def read_inputs(folder=None):
    """Check all four inputs before parsing. Only the explicit download mode uses HTTP."""
    inputs = {}
    for path, digest in HASHES.items():
        if folder is None:
            with urlopen(URL + path, timeout=30) as reply:
                data = reply.read()
        else:
            data = (folder / path).read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"{path} differs from the pinned input. Check revision and line endings.")
        inputs[path] = data.decode("utf-8")
    return inputs


def read():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("folder", type=Path, nargs="?")
    source.add_argument("--download", action="store_true")
    args = parser.parse_args()
    inputs = read_inputs(args.folder)
    obj = json.loads(inputs["literature/data/counts.json"])
    releases = obj["pypi_first_upload"]
    if len(releases) != 18 or max(int(x[:4]) for x in releases.values()) != 2018:
        raise ValueError("Unexpected package panel or release years")
    groups = {}
    for row in obj["counts"]:
        counts = groups.setdefault(row["domain"], {}).setdefault(row["year"], {})
        if row["item"] in counts or row["count"] < 0:
            raise ValueError("Duplicate or negative count")
        counts[row["item"]] = row["count"]
    if len(obj["counts"]) != 2340:
        raise ValueError("Incomplete mention panel")
    return tuple(releases), groups, inputs


def ranks(tools, scores):
    # Mean position under a uniform order within equal scores.
    return {i: 1 + sum(scores[j] > scores[i] for j in tools)
            + F(sum(scores[j] == scores[i] for j in tools) - 1, 2) for i in tools}


def compare(tools, counts, start=2020, end=2025):
    """Same targets and prices for every order. Each mention is a paper-tool pair."""
    if start > end:
        raise ValueError("Empty evaluation period")
    years = range(start, end + 1)
    pooled = {i: sum(counts[t][i] for t in years) for i in tools}
    n = sum(pooled.values())
    if n <= 0:
        raise ValueError("No targets in this period")

    def cost(source):
        total = F(0)
        for t in years:
            order = ranks(tools, source(t))
            total += sum(counts[t][i] * order[i] for i in tools)
        return total

    frozen = cost(lambda t: counts[start - 1])
    lagged = cost(lambda t: counts[t - 1])
    static = cost(lambda t: pooled)
    yearly = cost(lambda t: counts[t])
    # Independent pairwise accounting. Every inverted pair adds its
    # count difference to linear search cost, half that amount on a tie.
    pairs = []
    for i, j in combinations(tools, 2):
        change = min(pooled[i], pooled[j]) - sum(min(counts[t][i], counts[t][j]) for t in years)
        loss = F(0)
        for t in years:
            previous = counts[t - 1][i] - counts[t - 1][j]
            now = counts[t][i] - counts[t][j]
            if previous == 0:
                loss += F(abs(now), 2)
            elif previous * now < 0:
                loss += abs(now)
        pairs.append((change - loss, i, j, change, loss))
    if (static - yearly != sum(p[3] for p in pairs)
            or lagged - yearly != sum(p[4] for p in pairs)
            or static - lagged != sum(p[0] for p in pairs)):
        raise ArithmeticError("Pairwise contributions disagree with the direct rank costs")
    if yearly > min(lagged, static) or static > frozen:
        raise ArithmeticError("Hindsight optimum exceeded a feasible comparison")
    return n, frozen, lagged, static, yearly, pairs


def show(label, result):
    n, frozen, lagged, static, yearly, _ = result
    means = [float(x / n) for x in (frozen, lagged, static, yearly)]
    print(f"{label:16} {n:7d}", *(f"{v:9.5f}" for v in means),
          f"{float(1-lagged/frozen):9.3%} {float(1-lagged/static):9.3%}")


def coupling(inputs, counts):
    """D85 point estimates. This check does not bootstrap or refit the regressions."""
    papers = json.loads(inputs["return-flow/data/pmc.json"])["counts"]
    supply = {r["year"]: r["count"] for r in papers
              if r["domain"] == "all" and r["item"] == "return"}
    q = {t: F(k, counts[t]["any"]) for t, k in supply.items()}
    rows = list(csv.DictReader(io.StringIO(inputs["coupled-r/results/k_by_package.csv"])))
    words = {x.strip() for x in inputs["coupled-r/word_names.txt"].splitlines()
             if x.strip() and not x.startswith("#")}
    if len(rows) != 1491 or len(words) != 22:
        raise ValueError("Unexpected tool sample or exclusions")
    flagged = [r for r in rows if int(r["cites_paper"])]
    for label, rs in (("primary", flagged),
                      ("distinct", [r for r in flagged if int(r["distinct_name"])]),
                      ("post-hoc", [r for r in flagged if r["pypi"] not in words])):
        product = sum(int(r["k"]) * q[int(r["cohort"])] for r in rs) / len(rs)
        hits = [r for r in rs if int(r["k"])]
        missed = sum(int(r["dependents_2y"]) == 0 for r in hits)
        print(label, "flagged", len(rs), "mean k*q", round(float(product), 6),
              "positive PMC hits", len(hits), "of which no two-year dependent", missed)
    print("2025 return-paper proxy:", supply[2025])
    mentions = sum(n for item, n in counts[2025].items() if item not in ("any", "total"))
    print("Same-year illustration of multiplicity, not the D85 estimate:",
          float(mentions*q[2025]))


def shuffle_check(tools, counts):
    # Every ordering preserves the pooled mix of targets. The 2019 baseline
    # remains first. Change only which year's counts predict each next year.
    years = range(2020, 2026)
    costs = {}
    for previous in range(2019, 2026):
        order = ranks(tools, counts[previous])
        for current in years:
            costs[previous, current] = sum(counts[current][i] * order[i] for i in tools)

    def total(seq):
        return sum(costs[a, b] for a, b in zip((2019, *seq), seq))

    actual = total(tuple(years))
    permuted = [total(perm) for perm in permutations(years)]
    print("Temporal-order diagnostic (includes observed sequence):",
          "at least as good", sum(s <= actual for s in permuted),
          "of", len(permuted), "median total checks", median(permuted))
    return actual


def main():
    tools, domains, inputs = read()
    all_counts = domains["all"]
    result = compare(tools, all_counts)
    n, frozen, lagged, static, yearly, pairs = result
    print("Input SHA-256 verified. Lower mean rank is better.")
    print("Field              pairs    frozen    lagged    static    yearly  vsFrozen  vsStatic")
    for field in ("all", *sorted(set(domains) - {"all"})):
        show(field, compare(tools, domains[field]))
    print("Total checks (frozen, lagged, static hindsight, yearly hindsight):",
          frozen, lagged, static, yearly)
    print("Time variation, lag loss, net vs best static:", static-yearly,
          lagged-yearly, static-lagged)
    print("Break-even total update cost per target vs best static:", float((static-lagged)/n))
    print("Positive, negative and neutral pairs:",
          sum(x[0] > 0 for x in pairs), sum(x[0] < 0 for x in pairs),
          sum(x[0] == 0 for x in pairs))
    print("Five largest pair gains and three largest losses (checks):")
    ordered = sorted(pairs, reverse=True)
    for gain, left, right, potential, loss in ordered[:5] + ordered[-3:]:
        print(left, right, "potential", potential, "lag loss", loss, "net", gain)
    print("Start-year sensitivity, all ending 2025. Frozen uses the year before each start.")
    for start in range(2020, 2025):
        show(f"{start}-25", compare(tools, all_counts, start))
    print("Omit one tool and rerank both policies:")
    for omitted in tools:
        show(omitted, compare([i for i in tools if i != omitted], all_counts))
    print("Yearly example. Columns are year, NumPy count, TensorFlow count.")
    for year in range(2019, 2026):
        print(year, all_counts[year]["numpy"], all_counts[year]["tensorflow"])
    print("2025 paper-tool pairs and papers naming any listed tool:",
          sum(all_counts[2025][i] for i in tools), all_counts[2025]["any"])

    if shuffle_check(tools, all_counts) != lagged:
        raise ArithmeticError("Two versions of the lagged rule disagree")
    coupling(inputs, all_counts)


if __name__ == "__main__":
    main()
