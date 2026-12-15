"""Python tools in PubMed Central (literature/PLAN.md, D83).

Run from research/package-vortex:
    python3 literature/study.py --check
    python3 literature/study.py --fetch      # about 2,400 count queries to NCBI, paced; writes data/counts.json
    python3 literature/study.py --analyse    # reads data/counts.json; writes results/
Needs numpy and scipy for the analysis; the fetch uses the standard library.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA, RESULTS = HERE / "data", HERE / "results"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
PACE = 0.4

PACKAGES = {  # name: (body query, PyPI name)
    "numpy": ("numpy[body]", "numpy"),
    "scipy": ("scipy[body]", "scipy"),
    "matplotlib": ("matplotlib[body]", "matplotlib"),
    "scikit-learn": ('("scikit-learn"[body] OR sklearn[body])', "scikit-learn"),
    "pandas": ("(pandas[body] AND python[body])", "pandas"),
    "seaborn": ("seaborn[body]", "seaborn"),
    "statsmodels": ("statsmodels[body]", "statsmodels"),
    "networkx": ("networkx[body]", "networkx"),
    "biopython": ("biopython[body]", "biopython"),
    "tensorflow": ("tensorflow[body]", "tensorflow"),
    "keras": ("keras[body]", "keras"),
    "pytorch": ("pytorch[body]", "torch"),
    "xarray": ("xarray[body]", "xarray"),
    "dask": ("dask[body]", "dask"),
    "plotly": ("plotly[body]", "plotly"),
    "scanpy": ("scanpy[body]", "scanpy"),
    "napari": ("napari[body]", "napari"),
    "snakemake": ("snakemake[body]", "snakemake"),
}
DOMAINS = {
    "neuroscience": "(neuron*[tiab] OR brain[tiab] OR cortex[tiab] OR neural[tiab])",
    "genomics": "(genom*[tiab] OR sequencing[tiab] OR transcriptom*[tiab])",
    "ecology": "(ecolog*[tiab] OR biodiversity[tiab] OR species[tiab] OR evolution*[tiab])",
    "epidemiology": '(epidemiolog*[tiab] OR prevalence[tiab] OR cohort[tiab] OR "public health"[tiab])',
    "clinical": "(patient*[tiab] OR clinical[tiab] OR hospital*[tiab])",
    "imaging": "(imaging[tiab] OR microscopy[tiab] OR MRI[tiab])",
}
ANY = "(" + " OR ".join(q for q, _ in PACKAGES.values()) + ")"
YEARS_ALL = range(2005, 2026)
YEARS_DOM = range(2010, 2026)
T = 1e-4


def esearch(term):
    url = EUTILS + "?" + urllib.parse.urlencode(dict(db="pmc", term=term, retmode="json", retmax=0))
    for attempt in range(2):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return int(json.load(r)["esearchresult"]["count"])
        except Exception:
            if attempt:
                raise
            time.sleep(3)


def pypi_first(name):
    with urllib.request.urlopen(f"https://pypi.org/pypi/{name}/json", timeout=60) as r:
        d = json.load(r)
    ups = [f["upload_time"] for files in d["releases"].values() for f in files]
    return min(ups) if ups else None


def queries():
    out = []
    for y in YEARS_ALL:
        out.append(("total", "all", y, f"{y}[pdat]"))
        out.append(("any", "all", y, f"{ANY} AND {y}[pdat]"))
        for p, (q, _) in PACKAGES.items():
            out.append((p, "all", y, f"{q} AND {y}[pdat]"))
    for y in YEARS_DOM:
        for d, dq in DOMAINS.items():
            out.append(("total", d, y, f"{dq} AND {y}[pdat]"))
            out.append(("any", d, y, f"{ANY} AND {dq} AND {y}[pdat]"))
            for p, (q, _) in PACKAGES.items():
                out.append((p, d, y, f"{q} AND {dq} AND {y}[pdat]"))
    return out


def fetch():
    DATA.mkdir(exist_ok=True)
    rel = {p: pypi_first(n) for p, (_, n) in PACKAGES.items()}
    counts = []
    qs = queries()
    for i, (p, d, y, term) in enumerate(qs, 1):
        counts.append(dict(item=p, domain=d, year=y, term=term, count=esearch(term)))
        time.sleep(PACE)
        if i % 200 == 0:
            print(f"{i}/{len(qs)}", flush=True)
    payload = dict(source=EUTILS + " db=pmc", fetched_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                   pypi_first_upload=rel, counts=counts)
    raw = json.dumps(payload, indent=1).encode("utf-8")
    (DATA / "counts.json").write_bytes(raw)
    (DATA / "counts.sha256").write_text(hashlib.sha256(raw).hexdigest() + "  counts.json\n")
    print("saved", len(counts), "counts")


def analyse():
    import numpy as np
    from scipy import stats
    d = json.loads((DATA / "counts.json").read_text())
    c = {(r["item"], r["domain"], r["year"]): r["count"] for r in d["counts"]}
    rel = {p: int(v[:4]) for p, v in d["pypi_first_upload"].items() if v}
    share = lambda p, dom, y: c[(p, dom, y)] / c[("total", dom, y)] if c[("total", dom, y)] else 0.0
    res, rows = {}, []

    # C1 faster
    c1 = []
    for p, r in rel.items():
        if not 2006 <= r <= 2020:
            continue
        hit = next((y for y in YEARS_ALL if y >= r and share(p, "all", y) >= T), None)
        yrs = (hit - r) if hit is not None else (2025 - r + 1)
        c1.append((p, r, yrs, hit is not None))
    rho = stats.spearmanr([x[1] for x in c1], [x[2] for x in c1])
    pl = stats.spearmanr([x[1] for x in c1], [x[2] for x in c1], alternative="less").pvalue
    pg = stats.spearmanr([x[1] for x in c1], [x[2] for x in c1], alternative="greater").pvalue
    res["C1"] = dict(packages=[dict(package=a, release=b, years_to_threshold=e, reached=f) for a, b, e, f in c1],
                     spearman=float(rho.statistic), p_less=float(pl), p_greater=float(pg),
                     verdict="holds" if rho.statistic < 0 and pl < 0.05 else
                     "against" if rho.statistic > 0 and pg < 0.05 else "unresolved")

    # C2 wider
    c2 = []
    for p, r in rel.items():
        if not 2010 <= r <= 2020:
            continue
        doms = sum(1 for dom in DOMAINS if any(share(p, dom, y) >= T for y in range(r, min(r + 5, 2025) + 1)))
        c2.append((p, r, doms))
    rho2 = stats.spearmanr([x[1] for x in c2], [x[2] for x in c2])
    pg2 = stats.spearmanr([x[1] for x in c2], [x[2] for x in c2], alternative="greater").pvalue
    pl2 = stats.spearmanr([x[1] for x in c2], [x[2] for x in c2], alternative="less").pvalue
    res["C2"] = dict(packages=[dict(package=a, release=b, domains_within_5y=e) for a, b, e in c2],
                     spearman=float(rho2.statistic), p_greater=float(pg2), p_less=float(pl2),
                     verdict="holds" if rho2.statistic > 0 and pg2 < 0.05 else
                     "against" if rho2.statistic < 0 and pl2 < 0.05 else "unresolved")

    # C3 coupling
    c3 = {}
    yrs = np.array(range(2012, 2026), float)
    for dom in DOMAINS:
        s = np.array([share("any", dom, int(y)) for y in yrs])
        ok = s > 0
        b, a = np.polyfit(yrs[ok], np.log(s[ok]), 1)
        resid = np.log(s[ok]) - (a + b * yrs[ok])
        se = math.sqrt((resid @ resid) / (ok.sum() - 2) / ((yrs[ok] - yrs[ok].mean()) ** 2).sum())
        c3[dom] = dict(slope=float(b), lo=float(b - 2.179 * se), hi=float(b + 2.179 * se),
                       share_2012=float(s[0]), share_2025=float(s[-1]))
    res["C3"] = dict(domains=c3, verdict="holds" if all(v["lo"] > 0 for v in c3.values()) else
                     "against" if any(v["hi"] < 0 for v in c3.values()) else "unresolved")

    # C4 more combined
    m = [sum(c[(p, "all", y)] for p in PACKAGES) / c[("any", "all", y)] for y in range(2012, 2026)]
    rho4 = stats.spearmanr(list(range(2012, 2026)), m)
    pg4 = stats.spearmanr(list(range(2012, 2026)), m, alternative="greater").pvalue
    pl4 = stats.spearmanr(list(range(2012, 2026)), m, alternative="less").pvalue
    res["C4"] = dict(tools_per_using_paper={y: round(v, 4) for y, v in zip(range(2012, 2026), m)},
                     spearman=float(rho4.statistic), p_greater=float(pg4), p_less=float(pl4),
                     verdict="holds" if rho4.statistic > 0 and pg4 < 0.05 else
                     "against" if rho4.statistic < 0 and pl4 < 0.05 else "unresolved")

    for y in YEARS_ALL:
        row = dict(year=y, total=c[("total", "all", y)], any_share_per_10k=round(1e4 * share("any", "all", y), 3))
        for p in PACKAGES:
            row[p] = round(1e4 * share(p, "all", y), 3)
        rows.append(row)
    RESULTS.mkdir(exist_ok=True)
    with open(RESULTS / "shares_all.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    (RESULTS / "results.json").write_text(json.dumps(res, indent=1))
    lines = [f"C1 {res['C1']['verdict']}, C2 {res['C2']['verdict']}, C3 {res['C3']['verdict']}, C4 {res['C4']['verdict']}"]
    lines += [f"{k}: {json.dumps(res[k])}" for k in ("C1", "C2", "C3", "C4")]
    (RESULTS / "report.txt").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def check():
    q = queries()
    assert len(q) == len(YEARS_ALL) * (len(PACKAGES) + 2) + len(YEARS_DOM) * len(DOMAINS) * (len(PACKAGES) + 2)
    assert all("[pdat]" in t for *_, t in q)
    return f"{len(q)} queries planned; terms well formed"


if __name__ == "__main__":
    if "--check" in sys.argv:
        print(check())
    elif "--fetch" in sys.argv:
        fetch()
    elif "--analyse" in sys.argv:
        analyse()
