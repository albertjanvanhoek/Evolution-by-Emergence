"""Two controls using published aggregates on the package-study branch."""
import csv
from fractions import Fraction
from hashlib import sha256
import io
import json
from math import expm1, log
from random import Random

REVISION = "5016bda7bfd1475222f0f64ad37a9a09383f2c9e"
COUNTS = "literature/data/counts.json"
SNAPSHOTS = "reach/results/snapshots_{}_nodes.csv"
HASHES = {
    COUNTS: "df2fb7d4df1526f7606788beebf6b2878e83e0fdbfa7e08e38ee518f4a8e6cde",
    SNAPSHOTS.format("all"): "a624835b5c9093c01686c9dbee973edc600ee7e26c85a52aeb597f5cbfd05248",
    SNAPSHOTS.format("live"): "7641a53c74096b49305de1b6a222d8269877ba03f9f90b97643cca10c1382c40",
}
ROOTS = {'all': 8, 'live': 11}
ORDERS = ("frozen", "lagged", "pooled_hindsight", "annual_hindsight")


def read(folder, path):
    raw = (folder / path).read_bytes()
    if sha256(raw).hexdigest() != HASHES[path]:
        raise ValueError(f"{path} differs from {REVISION}. Check line endings.")
    return raw.decode("utf-8")


def selection(scores, budget):
    """Probability of making the cut when ties are broken uniformly."""
    if not 0 <= budget <= len(scores):
        raise ValueError("Invalid budget")
    choices = {}
    for tool, score in scores.items():
        above = sum(x > score for x in scores.values())
        tied = sum(x == score for x in scores.values())
        choices[tool] = Fraction(min(tied, max(0, budget - above)), tied)
    assert sum(choices.values()) == budget
    return choices


def rankings(folder):
    panel = json.loads(read(folder, COUNTS))
    tools = panel["pypi_first_upload"]
    assert len(tools) == 18 and all(int(t[:4]) < 2019 for t in tools.values())
    counts = {y: {} for y in range(2019, 2026)}
    for row in panel["counts"]:
        year, item = row["year"], row["item"]
        if row["domain"] == "all" and item in tools and year in counts:
            assert item not in counts[year] and row["count"] >= 0
            counts[year][item] = row["count"]
    assert all(c.keys() == tools.keys() for c in counts.values())
    years = range(2020, 2026)
    pooled = {i: sum(counts[y][i] for y in years) for i in tools}
    for b in range(len(tools) + 1):
        hits = dict.fromkeys(ORDERS, 0)
        for y in years:
            sources = counts[2019], counts[y - 1], pooled, counts[y]
            for label, scores in zip(ORDERS, sources, strict=True):
                p = selection(scores, b)
                hits[label] += sum(p[i] * counts[y][i] for i in tools)
        yield dict(checks=b, distinct_tools=b, matches=sum(pooled.values()), **hits)


def degree_sequence(snapshots, roots):
    """Same synthetic outdegree sequence in all generated histories of a panel."""
    degrees = [0] * roots
    links = 0
    for row in snapshots:
        added = row["nodes"] - len(degrees)
        q, r = divmod(row["links"] - links, added)
        if not (1 <= q <= q + bool(r) <= roots):
            raise ValueError("Extreme constructions need between one and as many arcs as roots per arrival")
        degrees.extend(q + (i < r) for i in range(added))
        links = row["links"]
    return degrees


def generated(degrees, roots, rule, seed=0):
    """Reachable sets stored as bit vectors. Old arcs are never rewritten."""
    rng = Random(seed)
    reachable = []
    used_roots = 0
    for i, d in enumerate(degrees):
        if i < roots:
            targets = []
        elif rule == "random":
            targets = rng.sample(range(i), d)
        elif rule == "roots":
            targets = list(range(d))
        elif rule == "chain":
            targets = [i - 1] if i > roots else []
            extra = d - len(targets)
            targets.extend((used_roots + j) % roots for j in range(extra))
            used_roots += extra
        else:
            raise ValueError(rule)
        assert len(set(targets)) == len(targets) == d
        bits = 0
        for j in targets:
            bits |= reachable[j] | (1 << j)
        reachable.append(bits)
        yield bits.bit_count()


def network_series(folder):
    for group in ("all", "live"):
        raw = read(folder, SNAPSHOTS.format(group))
        snapshots = [dict(date=r["date"], year=float(r["year"]), nodes=int(r["nodes"]),
                          links=int(r["links"]), observed=float(r["mean_reach"]))
                     for r in csv.DictReader(io.StringIO(raw))]
        roots = ROOTS[group]
        degrees = degree_sequence(snapshots, roots)
        for rule in ("roots", "chain", "random"):
            for seed in range(12 if rule == "random" else 1):
                reach = iter(generated(degrees, roots, rule, seed))
                label = rule if rule != "random" else f"draw_{seed:02}"
                total = sites = edges = 0
                for row in snapshots:
                    while sites < row["nodes"]:
                        edges += degrees[sites]
                        size = next(reach)
                        if rule == "roots":
                            assert size == degrees[sites]
                        if rule == "chain":
                            assert size == min(sites, edges)
                        total += size
                        sites += 1
                    assert edges == row["links"]
                    row[label] = total / sites
        for r in snapshots:
            yield dict(panel=group, **r)


def slope(x, y):
    xbar, ybar = sum(x) / len(x), sum(y) / len(y)
    return sum((a - xbar) * (b - ybar) for a, b in zip(x, y, strict=True)) / sum(
        (a - xbar) ** 2 for a in x)


def comparisons(series):
    for group in ("all", "live"):
        rows = [r for r in series if r["panel"] == group]
        years = [r["year"] for r in rows]
        sizes = [log(r["nodes"]) for r in rows]
        for label in ("observed", "roots", "chain", *(f"draw_{i:02}" for i in range(12))):
            values = [r[label] for r in rows]
            logs = list(map(log, values))
            annual = slope(years, logs)
            yield dict(panel=group, series=label, start=values[0], end=values[-1],
                       elasticity=slope(sizes, logs), log_per_year=annual,
                       growth_pct=100 * expm1(annual))
