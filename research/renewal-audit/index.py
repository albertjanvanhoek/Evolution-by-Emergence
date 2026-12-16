"""Rebuild the two source indexes from the branch snapshot. Python 3.10+.

Run inside a Git clone containing the commits in HEADS.csv. No network calls.
This is source navigation, not a Lean parser or a proof checker.
"""
import csv
import hashlib
import re
import subprocess
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
CORE = "formalization/ebe-core/EbECore.lean"
ROOTS = ("formalization/cumulative-accessibility/", "formalization/collective-alignment/",
         "formalization/persistence-drift/", "formalization/ebe-core/",
         "research/anchored-correctability/lean/", "papers/the-room-learning-constitution/")
TOKEN = re.compile(r'/-|-/|--|"')
STRING = re.compile(r'"(?:\\.|[^"\\])*"', re.S)
DECL = re.compile(r"^[ \t]*(?:@\[[^\n]*?\][ \t]*)*"
                  r"(?:(?:private|protected|noncomputable|unsafe|partial|local|scoped|public)\s+)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive|class|axiom)\s+([^\s:({\[]+)", re.M)


def source(raw):
    """Mask Lean comments (including nested blocks) and ordinary string literals."""
    i, depth = 0, 0
    out = []
    while m := TOKEN.search(raw, i):
        if not depth:
            out.append(raw[i:m.start()])
        else:
            out.append("\n" * raw.count("\n", i, m.start()))
        j, i = m.start(), m.end()
        if m[0] == "/-":
            depth += 1
        elif depth:
            if m[0] == "-/":
                depth -= 1
        elif m[0] == "--":
            i = raw.find("\n", i)
            if i == -1:
                i = len(raw)
        elif m[0] == '"' and (s := STRING.match(raw, j)):
            i = s.end()
            out.append("\n" * s[0].count("\n"))
        out.append(" ")
    assert not depth
    return "".join(out) + raw[i:]


def git(*args):
    return subprocess.check_output(["git", *args])


def tree(commit):
    for record in git("ls-tree", "-r", "-z", commit).split(b"\0"):
        if record.endswith(b".lean"):
            metadata, path = record.split(b"\t", 1)
            yield path.decode(), metadata.split()[2].decode()


def blob(sha):
    return git("cat-file", "blob", sha)


def write(dest, file, columns, rows):
    with (dest / file).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(columns.split())
        writer.writerows(rows)


def generate(tree=tree, blob=blob, dest=HERE):
    with (HERE / "HEADS.csv").open(encoding="utf-8") as f:
        heads = list(csv.DictReader(f))
    assert heads[0]["scope"] == "main"
    entries, raw, code, main = defaultdict(list), {}, {}, {}
    for h in heads:
        commit = h["commit"]
        for path, sha in tree(commit):
            entries[path, sha].append(h)
            if h["scope"] == "main":
                main[path] = sha
            if sha not in raw:
                b = blob(sha)
                assert hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest() == sha
                raw[sha] = b.decode()
                code[sha] = source(raw[sha])
                assert raw[sha].count("\n") == code[sha].count("\n")

    modules = {}
    for path in main:
        for root in ROOTS:
            if path.startswith(root):
                key = path[len(root):-5].replace("/", ".")
                assert key not in modules
                modules[key] = path

    def imports(path):
        for name in re.findall(r"^\s*import\s+(\S+)", code[main[path]], re.M):
            if name.split(".")[0] not in {"Mathlib", "Lean", "Std", "Init", "Batteries"}:
                yield modules[name]

    reach = {CORE: "root"}
    direct = set(imports(CORE))
    todo = list(direct)
    while todo:
        path = todo.pop()
        if path not in reach:
            reach[path] = "direct" if path in direct else "indirect"
            todo.extend(imports(path))

    names = defaultdict(list)
    rows = []
    for (path, sha), branches in entries.items():
        h = branches[0]  # HEADS.csv lists main first, then open PRs, then other heads.
        is_main = h["scope"] == "main"
        scope = h["scope"]
        count = sum(int(head["branch_count"]) for head in branches)
        text = code[sha]
        decls = list(DECL.finditer(text))
        results = [m for m in decls if m[1] in {"theorem", "lemma"}]
        if is_main and path in reach:
            for d in decls:
                names[d[2].split(".")[-1]].append((path, text.count("\n", 0, d.start()) + 1))
        markers = sorted(set(re.findall(r"\b(?:sorry|admit|sorryAx|axiom)\b", text)))
        rows.append((scope, path, sha, h["commit"], count, len(raw[sha].splitlines()),
                     len(results), len(decls) - len(results),
                     len(re.findall(r"^\s*#check\b", text, re.M)),
                     len(re.findall(r"^\s*#print\s+axioms\b", text, re.M)),
                     " ".join(markers), reach.get(path, "outside") if is_main else ""))
    write(dest, "LEAN.csv", "scope path blob sample_commit branch_count lines theorem_or_lemma "
          "other_decl check print_axioms markers core_import", sorted(rows))
    content = code[main[CORE]]
    checks = re.findall(r"^[ \t]*#check\s+@?(\S+)", content, re.M)
    prints = re.findall(r"^[ \t]*#print\s+axioms\s+@?(\S+)", content, re.M)
    assert sorted(checks) == sorted(prints) and len(set(checks)) == len(checks)
    links = []
    for name in checks:
        hits = names[name.split(".")[-1]]
        assert len(hits) == 1, (name, hits)
        path, line = hits[0]
        links.append((name, path, line))
    write(dest, "CORE.csv", "checked_name path line", links)


if __name__ == "__main__":
    generate()
