"""Find explicit theorem-to-theorem paths in Sutherland's lean4export files.
Only references in a theorem value are followed. No declaration types,
definition bodies, or quantifier / binder types are traversed. A path is
syntactic evidence, not rechecking and not proof of mathematical necessity.
Python 3.10+ standard library. Optional pydantic-core accelerates JSON parsing.
Input: a single uncompressed .ndjson file from the MIT reports, or '-' for stdin.
"""
import argparse
import sys
import json
import hashlib
import collections
from array import array
try:
    from pydantic_core import from_json as parse
except ImportError:
    from json import loads as parse
PREFIX = 'OAI.NumberTheory.'
GOAL = PREFIX + 'ExtendedRiemannHypothesis.Price.Height.heightObstruction'
FILES = {
    'cc285f15a6f4141e1078a8e87a9182932f175a30af24362ebade5f63fd496f3c': ('ClassicalABC', ['ABC.abc', 'ABC.abc.variants.lt_constant_mul', 'ABC.abc.variants.quality']),
    'd7b6cb7657ced57815da34b6ff8e9aa106d4dde956e75b874bec68fa5c65c23b': ('EffectiveABC', ['ABC.Effective.' + t for t in ('log_radical_bound', 'explicit_abc_bound', 'strict_cutoff', 'optimal_multiplier', 'primrec_maximizers', 'primrec_optimum')]),
    '496f3f5c8d6c1e6eabbbbdccc66b1eeece90d519477a00db25fe74515adb46ea': ('ExtendedRiemannHypothesis', ['ERH.extended_riemann_hypothesis', 'ExtendedRiemannHypothesis.riemannHypothesis', 'GRH.generalized_riemann_hypothesis']),
}


def index_export(f):
    names = ['']
    # Positive entries are expression IDs plus one. Negative entries are
    # constant names. Zero means no child. Compact arrays fit the large exports.
    first, second = (array('i'), array('i'))
    digest = hashlib.sha256()
    theorems = {}
    for line in f:
        digest.update(line)
        obj = parse(line)
        if 'ie' in obj:
            if obj['ie'] != len(first):
                raise ValueError('Nonconsecutive expression IDs')
            a = b = 0
            if 'app' in obj:
                rec = obj['app']
                a, b = (rec['fn'] + 1, rec['arg'] + 1)
            elif 'const' in obj:
                a = -obj['const']['name']
            elif 'lam' in obj:
                a = obj['lam']['body'] + 1
            elif 'proj' in obj:
                a = obj['proj']['struct'] + 1
            elif 'letE' in obj:
                rec = obj['letE']
                a, b = (rec['value'] + 1, rec['body'] + 1)
            elif not any((k in obj for k in ('forallE', 'sort', 'bvar', 'natVal', 'strVal'))):
                raise ValueError(obj)
            first.append(a)
            second.append(b)
        elif 'in' in obj:
            if obj['in'] != len(names):
                raise ValueError('Nonconsecutive name IDs')
            n = obj.get('str') or obj['num']
            pre = names[n['pre']]
            piece = n['str'] if 'str' in n else str(n['i'])
            names.append((pre + '.' if pre else '') + piece)
        elif 'thm' in obj:
            t = obj['thm']
            theorems[t['name']] = t['value']
    return (digest.hexdigest(), names, theorems, first, second)


def get_path(start, goal, thms, first, second, memo):

    def direct(t):
        if t in memo:
            return memo[t]
        refs = set()
        seen = set()
        q = [thms[t]]
        while q:
            i = q.pop()
            if i in seen:
                continue
            seen.add(i)
            a, b = (first[i], second[i])
            if a < 0 and -a in thms:
                refs.add(-a)
            if a > 0:
                q.append(a - 1)
            if b > 0:
                q.append(b - 1)
        memo[t] = sorted(refs)
        return memo[t]
    parent = {start: None}
    todo = collections.deque([start])
    while todo:
        t = todo.popleft()
        if t == goal:
            path = []
            while t is not None:
                path.append(t)
                t = parent[t]
            return path[::-1]
        for x in direct(t):
            if x not in parent:
                parent[x] = t
                todo.append(x)
    return []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('export')
    a = parser.parse_args()
    with sys.stdin.buffer if a.export == '-' else open(a.export, 'rb') as f:
        digest, names, thms, first, second = index_export(f)
    file, roots = FILES[digest]
    print(file, digest, len(first), 'expressions', file=sys.stderr, flush=True)
    byname = {names[i]: i for i in thms if PREFIX in names[i]}
    memo = {}
    paths = {}
    for r in roots:
        key = PREFIX + r
        path = get_path(byname[key], byname[GOAL], thms, first, second, memo)
        paths[key] = [names[t] for t in path]
        print(r, len(path), file=sys.stderr, flush=True)
    print(json.dumps(dict(export=file, sha256=digest, paths=paths), indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
