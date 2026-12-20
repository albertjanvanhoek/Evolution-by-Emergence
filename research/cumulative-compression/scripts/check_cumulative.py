#!/usr/bin/env python3
"""CI checks: accounting, information boundary, tensor witness, declared bound,
world construction. No check requires the hypothesis to pass (PLAN.md)."""

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cumulative as C  # noqa: E402


def main():
    C.hadamard_witness()
    w = C.make_world(900, "composed")
    t = w["tasks"][3]
    for attempt in (lambda: list(t._fore_y), lambda: len(t._fore_y), lambda: t._fore_y.x):
        try:
            attempt()
        except RuntimeError:
            pass
        else:
            raise AssertionError("forecast labels readable before commitment")
    rng = random.Random(3)
    for _ in range(300):
        recs = [(rng.randrange(1 << C.N), rng.randrange(2)) for _ in range(16)]
        led = C.Ledger(1e9)
        C.gauss(recs, led)
        assert led.spent <= C.gauss_bound(16)
    for seed in (900, 901):   # never the study seeds 100 to 123
        for kind in C.WORLDS:
            w = C.make_world(seed, kind)
            kinds = [x.kind for x in w["tasks"]]
            assert kinds.count("source") == 2 and kinds.count("reuse") == 8 and kinds.count("fresh") == 8
            assert kinds.count("decoy") == 2 and kinds.count("postchange") == 4
            assert all(i >= C.CHANGE_AT for i, k in enumerate(kinds) if k == "postchange")
            if kind == "composed":
                for x in w["tasks"]:
                    if x.parent is not None:
                        assert x.parent < x.index, "a task must come after the one it builds on"
            for arm in C.ARMS:
                for budget, h in [(128, 0.1), (256, 2.0)]:
                    r = C.run_sequence(seed, kind, arm, budget, h)
                    for row in r["rows"]:
                        assert row["work"] <= budget + 1e-9
                    if arm != "growing":
                        assert not r["state"]["promoted"]
                    assert len(r["state"]["dict"]) <= C.DICT_MAX
    print("cumulative checks passed")


if __name__ == "__main__":
    main()
