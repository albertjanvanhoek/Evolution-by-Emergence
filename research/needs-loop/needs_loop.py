"""Part B of research/needs-loop: kept things create new needs, and keeping costs.

The model and the predictions are in PLAN.md, committed before this file was run.

    python needs_loop.py            # full run, writes results/needs_loop.json
    python needs_loop.py --quick    # fewer runs, prints only

Standard library only. Seeded: every run gets its own random stream.
"""
from __future__ import annotations

import json
import math
import random
import statistics
import sys
from pathlib import Path

BASE = dict(v=2.0, d=0.01, B=100.0, s=1.0, w=50.0, K0=20, O0=20, cap=5000)
REF = 100.0  # repertoire at which search tools and growing neighbourhoods are scaled to 1


def poisson(mean: float, rng: random.Random) -> int:
    limit, k, prod = math.exp(-mean), 0, rng.random()
    while prod > limit:
        k += 1
        prod *= rng.random()
    return k


def tries(K: float, q: dict) -> float:
    """Tries per unit of time that the free budget pays for."""
    e = max(0.0, q["B"] + q["s"] * K)
    return e * K / REF if q["search"] == "tools" else e


def hit_rate(K: float, q: dict) -> float:
    """Rate at which one open need is met."""
    e = tries(K, q)
    if q["search"] == "nearby":
        return e / (K * q["w"] * (K / REF) ** q.get("a", 0.0))
    return 2 * e / (K * (K - 1))


def affordable(K: int, q: dict) -> bool:
    return q["s"] >= 0 or q["B"] + q["s"] * K >= 0


def run(q: dict, rng: random.Random, path: list | None = None) -> tuple[int, int, float]:
    """One run, counting only. Returns kept things, open needs and time at the end.

    When a new thing cannot be paid for, needs can only fade, so K is final.
    """
    K, O, t = q["K0"], q["O0"], 0.0
    while O > 0 and K < q["cap"]:
        if not affordable(K + 1, q):
            break
        p = hit_rate(K, q)
        t += rng.expovariate(O * (p + q["d"]))
        if rng.random() * (p + q["d"]) < p:
            K += 1
            O += poisson(q["v"], rng) - 1
        else:
            O -= 1
        if path is not None:
            path.append((t, K, O))
    return K, O, t


def final_size(q: dict) -> tuple[float, float]:
    """Turning point K* (R = 1) and final size, from the integral in PLAN.md."""
    k, stock, step, turn = float(q["K0"]), float(q["O0"]), 0.01, math.nan
    while stock > 0 and k < 10 * q["cap"]:
        gain = q["v"] - 1 - q["d"] / hit_rate(k + step / 2, q)
        if gain < 0 and math.isnan(turn):
            turn = k
        stock += gain * step
        k += step
    return turn, k


def goes_on(v: float, theta: float) -> float:
    """Chance that one open need starts an endless line, when a need is met with
    chance theta and each kept thing creates Poisson(v) needs."""
    x = 0.0  # chance that the line from one open need dies out
    for _ in range(200_000):
        new = (1 - theta) + theta * math.exp(v * (x - 1))
        if abs(new - x) < 1e-13:
            break
        x = new
    return 1 - x


def run_written_out(q: dict, rng: random.Random) -> int:
    """The same process with every thing, neighbour and pair written out.

    Each try really picks two things and looks up whether that pair meets a need.
    """
    w = int(q["w"])
    neighbours: list[list[int | None]] = []
    needs: dict[tuple[int, int], int] = {}

    def add_needs(x: int, n: int) -> None:
        if q["search"] == "nearby":
            pool = [y for y in neighbours[x] if y is not None]
        else:
            pool = None
        for _ in range(n):
            if pool is not None:
                y = rng.choice(pool)
            else:
                y = rng.randrange(len(neighbours) - 1)
                y += y >= x
            key = (x, y) if pool is not None else (min(x, y), max(x, y))
            needs[key] = needs.get(key, 0) + 1

    def add_thing() -> int:
        x = len(neighbours)
        known = rng.sample(range(x), min(w, x)) if x else []
        neighbours.append(known + [None] * (w - len(known)))
        return x

    for _ in range(q["K0"]):
        add_thing()
    for _ in range(q["O0"]):
        add_needs(rng.randrange(1, q["K0"]), 1)

    open_needs = q["O0"]
    while open_needs > 0 and len(neighbours) < q["cap"]:
        K = len(neighbours)
        dt = 1 / tries(K, q)
        for _ in range(poisson(open_needs * q["d"] * dt, rng)):  # fading
            if not open_needs:
                break
            key = rng.choices(list(needs), weights=list(needs.values()))[0]
            needs[key] -= 1
            if not needs[key]:
                del needs[key]
            open_needs -= 1
        x = rng.randrange(K)
        if q["search"] == "nearby":
            y = neighbours[x][rng.randrange(w)]
            key = (x, y)
        else:
            y = rng.randrange(K - 1)
            y += y >= x
            key = (min(x, y), max(x, y))
        if key in needs:
            needs[key] -= 1
            if not needs[key]:
                del needs[key]
            open_needs -= 1
            new = add_thing()
            n = poisson(q["v"], rng)
            add_needs(new, n)
            open_needs += n
    return len(neighbours)


def summary(values: list[float]) -> dict:
    z = sorted(values)
    cut = statistics.quantiles(z, n=20)
    return dict(median=statistics.median(z), low5=cut[0], high95=cut[-1])


def wilson(k: int, n: int) -> tuple[float, float]:
    z, p = 1.959964, k / n
    mid, half = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (mid - half) / (1 + z * z / n), (mid + half) / (1 + z * z / n)


DESIGNS = {
    "B1a everywhere, kept things pay for themselves": dict(search="everywhere", s=0.0),
    "B1b everywhere, kept things earn": dict(search="everywhere", s=1.0),
    "B1c nearby, kept things pay for themselves": dict(search="nearby", s=0.0),
    "B1d nearby, kept things cost more than they yield": dict(search="nearby", s=-0.5),
    "B1e nearby, kept things earn": dict(search="nearby", s=1.0),
    "B1f everywhere with search tools, kept things earn": dict(search="tools", s=1.0),
}


def main(quick: bool) -> dict:
    n = 20 if quick else 200
    out: dict = {"runs": n, "base": BASE, "B1": {}, "B2": [], "B3": [], "B4": {}, "B5": {}, "paths": {}}

    for name, change in DESIGNS.items():
        q = {**BASE, **change}
        ends = [run(q, random.Random(f"{name}-{i}")) for i in range(n)]
        row = summary([e[0] for e in ends])
        row["reached_cap"] = sum(e[0] >= q["cap"] for e in ends)
        if row["reached_cap"] == 0 and q["s"] >= 0:
            row["formula_turning_point"], row["formula_final"] = final_size(q)
        out["B1"][name] = row
        print(name, {k: round(x, 1) for k, x in row.items()}, flush=True)
        path: list = [(0.0, q["K0"], q["O0"])]
        run(q, random.Random(f"{name}-0"), path)
        out["paths"][name] = path[:: max(1, len(path) // 400)] + [path[-1]]

    m = 400 if quick else 4000
    for v, ratio in [(2, 0.8), (2, 1.2), (2, 1.5), (2, 2.0), (2, 4.0), (1.5, 4.0), (3, 1.0), (0.9, 100.0)]:
        q = {**BASE, "search": "nearby", "v": v, "B": 0.0, "s": ratio * BASE["d"] * BASE["w"], "O0": 1, "cap": 2000}
        k = sum(run(q, random.Random(f"B2-{v}-{ratio}-{i}"))[0] >= q["cap"] for i in range(m))
        theta = ratio / (1 + ratio)
        row = dict(v=v, s_over_dw=ratio, R=v * theta, runs=m, went_on=k / m, ci=wilson(k, m), formula=goes_on(v, theta))
        out["B2"].append(row)
        print("B2", {a: (round(x, 4) if isinstance(x, float) else x) for a, x in row.items()}, flush=True)

    g = 10 if quick else 40
    for i in range(13):
        v = 1 + 0.25 * i
        for j in range(13):
            ratio = 10 ** (-1 + j / 6)
            q = {**BASE, "search": "nearby", "v": v, "B": 0.0, "s": ratio * BASE["d"] * BASE["w"], "cap": 2000}
            k = sum(run(q, random.Random(f"B3-{i}-{j}-{r}"))[0] >= q["cap"] for r in range(g))
            out["B3"].append(dict(v=v, s_over_dw=ratio, share=k / g, predicted=bool(ratio * (v - 1) > 1)))
    wrong = [c for c in out["B3"] if (c["share"] > 0) and not c["predicted"]]
    print("B3 cells that go on where the formula says stop:", len(wrong), flush=True)

    for a in (0.25, 0.5):
        q = {**BASE, "search": "nearby", "B": 0.0, "a": a, "cap": 20000}
        ends = [run(q, random.Random(f"B4-{a}-{i}"))[0] for i in range(n)]
        row = summary(ends)
        row["reached_cap"] = sum(e >= q["cap"] for e in ends)
        row["formula_turning_point"], row["formula_final"] = final_size(q)
        out["B4"][str(a)] = row
        print("B4 power", a, {k: round(x, 1) for k, x in row.items()}, flush=True)

    e = 4 if quick else 40
    for name in list(DESIGNS)[0], list(DESIGNS)[2]:
        q = {**BASE, **DESIGNS[name]}
        row = summary([run_written_out(q, random.Random(f"B5-{name}-{i}")) for i in range(e)])
        row["runs"], row["count_version_median"] = e, out["B1"][name]["median"]
        out["B5"][name] = row
        print("B5", name, {k: round(x, 1) for k, x in row.items()}, flush=True)
    return out


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    result = main(quick)
    if not quick:
        target = Path(__file__).parent / "results" / "needs_loop.json"
        target.parent.mkdir(exist_ok=True)
        target.write_text(json.dumps(result, indent=1) + "\n")
