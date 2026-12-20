"""Follow-up to B1f, written after the full run (not in PLAN.md).

B1f assumed that search power grows in step with the number of kept things. How
strong does that have to be? Here search power grows as (K/100)**g:
g = 1 means that 1% more kept things make each paid try 1% more powerful.

    python followup_tools.py       # writes results/tools_followup.json
"""
import json
import random
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import needs_loop as nl  # noqa: E402

G = [1.0]


def tries(K, q):
    return max(0.0, q["B"] + q["s"] * K) * (K / nl.REF) ** G[0]


nl.tries = tries
out, n = [], 50
for v, g in [(2, 0.0), (2, 0.5), (2, 0.8), (2, 1.0), (2, 1.5), (0.9, 1.5)]:
    G[0] = g
    q = {**nl.BASE, "search": "everywhere", "v": v, "cap": 20000}
    ends = [nl.run(q, random.Random(f"tools-{v}-{g}-{i}"))[0] for i in range(n)]
    row = dict(v=v, g=g, runs=n, median=statistics.median(ends), reached_20000=sum(e >= q["cap"] for e in ends))
    if row["reached_20000"] == 0:
        row["formula_final"] = round(nl.final_size(q)[1], 1)
    row["R_at"] = {str(k): round(v * nl.hit_rate(k, q) / (nl.hit_rate(k, q) + q["d"]), 3) for k in (100, 1000, 10000, 1000000)}
    out.append(row)
    print(row, flush=True)
target = Path(__file__).parent / "results" / "tools_followup.json"
target.write_text(json.dumps(out, indent=1) + "\n")
