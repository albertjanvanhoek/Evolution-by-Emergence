"""Optional replay using the pinned #182 source (see PROBES.md).

Read only two verified files from the supplied directory, using the original
world generator, pulse interpreter, copying rule and work ledger.
"""
import argparse
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys
from types import ModuleType

from probe_replay import (N, ORDERS, PAIRS, draw, history, mask, orbit_scores,
                          plates, unrank)


def source(directory, name, digest):
    text = (directory / name).read_text(encoding="utf-8")
    if sha256(text.encode()).hexdigest() != digest:
        raise ValueError(f"{name} differs from #182 at aadb3ff")
    return compile(text, name, "exec")


def load(directory):
    machine = source(directory, "machine.py",
                     "2a88ba9336cd9484116ffa83da78024732f2fd9d7ae5409204962a2b52f5af79")
    drift = source(directory, "drift/run.py",
                   "d16fb98ee8cd1347eb25e2eb4964f07ac64e5d1881663b48b615398c3988d109")
    mod = ModuleType("machine")
    sys.modules["machine"] = mod
    exec(machine, vars(mod))
    run = ModuleType("drift_run")
    exec(drift, vars(run))
    return mod, run


def check(directory):
    m, run = load(directory)
    scores = orbit_scores()
    for size in range(3):
        for menu in combinations(range(len(PAIRS)), size):
            if m.coverage(menu, 7) != mask(tuple(PAIRS[i] for i in menu)):
                raise ArithmeticError(f"Different seven-pulse solutions for {menu}")
    print("All 2,212 possible menus agree with the original decision trees.")

    # Use the original labelled terminals and pulse by pulse observations.
    # Unlike probe_replay, change the tie order directly, without relabelling
    # either the hidden plate or any learned probes.
    def choose(pool, menu):
        tests = sorted(m.menu_tests(menu), key=lambda test: (
            len(test), sorted(rank[pin] for pin in test)))
        return max(tests, key=lambda test: m.balance(pool, test))

    m.choose = choose
    totals = [0, 0]
    for seed in range(N):
        _, hidden = run.world(6, .05, seed)
        if list(plates(seed)) != [m.PAIRS[i] for i in hidden]:
            raise ArithmeticError(f"Plate schedule mismatch at seed {seed}")
        state = m.Machine()
        late = [0, 0]
        for t, plate in enumerate(hidden, 1):
            rank = unrank(draw(f"D85/priority/{seed}/{t}", ORDERS))
            state, found, _, _ = m.renew(state, plate, trace=True)
            if t == 20:
                frozen = state
            elif t > 20:
                frozen, fixed, _, _ = m.renew(frozen, plate, fixed=True, trace=True)
                if t > 60:
                    late[0] += int(found is not None)
                    late[1] += int(fixed is not None)
        if late != history(seed, scores)[2]:
            raise ArithmeticError(f"Late solve counts disagree at seed {seed}")
        totals = [a + b for a, b in zip(totals, late)]
    print(f"Matched all {N} schedules and fresh-order late counts in both arms.")
    print(f"Late solves with updating {totals[0]}, frozen {totals[1]}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    check(parser.parse_args().directory)
