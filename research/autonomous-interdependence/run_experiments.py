"""Reproduce the sweeps behind README.md (about 90 s on one core).

python run_experiments.py   -> data/runs.csv, data/leverage.csv, data/summary.csv, data/leverage_summary.csv
"""
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import peace_network as pn

OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)
REPS = 20

exps = []
for h in [0, 0.2, 0.4, 0.6, 0.8, 1.0]:
    exps.append(("E1_specialisation", dict(h=h)))
    exps.append(("E1b_specialisation_no_need_weight", dict(h=h, beta=0.0)))
for mu in [0, 0.25, 0.5, 0.75, 1.0]:
    exps.append(("E2_misperception", dict(h=0.8, mu=mu)))
for tau in [0, 0.01, 0.02, 0.04, 0.08, 0.16]:
    exps.append(("E3_extraction", dict(h=0.8, tau=tau)))
for q in [0, 0.15, 0.3, 0.45, 0.6]:
    exps.append(("E4_concentration", dict(h=0.8, q=q)))
for h in [0.4, 0.8, 1.0]:
    for w in ["random", "complementary"]:
        exps.append(("E5_wiring", dict(h=h, wiring=w)))
for mu in [0, 0.5, 1.0]:
    exps.append(("R1_c0_0.6_misperception", dict(h=0.8, mu=mu, c0=0.6)))
for h in [0, 0.4, 0.8, 1.0]:
    exps.append(("R1_c0_0.6_specialisation", dict(h=h, c0=0.6)))

rows = []
for name, kw in exps:
    for s in range(REPS):
        o = pn.run(kw, seed=s)
        o.update(kw)
        o["experiment"] = name
        o["seed"] = s
        rows.append(o)
runs = pd.DataFrame(rows)
runs.to_csv(OUT / "runs.csv", index=False)

lev_rows = []
for q in [0, 0.15, 0.3, 0.45, 0.6]:
    for s in range(6):
        L = pn.leverage(dict(h=0.8, q=q), seed=s)
        lev_rows.append(dict(q=q, seed=s, L_max=L.max(), L_mean=L.mean(),
                             L_dominant_mean=L[:4].mean(), L_others_mean=L[4:].mean()))
lev = pd.DataFrame(lev_rows)
lev.to_csv(OUT / "leverage.csv", index=False)

cols = ["breaks_per_node_100", "unmet_need", "collapsed", "sharing_share", "D_mean", "attacker_D_mean",
        "net_transfer_share", "transfer_direction", "share_attacks_same_channel", "share_edges_same_channel", "K",
        "share_attacks_on_extractors", "share_attacks_on_dominant", "share_attacks_by_dominant"]
parts = []
for name, by in [("E1_specialisation", "h"), ("E1b_specialisation_no_need_weight", "h"), ("E2_misperception", "mu"),
                 ("E3_extraction", "tau"), ("E4_concentration", "q"), ("E5_wiring", ["h", "wiring"]),
                 ("R1_c0_0.6_misperception", "mu"), ("R1_c0_0.6_specialisation", "h")]:
    g = runs[runs.experiment == name].groupby(by)
    m = g[cols].mean()
    m["breaks_se"] = g["breaks_per_node_100"].sem()
    m["collapsed_se"] = g["collapsed"].sem()
    m["n_seeds"] = g.size()
    m = m.reset_index()
    m.insert(0, "experiment", name)
    parts.append(m)
pd.concat(parts, ignore_index=True).to_csv(OUT / "summary.csv", index=False)
lev.groupby("q").agg(L_max=("L_max", "mean"), L_max_se=("L_max", "sem"), L_dominant=("L_dominant_mean", "mean"),
                     L_others=("L_others_mean", "mean"), n=("seed", "size")).reset_index().to_csv(
    OUT / "leverage_summary.csv", index=False)
print(len(runs), "runs written to", OUT)
