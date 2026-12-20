"""Follow-up to B3, written after the full run (not in PLAN.md).

Two grid cells went on where the formula says stop. Is that the process, or the
choice to stop counting at 2000 kept things? Rerun both cells with higher stops.

    python followup_b3.py           # writes results/b3_followup.json
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import needs_loop as nl  # noqa: E402

here = Path(__file__).parent / "results"
cells = [c for c in json.loads((here / "needs_loop.json").read_text())["B3"] if c["share"] > 0 and not c["predicted"]]
out, n = [], 400
for c in cells:
    for cap in (2000, 8000, 32000):
        q = {**nl.BASE, "search": "nearby", "v": c["v"], "B": 0.0, "s": c["s_over_dw"] * nl.BASE["d"] * nl.BASE["w"], "cap": cap}
        k = sum(nl.run(q, random.Random(f"chk-{i}"))[0] >= cap for i in range(n))
        row = dict(v=c["v"], s_over_dw=c["s_over_dw"], distance_to_line=c["s_over_dw"] * (c["v"] - 1), stop_at=cap, reached=k, runs=n)
        out.append(row)
        print(row)
(here / "b3_followup.json").write_text(json.dumps(out, indent=1) + "\n")
