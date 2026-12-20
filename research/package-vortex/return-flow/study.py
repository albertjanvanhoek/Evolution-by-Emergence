"""The return direction: tools that science gives back to the commons (return-flow/PLAN.md, D84).

Run from research/package-vortex:
    python3 return-flow/study.py --check
    python3 return-flow/study.py --fetch-pmc                         # about 170 count queries to NCBI
    EBE_DOWNLOAD_TS=1797340577 python3 return-flow/study.py --fetch-pypi --data DIR   # about 2,100 PyPI requests
    EBE_DOWNLOAD_TS=1797340577 python3 return-flow/study.py --analyse --data DIR
DIR holds noarch-repodata.json.bz2, linux-64-repodata.json.bz2 and channeldata.json (the D74 download).
The fetches use the standard library; the analysis needs numpy.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import random
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent / "literature"))
from analyse import YEAR, build, load, year_of  # noqa: E402
from study import DOMAINS, esearch  # noqa: E402  (literature/study.py)

DATA, RESULTS = HERE / "data", HERE / "results"
LIT = HERE.parent / "literature" / "data" / "counts.json"
YEARS = range(2014, 2026)
COHORTS = range(2018, 2025)
PER_COHORT = 300
PMC_PACE, PYPI_PACE = 0.4, 0.2
T10 = 2.228  # t(0.975, 10) for 12 years

RETURN = ('("python package"[tiab] OR "python library"[tiab] OR "python toolkit"[tiab] OR '
          '"python module"[tiab] OR "python tool"[tiab] OR "python framework"[tiab] OR '
          '"python software"[tiab] OR "implemented in python"[tiab] OR "open-source python"[tiab])')
GITHUB = "github.com[body]"

PAPER = re.compile(r"doi\.org/|\bdoi:\s*10\.|arxiv\.org/(?:abs|pdf)|biorxiv\.org|medrxiv\.org|joss\.theoj\.org"
                   r"|\b10\.\d{4,9}/[^\s\"'<>)\]]+", re.I)
CITE = re.compile(r"\bcite\b|\bcitation|\bciting\b|please reference", re.I)
ZENODO = re.compile(r"zenodo|10\.5281/", re.I)


# ---------------------------------------------------------------- flags
def scan(text):
    """Primary-flag matches with context, and whether citation words appear."""
    hits = []
    for m in PAPER.finditer(text):
        a, b = max(0, m.start() - 150), min(len(text), m.end() + 150)
        hits.append(dict(match=m.group(0), context=text[a:b]))
    return hits, bool(CITE.search(text))


def zenodo_hit(h):
    """Exploratory, not in the plan: a match that is a Zenodo record (software or data, not a paper)."""
    i = h["context"].find(h["match"])
    return bool(ZENODO.search(h["context"][max(0, i - 60):i] + h["match"]))


def pypi_name(source_url, conda_name):
    urls = source_url if isinstance(source_url, list) else [source_url]
    for u in urls:
        if not isinstance(u, str):
            continue
        if not re.search(r"files\.pythonhosted\.org|pypi\.io|pypi\.org|pypi\.python\.org", u):
            continue
        m = re.search(r"/packages/source/[^/]/([^/]+)/", u)
        return m.group(1) if m else conda_name
    return None


# ---------------------------------------------------------------- population and sample
def population(data_dir: Path, now: float):
    recs = load(data_dir)
    info, children = build(recs, now)
    chan = json.loads((data_dir / "channeldata.json").read_text())["packages"]
    pop = {}
    for n, i in info.items():
        if i["stock"] or i["base"] or n.startswith("r-") or i["t0"] is None:
            continue
        y = year_of(i["t0"])
        if y not in COHORTS:
            continue
        pn = pypi_name(chan.get(n, {}).get("source_url"), n)
        if pn is None:
            continue
        deps2 = sum(1 for tc, _ in children.get(n, []) if i["t0"] < tc <= i["t0"] + 2 * YEAR)
        pop[n] = dict(cohort=y, pypi=pn, dependents_2y=deps2, parents=len(i["parents"]))
    return pop


def sample(pop, seed=0):
    rng = random.Random(seed)
    out = []
    for y in COHORTS:
        names = sorted(n for n, p in pop.items() if p["cohort"] == y)
        out += sorted(rng.sample(names, min(PER_COHORT, len(names))))
    return out


# ---------------------------------------------------------------- fetches
def save(name, payload):
    DATA.mkdir(exist_ok=True)
    raw = json.dumps(payload, indent=1).encode("utf-8")
    (DATA / f"{name}.json").write_bytes(raw)
    (DATA / f"{name}.sha256").write_text(hashlib.sha256(raw).hexdigest() + f"  {name}.json\n")


def fetch_pmc():
    qs = []
    doms = {"all": None, **DOMAINS}
    for y in YEARS:
        for d, dq in doms.items():
            f = f" AND {dq}" if dq else ""
            qs.append(("return", d, y, f"{RETURN}{f} AND {y}[pdat]"))
            qs.append(("github", d, y, f"{GITHUB}{f} AND {y}[pdat]"))
    counts = []
    for i, (item, d, y, term) in enumerate(qs, 1):
        counts.append(dict(item=item, domain=d, year=y, term=term, count=esearch(term)))
        time.sleep(PMC_PACE)
        if i % 50 == 0:
            print(f"{i}/{len(qs)}", flush=True)
    save("pmc", dict(source="eutils esearch db=pmc",
                     fetched_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), counts=counts))
    print("saved", len(counts), "PMC counts")


def pypi_text(name, cache: Path):
    f = cache / f"{name}.json"
    if f.exists():
        return json.loads(f.read_text())
    url = f"https://pypi.org/pypi/{urllib.parse.quote(name)}/json"
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                info = json.load(r)["info"]
            out = dict(status=200, description=info.get("description") or "", summary=info.get("summary") or "",
                       project_urls=info.get("project_urls") or {})
            break
        except urllib.error.HTTPError as e:
            out = dict(status=e.code)
            if e.code == 404:
                break
            time.sleep(3)
        except Exception as e:  # network trouble: retry, then record
            out = dict(status=f"error: {type(e).__name__}")
            time.sleep(3)
    f.write_text(json.dumps(out))
    return out


def fetch_pypi(data_dir: Path, now: float):
    pop = population(data_dir, now)
    names = sample(pop)
    cache = Path(os.environ.get("CS_WORKDIR", "/tmp")) / ".cache" / "pypi-return-flow"
    cache.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, n in enumerate(names, 1):
        d = pypi_text(pop[n]["pypi"], cache)
        if d["status"] == 200:
            text = "\n".join([d["summary"], d["description"], json.dumps(d["project_urls"])])
            hits, cite = scan(text)
            rows.append(dict(name=n, **pop[n], status=200, text_chars=len(text),
                             text_sha256=hashlib.sha256(text.encode("utf-8")).hexdigest(), hits=hits, cite=cite))
        else:
            rows.append(dict(name=n, **pop[n], status=d["status"]))
        time.sleep(PYPI_PACE)
        if i % 200 == 0:
            print(f"{i}/{len(names)}", flush=True)
    sizes = {y: sum(1 for p in pop.values() if p["cohort"] == y) for y in COHORTS}
    save("pypi", dict(source="https://pypi.org/pypi/<name>/json", fetched_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                      population_per_cohort=sizes, sample=rows))
    print("saved", len(rows), "PyPI records; population per cohort", sizes)


# ---------------------------------------------------------------- statistics
def slope_ci(years, y):
    import numpy as np
    x = np.asarray(years, float)
    y = np.asarray(y, float)
    b, a = np.polyfit(x, y, 1)
    r = y - (a + b * x)
    se = math.sqrt((r @ r) / (len(x) - 2) / ((x - x.mean()) ** 2).sum())
    from scipy import stats
    t = stats.t.ppf(0.975, len(x) - 2)
    return float(b), float(b - t * se), float(b + t * se)


def logit(y, X, iters=50):
    import numpy as np
    X = np.column_stack([np.ones(len(y)), X])
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ b))
        H = X.T @ (X * (p * (1 - p))[:, None])
        step = np.linalg.solve(H, X.T @ (y - p))
        b += step
        if abs(step).max() < 1e-10:
            break
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return b, se


def ols_hc1(y, X):
    import numpy as np
    X = np.column_stack([np.ones(len(y)), X])
    XtX_inv = np.linalg.inv(X.T @ X)
    beta = XtX_inv @ X.T @ y
    e = y - X @ beta
    n, k = X.shape
    cov = XtX_inv @ ((X * e[:, None] ** 2).T @ X) @ XtX_inv * n / (n - k)
    return beta, np.sqrt(np.diag(cov))


def verdict(lo, hi):
    return "holds" if lo > 0 else "against" if hi < 0 else "unresolved"


def test_b(rows, flag):
    import numpy as np
    yrs = np.array([r["cohort"] for r in rows], float)
    f = np.array([flag(r) for r in rows], float)
    b, se = logit(f, (yrs - 2021)[:, None])
    b1 = dict(slope=float(b[1]), lo=float(b[1] - 1.96 * se[1]), hi=float(b[1] + 1.96 * se[1]),
              share_by_cohort={int(y): round(float(f[yrs == y].mean()), 4) for y in sorted(set(yrs))},
              n_by_cohort={int(y): int((yrs == y).sum()) for y in sorted(set(yrs))})
    b1["verdict"] = verdict(b1["lo"], b1["hi"])
    dummies = np.column_stack([(yrs == y).astype(float) for y in sorted(set(yrs))[1:]])
    X = np.column_stack([f, np.log1p([r["parents"] for r in rows]), dummies])
    y = np.log1p([r["dependents_2y"] for r in rows])
    beta, s = ols_hc1(y, X)
    dep = np.array([r["dependents_2y"] for r in rows], float)
    b2 = dict(coef=float(beta[1]), lo=float(beta[1] - 1.96 * s[1]), hi=float(beta[1] + 1.96 * s[1]), n=len(rows),
              mean_dependents_flagged=round(float(dep[f == 1].mean()), 3) if f.sum() else None,
              mean_dependents_other=round(float(dep[f == 0].mean()), 3),
              share_with_any_dependent_flagged=round(float((dep[f == 1] > 0).mean()), 4) if f.sum() else None,
              share_with_any_dependent_other=round(float((dep[f == 0] > 0).mean()), 4))
    b2["verdict"] = verdict(b2["lo"], b2["hi"])
    return b1, b2


def analyse(data_dir: Path | None = None):
    import numpy as np
    res = {}
    # ---- Test A
    pmc = json.loads((DATA / "pmc.json").read_text())
    c = {(r["item"], r["domain"], r["year"]): r["count"] for r in pmc["counts"]}
    lit = json.loads(LIT.read_text())
    u = {(r["domain"], r["year"]): r["count"] for r in lit["counts"] if r["item"] == "any"}
    tot = {(r["domain"], r["year"]): r["count"] for r in lit["counts"] if r["item"] == "total"}
    yrs = list(YEARS)
    ret = [c[("return", "all", y)] for y in yrs]
    a1 = slope_ci(yrs, np.log(ret))
    q = [c[("return", "all", y)] / u[("all", y)] for y in yrs]
    a2 = slope_ci(yrs, np.log(q))
    res["A1"] = dict(slope=a1[0], lo=a1[1], hi=a1[2], verdict=verdict(a1[1], a1[2]),
                     return_papers={y: v for y, v in zip(yrs, ret)})
    res["A_ratio"] = dict(slope=a2[0], lo=a2[1], hi=a2[2], ratio={y: round(v, 5) for y, v in zip(yrs, q)},
                          A2_keeps_pace=-0.05 < a2[1] and a2[2] < 0.05, A3_speeds_up=a2[1] > 0, A4_takes=a2[2] < 0)
    fields = {}
    for d in DOMAINS:
        ys = [y for y in yrs if c[("return", d, y)] > 0 and u[(d, y)] > 0]
        s = slope_ci(ys, np.log([c[("return", d, y)] / u[(d, y)] for y in ys]))
        fields[d] = dict(slope=s[0], lo=s[1], hi=s[2], years_used=len(ys), years_zero=len(yrs) - len(ys),
                         return_2014=c[("return", d, 2014)], return_2025=c[("return", d, 2025)])
    res["A_fields"] = fields
    res["A_github_share_percent"] = {d: {y: round(100 * c[("github", d, y)] / tot[(d, y)], 3) for y in yrs}
                                     for d in ["all", *DOMAINS]}
    rows_a = [dict(year=y, return_papers=c[("return", "all", y)], using_papers=u[("all", y)], ratio=round(qq, 5),
                   github_share_percent=res["A_github_share_percent"]["all"][y]) for y, qq in zip(yrs, q)]
    # ---- Test B
    pyp = json.loads((DATA / "pypi.json").read_text())
    ok = [r for r in pyp["sample"] if r["status"] == 200]
    res["B_sample"] = dict(population_per_cohort=pyp["population_per_cohort"], sampled=len(pyp["sample"]),
                           with_pypi_record=len(ok))
    primary = lambda r: bool(r["hits"])
    strict = lambda r: bool(r["hits"]) and r["cite"]
    no_zenodo = lambda r: any(not zenodo_hit(h) for h in r["hits"])
    for key, flag in (("primary", primary), ("strict", strict), ("exploratory_no_zenodo", no_zenodo)):
        b1, b2 = test_b(ok, flag)
        res[f"B1_{key}"], res[f"B2_{key}"] = b1, b2
    RESULTS.mkdir(exist_ok=True)
    (RESULTS / "results.json").write_text(json.dumps(res, indent=1))
    with open(RESULTS / "test_a_by_year.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows_a[0]))
        w.writeheader()
        w.writerows(rows_a)
    lines = [f"A1 {res['A1']['verdict']} (slope {a1[0]:.3f}, {a1[1]:.3f} to {a1[2]:.3f})",
             f"A ratio slope {a2[0]:.3f} ({a2[1]:.3f} to {a2[2]:.3f}): A2 keeps pace {res['A_ratio']['A2_keeps_pace']}, "
             f"A3 speeds up {res['A_ratio']['A3_speeds_up']}, A4 takes {res['A_ratio']['A4_takes']}"]
    for key in ("primary", "strict", "exploratory_no_zenodo"):
        b1, b2 = res[f"B1_{key}"], res[f"B2_{key}"]
        lines.append(f"B1 {key} {b1['verdict']} (logit slope {b1['slope']:.3f}, {b1['lo']:.3f} to {b1['hi']:.3f}); "
                     f"shares {b1['share_by_cohort']}")
        lines.append(f"B2 {key} {b2['verdict']} (coef {b2['coef']:.3f}, {b2['lo']:.3f} to {b2['hi']:.3f}); "
                     f"mean dependents {b2['mean_dependents_flagged']} vs {b2['mean_dependents_other']}")
    lines.append("fields: " + json.dumps({d: [round(v['slope'], 3), round(v['lo'], 3), round(v['hi'], 3), v['years_zero']]
                                         for d, v in fields.items()}))
    lines.append("sample: " + json.dumps(res["B_sample"]))
    (RESULTS / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def hand_sample(n=40, seed=1):
    pyp = json.loads((DATA / "pypi.json").read_text())
    flagged = sorted((r for r in pyp["sample"] if r["status"] == 200 and r["hits"]), key=lambda r: r["name"])
    return random.Random(seed).sample(flagged, min(n, len(flagged)))


# ---------------------------------------------------------------- checks
def check():
    import numpy as np
    h, cite = scan("If you use this, please cite https://doi.org/10.1038/s41586-020-2649-2")
    assert len(h) >= 1 and cite
    assert scan("Paper: arXiv https://arxiv.org/abs/1912.01703")[0]
    assert not scan("A small CLI to rename files. See https://github.com/x/y")[0]
    assert zenodo_hit(scan("[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.123.svg)]")[0][0])
    assert not zenodo_hit(scan("Cite: https://doi.org/10.1093/bioinformatics/btz123")[0][0])
    assert pypi_name("https://pypi.io/packages/source/s/scanpy/scanpy-1.13.0.tar.gz", "scanpy") == "scanpy"
    assert pypi_name(["https://github.com/a/b/archive/v1.tar.gz"], "b") is None
    assert pypi_name("https://files.pythonhosted.org/packages/ab/cd/foo-1.0.tar.gz", "foo") == "foo"
    rng = np.random.default_rng(0)
    x = rng.normal(size=4000)
    yb = (rng.random(4000) < 1 / (1 + np.exp(-(-1 + 0.8 * x)))).astype(float)
    b, se = logit(yb, x[:, None])
    assert abs(b[1] - 0.8) < 4 * se[1], b
    yo = 0.5 * x + rng.normal(size=4000)
    beta, s = ols_hc1(yo, x[:, None])
    assert abs(beta[1] - 0.5) < 4 * s[1]
    b, lo, hi = slope_ci(range(2014, 2026), [0.3 * t for t in range(12)])
    assert abs(b - 0.3) < 1e-9
    assert verdict(0.1, 0.2) == "holds" and verdict(-0.2, -0.1) == "against" and verdict(-0.1, 0.1) == "unresolved"
    return "checks passed"


def main():
    now = float(os.environ.get("EBE_DOWNLOAD_TS", time.time()))
    data = Path(sys.argv[sys.argv.index("--data") + 1]) if "--data" in sys.argv else None
    if "--check" in sys.argv:
        print(check())
    if "--fetch-pmc" in sys.argv:
        fetch_pmc()
    if "--fetch-pypi" in sys.argv:
        fetch_pypi(data, now)
    if "--analyse" in sys.argv:
        analyse(data)


if __name__ == "__main__":
    main()
