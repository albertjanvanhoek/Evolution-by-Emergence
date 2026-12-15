"""Reproduction spot-check for the Amendment 5 vortex run: rerun 6 random pairs and compare them
field by field with emergence5_vortex_results.json.

Run:  python3 emergence5_vortex_spotcheck.py
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import emergence5 as e5  # noqa: E402

e5.set_world(e5.GRID)
res = json.loads((HERE / "emergence5_vortex_results.json").read_text())
idx = {(x["v"], x["seed"]): x for x in res["vortex"]}
pick = random.Random(2026).sample(sorted(idx), 6)
bad = 0
for v, s in pick:
    a = json.loads(json.dumps(e5.strict(e5.vortex_pair5((v, s, res["kappa"], res["t_c"])))))
    same = a == idx[(v, s)]
    bad += not same
    print((v, s), "enrolled", a["enrolled"], "identical" if same else "DIFFERENT")
print("pairs with any difference:", bad)
