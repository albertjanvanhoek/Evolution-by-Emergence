"""Boolean renewal with complete turnover and optional temporary overlap."""
from itertools import combinations, product


def roles(mask):
    return "".join(chr(65+i) for i in range(mask.bit_length()) if mask & (1 << i)) or "-"


def label(routes):
    return " ".join(f"{roles(1<<i)}:"+"|".join(map(roles, ways))
                    for i, ways in enumerate(routes))


def contains(x, required):
    return x & required == required


def antichains(allowed):
    """Nonempty minimal alternatives from at most three allowed input roles."""
    inputs = [x for x in range(1, allowed+1) if contains(allowed, x)]
    for k in range(1, len(inputs)+1):
        for ways in combinations(inputs, k):
            if all(not contains(b, a) for a, b in combinations(ways, 2)):
                yield ways


def local(ways, output, full):
    return tuple(output * any(contains(x, p) for p in ways) for x in range(full+1))


def minimal(rows):
    """Exhaust proper candidate groups. The generators fix empty and full."""
    for x in range(1, len(rows[0])-1):
        if all(not x & (1 << i) or row[x] for i, row in enumerate(rows)):
            return False
    return True


def maps(n, own_input):
    """Stream labelled maps. Yield None for a nonminimal map."""
    if n not in (2, 3, 4) or (n == 4 and own_input):
        raise ValueError("Outside the enumeration plan")
    full = (1 << n)-1
    options = []
    for i in range(n):
        bit = 1 << i
        allowed = full if own_input else full ^ bit
        options.append([(ways, local(ways, bit, full)) for ways in antichains(allowed)])
    for entries in product(*options):
        rules, rows = zip(*entries)
        if minimal(rows):
            yield rules, tuple(map(sum, zip(*rows)))
        else:
            yield None


def table(rules):
    full = (1 << len(rules))-1
    rows = (local(ways, 1 << i, full) for i, ways in enumerate(rules))
    return tuple(map(sum, zip(*rows)))


def without(rules, i, route=None):
    """Block one way to produce i, or all ways if route is None."""
    remaining = () if route is None else tuple(x for x in rules[i] if x != route)
    return table(rules[:i]+(remaining,)+rules[i+1:])


def orbit(f, x):
    """Transient and cycle, with death represented by the singleton cycle (0,)."""
    seen, states = {}, []
    while x not in seen:
        seen[x] = len(states)
        states.append(x)
        x = f[x]
    k = seen[x]
    return tuple(states[:k]), tuple(states[k:])


def canonical(cycle):
    k = cycle.index(min(cycle))
    return cycle[k:]+cycle[:k]


def persists(f, x):
    return orbit(f, x)[1] != (0,)


def cover_time(f, x):
    """Number of consecutive states, including the first, needed to see all roles."""
    full = len(f)-1
    union = 0
    for t in range(1, full.bit_length()+1):
        if not x:
            return None
        union |= x
        if union == full:
            return t
        x = f[x]
    raise AssertionError("A surviving window omits a role")


def overlap(f, seed, mode):
    """States through the first hit of full, or through repetition of the age state.

    A pair (now, carry) records availability at this step and the subset still
    eligible for one more step. After reaching full, return to ordinary renewal.
    """
    if mode not in ("founders", "twice", "retain"):
        raise ValueError(mode)
    full = len(f)-1
    now = carry = seed
    seen = set()
    states = []
    while (now, carry) not in seen:
        states.append(now)
        if now == full:
            assert f[now] == full
            return len(states)-1, tuple(states)
        seen.add((now, carry))
        births = f[now]
        now = carry | births
        if mode == "founders":
            carry = 0
        elif mode == "twice":
            carry = births
        else:
            carry = now
    return None, tuple(states)


def ring(n):
    """A moves to B, B moves to C and the last role moves to A."""
    full = (1 << n)-1
    return tuple(((x << 1) & full) | (x >> (n-1)) for x in range(full+1))


def test_route(f, rules, cycle, i, p):
    """Try a permanent block and a one-transition interruption at every phase."""
    g = without(rules, i, p)
    full = len(f)-1
    permanent = tuple(persists(g, x) for x in cycle)
    pulse = tuple(persists(f, g[x]) for x in cycle)
    active = tuple(contains(x, p) for x in cycle)
    active_pulses = [survives for survives, on in zip(pulse, active) if on]
    assert len(set(permanent)) == 1
    assert all(not a or b for a, b in zip(permanent, pulse))
    assert persists(g, full) == (len(rules[i]) > 1)
    return dict(alternative=int(len(rules[i]) > 1),
                used=int(any(active)), permanent_fatal=int(not permanent[0]),
                fatal_phases=pulse.count(False), phases=len(cycle),
                active_phases=sum(active), mixed=int(len(set(pulse)) > 1),
                mixed_active=int(len(set(active_pulses)) > 1),
                pulse_everywhere=int(not any(pulse)),
                pulse_nowhere=int(all(pulse)))
