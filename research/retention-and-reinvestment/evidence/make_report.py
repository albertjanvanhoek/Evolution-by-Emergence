"""Rebuild paths.csv and the offline source map from this directory.

Pass an optional local openai/math Git clone to check each source location.
The release commit is fixed by scan_imports.py. No network access is needed.
"""
from pathlib import Path
import csv
import html
import json
import re
import subprocess
import sys
from functools import lru_cache
from scan_imports import REV


@lru_cache(maxsize=None)
def source_lines(path):
    return subprocess.check_output(['git', '-C', sys.argv[1], 'show', REV + ':' + path], encoding='utf-8').splitlines()

meta = json.loads(Path('imports.json').read_text(encoding='utf-8'))
rev = meta['commit']
assert rev == REV
base = 'https://github.com/openai/math/blob/' + rev + '/'
pfx = 'OAI.NumberTheory.'
lean = base + 'lean/OAI/NumberTheory/'
a = 'preprints/The-abc-conjecture-December-11-2026/'
e = 'preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/'
v = 'preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/'
g = 'preprints/Arithmetic-tensor-geometry-December-11-2026/'
d = 'preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/'
n = 'preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/'
V = 'https://www.youtube.com/watch?v=R_n7xWQkWdU'
MIT = 'https://math.mit.edu/~drew/'
numbers = ['01', '02', '03', '04', '05', '06', '07', '08', '09', '10']
sources = [
    ('Release history', base + 'history.md#december-12-2026', 'Twelve manuscripts across families 382–384.'),
    ('How OpenAI produced the results', base + 'README.md', 'The model is unnamed. The reported average compute covers the collection.'),
    ('Extended Riemann hypothesis', base + e + 'paper.pdf', 'The introduction develops the prime-counting example.'),
    ('The abc conjecture', base + a + 'paper.pdf', 'Theorem A gives a cutoff. Theorem D counts exceptional ranges.'),
    ('Vojta and strong Bombieri–Lang', base + v + 'paper.pdf', 'Appendix A gives the explicit estimate on the three-marked line.'),
    ('Lean catalogue', base + 'lean/formalization.yaml', 'Use the declaration names to locate the solution files.'),
    ('Alpöge’s November note', 'https://alpo.ge/remark.pdf', 'A personal account of the original proof and the role of AI.'),
    ('Lean FRO and Mathlib Initiative', 'https://leanprover-community.github.io/blog/posts/riemann-hypothesis/', 'The 21 November statement certifies the original RH proof.'),
    ('December statements · tar.gz', 'https://alpo.ge/statements_only.tar.gz', 'Original archive. Each of the 41 main declarations ends in sorry.'),
    ('Mark Prizmic’s compilation report', 'https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/main/lean/openai_unconditional#verification', 'An externally reported build with AI assistance. The report distinguishes its checks from Comparator.'),
]
raw = {
    'video': V,
    'abc': base + a + 'paper.pdf',
    'erh': base + e + 'paper.pdf',
    'vojta': base + v + 'paper.pdf',
    'price': lean + 'ExtendedRiemannHypothesis/Price/TensorHeight.lean#L46-L52',
    'abcA': base + a + 'build/main.tex#L125-L153',
    'abcD': base + a + 'build/main.tex#L252-L272',
    'least': base + a + 'build/main.tex#L5047-L5067',
    'abcProof': base + a + 'build/main.tex#L416-L463',
    'example': base + e + 'build/main.tex#L257-L310',
    'erhProof': base + e + 'build/main.tex#L504-L515',
    'vline': base + v + 'build/main.tex#L7898-L7907',
    'profile': lean + 'Transcendence/Schanuel/TensorHeight/Obstruction.lean#L12-L16',
    'height': lean + 'Transcendence/Schanuel/ThermalPrice/Height.lean#L26-L38',
    'limit': lean + 'ABC/Effective/Statement.lean#L28-L41',
    'strict': lean + 'ABC/Effective/Main.lean#L61-L71',
    'nov': base + n + 'paper.pdf',
    'arith': base + g + 'paper.pdf',
    'adelic': base + d + 'paper.pdf',
    'mitE': MIT + 'erh/',
    'mitA': MIT + 'abc/',
    'scope': base + 'lean/docs/382.md',
    'commit': base.replace('/blob/', '/commit/').rstrip('/'),
    'novnote': sources[6][1],
    'cert': sources[7][1],
    'arc': sources[8][1],
    'prizmic': sources[9][1],
    'release': sources[0][1],
    'abcRules': base + 'lean/docs/383.md',
    'erhRules': base + 'lean/docs/384.md',
    'abcPri': base + a + 'build/main.tex#L397-L407',
    'erhPri': base + e + 'build/main.tex#L128-L141',
    'line': base + a + 'build/main.tex#L5000-L5019',
    'explain': base + a + 'build/main.tex#L3505-L3534',
}
raw['erhdirect'] = lean + 'ExtendedRiemannHypothesis/Price/Height/Close.lean#L18-L21'
raw['abcdirect'] = lean + 'ABC/HeightPrice/Close.lean#L70-L73'
P = {}


def decl(nm, file, beg, end):
    path = 'lean/OAI/NumberTheory/' + file + '.lean'
    if len(sys.argv) > 1:
        lines = source_lines(path)
        assert 1 <= beg <= end <= len(lines), path
        assert 'theorem' in lines[beg - 1] and nm.split('.')[-1] in lines[beg - 1], nm
    P[nm] = base + path + f'#L{beg}-L{end}'

E = 'ExtendedRiemannHypothesis.'
decl('ERH.extended_riemann_hypothesis', 'ExtendedRiemannHypothesis/FormalConjectures', 245, 262)
decl('GRH.generalized_riemann_hypothesis', 'ExtendedRiemannHypothesis/FormalConjectures', 179, 190)
for name, file, k, l in [
    ('dedekindZeta_criticalLine', 'Main', 16, 21),
    ('riemannHypothesis', 'Main', 24, 25),
    ('arithmeticBound', 'Activation/Theorem', 109, 123),
    ('ColdPrice.exists_pf', 'Price/Global', 20, 23),
    ('Price.localProductFormula', 'Price/Global', 13, 14),
    ('Price.Height.exists_price', 'Price/Height/Close', 18, 21),
    ('Price.Height.heightObstruction', 'Price/TensorHeight', 47, 52),
]:
    decl(E + name, 'ExtendedRiemannHypothesis/' + file, k, l)
for name, file, k, l in [
    ('abc', 'Main', 63, 72),
    ('abc.variants.lt_constant_mul', 'Main', 46, 55),
    ('abc.variants.quality', 'Main', 93, 100),
    ('finite_obstruction', 'FiniteObstruction', 16, 17),
    ('Cost.no_transport', 'Cost/Main', 34, 35),
    ('Cost.prices', 'Cost/Main', 23, 26),
    ('HeightPrice.exists_price', 'HeightPrice/Close', 54, 73),
    ('Effective.one_target', 'Effective/OneTarget', 11, 12),
    ('Effective.Price.obstruction', 'Effective/Price/RepeatedTarget', 115, 122),
]:
    decl('ABC.' + name, 'ABC/' + file, k, l)
for name, k, l in [
    ('log_radical_bound', 24, 30),
    ('effective_abc', 33, 34),
    ('explicit_abc_bound', 56, 59),
    ('strict_cutoff', 62, 65),
    ('optimal_multiplier', 68, 71),
    ('primrec_maximizers', 75, 82),
    ('primrec_optimum', 86, 97),
]:
    decl('ABC.Effective.' + name, 'ABC/Effective/Main', k, l)
labels = [
    'Extended Riemann hypothesis',
    'Classical Riemann hypothesis',
    'GRH for primitive Dirichlet characters',
    'Classical abc · finitely many exceptions',
    'Classical abc · uniform multiplier',
    'Classical abc · quality',
    'Effective abc · logarithmic estimate',
    'Effective abc · explicit bound',
    'Effective abc · strict cutoff',
    'Effective abc · least multiplier',
    'Effective abc · maximizers',
    'Effective abc · optimal value',
]
paths = []
for nm in [
    'erh',
    'class',
    'eff',
]:
    f = json.loads(Path(nm + '.path.json').read_text(encoding='utf-8'))
    for src, path in f['paths'].items():
        assert src == path[0] and path[-1].endswith('heightObstruction')
        steps = [m.removeprefix(pfx) for m in path]
        assert all((m in P for m in steps))
        paths.append([labels[len(paths)], steps])
assert len(paths) == 12
with open('paths.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f, lineterminator='\n')
    writer.writerow(['result', 'step', 'lean_theorem', 'source'])
    for label, seq in paths:
        for i, k in enumerate(seq, 1):
            writer.writerow([label, i, pfx + k, P[k]])


def anchor(url, text):
    return f'<a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer">{text}</a>'


def rows():
    return ''.join((f'<div class="resource"><span>{i}</span><div>{anchor(url, t)}<p>{s}</p></div></div>' for i, (t, url, s) in zip(numbers, sources)))

with open('shared.csv', encoding='utf-8') as f:
    shared = [[r['module'].removeprefix(pfx), r['component'], int(r['classical_abc'])] for r in csv.DictReader(f)]
assert len(shared) == 252 and sum((r[2] for r in shared)) == 243
out = Path('layout.html.in').read_text(encoding='utf-8')
out = out.replace('##SOURCES##', rows())
out = out.replace('##PATHS##', json.dumps(paths))
out = out.replace('##NODES##', json.dumps(P))
out = out.replace('##MODULES##', json.dumps(shared))
out = out.replace('##LEAN##', lean)


def convert(m):
    return anchor(raw[m[1]], m[2])

out = re.sub('\\[\\[(\\w+)\\|([^\\]]+)\\]\\]', convert, out)
assert '[[' not in out.split('<script>')[0]
Path('Riemann-abc-source-map.html').write_text(out, encoding='utf-8')
