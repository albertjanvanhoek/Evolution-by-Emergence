"""Post-hoc one-addition witnesses and a family requiring more for a fixed pair."""
import argparse
from pathlib import Path

from hidden import compatible_alternatives, domain, groups, visible
from renewal import canonical, contains, orbit, persists, roles, table, without
from run import DESIGNS, save


def bits(x):
    return [1 << i for i in range(x.bit_length()) if x & (1 << i)]


def short_witness(base, observed, i, p):
    """Turn a possible hidden alternative p into one testable by a single addition.

    The output can be a different alternative. See PROBES.md for the proof.
    """
    f = table(base)
    bit = 1 << i
    (old,) = base[i]
    omit = bits(old & ~p)[0]
    union = 0
    for x, y in enumerate(f):
        if not x & omit and contains(y | bit, x):
            union |= x
    assert not union & omit and contains(f[union] | bit, union)
    add = bits(p & ~union)[0]
    prefix = old ^ omit
    assert prefix in observed
    for b in [add]+bits(p):
        if (prefix | b) not in observed:
            return prefix | b
        prefix |= b
    raise AssertionError("A hidden set became visible")


def short_checks():
    for n, own in DESIGNS:
        checked = 0
        for (cycle, obs), members in groups(n, own).items():
            if len(members) == 1:
                continue
            record = dict(obs)
            base = visible(record, n)
            for i, ways in enumerate(base):
                if len(ways) != 1:
                    continue
                choices = tuple(compatible_alternatives(base, i, record, own))
                for p in choices:
                    small = short_witness(base, record, i, p)
                    assert small in choices
                    assert min((small & ~x).bit_count() for x in cycle) == 1
                    checked += 1
        yield dict(n=n, alternatives_checked=checked)


def family(k):
    """k pairs rotate. The last pair makes A and B. B can help remake A."""
    if k < 3:
        raise ValueError("At least three pairs")
    pairs = tuple(3 << (2*i) for i in range(k))
    baseline = tuple((pairs[(i-1) % k],) for i in range(k) for _ in range(2))
    full = (1 << (2*k))-1
    last = 1 << (2*k-1)
    small = 2 | last  # B plus the last role
    large = full ^ 1 ^ (last >> 1)  # all except A and the penultimate role
    return pairs, baseline, small, large


def examples():
    for k in range(3, 7):
        pairs, rules, small, large = family(k)
        f = table(rules)
        full = len(f)-1
        assert canonical(orbit(f, 3)[1]) == pairs
        assert not persists(without(rules, 0, pairs[-1]), full)
        for size, p in (("short", small), ("long", large)):
            variant = ((pairs[-1], p),)+rules[1:]
            g = table(variant)
            assert not any(contains(g[x], x) for x in range(1, full))
            assert all(f[x] == g[x] for x in domain(pairs, full))
            assert persists(without(variant, 0, pairs[-1]), full)
            # Directly minimise the number of additions among *all* one-step tests.
            cost = min((x & ~start).bit_count()
                       for x in range(full+1) if f[x] != g[x] for start in pairs)
            assert cost == (1 if size == "short" else 2*k-4)
            assert short_witness(rules, domain(pairs, full), 0, p) == small
            yield dict(roles=2*k, variant=size, input_for_A=roles(p), additions=cost)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    out = parser.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    save(out / "short_checks.csv", short_checks())
    save(out / "family.csv", examples())
