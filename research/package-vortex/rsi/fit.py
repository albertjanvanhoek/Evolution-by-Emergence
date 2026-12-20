"""Fit the idea-production form of the RSI working paper to conda-forge (rsi/PLAN.md, D78).

Run from research/package-vortex:
    python3 rsi/fit.py --check
    EBE_DOWNLOAD_TS=1797340577 python3 rsi/fit.py --data DIR
Writes rsi/results/series.csv, rsi/results/results.json and rsi/results/report.txt.
Needs numpy, and analyse.py from the folder above.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from analyse import build, halfyears, load  # noqa: E402


def bounds(label):
    y, h = int(label[:4]), int(label[-1])
    a = dt.datetime(y, 1 if h == 1 else 7, 1, tzinfo=dt.timezone.utc).timestamp()
    b = dt.datetime(y if h == 1 else y + 1, 7 if h == 1 else 1, 1, tzinfo=dt.timezone.utc).timestamp()
    return a, b


def series(recs, info, now):
    rows = []
    for r in halfyears(info, now):
        a, b = bounds(r["half"])
        b_obs = min(b, now)
        scale = (b - a) / (b_obs - a)
        builds = active = 0
        for name, rs in recs.items():
            if info[name]["base"]:
                continue
            k = sum(1 for t, _, _ in rs if t is not None and a <= t < b_obs)
            builds += k
            active += k > 0
        rows.append(dict(half=r["half"], stock=r["stock"], credited=r["births"] * scale,
                         all_new=(r["births"] + r["immigrants"]) * scale,
                         builds=builds * scale, active=active * scale, observed_share=r["observed_share"]))
    return rows


def ols(y, *xs):
    X = np.column_stack([np.ones(len(y)), *xs])
    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y - X @ coef
    dof = len(y) - X.shape[1]
    cov = (resid @ resid / dof) * np.linalg.inv(X.T @ X)
    return coef, np.sqrt(np.diag(cov)), dof


T975 = {14: 2.145, 13: 2.160}  # Student t, 97.5%, for 16 points with 2 or 3 parameters


def fits(Q, Qdot, R, reps=2000, seed=0):
    lq, ld, lr = np.log(Q), np.log(Qdot), np.log(R)
    cb, sb, dof = ols(ld - lq, lq)
    b = dict(b=cb[1], lo=cb[1] - T975[dof] * sb[1], hi=cb[1] + T975[dof] * sb[1])
    c2, s2, dof2 = ols(ld, lr, lq)
    c3, s3, dof3 = ols(lr, lq)
    lam, gam, s = c2[1], c2[2], c3[1]
    beta = 1 - gam
    F = lam * s / beta if beta > 0 else float("nan")
    rng = np.random.default_rng(seed)
    Fs, undefined = [], 0
    n = len(Q)
    for _ in range(reps):
        i = rng.integers(0, n, n)
        if len(set(i.tolist())) < 4:
            undefined += 1
            continue
        k2, *_ = np.linalg.lstsq(np.column_stack([np.ones(n), lr[i], lq[i]]), ld[i], rcond=None)
        k3, *_ = np.linalg.lstsq(np.column_stack([np.ones(n), lq[i]]), lr[i], rcond=None)
        bt = 1 - k2[2]
        if bt <= 0:
            undefined += 1
            continue
        Fs.append(k2[1] * k3[1] / bt)
    Fs = np.array(Fs)
    return dict(reduced=b,
                idea=dict(lam=lam, lam_se=s2[1], gamma=gam, gamma_se=s2[2], beta=beta),
                feedback=dict(s=s, s_se=s3[1]),
                F=dict(F=F, lo=float(np.percentile(Fs, 2.5)) if len(Fs) else float("nan"),
                       hi=float(np.percentile(Fs, 97.5)) if len(Fs) else float("nan"),
                       undefined=undefined, reps=reps))


def verdicts(res):
    r = res["reduced"]
    r1 = "holds" if r["hi"] < 0 else "against" if r["lo"] > 0 else "unresolved"
    f = res["F"]
    r2 = "holds" if f["hi"] < 1 else "against" if f["lo"] > 1 else "unresolved"
    return dict(R1=r1, R2=r2)


def accounting(rows, key_out, key_in):
    first, last = rows[:4], rows[-4:]
    out0, out1 = sum(r[key_out] for r in first), sum(r[key_out] for r in last)
    in0, in1 = sum(r[key_in] for r in first), sum(r[key_in] for r in last)
    return dict(output_ratio=out1 / out0, input_ratio=in1 / in0,
                per_input_change=(out1 / in1) / (out0 / in0) - 1)


def check():
    rng = np.random.default_rng(1)
    t = np.arange(16)
    Q = 6000 * np.exp(0.12 * t)
    R = 2.0 * Q ** 0.8 * np.exp(rng.normal(0, 0.15, 16))
    Qdot = 0.5 * R ** 0.6 * Q ** 0.3 * np.exp(rng.normal(0, 0.02, 16))
    res = fits(Q, Qdot, R)
    assert abs(res["idea"]["lam"] - 0.6) < 0.1 and abs(res["idea"]["gamma"] - 0.3) < 0.15, res["idea"]
    assert abs(res["feedback"]["s"] - 0.8) < 0.15, res["feedback"]
    # true F = 0.6*0.8/0.7 = 0.686; true reduced b = 0.6*0.8 - 0.7 = -0.22
    assert 0.4 < res["F"]["F"] < 1.0 and res["reduced"]["b"] < 0, res
    return "toy series: lambda, gamma, s, F and b recovered within tolerance"


def main():
    if "--check" in sys.argv:
        print(check())
        return
    print(check())
    data = Path(sys.argv[sys.argv.index("--data") + 1])
    now = float(os.environ["EBE_DOWNLOAD_TS"])
    recs = load(data)
    info, _ = build(recs, now)
    rows = series(recs, info, now)
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    with open(out / "series.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
    Q = np.array([r["stock"] for r in rows], float)
    res = {}
    for out_key in ("credited", "all_new"):
        for in_key in ("builds", "active"):
            f = fits(Q, np.array([r[out_key] for r in rows]), np.array([r[in_key] for r in rows]))
            res[f"{out_key}/{in_key}"] = dict(**f, verdicts=verdicts(f))
    main_res = res["credited/builds"]
    acc = {k: accounting(rows, *k.split("/")) for k in ("credited/builds", "credited/active")}
    payload = dict(main="credited/builds", verdicts=main_res["verdicts"], fits=res, accounting=acc)
    (out / "results.json").write_text(json.dumps(payload, indent=1, default=float))
    lines = [f"{k}: {v}" for k, v in main_res["verdicts"].items()]
    for k, f in res.items():
        lines.append(f"{k}: b={f['reduced']['b']:.3f} [{f['reduced']['lo']:.3f},{f['reduced']['hi']:.3f}] "
                     f"lambda={f['idea']['lam']:.3f}±{f['idea']['lam_se']:.3f} beta={f['idea']['beta']:.3f} "
                     f"s={f['feedback']['s']:.3f} F={f['F']['F']:.3f} [{f['F']['lo']:.3f},{f['F']['hi']:.3f}] "
                     f"undefined {f['F']['undefined']}/{f['F']['reps']} -> {f['verdicts']}")
    lines.append("accounting: " + json.dumps(acc))
    (out / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
