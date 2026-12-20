"""Cross-check the stored import graph, source tables and theorem paths offline.

This checks the archived data against each other. Re-extracting them requires
the Git checkout and proof exports listed in README.md.
"""
import csv
import json
from pathlib import Path

from scan_imports import BLOB, REV, ROOTS, path
from trace_proofs import FILES, GOAL, PREFIX

HERE = Path(__file__).resolve().parent


def read_json(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def closure(graph, root):
    seen = set()
    todo = [root]
    while todo:
        node = todo.pop()
        if node not in seen:
            seen.add(node)
            todo.extend(graph[node])
    return seen


def check_graph():
    data = read_json("imports.json")
    assert data["commit"] == REV and data["roots"] == ROOTS
    graph = data["imports"]
    erh, classical, effective = [closure(graph, root) for root in ROOTS]
    assert (len(erh), len(classical), len(effective)) == (1081, 507, 569)
    assert erh | classical | effective == set(graph) == set(data["lines"])
    assert len(graph) == 1414 and len(classical | effective) == 585
    shared = erh & (classical | effective)
    assert len(shared) == 252 and len(shared & classical) == 243
    assert shared <= effective

    with (HERE / "shared.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert [row["module"] for row in rows] == sorted(shared)
    for row in rows:
        name = row["module"]
        assert row["component"] == ".".join(name.split(".")[2:4])
        assert row["ERH"] == row["effective_abc"] == "1"
        assert int(row["classical_abc"]) == (name in classical)
        assert int(row["newlines"]) == data["lines"][name]
        assert row["source"] == BLOB + path(name)
    assert sum(r["component"] == "Transcendence.Tensor" for r in rows) == 116
    assert sum(r["component"] == "ExtendedRiemannHypothesis.Price" for r in rows) == 45
    print("1,414 modules and all 252 shared rows agree with the archived graph.")


def check_paths():
    counts = []
    digests = set()
    for name in ("erh", "class", "eff"):
        data = read_json(name + ".path.json")
        digest = data["sha256"]
        export, roots = FILES[digest]
        digests.add(digest)
        assert export == data["export"]
        assert list(data["paths"]) == [PREFIX + root for root in roots]
        for root, route in data["paths"].items():
            assert route[0] == root and route[-1] == GOAL
            assert len(route) == len(set(route))
        counts.append(len(roots))
    assert digests == set(FILES) and counts == [3, 3, 6]
    print("12 paths from three archived exports reach heightObstruction.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this check without Python optimization.")
    check_graph()
    check_paths()
