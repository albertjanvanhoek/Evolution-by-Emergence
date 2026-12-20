"""Find a declaration even in retired Lean sources. Run in a full Git clone.

Use the same pinned heads as index.py. Mask comments and strings as there.
This is a source search, not a reconstruction of past Lean environments.
"""
import argparse
import csv
import hashlib
import re
from collections import defaultdict
from subprocess import PIPE, Popen

from index import DECL, HERE, git, source


def rows(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def history(heads):
    # Include diffs against each parent, original paths before renames, and roots.
    stream = git("log", "--full-history", "--root", "-m", "--no-abbrev", "--no-renames",
                 "--raw", "--format=format:%H", *heads, "--", ":(top,glob)**/*.lean")
    versions = defaultdict(dict)
    for line in stream.decode().splitlines():
        if line.startswith(":"):
            meta, path = line.split("\t", 1)
            blob = meta.split()[3]
            if blob != "0" * 40:
                versions[blob].setdefault(path, commit)
        elif line:
            commit = line
    return versions


def texts(versions):
    with Popen(["git", "cat-file", "--batch"], stdin=PIPE, stdout=PIPE) as p:
        for sha in versions:
            p.stdin.write((sha + "\n").encode())
            p.stdin.flush()
            obj, kind, size = p.stdout.readline().split()
            raw = p.stdout.read(int(size))
            expected = hashlib.sha1(b"blob " + size + b"\0" + raw).hexdigest()
            if not (obj.decode() == sha == expected and kind == b"blob" and p.stdout.read(1) == b"\n"):
                raise ValueError(f"Git object mismatch at {sha}")
            yield sha, raw.decode()
        p.stdin.close()
        if p.wait():
            raise RuntimeError("git cat-file failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pattern", nargs="?", help="regular expression on declaration names")
    parser.add_argument("--retired", action="store_true", help="only blobs absent at every pinned tip")
    args = parser.parse_args()
    pattern = re.compile(args.pattern, re.I) if args.pattern else None
    heads = [r["commit"] for r in rows("HEADS.csv")]
    tips = {(r["blob"], r["path"]): r for r in rows("LEAN.csv")}
    versions = history(heads)
    paths = {(sha, path) for sha, entries in versions.items() for path in entries}
    if not tips.keys() <= paths:
        raise ValueError("history is incomplete, check for a shallow clone")
    older = versions.keys() - {sha for sha, _ in tips}
    print(len({path for _, path in paths}), "paths,", len(paths), "path/blob combinations,",
          len(versions), "distinct Lean blobs,", len(older), "absent at tips")
    for sha, raw in texts(versions):
        code = source(raw)
        for decl in DECL.finditer(code):
            if not pattern or not pattern.search(decl[2]) or (args.retired and sha not in older):
                continue
            line = code.count("\n", 0, decl.start()) + 1
            for path, commit in versions[sha].items():
                row = tips.get((sha, path))
                scope = row["scope"] if row else "history"
                ref = row["sample_commit"] if row else commit
                print(scope, decl[2], f"{ref}:{path}:{line}")


if __name__ == "__main__":
    main()
