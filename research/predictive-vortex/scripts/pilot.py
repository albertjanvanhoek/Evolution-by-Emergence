#!/usr/bin/env python3
"""Predictive compression and paid transfer: the pilot frozen in PLAN.md.

Deterministic (random.Random(seed)), standard library only, no network.

Usage:
  python pilot.py --smoke           run one non-study seed (999) and print a summary
  python pilot.py --study --write   run the frozen study and write results/study.json
  python pilot.py --study           rerun and fail if results/study.json differs

Every choice PLAN.md leaves open is listed in WORK_LOG.md ("Implementation
choices"). The cost machine counts declared primitive operations through
Ledger.op(); nothing is charged by wall time.
"""

from __future__ import annotations

import json
import math
import random
import sys
from dataclasses import dataclass, field
from itertools import combinations
from pathlib import Path

N = 10                      # input variables
FULL = (1 << N) - 1
RULE_BITS = 11              # raw rule code: tag bit + 10 mask bits
IDX_W = 4                   # fixed dictionary index width (dictionary <= 12)
INPUT_W = 4                 # ceil(log2 10)
DICT_MAX = 12
PROMOTE_COST = 11
P_RULE = 15 / 16
N_FORECAST = 128
SOLVED = 0.9


def popcount(x: int) -> int:
    return bin(x).count("1")


def parity(mask: int, x: int) -> int:
    return popcount(mask & x) & 1


# ---------------------------------------------------------------------------
# Cost machine

class OutOfBudget(Exception):
    pass


class Ledger:
    """Counts declared operations. Raises OutOfBudget before exceeding the cap."""

    def __init__(self, cap: float):
        self.cap = cap
        self.spent = 0.0
        self.by_kind: dict[str, float] = {}

    def remaining(self) -> float:
        return self.cap - self.spent

    def can(self, units: float) -> bool:
        return self.spent + units <= self.cap + 1e-9

    def op(self, kind: str, units: float = 1.0) -> None:
        if not self.can(units):
            raise OutOfBudget(kind)
        self.spent += units
        self.by_kind[kind] = self.by_kind.get(kind, 0.0) + units


# ---------------------------------------------------------------------------
# World

class GuardedLabels:
    """Forecast labels that raise on any access until released."""

    def __init__(self, ys):
        self.__ys = list(ys)
        self.released = False

    def release(self):
        self.released = True
        return list(self.__ys)

    def __getattr__(self, name):
        raise RuntimeError("forecast labels accessed before predictions were committed")

    def __iter__(self):
        raise RuntimeError("forecast labels accessed before predictions were committed")

    def __len__(self):
        raise RuntimeError("forecast labels accessed before predictions were committed")


@dataclass
class Episode:
    """Labelled data are visible; forecast labels are hidden until reveal()."""
    name: str
    fit: list            # (x, y)
    check: list          # (x, y)
    forecast_x: list     # x only
    _forecast_y: GuardedLabels = field(repr=False)

    def labelled(self):
        return self.fit + self.check

    def reveal(self, committed: bool):
        if not committed:
            raise RuntimeError("forecast labels requested before predictions were committed")
        return self._forecast_y.release()


def partition(rng: random.Random):
    idx = list(range(N))
    rng.shuffle(idx)
    groups = [idx[:3], idx[3:6], idx[6:]]
    return [sum(1 << i for i in g) for g in groups]


def later_task_masks(base, rng: random.Random):
    """Nine distinct masks: three pair combinations, three base rules XOR an
    input bit, three pair combinations XOR an input bit (implementation choice)."""
    r1, r2, r3 = base
    pairs = [r1 ^ r2, r1 ^ r3, r2 ^ r3]
    out = list(pairs)
    for r in base:
        while True:
            m = r ^ (1 << rng.randrange(N))
            if m not in out and m not in base and m != 0:
                out.append(m)
                break
    for p in pairs:
        while True:
            m = p ^ (1 << rng.randrange(N))
            if m not in out and m not in base and m != 0:
                out.append(m)
                break
    rng.shuffle(out)
    return out


def sample_inputs(rng: random.Random, k: int):
    return rng.sample(range(1 << N), k)


def make_episode(name, rng, label_fn, n_fit, n_check, n_fore):
    xs = sample_inputs(rng, n_fit + n_check + n_fore)
    data = [(x, label_fn(x)) for x in xs]
    fit, check = data[:n_fit], data[n_fit:n_fit + n_check]
    fore = data[n_fit + n_check:]
    return Episode(name, fit, check, [x for x, _ in fore], GuardedLabels([y for _, y in fore]))


def build_world(seed: int, kind: str):
    """kind: 'shared', 'unrelated' or 'random'. Sources are identical across kinds."""
    rng = random.Random(seed)
    base = partition(rng)
    sources = [make_episode(f"source{i}", rng, (lambda m: lambda x: parity(m, x))(b), 32, 16, N_FORECAST)
               for i, b in enumerate(base)]
    task_rng = random.Random(seed * 1000 + 1)
    masks = later_task_masks(base, task_rng)
    if kind == "unrelated":
        urng = random.Random(seed * 1000 + 2)
        new = []
        for m in masks:
            w = popcount(m)
            while True:
                u = sum(1 << i for i in urng.sample(range(N), w))
                if u not in new:
                    new.append(u)
                    break
        masks = new
    data_rng = random.Random(seed * 1000 + 3)
    passes = []
    for p in range(2):
        eps = []
        for j, m in enumerate(masks):
            if kind == "random":
                lrng = random.Random(seed * 100000 + p * 100 + j)
                table = {}
                fn = (lambda t, r: lambda x: t.setdefault(x, r.randrange(2)))(table, lrng)
            else:
                fn = (lambda mm: lambda x: parity(mm, x))(m)
            eps.append(make_episode(f"pass{p}_task{j}", data_rng, fn, 8, 8, N_FORECAST))
        passes.append(eps)
    return {"base": base, "sources": sources, "masks": masks, "passes": passes}


# ---------------------------------------------------------------------------
# Bit-sliced data: column j holds bit j of each record (blocks of 64 records)

def columns(xs):
    cols = []
    for j in range(N):
        v = 0
        for i, x in enumerate(xs):
            if (x >> j) & 1:
                v |= 1 << i
        cols.append(v)
    return cols


def label_word(ys):
    v = 0
    for i, y in enumerate(ys):
        if y:
            v |= 1 << i
    return v


def blocks(n_records: int) -> int:
    return max(1, math.ceil(n_records / 64))


def mask_vector(mask, cols, led, nblk, cache=None):
    """Parity of `mask` over all records, charging (w-1)*nblk XORs (w>=1)."""
    if cache is not None and mask in cache:
        return cache[mask]
    bits = [j for j in range(N) if (mask >> j) & 1]
    v = 0
    for k, j in enumerate(bits):
        if k > 0:
            led.op("xor", nblk)
        v ^= cols[j]
    if cache is not None:
        cache[mask] = v
    return v


def prediction_cost(mask: int) -> float:
    w = popcount(mask)
    nb = blocks(N_FORECAST)
    return w * nb + max(0, w - 1) * nb   # read w forecast columns, XOR them


# ---------------------------------------------------------------------------
# Gaussian elimination over GF(2) with an operation count (bit-sliced)

def gauss(records, led: Ledger):
    """Solve X m = y. Returns (rank, particular_mask or None, pivot rows info).
    Declared ops per pivot: 2 to find it, 1 to form the row mask, 2 per other
    column (test, XOR), 1 to mark it used. Reading 11 column blocks first."""
    n = len(records)
    nb = blocks(n)
    led.op("read", (N + 1) * nb)
    cols = columns([x for x, _ in records])
    lab = label_word([y for _, y in records])
    allc = cols + [lab]
    used = 0
    pivots = []          # (variable, row)
    for j in range(N):
        led.op("pivot_find", 2)
        cand = allc[j] & ~used & ((1 << n) - 1)
        if cand == 0:
            continue
        r = (cand & -cand).bit_length() - 1
        led.op("row_mask", 1)
        rows = allc[j] & ~(1 << r)
        for k in range(N + 1):
            if k == j:
                continue
            led.op("test", 1)
            if (allc[k] >> r) & 1:
                led.op("xor", nb)
                allc[k] ^= rows
        allc[j] &= (1 << r)
        led.op("mark", 1)
        used |= 1 << r
        pivots.append((j, r))
    # consistency: a row with all variable bits zero but label one
    led.op("consistency", 2)
    var_any = 0
    for j in range(N):
        var_any |= allc[j]
    if allc[N] & ~var_any & ((1 << n) - 1):
        return len(pivots), None, pivots
    mask = 0
    for j, r in pivots:
        led.op("extract", 1)
        if (allc[N] >> r) & 1:
            mask |= 1 << j
    return len(pivots), mask, pivots


def gauss_bound(n_records: int) -> float:
    """Declared upper bound on gauss() cost, known without solving: reads, then
    per pivot 2 + 1 + 10 tests + 10 XORs (one block each per 64 records) + 1,
    consistency 2, extraction up to 10. For 16 records: 263."""
    nb = blocks(n_records)
    return (N + 1) * nb + N * (2 + 1 + N * (1 + nb) + 1) + 2 + N


def rowspace_basis(records):
    """Echelon basis of the input rows (no charge: used only after charging)."""
    basis = []
    for x, _ in records:
        v = x
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return basis


def in_span(basis, x):
    for b in basis:
        x = min(x, x ^ b)
    return x == 0


# ---------------------------------------------------------------------------
# Learners. Each returns (mask or None, confidence, determined_set or None, info)

def search(ep: Episode, led: Ledger, dictionary, include_raw=True):
    """Ordered candidate search; accepts the first mask matching all 16 labels.
    Order: dictionary singles, dictionary pairs, dictionary rule XOR one input,
    then raw masks by weight (constant zero first)."""
    recs = ep.labelled()
    nb = blocks(len(recs))
    led.op("read", (N + 1) * nb)
    cols = columns([x for x, _ in recs])
    lab = label_word([y for _, y in recs])
    cache = {}
    tried = set()

    used = {"entries": ()}

    def try_mask(m, access, entries=()):
        if m in tried:
            return False
        need = 1 + access + max(0, popcount(m) - 1) * nb + nb + prediction_cost(m)
        if not led.can(need):
            raise OutOfBudget("candidate+reserve")
        tried.add(m)
        led.op("propose", 1)
        if access:
            led.op("dict_access", access)
        v = mask_vector(m, cols, led, nb, cache)
        led.op("compare", nb)
        if v == lab:
            used["entries"] = entries
        return v == lab

    D = list(dictionary)
    try:
        for d in D:
            if try_mask(d, 1, (d,)):
                search.last_entries = used["entries"]
                return d, "dict_single"
        for a, b in combinations(D, 2):
            if try_mask(a ^ b, 2, (a, b)):
                search.last_entries = used["entries"]
                return a ^ b, "dict_pair"
        for d in D:
            for i in range(N):
                if try_mask(d ^ (1 << i), 1, (d,)):
                    search.last_entries = used["entries"]
                    return d ^ (1 << i), "dict_input"
        if include_raw:
            for w in range(0, N + 1):
                for bits in combinations(range(N), w):
                    m = sum(1 << i for i in bits)
                    if try_mask(m, 0):
                        return m, "raw"
    except OutOfBudget:
        search.last_entries = ()
        return None, "exhausted"
    search.last_entries = ()
    return None, "not_found"


def rule_code_bits(kind: str) -> int:
    return {"dict_single": 2 + IDX_W, "dict_pair": 3 + 2 * IDX_W,
            "dict_input": 3 + IDX_W + INPUT_W, "raw": RULE_BITS,
            "algebraic": RULE_BITS, "rebuilt": RULE_BITS}.get(kind, 0)


def predict_with_mask(ep, mask, led):
    led.op("predict_read", popcount(mask) * blocks(N_FORECAST))
    if popcount(mask) > 1:
        led.op("xor", (popcount(mask) - 1) * blocks(N_FORECAST))
    return [(parity(mask, x), P_RULE) for x in ep.forecast_x]


UNINFORMATIVE = None


def run_algebraic(ep, led):
    try:
        rank, mask, _ = gauss(ep.labelled(), led)
    except OutOfBudget:
        return None, "exhausted", None
    if mask is None:
        return None, "inconsistent", None
    if rank == N:
        if not led.can(prediction_cost(mask)):
            return None, "exhausted", None
        return mask, "algebraic", None
    # Determined outputs: those in the row space of the labelled inputs.
    cost = 40 * rank
    if not led.can(cost + prediction_cost(FULL)):
        return None, "exhausted", None
    led.op("determinacy", cost)
    basis = rowspace_basis(ep.labelled())
    det = {i for i, x in enumerate(ep.forecast_x) if in_span(basis, x)}
    return mask, "algebraic_partial", det


# ---------------------------------------------------------------------------
# Scoring

def score(preds, ys):
    """preds: list of (y_hat or None, p). Returns accuracy and log loss in bits."""
    correct, bits = 0, 0.0
    for (yh, p), y in zip(preds, ys):
        if yh is None:
            bits += 1.0
            correct += 0  # an uninformative prediction is not counted as correct
        else:
            ok = (yh == y)
            correct += ok
            bits += -math.log2(p if ok else 1 - p)
    return correct / len(ys), bits


# ---------------------------------------------------------------------------
# One episode for one arm

def run_episode(arm, ep, budget, h, state, history):
    """state: per-arm persistent state (dictionary for retained).
    history: list of (episode, solved) of earlier episodes (raw history)."""
    led = Ledger(budget)
    info = {"arm": arm, "episode": ep.name}
    mask, kind, det = None, "none", None
    try:
        if arm == "retained":
            upkeep = h * RULE_BITS * len(state["dict"])
            if not led.can(upkeep):
                led.op("upkeep", min(upkeep, led.remaining()))
                kind = "upkeep_exhausted"
            else:
                led.op("upkeep", upkeep)
                search.last_entries = ()
                mask, kind = search(ep, led, state["dict"])
                info["used_later_rule"] = any(e not in state.get("sources", []) for e in search.last_entries)
        elif arm == "erased":
            mask, kind = search(ep, led, [])
        elif arm == "rebuilt":
            rebuilt = []
            for past, solved in history:
                if not solved:
                    continue
                # reserve enough for the cheapest useful search afterwards;
                # affordability uses a declared bound, never an uncharged trial
                if not led.can(gauss_bound(16) + 40):
                    info["partial_rebuild"] = True
                    break
                _, m, _ = gauss(past.labelled()[:16], led)
                if m is not None and m not in rebuilt:
                    rebuilt.append(m)
                if len(rebuilt) >= DICT_MAX:
                    break
            info["rebuilt_rules"] = len(rebuilt)
            mask, kind = search(ep, led, rebuilt)
        elif arm == "algebraic":
            mask, kind, det = run_algebraic(ep, led)
    except OutOfBudget:
        mask, kind = None, "exhausted"

    if mask is not None:
        preds = predict_with_mask(ep, mask, led)
        if det is not None:
            preds = [(yh, p) if i in det else (None, 0.5) for i, (yh, p) in enumerate(preds)]
    else:
        preds = [(None, 0.5)] * len(ep.forecast_x)
    committed = True
    ys = ep.reveal(committed)
    acc, bits = score(preds, ys)
    code = rule_code_bits(kind if mask is not None else "none") + bits

    promoted = False
    if arm == "retained" and mask is not None:
        gain = len(ys) - bits
        if state.get("promote", True) and acc >= SOLVED and gain - RULE_BITS > 0 and mask not in state["dict"] \
                and len(state["dict"]) < DICT_MAX and led.can(PROMOTE_COST):
            led.op("promote", PROMOTE_COST)
            state["dict"].append(mask)
            promoted = True
    info.update({"mask": mask, "kind": kind, "accuracy": acc, "logloss_bits": round(bits, 9),
                 "code_bits": round(code, 9), "work": round(led.spent, 9),
                 "solved": acc >= SOLVED, "promoted": promoted,
                 "exhausted": kind in ("exhausted", "upkeep_exhausted")})
    assert led.spent <= budget + 1e-9, "work exceeded the gross budget"
    return info


# ---------------------------------------------------------------------------
# Source learning (common), charged and recorded separately

def learn_sources(world):
    """Gaussian elimination on 32 fitting observations; check on 16; forecast 128;
    promote into the retained dictionary by the same rule. Unlimited source budget."""
    out, dictionary, total = [], [], 0.0
    for ep in world["sources"]:
        led = Ledger(1e9)
        rank, mask, _ = gauss(ep.fit, led)
        ok_check = False
        if mask is not None:
            w = popcount(mask)
            nbc = blocks(len(ep.check))
            led.op("read", (w + 1) * nbc)          # active input columns and labels
            if w > 1:
                led.op("xor", (w - 1) * nbc)
            led.op("compare", nbc)
            ok_check = all(parity(mask, x) == y for x, y in ep.check)
        if ok_check:
            preds = predict_with_mask(ep, mask, led)
        else:
            preds = [(None, 0.5)] * len(ep.forecast_x)
        ys = ep.reveal(True)
        acc, bits = score(preds, ys)
        promoted = False
        if ok_check and acc >= SOLVED and (len(ys) - bits) - RULE_BITS > 0 and len(dictionary) < DICT_MAX:
            led.op("promote", PROMOTE_COST)
            dictionary.append(mask)
            promoted = True
        total += led.spent
        out.append({"episode": ep.name, "mask": mask if ok_check else None, "accuracy": acc,
                    "logloss_bits": round(bits, 9), "work": led.spent, "promoted": promoted,
                    "code_bits": round(RULE_BITS + bits, 9)})
    return out, dictionary, total


# ---------------------------------------------------------------------------
# Tensor-price audit (outside the learning policy and its budget)

INPUT_SITES = [(i % 5, i // 5) for i in range(N)]          # 2 x 5 grid


def output_site(k):                                         # outputs on y = 3
    return (k, 3)


def hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def mean_width(points):
    """Planar mean width normalized so a segment gets its length: half the perimeter."""
    h = hull(points)
    if len(h) <= 1:
        return 0.0
    if len(h) == 2:
        return math.dist(h[0], h[1])
    return sum(math.dist(h[i], h[(i + 1) % len(h)]) for i in range(len(h))) / 2


def mst_length(points):
    pts = list(dict.fromkeys(points))
    if len(pts) <= 1:
        return 0.0
    inside, total = {pts[0]}, 0.0
    while len(inside) < len(pts):
        d, q = min((math.dist(a, b), b) for a in inside for b in pts if b not in inside)
        inside.add(q)
        total += d
    return total


def price_audit(mask, k):
    if not mask:
        return {"price": 0.0, "wire_upper_bound": 0.0}
    pts = [INPUT_SITES[i] for i in range(N) if (mask >> i) & 1] + [output_site(k)]
    return {"price": round(mean_width(pts), 9), "wire_upper_bound": round(mst_length(pts), 9)}


def hadamard_witness(max_sites=5):
    """Check: applying H=[[1,1],[1,-1]] at every site to the shared-label diagonal
    on n sites gives 2 x (even-parity tensor), which is the relation tensor of
    'output = parity of inputs'. Integer arithmetic, n = 1..max_sites."""
    for n in range(1, max_sites + 1):
        diag = {0: 1, (1 << n) - 1: 1}
        out = {}
        for y in range(1 << n):
            s = 0
            for x, c in diag.items():
                s += c * (-1) ** popcount(x & y)
            out[y] = s
        for y in range(1 << n):
            expect = 2 if popcount(y) % 2 == 0 else 0
            if out[y] != expect:
                raise AssertionError(f"Hadamard witness failed at n={n}, y={y}")
        # relation tensor of z = parity(x_1..x_{n-1}): coefficient 1 iff total parity even
        for y in range(1 << n):
            inputs, z = y >> 1, y & 1
            rel = 1 if z == popcount(inputs) % 2 else 0
            if 2 * rel != out[y]:
                raise AssertionError("relation tensor mismatch")
    return True


# ---------------------------------------------------------------------------
# Study

ARMS = ["retained", "erased", "rebuilt", "algebraic"]


def run_condition(seed, kind, budget, h, audit=True, promote=True):
    world = build_world(seed, kind)
    src, dictionary, src_cost = learn_sources(world)
    history = [(ep, s["accuracy"] >= SOLVED) for ep, s in zip(world["sources"], src)]
    res = {"sources": src, "source_work": src_cost, "arms": {}}
    for arm in ARMS:
        w = build_world(seed, kind)            # fresh episode objects per arm
        learn_sources(w)                       # reveal source labels identically
        hist = [(ep, ok) for (ep, _), ok in zip([(e, None) for e in w["sources"]], [x[1] for x in history])]
        state = {"dict": list(dictionary) if arm == "retained" else [],
                 "sources": list(dictionary), "promote": promote}
        rows = []
        for p, eps in enumerate(w["passes"]):
            for j, ep in enumerate(eps):
                info = run_episode(arm, ep, budget, h, state, hist)
                info["pass"] = p
                if audit:
                    info["price"] = price_audit(info["mask"], 3 + j) if info["mask"] is not None else None
                rows.append(info)
                hist.append((ep, info["solved"]))
        res["arms"][arm] = {"episodes": rows, "dictionary_final": len(state["dict"])}
    return res


def run_feedback(seed, kind, conversion, h=0.1, start=256.0, cap=256.0, promote=True):
    world = build_world(seed, kind)
    src, dictionary, src_cost = learn_sources(world)
    history_ok = [s["accuracy"] >= SOLVED for s in src]
    out = {}
    for arm in ARMS:
        w = build_world(seed, kind)
        learn_sources(w)
        hist = list(zip(w["sources"], history_ok))
        state = {"dict": list(dictionary) if arm == "retained" else [],
                 "sources": list(dictionary), "promote": promote}
        fund, solved, credit, spent = start, 0, 0.0, 0.0
        rows = []
        for eps in w["passes"]:
            for ep in eps:
                budget = min(cap, fund)
                info = run_episode(arm, ep, budget, h, state, hist)
                fund -= info["work"]
                spent += info["work"]
                gain_bits = N_FORECAST - info["logloss_bits"]
                fund = max(0.0, fund + conversion * gain_bits)
                credit += conversion * gain_bits
                solved += info["solved"]
                hist.append((ep, info["solved"]))
                rows.append({"budget": round(budget, 6), "solved": info["solved"],
                             "work": info["work"], "fund_after": round(fund, 6)})
        out[arm] = {"solved_of_18": solved, "final_fund": round(fund, 6),
                    "total_credit": round(credit, 6), "total_work": round(spent, 6),
                    "source_work": src_cost,
                    "net_after_source_and_work": round(credit - spent - src_cost, 6),
                    "episodes": rows}
    return out


SEEDS = list(range(24))
WORLDS = ["shared", "unrelated", "random"]
CONDITIONS = [(64, 0.1), (128, 0.1), (512, 0.1), (128, 2.0)]


def summarize_condition(per_seed):
    """per_seed: list of run_condition results for one world and condition."""
    summ = {}
    for arm in ARMS:
        novel_solved, novel_bits, work, code, wrong, exhausted, rep_solved = [], [], [], [], 0, 0, []
        for r in per_seed:
            eps = r["arms"][arm]["episodes"]
            first = [e for e in eps if e["pass"] == 0]
            second = [e for e in eps if e["pass"] == 1]
            novel_solved.append(sum(e["solved"] for e in first))
            rep_solved.append(sum(e["solved"] for e in second))
            novel_bits.append(sum(e["logloss_bits"] for e in first) / len(first))
            work.append(sum(e["work"] for e in eps))
            dict_defs = RULE_BITS * (r["arms"][arm]["dictionary_final"] if arm == "retained" else 0)
            code.append(sum(e["code_bits"] for e in eps) + dict_defs)
            wrong += sum(1 for e in eps if e["mask"] is not None and e["accuracy"] < SOLVED)
            exhausted += sum(1 for e in eps if e["exhausted"])
        src_work = sum(r["source_work"] for r in per_seed) / len(per_seed)
        summ[arm] = {"mean_novel_solved": round(sum(novel_solved) / len(novel_solved), 4),
                     "mean_source_work": round(src_work, 4),
                     "mean_whole_history_work": round(src_work + sum(work) / len(work), 4),
                     "novel_solved_per_seed": novel_solved,
                     "mean_repeat_solved": round(sum(rep_solved) / len(rep_solved), 4),
                     "mean_novel_logloss_bits": round(sum(novel_bits) / len(novel_bits), 4),
                     "mean_work": round(sum(work) / len(work), 4),
                     "mean_code_bits_dictionary_inclusive": round(sum(code) / len(code), 4),
                     "accepted_rules_below_90pct": wrong, "exhausted_episodes": exhausted}
    return summ


def primary_test(per_seed):
    ok_seeds = 0
    for r in per_seed:
        s = {a: sum(e["solved"] for e in r["arms"][a]["episodes"] if e["pass"] == 0) for a in ARMS}
        if s["retained"] >= s["erased"] + 2 and s["retained"] >= s["rebuilt"] + 1:
            ok_seeds += 1
    def mean_bits(a):
        vals = []
        for r in per_seed:
            first = [e for e in r["arms"][a]["episodes"] if e["pass"] == 0]
            vals.append(sum(e["logloss_bits"] for e in first) / len(first))
        return sum(vals) / len(vals)
    lower = mean_bits("retained") < min(mean_bits("erased"), mean_bits("rebuilt"))
    return {"seeds_meeting_margin": ok_seeds, "of": len(per_seed), "required": 18,
            "retained_lower_mean_logloss": lower,
            "positive": ok_seeds >= 18 and lower}


def study():
    hadamard_witness()
    results = {"conditions": {}, "feedback": {}, "dependency_test": None}
    raw_primary = None
    for budget, h in CONDITIONS:
        key = f"B={budget},h={h}"
        results["conditions"][key] = {}
        for kind in WORLDS:
            per_seed = [run_condition(s, kind, budget, h) for s in SEEDS]
            entry = {"summary": summarize_condition(per_seed)}
            if kind == "shared" and (budget, h) != (128, 0.1):
                # secondary reporting, added after the first run; not an endpoint
                entry["margin_as_in_primary_test_secondary"] = primary_test(per_seed)
            if kind == "shared" and (budget, h) == (128, 0.1):
                entry["primary_test"] = primary_test(per_seed)
                raw_primary = per_seed
                prices = [e["price"] for r in per_seed for a in ARMS for e in r["arms"][a]["episodes"]
                          if e.get("price")]
                entry["price_audit"] = {
                    "rules_priced": len(prices),
                    "price_never_above_wire_bound": all(p["price"] <= p["wire_upper_bound"] + 1e-9 for p in prices),
                    "mean_price": round(sum(p["price"] for p in prices) / len(prices), 6),
                    "mean_wire_upper_bound": round(sum(p["wire_upper_bound"] for p in prices) / len(prices), 6)}
            results["conditions"][key][kind] = entry
    # dependency test: the audit must not change predictions or ledgers
    no_audit = [run_condition(s, "shared", 128, 0.1, audit=False) for s in SEEDS]
    same = True
    for a, b in zip(raw_primary, no_audit):
        for arm in ARMS:
            for ea, eb in zip(a["arms"][arm]["episodes"], b["arms"][arm]["episodes"]):
                keys = [k for k in ea if k != "price"]
                if any(ea[k] != eb[k] for k in keys):
                    same = False
    results["dependency_test"] = {"identical_without_price_audit": same}
    # Exploratory controls added after the adversarial review (not endpoints).
    expl = {}
    fixed = [run_condition(s, "shared", 128, 0.1, promote=False) for s in SEEDS]
    expl["no_new_dictionary_entries_primary"] = primary_test(fixed)
    expl["no_new_dictionary_entries_mean_novel_solved"] = summarize_condition(fixed)["retained"]["mean_novel_solved"]
    fbf = [run_feedback(s, "shared", 4, promote=False)["retained"] for s in SEEDS]
    expl["no_new_dictionary_entries_feedback_mean_solved_of_18"] = round(sum(r["solved_of_18"] for r in fbf) / len(fbf), 4)
    expl["no_new_dictionary_entries_feedback_seeds_repaid"] = sum(1 for r in fbf if r["net_after_source_and_work"] > 0)
    novel = [e for r in raw_primary for e in r["arms"]["retained"]["episodes"] if e["pass"] == 0]
    expl["primary_novel_solutions"] = sum(1 for e in novel if e["solved"])
    expl["primary_novel_solutions_using_a_later_acquired_rule"] = sum(1 for e in novel if e["solved"] and e.get("used_later_rule"))
    results["exploratory_after_review"] = expl
    for conv in [4, 0]:
        for kind in WORLDS:
            per = [run_feedback(s, kind, conv) for s in SEEDS]
            agg = {}
            for arm in ARMS:
                agg[arm] = {"mean_solved_of_18": round(sum(p[arm]["solved_of_18"] for p in per) / len(per), 4),
                            "mean_final_fund": round(sum(p[arm]["final_fund"] for p in per) / len(per), 4),
                            "mean_total_credit": round(sum(p[arm]["total_credit"] for p in per) / len(per), 4),
                            "mean_total_work": round(sum(p[arm]["total_work"] for p in per) / len(per), 4),
                            "mean_source_work": round(sum(p[arm]["source_work"] for p in per) / len(per), 4),
                            "seeds_repaid_source_and_work": sum(1 for p in per if p[arm]["net_after_source_and_work"] > 0),
                            "seeds_bankrupt": sum(1 for p in per if p[arm]["final_fund"] < 1.0),
                            "solved_per_seed": [p[arm]["solved_of_18"] for p in per]}
            results["feedback"][f"conversion={conv},{kind}"] = agg
    return results


def main():
    here = Path(__file__).resolve().parent.parent
    if "--smoke" in sys.argv:
        hadamard_witness()
        for kind in WORLDS:
            r = run_condition(999, kind, 128, 0.1)
            print(kind, "source work", r["source_work"], "sources", [(s["accuracy"], s["promoted"]) for s in r["sources"]])
            for arm in ARMS:
                eps = r["arms"][arm]["episodes"]
                print(f"  {arm:9s} solved p0 {sum(e['solved'] for e in eps if e['pass']==0)}/9 "
                      f"p1 {sum(e['solved'] for e in eps if e['pass']==1)}/9 kinds {[e['kind'] for e in eps if e['pass']==0]} "
                      f"work {[e['work'] for e in eps if e['pass']==0]}")
        fb = run_feedback(999, "shared", 4)
        print("feedback", {a: (fb[a]["solved_of_18"], fb[a]["final_fund"]) for a in ARMS})
        return
    if "--study" in sys.argv:
        res = study()
        out = here / "results" / "study.json"
        text = json.dumps(res, indent=1, sort_keys=True) + "\n"
        if "--write" in sys.argv:
            out.parent.mkdir(exist_ok=True)
            out.write_text(text)
        elif not out.exists() or out.read_text() != text:
            raise AssertionError("results/study.json differs from this run")
        print(json.dumps({k: v for k, v in res.items() if k != "conditions"}, indent=1)[:3000])
        return
    print(__doc__)


if __name__ == "__main__":
    main()
