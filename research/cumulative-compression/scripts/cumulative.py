#!/usr/bin/env python3
"""Does a newly learned compression make another task solvable? (PLAN.md)

Deterministic (random.Random(seed)), standard library only, no network.

  python cumulative.py --smoke           one non-study seed (999), summary
  python cumulative.py --study --write   run the frozen study, write results/study.json
  python cumulative.py --study           rerun and fail if results/study.json differs

Implementation choices left open by PLAN.md are listed in WORK_LOG.md. The
benchmark follows AMENDMENT_1.md (committed before any run; exploratory).
"""

from __future__ import annotations

import json
import math
import random
import sys
from dataclasses import dataclass, field
from itertools import combinations
from pathlib import Path

N = 8
FULL = (1 << N) - 1
RULE_BITS = 9               # tag + 8 mask bits
IDX_W = 4
INPUT_W = 3
DICT_MAX = 12
PROMOTE_COST = 9
P_RULE = 15 / 16
N_FORE = 64
SOLVED = 0.9
UNUSED_LIMIT = 8
CHANGE_AT = 16              # task index (0-based) from which the change holds


def popcount(x):
    return bin(x).count("1")


def parity(m, x):
    return popcount(m & x) & 1


# ---------------------------------------------------------------- cost machine

class OutOfBudget(Exception):
    pass


class Ledger:
    def __init__(self, cap):
        self.cap, self.spent, self.by_kind = cap, 0.0, {}

    def remaining(self):
        return self.cap - self.spent

    def can(self, u):
        return self.spent + u <= self.cap + 1e-9

    def op(self, kind, u=1.0):
        if not self.can(u):
            raise OutOfBudget(kind)
        self.spent += u
        self.by_kind[kind] = self.by_kind.get(kind, 0.0) + u


def blocks(n):
    return max(1, math.ceil(n / 64))


def columns(xs):
    cols = []
    for j in range(N):
        v = 0
        for i, x in enumerate(xs):
            if (x >> j) & 1:
                v |= 1 << i
        cols.append(v)
    return cols


def word(ys):
    v = 0
    for i, y in enumerate(ys):
        if y:
            v |= 1 << i
    return v


def pred_cost(m):
    w, nb = popcount(m), blocks(N_FORE)
    return w * nb + max(0, w - 1) * nb


def gauss_bound(n):
    nb = blocks(n)
    return (N + 1) * nb + N * (2 + 1 + N * (1 + nb) + 1) + 2 + N


def gauss(records, led):
    n = len(records)
    nb = blocks(n)
    led.op("read", (N + 1) * nb)
    allc = columns([x for x, _ in records]) + [word([y for _, y in records])]
    used, pivots = 0, []
    for j in range(N):
        led.op("pivot_find", 2)
        cand = allc[j] & ~used & ((1 << n) - 1)
        if not cand:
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
    led.op("consistency", 2)
    var_any = 0
    for j in range(N):
        var_any |= allc[j]
    if allc[N] & ~var_any & ((1 << n) - 1):
        return len(pivots), None
    m = 0
    for j, r in pivots:
        led.op("extract", 1)
        if (allc[N] >> r) & 1:
            m |= 1 << j
    return len(pivots), m


# ---------------------------------------------------------------- world

class Guarded:
    def __init__(self, ys):
        self.__ys = list(ys)

    def release(self):
        return list(self.__ys)

    def __getattr__(self, name):
        raise RuntimeError("forecast labels accessed before predictions were committed")

    def __iter__(self):
        raise RuntimeError("forecast labels accessed before predictions were committed")

    def __len__(self):
        raise RuntimeError("forecast labels accessed before predictions were committed")


@dataclass
class Task:
    index: int
    kind: str           # source, reuse, fresh, decoy, postchange
    mask: int           # the rule that labels the forecasts
    parent: int | None  # index of the task it builds on (reuse, postchange)
    fit: list
    check: list
    fore_x: list
    _fore_y: Guarded = field(repr=False)

    def labelled(self):
        return self.fit + self.check

    def reveal(self, committed):
        if not committed:
            raise RuntimeError("forecast labels requested before commitment")
        return self._fore_y.release()


def rand_weight_mask(rng, w):
    return sum(1 << i for i in rng.sample(range(N), w))


def make_world(seed, kind):
    """kind: composed, unrelated, random. Sources identical across kinds."""
    rng = random.Random(seed)
    idx = list(range(N))
    rng.shuffle(idx)
    pairs = [idx[0:2], idx[2:4], idx[4:6], idx[6:8]]
    base = [sum(1 << i for i in p) for p in pairs]
    grng = random.Random(seed * 1000 + 11)
    # new b2 after the change: a different pair
    allpairs = [sum(1 << i for i in c) for c in combinations(range(N), 2)]
    new_b2 = grng.choice([p for p in allpairs if p != base[1]])

    specs = []          # (kind, mask, parent_label)
    used = set(base)

    def fresh_mask():
        while True:
            m = rand_weight_mask(grng, grng.choice([2, 3, 4, 5]))
            if m not in used:
                used.add(m)
                return m

    def modify(parent_mask, bases):
        while True:
            opt = grng.randrange(len(bases) + N)
            mod = bases[opt] if opt < len(bases) else 1 << (opt - len(bases))
            m = parent_mask ^ mod
            if m and m not in used:
                used.add(m)
                return m

    fresh = [("fresh", fresh_mask(), None) for _ in range(8)]
    reuse1 = []
    for i in range(4):
        p = grng.randrange(8)
        reuse1.append(("reuse", modify(fresh[p][1], base), ("F", p)))
    reuse2 = []
    for i in range(4):
        p = grng.randrange(4)
        reuse2.append(("reuse", modify(reuse1[p][1], base), ("R", p)))
    decoys = []
    for _ in range(2):
        a = rand_weight_mask(grng, grng.choice([2, 3]))
        while True:
            mm = grng.randrange(1, 1 << N)
            b = a ^ mm
            if b and b not in used:
                break
        used.add(b)
        decoys.append(("decoy", b, ("decoy", a, mm)))
    pc1 = new_b2 ^ base[0]
    pc2 = pc1 ^ (1 << grng.randrange(N))
    pc3 = pc2 ^ base[2]
    pc4 = pc1 ^ base[3]
    pcs = [("postchange", pc1, None), ("postchange", pc2, ("P", 0)),
           ("postchange", pc3, ("P", 1)), ("postchange", pc4, ("P", 0))]

    # ordering: 18 non-postchange tasks into slots 2..15 (14) and 4 of 16..23;
    # postchange into the other 4 of 16..23; parents before children.
    orng = random.Random(seed * 1000 + 12)
    items = [("F", i) for i in range(8)] + [("R", i) for i in range(4)] + \
            [("R2", i) for i in range(4)] + [("D", i) for i in range(2)]
    deps = {("R", i): reuse1[i][2] for i in range(4)}
    deps.update({("R2", i): ("R", reuse2[i][2][1]) for i in range(4)})
    order = []
    remaining = list(items)
    while remaining:
        ready = [x for x in remaining if x not in deps or deps[x] in order]
        pick = orng.choice(ready)
        order.append(pick)
        remaining.remove(pick)
    late_slots = sorted(orng.sample(range(CHANGE_AT, 24), 4))
    pc_slots = [s for s in range(CHANGE_AT, 24) if s not in late_slots]
    slots = list(range(2, CHANGE_AT)) + late_slots      # 14 + 4 = 18 slots in order
    position = {}
    for it, s in zip(order, slots):
        position[it] = s
    for k in range(4):
        position[("P", k)] = pc_slots[k]

    lookup = {("F", i): fresh[i] for i in range(8)}
    lookup.update({("R", i): reuse1[i] for i in range(4)})
    lookup.update({("R2", i): reuse2[i] for i in range(4)})
    lookup.update({("D", i): decoys[i] for i in range(2)})
    lookup.update({("P", k): pcs[k] for k in range(4)})

    def parent_index(it):
        spec = lookup[it]
        p = spec[2]
        if p is None or p[0] == "decoy":
            return None
        if it[0] == "R2":
            return position[("R", p[1])]
        return position[(p[0], p[1])]

    tasks_spec = [None] * 24
    tasks_spec[0] = ("source", base[0], None, None)
    tasks_spec[1] = ("source", base[1], None, None)
    for it, s in position.items():
        k, m, p = lookup[it]
        tasks_spec[s] = (k, m, parent_index(it), p if k == "decoy" else None)

    # replace for control worlds
    if kind == "unrelated":
        urng = random.Random(seed * 1000 + 13)
        new = []
        for i, (k, m, par, extra) in enumerate(tasks_spec):
            if k in ("reuse", "postchange"):
                while True:
                    u = rand_weight_mask(urng, popcount(m))
                    if u not in used:
                        used.add(u)
                        break
                new.append((k, u, None, None))
            else:
                new.append((k, m, par, extra))
        tasks_spec = new

    drng = random.Random(seed * 1000 + 14)
    tasks = []
    for i, (k, m, par, extra) in enumerate(tasks_spec):
        n_fit, n_chk = (32, 16) if k == "source" else (8, 8)
        if k == "decoy" and kind != "random":
            a, mm = extra[1], extra[2]
            sub = [x for x in range(1 << N) if parity(mm, x) == 0]
            fx = drng.sample(sub, n_fit + n_chk)
            rest = [x for x in range(1 << N) if x not in set(fx)]
            fo = drng.sample(rest, N_FORE)
            lab_fit = [(x, parity(a, x)) for x in fx]
            fit, chk = lab_fit[:n_fit], lab_fit[n_fit:]
            ys = [parity(m, x) for x in fo]
        else:
            xs = drng.sample(range(1 << N), n_fit + n_chk + N_FORE)
            if kind == "random" and k != "source":
                lrng = random.Random(seed * 100000 + i)
                lab = {x: lrng.randrange(2) for x in xs}
                f = lambda x: lab[x]
            else:
                f = lambda x, mm=m: parity(mm, x)
            data = [(x, f(x)) for x in xs]
            fit, chk = data[:n_fit], data[n_fit:n_fit + n_chk]
            fo = [x for x, _ in data[n_fit + n_chk:]]
            ys = [y for _, y in data[n_fit + n_chk:]]
        tasks.append(Task(i, k, m, par, fit, chk, fo, Guarded(ys)))
    return {"base": base, "new_b2": new_b2, "tasks": tasks}


# ---------------------------------------------------------------- search

def search(task, led, dictionary):
    recs = task.labelled()
    nb = blocks(len(recs))
    led.op("read", (N + 1) * nb)
    cols = columns([x for x, _ in recs])
    lab = word([y for _, y in recs])
    cache, tried = {}, set()

    def vec(m):
        if m in cache:
            return cache[m]
        bits = [j for j in range(N) if (m >> j) & 1]
        v = 0
        for k, j in enumerate(bits):
            if k:
                led.op("xor", nb)
            v ^= cols[j]
        cache[m] = v
        return v

    def attempt(m, access):
        if m in tried:
            return False
        need = 1 + access + max(0, popcount(m) - 1) * nb + nb + pred_cost(m)
        if not led.can(need):
            raise OutOfBudget("candidate+reserve")
        tried.add(m)
        led.op("propose", 1)
        if access:
            led.op("dict_access", access)
        v = vec(m)
        led.op("compare", nb)
        return v == lab

    D = list(dictionary)
    try:
        for d in D:
            if attempt(d, 1):
                return d, "dict_single", (d,)
        for a, b in combinations(D, 2):
            if attempt(a ^ b, 2):
                return a ^ b, "dict_pair", (a, b)
        for d in D:
            for i in range(N):
                if attempt(d ^ (1 << i), 1):
                    return d ^ (1 << i), "dict_input", (d,)
        for w in range(0, N + 1):
            for bits in combinations(range(N), w):
                m = sum(1 << i for i in bits)
                if attempt(m, 0):
                    return m, "raw", ()
    except OutOfBudget:
        return None, "exhausted", ()
    return None, "not_found", ()


def code_bits(kind):
    return {"dict_single": 2 + IDX_W, "dict_pair": 3 + 2 * IDX_W, "dict_input": 3 + IDX_W + INPUT_W,
            "raw": RULE_BITS, "algebraic": RULE_BITS}.get(kind, 0)


def predict(task, m, led):
    led.op("predict_read", popcount(m) * blocks(N_FORE))
    if popcount(m) > 1:
        led.op("xor", (popcount(m) - 1) * blocks(N_FORE))
    return [(parity(m, x), P_RULE) for x in task.fore_x]


def score(preds, ys):
    correct, bits = 0, 0.0
    for (yh, p), y in zip(preds, ys):
        if yh is None:
            bits += -math.log2(p if y == 1 else 1 - p) if p not in (0.5,) else 1.0
            continue
        ok = yh == y
        correct += ok
        bits += -math.log2(p if ok else 1 - p)
    return correct / len(ys), bits


# ---------------------------------------------------------------- learners

def new_state(sources, arm, promote=True):
    return {"dict": list(sources) if arm in ("growing", "fixed") else [],
            "meta": {s: {"origin": "source", "last_used": 0} for s in sources},
            "sources": list(sources), "promote": promote and arm == "growing",
            "release": arm == "growing", "promoted": [], "released": [], "history": []}


def run_task(arm, task, budget, h, st, removed=(), upkeep_override=None):
    led = Ledger(budget)
    info = {"task": task.index, "kind": task.kind}
    mask, how, entries = None, "none", ()
    # release by disuse, before upkeep
    if st["release"]:
        for d in list(st["dict"]):
            if task.index - st["meta"][d]["last_used"] >= UNUSED_LIMIT and st["meta"][d]["origin"] != "source":
                st["dict"].remove(d)
                st["released"].append((task.index, d, "unused"))
    try:
        if arm in ("growing", "fixed"):
            dict_now = [d for d in st["dict"] if d not in removed]
            upk = h * RULE_BITS * len(st["dict"]) if upkeep_override is None else upkeep_override
            info["upkeep"] = upk
            if not led.can(upk):
                led.op("upkeep", led.remaining())
                how = "upkeep_exhausted"
            else:
                led.op("upkeep", upk)
                mask, how, entries = search(task, led, dict_now)
        elif arm == "reconstruction":
            rebuilt = []
            for past, ok in st["history"]:
                if not ok:
                    continue
                if not led.can(gauss_bound(16) + 40):
                    break
                _, m = gauss(past.labelled()[:16], led)
                if m is not None and m not in rebuilt:
                    rebuilt.append(m)
                if len(rebuilt) >= DICT_MAX:
                    break
            info["rebuilt"] = len(rebuilt)
            mask, how, entries = search(task, led, rebuilt)
        elif arm == "strong":
            if led.can(gauss_bound(16) + pred_cost(FULL)):
                rank, m = gauss(task.labelled(), led)
                if m is not None and rank == N:
                    mask, how = m, "algebraic"
                else:
                    how = "underdetermined" if m is not None else "inconsistent"
            else:
                how = "exhausted"
    except OutOfBudget:
        mask, how = None, "exhausted"
    preds = predict(task, mask, led) if mask is not None else [(None, 0.5)] * N_FORE
    ys = task.reveal(True)
    acc, bits = score(preds, ys)
    later_used = tuple(e for e in entries if e not in st["sources"])
    promoted = False
    if arm in ("growing", "fixed"):
        for e in entries:
            if e in st["meta"]:
                st["meta"][e]["last_used"] = task.index
        if st["release"] and entries and acc < SOLVED:
            for e in entries:
                if e in st["dict"] and st["meta"][e]["origin"] != "source":
                    st["dict"].remove(e)
                    st["released"].append((task.index, e, "failed"))
        if st["promote"] and mask is not None and acc >= SOLVED and (N_FORE - bits) - RULE_BITS > 0 \
                and mask not in st["dict"] and len(st["dict"]) < DICT_MAX and led.can(PROMOTE_COST):
            led.op("promote", PROMOTE_COST)
            st["dict"].append(mask)
            st["meta"][mask] = {"origin": task.index, "last_used": task.index}
            st["promoted"].append((task.index, mask, mask == task.mask))
            promoted = True
    info.update({"mask": mask, "how": how, "accuracy": acc, "bits": round(bits, 9),
                 "code_bits": round(code_bits(how if mask is not None else "none") + bits, 9),
                 "work": round(led.spent, 9), "solved": acc >= SOLVED, "promoted": promoted,
                 "entries": list(entries), "later_used": list(later_used),
                 "exhausted": how in ("exhausted", "upkeep_exhausted")})
    assert led.spent <= budget + 1e-9
    return info


ARMS = ["growing", "fixed", "reconstruction", "strong"]


def run_sequence(seed, kind, arm, budget, h, promote=True, stop_after=None):
    w = make_world(seed, kind)
    tasks = w["tasks"]
    # common source learning: elimination on 32 fitting records, checked, forecast
    sources, src_work = [], 0.0
    for t in tasks[:2]:
        led = Ledger(1e9)
        _, m = gauss(t.fit, led)
        ok = False
        if m is not None:
            wgt = popcount(m)
            nbc = blocks(len(t.check))
            led.op("read", (wgt + 1) * nbc)
            if wgt > 1:
                led.op("xor", (wgt - 1) * nbc)
            led.op("compare", nbc)
            ok = all(parity(m, x) == y for x, y in t.check)
        preds = predict(t, m, led) if ok else [(None, 0.5)] * N_FORE
        acc, bits = score(preds, t.reveal(True))
        if ok and acc >= SOLVED and (N_FORE - bits) - RULE_BITS > 0:
            led.op("promote", PROMOTE_COST)
            sources.append(m)
        src_work += led.spent
    st = new_state(sources, arm, promote)
    st["history"] = [(t, True) for t in tasks[:2]]
    rows = []
    for t in tasks[2:]:
        if stop_after is not None and t.index > stop_after:
            break
        r = run_task(arm, t, budget, h, st)
        rows.append(r)
        st["history"].append((t, r["solved"]))
    return {"rows": rows, "source_work": src_work, "state": st, "world": w}


# ---------------------------------------------------------------- causal ablation

def ablate(seed, kind, budget, h, task_index, remove):
    """Replay the growing learner up to task_index, then run that task with the
    given entries removed from its dictionary (upkeep charged as in the original)."""
    full = run_sequence(seed, kind, "growing", budget, h, stop_after=task_index - 1)
    st = full["state"]
    w = make_world(seed, kind)
    t = w["tasks"][task_index]
    # removed entries stay in st["dict"], so upkeep is charged exactly as in the original
    r = run_task("growing", t, budget, h, st, removed=set(remove))
    return r["solved"]


# ---------------------------------------------------------------- benchmark (AMENDMENT_1.md)

def bench_predictions(world_tasks, i, sources, recovered, kind_counts):
    """Posterior predictive for task i under the declared simplified grammar."""
    t = world_tasks[i]
    lab = t.labelled()
    b1, b2 = sources
    rest = [j for j in range(N) if not ((b1 | b2) >> j) & 1]
    completions = []
    a = rest[0]
    for b in rest[1:]:
        p1 = (1 << a) | (1 << b)
        p2 = sum(1 << j for j in rest) ^ p1
        completions.append((p1, p2))
    weights = {}

    def add(m, w):
        if all(parity(m, x) == y for x, y in lab):
            weights[m] = weights.get(m, 0.0) + w

    tot = sum(kind_counts.values())
    pre = i < CHANGE_AT
    types = {k: v for k, v in kind_counts.items() if (k != "postchange" or not pre)}
    z = sum(types.values())
    # reuse
    parents = [m for m in recovered if m is not None]
    if parents and "reuse" in types:
        wr = types["reuse"] / z
        for c in completions:
            mods = [b1, b2, c[0], c[1]] + [1 << j for j in range(N)]
            for pm in parents:
                for mod in mods:
                    add(pm ^ mod, wr / (len(completions) * len(parents) * len(mods)))
    # fresh
    wf = types["fresh"] / z
    for wgt in (2, 3, 4, 5):
        masks = [sum(1 << j for j in c) for c in combinations(range(N), wgt)]
        for m in masks:
            add(m, wf / (4 * len(masks)))
    # postchange templates
    if "postchange" in types:
        wp = types["postchange"] / z
        newpairs = [sum(1 << j for j in c) for c in combinations(range(N), 2)]
        newpairs = [p for p in newpairs if p != b2]
        for c in completions:
            for nb2 in newpairs:
                pc1 = nb2 ^ b1
                tmpl = [[pc1], [pc1 ^ (1 << j) for j in range(N)],
                        [pc1 ^ (1 << j) ^ c[0] for j in range(N)], [pc1 ^ c[1]]]
                for group in tmpl:
                    for m in group:
                        add(m, wp / (len(completions) * len(newpairs) * 4 * len(group)))
    # decoy: B = A xor M, fitting inputs in ker M, labels consistent with A
    dec = {}
    if "decoy" in types:
        wd = types["decoy"] / z
        xs = [x for x, _ in lab]
        As = [sum(1 << j for j in c) for wgt in (2, 3) for c in combinations(range(N), wgt)]
        okA = [A for A in As if all(parity(A, x) == y for x, y in lab)]
        Ms = [M for M in range(1, 1 << N) if all(parity(M, x) == 0 for x in xs)]
        for A in okA:
            pa = (1 / 2) / (28 if popcount(A) == 2 else 56)
            for M in Ms:
                B = A ^ M
                dec[B] = dec.get(B, 0.0) + wd * pa / 255
    preds = []
    total = sum(weights.values()) + sum(dec.values())
    for x in t.fore_x:
        if total <= 0:
            preds.append((None, 0.5))
            continue
        p1 = (sum(w for m, w in weights.items() if parity(m, x)) +
              sum(w for m, w in dec.items() if parity(m, x))) / total
        p1 = min(max(p1, 2 ** -10), 1 - 2 ** -10)
        preds.append((1, p1))
    return preds


def run_bench(seed, kind):
    w = make_world(seed, kind)
    tasks = w["tasks"]
    sources = []
    for t in tasks[:2]:
        _, m = gauss(t.labelled(), Ledger(1e9))
        sources.append(m)
        t.reveal(True)
    counts = {"reuse": 8, "fresh": 8, "decoy": 2, "postchange": 4}
    recovered, out = [], []
    for t in tasks[2:]:
        preds = bench_predictions(tasks, t.index, sources, recovered, counts)
        ys = t.reveal(True)
        correct, bits = 0, 0.0
        for (yh, p), y in zip(preds, ys):
            q = p if y == 1 else 1 - p
            bits += -math.log2(q)
            correct += (p >= 0.5) == (y == 1)
        out.append({"task": t.index, "kind": t.kind, "accuracy": correct / N_FORE,
                    "bits": round(bits, 6), "solved": correct / N_FORE >= SOLVED})
        allrec = t.labelled() + list(zip(t.fore_x, ys))
        cands = [m for m in range(1 << N) if all(parity(m, x) == y for x, y in allrec)]
        recovered.append(cands[0] if len(cands) == 1 else None)
    return out


# ---------------------------------------------------------------- tensor audit

INPUT_SITES = [(i % 4, i // 4) for i in range(N)]


def out_site(k):
    return (k, 4)


def hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts
    cross = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def width(points):
    h = hull(points)
    if len(h) <= 1:
        return 0.0
    if len(h) == 2:
        return math.dist(*h)
    return sum(math.dist(h[i], h[(i + 1) % len(h)]) for i in range(len(h))) / 2


def rel_sites(mask, k):
    return [INPUT_SITES[i] for i in range(N) if (mask >> i) & 1] + [out_site(k)]


def construction_bounds(new_mask, k_new, stored):
    """stored: list of (mask, output index). Returns the tensor-price lower bound
    (price of the new relation tensor minus prices of the stored ones used, at
    least 0) and a simpler lower bound (distance from the new output site to the
    nearest site of the stored tensors: some wire must reach it)."""
    price_new = width(rel_sites(new_mask, k_new))
    price_old = sum(width(rel_sites(m, k)) for m, k in stored)
    support = [p for m, k in stored for p in rel_sites(m, k)]
    simple = min(math.dist(out_site(k_new), p) for p in support)
    return max(0.0, price_new - price_old), simple


def hadamard_witness(max_sites=5):
    for n in range(1, max_sites + 1):
        diag = {0: 1, (1 << n) - 1: 1}
        for y in range(1 << n):
            s = sum(c * (-1) ** popcount(x & y) for x, c in diag.items())
            if s != (2 if popcount(y) % 2 == 0 else 0):
                raise AssertionError("Hadamard witness")
    return True


# ---------------------------------------------------------------- study

SEEDS = list(range(100, 124))
WORLDS = ["composed", "unrelated", "random"]
CONDITIONS = [(128, 0.1), (512, 0.1), (128, 2.0), (512, 2.0)]
EXPLORATORY_CONDITIONS = [(256, 0.1), (256, 2.0)]   # AMENDMENT_1.md


def solved_by_kind(rows, kind):
    return sum(1 for r in rows if r["kind"] == kind and r["solved"])


def summarize(per_arm_runs):
    out = {}
    for arm, runs in per_arm_runs.items():
        def mean(f):
            return round(sum(f(r) for r in runs) / len(runs), 4)
        out[arm] = {k: mean(lambda r, k=k: solved_by_kind(r["rows"], k)) for k in ("reuse", "fresh", "decoy", "postchange")}
        out[arm]["mean_bits_per_task"] = mean(lambda r: sum(x["bits"] for x in r["rows"]) / len(r["rows"]))
        keeps = arm in ("growing", "fixed", "growing_without_new_entries")
        out[arm]["mean_code_bits_incl_dictionary"] = mean(
            lambda r: sum(x["code_bits"] for x in r["rows"])
            + (RULE_BITS * (len(r["state"]["promoted"]) + len(r["state"]["sources"])) if keeps else 0))
        out[arm]["mean_total_work"] = mean(lambda r: r["source_work"] + sum(x["work"] for x in r["rows"]))
        out[arm]["wrong_promotions"] = sum(1 for r in runs for p in r["state"]["promoted"] if not p[2])
        out[arm]["promotions"] = sum(len(r["state"]["promoted"]) for r in runs)
        out[arm]["releases"] = sum(len(r["state"]["released"]) for r in runs)
        out[arm]["exhausted"] = sum(1 for r in runs for x in r["rows"] if x["exhausted"])
        out[arm]["reuse_solved_per_seed"] = [solved_by_kind(r["rows"], "reuse") for r in runs]
    return out


def primary(seed_runs_g, seed_runs_f, budget, h, kind="composed"):
    margins, diffs, cases, enabled = 0, [], [], 0
    for s, g, f in zip(SEEDS, seed_runs_g, seed_runs_f):
        dg, df = solved_by_kind(g["rows"], "reuse"), solved_by_kind(f["rows"], "reuse")
        diffs.append(dg - df)
        margins += (dg - df) >= 2
        fixed_solved = {r["task"] for r in f["rows"] if r["solved"]}
        for r in g["rows"]:
            if r["kind"] == "reuse" and r["solved"] and r["task"] not in fixed_solved:
                if r["later_used"]:
                    fails = not ablate(s, kind, budget, h, r["task"], r["later_used"])
                else:
                    fails = False
                cases.append({"seed": s, "task": r["task"], "later_used": r["later_used"], "fails_without": fails})
                enabled += fails
    mean_diff = sum(diffs) / len(diffs)
    cond1 = margins >= 18 and mean_diff >= 1
    cond2 = bool(cases) and enabled / len(cases) >= 0.5
    if not cond1:
        verdict = "not demonstrated"
    elif not cond2:
        verdict = "not causally established"
    else:
        verdict = "positive"
    return {"seeds_with_margin_2": margins, "of": len(diffs), "mean_difference": round(mean_diff, 4),
            "condition_1": cond1, "ablation_cases": len(cases), "ablation_enabled": enabled,
            "condition_2": cond2, "verdict": verdict, "differences_per_seed": diffs, "cases": cases}


def feedback(seed, arm, conversion, kind="composed", h=0.1, promote=True):
    w = make_world(seed, kind)
    tasks = w["tasks"]
    base_run = run_sequence(seed, kind, arm, 1, h, promote, stop_after=1)
    st = base_run["state"]
    st["promote"] = promote and arm == "growing"
    st["history"] = [(t, True) for t in tasks[:2]]
    for t in tasks[:2]:
        t.reveal(True)
    fund, solved, credit, work = 256.0, 0, 0.0, 0.0
    for t in tasks[2:]:
        budget = fund / 2
        r = run_task(arm, t, budget, h, st)
        fund -= r["work"]
        work += r["work"]
        g = conversion * (N_FORE - r["bits"])
        fund = max(0.0, fund + g)
        credit += g
        solved += r["solved"]
        st["history"].append((t, r["solved"]))
    return {"solved": solved, "final_fund": round(fund, 6), "credit": round(credit, 6), "work": round(work, 6),
            "source_work": base_run["source_work"]}


def study():
    hadamard_witness()
    res = {"conditions": {}, "primary": None, "secondary_margins": {}, "feedback": {},
           "benchmark": {}, "tensor": {}, "dependency_test": None}
    store = {}
    for budget, h in CONDITIONS + EXPLORATORY_CONDITIONS:
        key = f"B={budget},h={h}"
        res["conditions"][key] = {}
        for kind in WORLDS:
            runs = {arm: [run_sequence(s, kind, arm, budget, h) for s in SEEDS] for arm in ARMS}
            if kind == "composed":
                runs["growing_without_new_entries"] = [run_sequence(s, kind, "growing", budget, h, promote=False) for s in SEEDS]
            store[(key, kind)] = runs
            res["conditions"][key][kind] = summarize(runs)
    g, f = store[("B=128,h=0.1", "composed")]["growing"], store[("B=128,h=0.1", "composed")]["fixed"]
    res["primary"] = primary(g, f, 128, 0.1)
    res["exploratory_primary_B256"] = {}
    for budget, h in EXPLORATORY_CONDITIONS:
        key = f"B={budget},h={h}"
        gg, ff = store[(key, "composed")]["growing"], store[(key, "composed")]["fixed"]
        res["exploratory_primary_B256"][key] = primary(gg, ff, budget, h)
    for key in ["B=512,h=0.1", "B=128,h=2.0", "B=512,h=2.0"]:
        gg, ff = store[(key, "composed")]["growing"], store[(key, "composed")]["fixed"]
        res["secondary_margins"][key] = {"composed": sum(1 for a, b in zip(gg, ff) if solved_by_kind(a["rows"], "reuse") - solved_by_kind(b["rows"], "reuse") >= 2)}
    for kind in ["unrelated"]:
        gg, ff = store[("B=128,h=0.1", kind)]["growing"], store[("B=128,h=0.1", kind)]["fixed"]
        res["secondary_margins"]["B=128,h=0.1"] = {kind: sum(1 for a, b in zip(gg, ff) if solved_by_kind(a["rows"], "reuse") - solved_by_kind(b["rows"], "reuse") >= 2)}
    # resource loop: 2 x 2, plus the strong solver
    loop = {}
    for arm, prom in [("growing", True), ("fixed", False), ("strong", False)]:
        for conv in (4, 0):
            rs = [feedback(s, arm, conv, promote=prom) for s in SEEDS]
            loop[f"{arm},conversion={conv}"] = {
                "mean_solved_of_22": round(sum(r["solved"] for r in rs) / len(rs), 4),
                "solved_per_seed": [r["solved"] for r in rs],
                "seeds_bankrupt": sum(1 for r in rs if r["final_fund"] < 1)}
    inter = [loop["growing,conversion=4"]["solved_per_seed"][i] - loop["growing,conversion=0"]["solved_per_seed"][i]
             - loop["fixed,conversion=4"]["solved_per_seed"][i] + loop["fixed,conversion=0"]["solved_per_seed"][i]
             for i in range(len(SEEDS))]
    loop["interaction_per_seed"] = inter
    loop["seeds_interaction_positive"] = sum(1 for x in inter if x > 0)
    loop["mean_interaction"] = round(sum(inter) / len(inter), 4)
    res["feedback"] = loop
    # benchmark (exploratory, AMENDMENT_1.md)
    for kind in WORLDS:
        b = [run_bench(s, kind) for s in SEEDS]
        res["benchmark"][kind] = {k: round(sum(sum(1 for r in rows if r["kind"] == k and r["solved"]) for rows in b) / len(b), 4)
                                  for k in ("reuse", "fresh", "decoy", "postchange")}
        res["benchmark"][kind]["mean_bits_per_task"] = round(sum(sum(r["bits"] for r in rows) / len(rows) for rows in b) / len(b), 4)
    # tensor audit: constructions made by the growing learner in the primary condition
    tighter, total, rows_t = 0, 0, []
    for run in g:
        for r in run["rows"]:
            if r["how"] in ("dict_pair", "dict_input") and r["solved"]:
                meta = run["state"]["meta"]
                stored = []
                for e in r["entries"]:
                    origin = meta[e]["origin"]
                    k = run["state"]["sources"].index(e) if origin == "source" else origin
                    stored.append((e, k))
                tb, sb = construction_bounds(r["mask"], r["task"], stored)
                total += 1
                tighter += tb > sb + 1e-9
                rows_t.append({"tensor_bound": round(tb, 6), "simple_bound": round(sb, 6), "charged_work": r["work"]})
    res["tensor"] = {"constructions": total, "tensor_bound_tighter": tighter,
                     "mean_tensor_bound": round(sum(x["tensor_bound"] for x in rows_t) / max(1, total), 6),
                     "mean_simple_bound": round(sum(x["simple_bound"] for x in rows_t) / max(1, total), 6)}
    # dependency test: tensor computations are outside the learner
    again = [run_sequence(s, "composed", "growing", 128, 0.1) for s in SEEDS]
    res["dependency_test"] = {"identical_without_tensor_audit": all(a["rows"] == b["rows"] for a, b in zip(again, g))}
    return res


def main():
    here = Path(__file__).resolve().parent.parent
    if "--smoke" in sys.argv:
        hadamard_witness()
        for kind in WORLDS:
            for arm in ARMS:
                r = run_sequence(999, kind, arm, 128, 0.1)
                rows = r["rows"]
                print(f"{kind:9s} {arm:14s} reuse {solved_by_kind(rows,'reuse')}/8 fresh {solved_by_kind(rows,'fresh')}/8 "
                      f"decoy {solved_by_kind(rows,'decoy')}/2 post {solved_by_kind(rows,'postchange')}/4 "
                      f"promoted {len(r['state']['promoted'])} released {len(r['state']['released'])} "
                      f"later_used {sum(1 for x in rows if x['later_used'])}")
        w = make_world(999, "composed")
        print([(t.index, t.kind, t.parent) for t in w["tasks"]])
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
        print(json.dumps(res["primary"], indent=1)[:1500])
        return
    print(__doc__)


if __name__ == "__main__":
    main()
