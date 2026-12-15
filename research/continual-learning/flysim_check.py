"""Reproduce the timing and renewal calculations. Standard library only.

Optional source check requires NumPy and an unmodified local checkout of
https://github.com/pskeough/flysim at 47b7efd5ff0ac8bd4e33ce858467e7e327112cd9.
Run python3 flysim_check.py /path/to/flysim to check selected methods.
No network downloads, threads, models, installation or files written by this test.
"""
import argparse
from hashlib import sha256
from math import exp, expm1, log2
from pathlib import Path
import sys
import threading
from collections import deque
from types import ModuleType, SimpleNamespace

PINS = {
    "memory": "0da20c97e9c3e7af29159639746fa097a6a8bb08e30a2a6a8e2befdf4fa3da24",
    "cognition": "027b1670185ec93727acd76b5e4e2e5eacb1858d4ba87a5ee1a684d82dfd64b0",
    "world": "bfeb9cce275ac405443baca29640774e21ab6b713f5cdfd453ffed399cc569a2",
}


def calculations():
    # The proposal rounds confidence to hundredths *before* the bid.
    # At full urgency and weight .5, the first winning hundredths are
    # .71 against .35 (strict) and .24 against the idle floor .12.
    busy = 90 * log2(1 / .705)
    idle = 90 * log2(1 / .235)
    forget = 90 * log2(1 / .08)
    print("Ordinary motor competitor, idle competitor, deletion (sim seconds)")
    print(*(round(x, 6) for x in (busy, idle, forget)))
    print("Hypothetical refresh process. Active rate 1/30 per second.")
    rate = 1 / 30
    for limit in [busy, idle]:
        p = -expm1(-rate * limit)
        failures = exp(-rate * limit)
        print(f"T {limit:.3f}, next refresh {p:.6f}, "
              f"mean consecutive renewals {expm1(rate * limit):.4f}, "
              f"100 in a row {p**100:.6g}")
        # A check reacquires the correct target. Any intervening relocation
        # makes the old target wrong. This extension is separate from FlySim.
        base, move = 1 / 300, 1 / 120
        active = p / rate
        cycle = active + failures / base
        correct = -expm1(-(rate + move) * limit) / (rate + move)
        parts = (correct / cycle, (active - correct) / cycle, 1 - active / cycle)
        assert abs(sum(parts) - 1) < 1e-12 and min(parts) >= 0
        print("correct active, stale active, inactive", *(round(x, 6) for x in parts))


def pinned_sources(root):
    # Work on UTF-8 text normalized to LF, including on Windows.
    lines = {}
    for key, digest in PINS.items():
        p = root / "flysim" / (key + ".py")
        s = p.read_text(encoding="utf-8")
        if sha256(s.encode("utf-8")).hexdigest() != digest:
            raise ValueError(f"{p} differs from the checked source. Stopping.")
        lines[key] = s.splitlines()

    def part(key, first, last):
        return "\n".join(lines[key][first - 1:last]) + "\n"
    return part


def source_check(root):
    part = pinned_sources(root)
    import numpy as np

    # Only the specified hash-checked definitions run. No app import or model
    # startup. The actuator records an offered intent, without driving a body.
    class Act:
        def __init__(self, *args):
            self.clear()

        def set(self, choice, strength, duration, now):
            self.item, self.until = (choice,), now + duration

        def current(self, t):
            return self.item if t <= self.until else None

        def clear(self):
            self.item, self.until = None, -1

    def unexpected(*args, **kwargs):
        raise AssertionError("Wall-free fixture must not request a detour")

    stub = ModuleType("_fly_gate_test.cognition")
    stub.DETOUR, stub.Actuator, stub.detour_bearing = False, Act, unexpected
    exec(part("cognition", 242, 259) + part("cognition", 1029, 1037), vars(stub))
    sys.modules[stub.__name__] = stub
    env = dict(__package__="_fly_gate_test", __name__="_fly_gate_test.memory",
               threading=threading, np=np, deque=deque)
    # Omit the line which launches the background thread. Methods are called
    # once per supplied snapshot, directly before the gate is checked.
    definitions = (part("world", 53, 82) + part("memory", 40, 151)
                   + part("memory", 201, 375) + part("cognition", 74, 75)
                   + "class Controller:\n" + part("cognition", 1803, 1820)
                   + part("cognition", 1833, 1836))
    exec(definitions, env)
    assert (env["HALF_LIFE"], env["MIN_CLAIM"], env["FORGET_CONF"],
            env["L1_CLAIM"]) == (90., .12, .08, .35)

    def trial(age, motor, distance=4., moon=.04, present=True, x=-10.):
        plate = dict(id=1, kind="sugar", x=distance, y=0., r=1.6)
        snap = dict(t=0., light=1., world=[plate],
                    sens=dict(pos=[0., 0.], heading=[1., 0.]))
        c = env["Controller"]()
        c.needs = SimpleNamespace(hunger=.85, thirst=0.)
        c.sim = SimpleNamespace(table=None, policy=SimpleNamespace(enabled=False),
                                cog_snapshot=lambda: snap)
        c.gate, c.order, c.l1_act, c.l2_act = {}, None, Act(), Act()
        c.log = SimpleNamespace(add=lambda *args: None)
        m = c.memory = env["Memory"](c)
        m.step()
        assert m.beliefs[1]["conf"] == 1 and m.weight == .5
        snap["t"], snap["light"], snap["sens"]["pos"] = age, moon, [x, 0.]
        if not present:
            snap["world"] = []
        if motor:
            c.l1_act.set("turn_right", 1, 1, age)
        m.step()
        c._arbitrate(age)
        return tuple(m.seen), m.beliefs.get(1, {}).get("status", "forgotten"), c.gate["holder"]

    for age, busy, idle, status in (
        (45, "memory", "memory", "remembered"),
        (46, "motor layer", "memory", "remembered"),
        (188, "motor layer", "memory", "remembered"),
        (189, "motor layer", "fly", "remembered"),
        (327, "motor layer", "fly", "remembered"),
        (328, "motor layer", "fly", "forgotten"),
    ):
        a, b = trial(age, True), trial(age, False)
        assert a == ((), status, busy) and b == ((), status, idle), (a, b)
        print(age, status, busy, idle)
    # Identical local cues and observed source IDs. Only the simulator's full
    # scene differs. Hold the motion, state, time and light fixed across arms.
    for light, still, removed in [
        (.04, ((), "remembered", "memory"), ((), "missing", "fly")),
        (1., ((1,), "seen", "memory"), ((), "missing", "fly")),
    ]:
        a, b = [trial(10, False, moon=light, x=0., present=value)
                for value in (True, False)]
        print("Light", light, "present", a, "removed", b)
        assert (a, b) == (still, removed)
    # At 6 mm even the 5.6 mm absence check is out of range.
    a, b = [trial(10, False, distance=6., x=0., present=value) for value in (True, False)]
    assert a == b == ((), "remembered", "memory")
    print("6 mm control", a, b)
    print("Passed. Isolated memory update and arbitration only.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so validation checks remain enabled.")
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("checkout", type=Path, nargs="?")
    root = args.parse_args().checkout
    if root is None:
        calculations()
    else:
        source_check(root)
