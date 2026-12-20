"""Reproduce the two-seat handovers in SCAP_TRANSMISSION.md (Python 3.10+).

Use --check for the finite sweeps and the saved table, --write to regenerate
it, or --grant 3 --years 6 to inspect the effect of a one-time grant.
"""
import argparse
import csv
import io
from dataclasses import dataclass, replace
from itertools import product
from pathlib import Path


@dataclass(frozen=True)
class Terms:
    base: int = 4
    income: int = 1
    copying: int = 1
    test: int = 2
    rebuild: int = 5
    delay: int = 0
    rounds: int = 1
    slots: int = 1


@dataclass(frozen=True)
class Plan:
    keep: int
    teach: bool
    tests: int


ORDINARY = Terms()
TARGET = Path(__file__).parent / "results" / "succession.csv"


def price(e, method, p):
    restore = 0 if method else e.rebuild
    return e.copying*p.keep + (2+restore if p.teach else 0) + e.test*p.tests


def choices(n, e):
    for k, teaching, tests in product(range(n+1), (False, True), range(e.slots+1)):
        yield Plan(k, teaching, tests)


def handover(file, p, e, world):
    """The actual file is the only source of old answers at the desk."""
    desk = dict(list(sorted(file.items()))[:p.keep])
    lab = {i: world(i) for i in range(p.keep, p.keep+p.tests)}
    for t in range(e.rounds):
        if p.teach and t >= e.delay:
            # Synchronous. A newly acquired answer travels on the next tick.
            desk, lab = desk | lab, lab | desk
    return desk


def truth(i):
    return int(i % 3 != 1)


def facts(n):
    return {i: truth(i) for i in range(n)}


def funded(n, method, e):
    for p in choices(n, e):
        if price(e, method, p) <= e.base + n*e.income:
            yield p, handover(facts(n), p, e, truth)


def sweep():
    cases = 0
    for n, method, copy, test, rebuild, delay, rounds, slots in product(
            range(6), (False, True), (1, 2), (1, 2, 3), (0, 5), (0, 1, 2),
            (0, 1, 2), range(4)):
        if copy > test:
            continue
        # Derive minimum prices by enumerating actual exchanges. Infinity
        # denotes a deadline or slot bottleneck, regardless of available cash.
        e = Terms(copying=copy, test=test, rebuild=rebuild,
                  delay=delay, rounds=rounds, slots=slots)
        best = [float("inf")]*5
        for p in choices(n, e):
            f = handover(facts(n), p, e, truth)
            assert f == facts(len(f))
            for r in range(len(f)-n+1):
                best[r] = min(best[r], price(e, method, p))
        assert best[0] == copy*n
        for r in range(1, 5):
            expected = copy*n + 2 + (0 if method else rebuild) + test*r
            if r > slots or delay >= rounds:
                expected = float("inf")
            assert best[r] == expected, (e, n, method, r, best[r])
        cases += 1
    return cases


def check_ports():
    # A carrier receives the next route instruction with the fresh answer.
    # Check every five-answer sequence and every six-port schedule.
    count = 0
    for answers in product((False, True), repeat=5):
        for ports in product((False, True), repeat=6):
            guide = ports[0]
            accumulated = []
            for t, value in enumerate(answers):
                packet = (value, ports[t+1]) if guide == ports[t] else None
                assert packet is not None
                answer, guide = packet
                accumulated.append(answer)
            assert tuple(accumulated) == answers and guide == ports[-1]
            count += 1
    # Without the guide no single attempt can serve every port and report,
    # even if a decoder chooses freely what to do on silence, zero and one.
    for pick in (0, 1):
        for decoder in product((0, 1), repeat=3):
            assert any(decoder[value if pick == port else 2] != value
                       for port, value in product((0, 1), repeat=2))
    return count


def check_examples():
    a, b = Plan(2, True, 0), Plan(2, False, 1)
    assert price(ORDINARY, True, a) == price(ORDINARY, True, b) == 4
    assert handover(facts(2), a, ORDINARY, truth) == handover(facts(2), b, ORDINARY, truth)
    for n in range(3):
        assert all(not p.teach and len(f) <= 2 for p, f in funded(n, False, ORDINARY))
    for goal, threshold in enumerate((1, 2, 3, 5)):
        for extra in range(9):
            terms = replace(ORDINARY, base=4+extra)
            success = any(p.teach and len(f) >= goal for p, f in funded(2, False, terms))
            assert success == (extra >= threshold)
    damaged = {0: truth(0), 1: 1-truth(1)}
    assert handover(damaged, Plan(1, True, 1), ORDINARY, truth) == facts(2)
    assert handover(damaged, Plan(2, False, 0), ORDINARY, truth) == damaged
    n = 2
    for target in (5, 11, 23, 47):
        e = replace(ORDINARY, income=3, slots=n+1)
        p = Plan(n, True, n+1)
        assert price(e, True, p) == e.base + n*e.income
        n = len(handover(facts(n), p, e, truth))
        assert n == target


def trajectory(trained, grant, years):
    """If the method is missing, restore it as soon as possible. Within
    that constraint, maximize the outgoing file, breaking ties by cost.
    There is no banking. The extra budget is available on the first step."""
    method = trained
    file = facts(2)
    yield [0, len(file), int(method), "", "", "", "", ""]
    for t in range(1, years+1):
        n = len(file)
        e = replace(ORDINARY, base=4+(grant if t == 1 else 0))
        possible = [p for p in choices(n, e) if price(e, method, p) <= e.base+n*e.income]
        def score(p):
            return p.teach, len(handover(file, p, e, truth)), -price(e, method, p)
        best = max(possible, key=score)
        spent = price(e, method, best)
        file = handover(file, best, e, truth)
        assert file == facts(len(file))
        method = best.teach
        yield [t, len(file), int(method), e.base+n*e.income, spent, best.keep,
               best.tests, len(file)-n]


def table(scenarios, years):
    stream = io.StringIO()
    out = csv.writer(stream, lineterminator="\n")
    out.writerow(["initial_method", "grant", "generation", "answers", "method",
                  "budget", "spent", "copied", "tested", "net_gain"])
    for trained, extra in scenarios:
        for row in trajectory(trained, extra, years):
            out.writerow([int(trained), extra, *row])
    return stream.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--write", action="store_true")
    modes.add_argument("--grant", type=int)
    parser.add_argument("--years", type=int, default=6)
    args = parser.parse_args()
    if args.grant is not None:
        if args.grant < 0 or args.years < 0:
            parser.error("Use nonnegative grants and generations.")
        print(table([(False, args.grant)], args.years), end="")
        return
    if not __debug__:
        raise RuntimeError("The checks require Python assertions.")
    print("Price and deadline cases:", sweep())
    print("Relay histories:", check_ports())
    check_examples()
    output = table([(True, 0), (False, 0), (False, 1), (False, 3), (False, 5)], 6)
    if args.write:
        TARGET.write_bytes(output.encode())
    else:
        assert TARGET.read_text(encoding="utf-8") == output, "Regenerate with --write"
    print("Matched, missed, restored, corrected and accelerating examples passed.")


if __name__ == "__main__":
    main()
