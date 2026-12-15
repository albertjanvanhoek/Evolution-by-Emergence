"""Part A of research/needs-loop: make, test, keep, build, with logic circuits.

A computer wires up random circuits from one simple part (a NAND gate: the output
is off only when both inputs are on). 22 useful jobs are listed in advance: NOT, and
AND, OR and XOR for 2 to 8 inputs. Six versions of the loop get the same number of
tries. The set-up follows the idea of Arthur and Polak (2006), reduced.

    python circuits.py            # full run, about 2 minutes on two cores
    python circuits.py --quick    # 2 repeats of 20 000 tries, prints only

Needs numpy for the two versions without a test. Seeded.
"""
from __future__ import annotations

import json
import os
import random
import statistics
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

N = 8                       # input variables
ROWS = 2 ** N
MASK = (1 << ROWS) - 1      # a circuit's behaviour is its 256-row truth table, as one integer
X = [sum(1 << r for r in range(ROWS) if (r >> i) & 1) for i in range(N)]
BITS = [np.array([(r >> i) & 1 for r in range(ROWS)], dtype=np.int64) for i in range(N)]


def f_and(ws):
    out = MASK
    for w in ws:
        out &= w
    return out


def f_or(ws):
    out = 0
    for w in ws:
        out |= w
    return out


def f_xor(ws):
    out = 0
    for w in ws:
        out ^= w
    return out


def f_not(ws):
    return MASK ^ ws[0]


def f_nand(ws):
    return MASK ^ (ws[0] & ws[1])


NAND = ("NAND", 2, f_nand)
TARGET = {f_not(X[:1]): ("NOT1", 1, f_not)}
for label, fn in (("AND", f_and), ("OR", f_or), ("XOR", f_xor)):
    for n_in in range(2, N + 1):
        TARGET[fn(X[:n_in])] = (f"{label}{n_in}", n_in, fn)
HARD = ("AND8", "OR8", "XOR8")


def pick_inputs(count, wires, unused, rng):
    """Inputs for one part: a loose wire with chance 0.7, otherwise any wire."""
    chosen = []
    for _ in range(count):
        if unused and rng.random() < 0.7:
            chosen.append(unused.pop(int(rng.random() * len(unused))))
        else:
            chosen.append(wires[int(rng.random() * len(wires))])
    return chosen


def tested(seed, tries, max_parts, build, only_hard=False):
    """Dice with a test. If `build`, what passes the test becomes a part."""
    rng, parts, found = random.Random(seed), [NAND], {}
    for t in range(1, tries + 1):
        wires = X[:rng.randint(1, N)]
        unused = list(wires)
        for _ in range(rng.randint(1, max_parts)):
            part = parts[int(rng.random() * len(parts))]
            out = part[2](pick_inputs(part[1], wires, unused, rng))
            wires = wires + [out]
            unused.append(out)
        job = TARGET.get(out)
        if job and job[0] not in found:
            found[job[0]] = t
            if build and (not only_hard or job[0] in HARD):
                parts.append(job)
    return found, len(parts)


def untested(seed, tries, keep):
    """Keep each new circuit with chance `keep`, useful or not, and build with it."""
    rng, parts, seen, found = random.Random(seed), [(2, np.array([1, 1, 1, 0]))], set(), {}
    for t in range(1, tries + 1):
        n = rng.randint(1, N)
        wires = BITS[:n]
        unused = list(wires)
        for _ in range(rng.randint(1, 6)):
            k, table = parts[int(rng.random() * len(parts))]
            index = 0
            for j, w in enumerate(pick_inputs(k, wires, unused, rng)):
                index = index + (w << j)
            out = table[index]
            wires = wires + [out]
            unused.append(out)
        o = int.from_bytes(np.packbits(out.astype(np.uint8), bitorder="little").tobytes(), "little")
        if o in TARGET:
            found.setdefault(TARGET[o][0], t)
        if o not in seen and 0 < o < MASK and rng.random() < keep:
            seen.add(o)
            parts.append((n, out[: 2 ** n].copy()))
    return found, len(parts)


VERSIONS = {
    "dice only": (tested, (6, False)),
    "dice only, up to 40 parts": (tested, (40, False)),
    "keep random results, no test": (untested, (1e-4,)),
    "keep everything, no test": (untested, (1.0,)),
    "full loop, only hard jobs rewarded": (tested, (6, True, True)),
    "full loop": (tested, (6, True)),
}


def job(args):
    version, seed, n_tries = args
    fn, rest = VERSIONS[version]
    return fn(seed, n_tries, *rest)


if __name__ == "__main__":
    quick = "--quick" in sys.argv
    repeats, n_tries = (2, 20_000) if quick else (10, 200_000)
    result = {"repeats": repeats, "tries": n_tries, "versions": {}}
    with Pool(os.cpu_count()) as pool:
        for version in VERSIONS:
            runs = pool.map(job, [(version, s, n_tries) for s in range(repeats)], chunksize=1)
            jobs = [len(f) for f, _ in runs]
            hard = [sum(h in f for h in HARD) for f, _ in runs]
            row = dict(
                jobs_median=statistics.median(jobs), jobs_range=[min(jobs), max(jobs)],
                hard_median=statistics.median(hard), hard_range=[min(hard), max(hard)],
                runs_reaching={h: sum(h in f for f, _ in runs) for h in HARD},
                parts_range=[min(p for _, p in runs), max(p for _, p in runs)],
                first_found=[f for f, _ in runs],
            )
            result["versions"][version] = row
            print(version, {k: v for k, v in row.items() if k != "first_found"}, flush=True)
    if not quick:
        target = Path(__file__).parent / "results" / "circuits.json"
        target.parent.mkdir(exist_ok=True)
        target.write_text(json.dumps(result, indent=1) + "\n")
