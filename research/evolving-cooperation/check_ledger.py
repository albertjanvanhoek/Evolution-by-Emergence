"""Optional comparison with the pinned PR #185 module. Standard library only."""
import hashlib
from pathlib import Path
import runpy
import sys
from pair import World, amounts

DIGEST = "e61bc157aafa243daea21d60bbfd444c387e38d13d3d860477dd0ecd1d59c0bd"


def compare(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Expected the pinned renewal.py at 4f38065e, including line endings")
    minimal = runpy.run_path(str(path))["minimal"]
    checked = 0
    for q in (2, 3, 4):
        for mode in ("mutual", "linear", "own"):
            reference = minimal(q, mode)
            world = World(q, mode)
            for x, y in reference.states():
                for a, b in reference.actions((x, y)):
                    got = amounts(x, y, a, b, world.u, world.v, mode)
                    assert got == reference.step((x, y), (a, b))
                    checked += 1
    print(f"{checked} state-action pairs agree with the original ledger.")


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
