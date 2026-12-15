"""Reproduction spot-check for Amendment 5's growth run: rerun 10 random runs with the current code
and compare them field by field with emergence5_results.json.

Run:  python3 emergence5_spotcheck.py
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emergence5 as e5  # noqa: E402  (sets single-thread BLAS before numpy loads)

e5.set_world(e5.GRID)
res = json.loads((HERE / "emergence5_results.json").read_text())
jobs = e5.job_list()
pick = random.Random(2026).sample(range(len(jobs)), 10)
bad = 0
for i in pick:
    a = json.loads(json.dumps(e5.strict(e5.run_growth(jobs[i]))))
    b = res["runs"][i]
    same = a == b
    bad += not same
    diff = [k for k in a if a[k] != b.get(k)]
    print(jobs[i], "identical" if same else f"DIFFERENT in {diff[:6]}", "| kept", a["need_stats"]["kept_sites"], b["need_stats"]["kept_sites"])
print("runs with any difference:", bad)
