"""Reproduce the local module counts and extract the shared source list.
Run from a directory where you want the new shared.csv and imports.json.
The argument is any Git clone of openai/math containing the release commit.
Only source is read. No Lean processes are launched.
"""
from pathlib import Path
import subprocess as sp
import re
import json
import csv
import sys
from collections import Counter
REV = '0a7d702ba75db81ba09de7600adeefcd637588c1'
ROOTS = ['OAI.NumberTheory.' + s for s in ('ExtendedRiemannHypothesis.FormalConjectures', 'ABC.Main', 'ABC.Effective.Main')]
BLOB = 'https://github.com/openai/math/blob/' + REV + '/lean/'


def path(m):
    return m.replace('.', '/') + '.lean'


def parse_header(s):
    # One module per import. Skip line comments and nested Lean block comments.
    depth = 0
    for line in s.splitlines():
        p = 0
        parts = []
        while p < len(line):
            if depth:
                mark = re.search('/-|-/', line[p:])
                if mark is None:
                    break
                p += mark.end()
                depth += 1 if mark.group() == '/-' else -1
            else:
                mark = re.search('/-|--', line[p:])
                parts.append(line[p:p + mark.start()] if mark else line[p:])
                if not mark or mark.group() == '--':
                    break
                p += mark.end()
                depth = 1
        stripped = ' '.join(parts).strip()
        if not stripped or stripped in ('module', 'prelude'):
            continue
        parsed = re.fullmatch('(?:(?:public|private|meta|all)\\s+)*import\\s+(?:all\\s+)?([^\\s]+)', stripped)
        if parsed:
            m = parsed[1]
            if m.startswith('OAI.'):
                yield m
        else:
            if re.search('\\bimport\\b', stripped):
                raise ValueError('Unparsed header line ' + stripped)
            break


def main(repo):
    graph = {}
    lines = {}
    # Read the pinned files in one Git process, regardless of the checkout.
    git = sp.Popen(['git', '-C', str(repo), 'cat-file', '--batch'], stdout=sp.PIPE, stdin=sp.PIPE)

    def visit(root):
        seen = set()
        todo = [root]
        while todo:
            mod = todo.pop()
            if mod in seen:
                continue
            seen.add(mod)
            if mod not in graph:
                git.stdin.write((REV + ':lean/' + path(mod) + '\n').encode())
                git.stdin.flush()
                head = git.stdout.readline().decode().strip()
                if ' blob ' not in head:
                    raise ValueError(head)
                src = git.stdout.read(int(head.split()[-1]) + 1)[:-1].decode()
                graph[mod] = list(parse_header(src))
                lines[mod] = src.count('\n')
                direct = re.findall("(?m)^[ \\t]*(?:(?:private|public|meta|all)\\s+)*import\\s+(?:all\\s+)?(OAI\\.[\\w'.«»]+)", src)
                if direct != graph[mod]:
                    raise ValueError((mod, 'Inspect discrepancy', direct, graph[mod]))
            todo.extend(graph[mod])
        return seen
    try:
        e, c, b = map(visit, ROOTS)
    finally:
        git.stdin.close()
        git.wait()
    shared = e & (b | c)
    print('Module counts including roots, followed by newline counts')
    for label, group in [('ERH', e), ('Classical', c), ('Effective', b), ('abc union', c | b), ('ERH & classical', e & c), ('ERH & effective', e & b), ('Shared', shared), ('Full union', e | c | b)]:
        print(label, len(group), sum((lines[m] for m in group)))
    print(Counter(('.'.join(i.split('.')[2:4]) for i in shared)))
    with open('shared.csv', 'w', encoding='utf-8', newline='') as f:
        out = csv.writer(f, lineterminator='\n')
        out.writerow(['module', 'component', 'ERH', 'classical_abc', 'effective_abc', 'newlines', 'source'])
        for m in sorted(shared):
            out.writerow([m, '.'.join(m.split('.')[2:4]), 1, int(m in c), int(m in b), lines[m], BLOB + path(m)])
    with open('imports.json', 'w', encoding='utf-8') as f:
        json.dump({'commit': REV, 'roots': ROOTS, 'imports': graph, 'lines': lines}, f, ensure_ascii=False, sort_keys=True, indent=2)
        f.write('\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
