"""Reproduction spot-check for Amendment 4: rerun 12 random runs and 4 vortex pairs and compare
them field by field with emergence4_results.json.

Run:  python3 emergence4_spotcheck.py              single-threaded linear algebra, as the study ran
      python3 emergence4_spotcheck.py --threaded   numpy loaded first, so threaded rounding is used
"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
if "--threaded" in sys.argv:
    import numpy  # noqa: F401  loaded before emergence4 sets single-thread BLAS
import emergence4 as e4  # noqa: E402
import json, random, math
import numpy as np
res = json.loads((HERE / "emergence4_results.json").read_text())
jobs = e4.job_list(); rng = random.Random(2026)
pick = rng.sample(range(len(jobs)), 12)
def flat(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from flat(v, p + "/" + k)
    elif isinstance(x, list):
        for i, v in enumerate(x): yield from flat(v, f"{p}[{i}]")
    else: yield p, x
def compare(a, b):
    fa, fb = dict(flat(a)), dict(flat(b)); worst = 0.0; nd = 0; keys_differ = set(fa) ^ set(fb)
    for k in fa:
        x, y = fa[k], fb.get(k)
        if x == y: continue
        nd += 1
        if isinstance(x, (int, float)) and isinstance(y, (int, float)) and not isinstance(x, bool):
            worst = max(worst, abs(x - y) / max(1.0, abs(x), abs(y)))
        else: worst = float("inf")
    return nd, worst, len(keys_differ)
bad = 0
for i in pick:
    a = json.loads(json.dumps(e4.strict(e4.run_job(jobs[i])))); b = res["runs"][i]
    nd, w, kd = compare(a, b); bad += nd > 0
    print(jobs[i][0], jobs[i][2], "seed", jobs[i][4], "identical" if nd == 0 else f"{nd} values differ, worst relative {w:.2e}",
          "| functioning", a["functioning"], b["functioning"])
idx = {(v["pi"], v["seed"]): v for v in res["vortex"]}
for p in [(3.0, 1), (3.0, 10), (4.0, 31), (3.0, 21)]:
    a = json.loads(json.dumps(e4.strict(e4.vortex_pair(p)))); nd, w, kd = compare(a, idx[p]); bad += nd > 0
    print("vortex", p, "identical" if nd == 0 else f"{nd} values differ, worst relative {w:.2e}", "| criterion", a["criterion"], idx[p]["criterion"])
print("runs with any difference:", bad)
