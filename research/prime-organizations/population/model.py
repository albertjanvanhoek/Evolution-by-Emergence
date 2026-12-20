"""Expected descendants and survival for the finite-type branching model in DESIGN.md."""
from cmath import exp
from collections import defaultdict
from dataclasses import dataclass
from functools import lru_cache
from math import cos, fsum, pi, sin

from polygons import classes, vertices

SIZES = tuple(range(7, 30, 2))
CAPS = tuple(range(8, 27))
DIAMETER = 1 / (2*sin(pi/30))
HORIZON = 100


@dataclass(frozen=True)
class Layout:
    n: int
    code: int
    sites: tuple[complex, ...]
    perimeter: float


def curve(n, r):
    """Equal-arclength samples of a regular Reuleaux r-gon, starting at corner 0."""
    radius = 0.5/cos(pi/(2*r))
    corners = [radius*exp(2j*pi*i/r) for i in range(r)]
    points = []
    for j in range(n):
        i, offset = divmod(j*r, n)
        center = corners[(i + (r+1)//2) % r]
        points.append(center + (corners[i]-center)*exp(1j*pi*offset/(r*n)))
    return points


def layout(n, code, menu, scale):
    if menu == "templates" and code:
        points = curve(n, code)
    else:
        points = vertices(code, n)
    mean = sum(points)/n
    centered = [z-mean for z in points]
    rotate = centered[0].conjugate()/abs(centered[0])
    if scale == "diameter":
        factor = DIAMETER / max(abs(a-b) for a in points for b in points)
    elif scale == "side":
        factor = n / fsum(abs(z-points[i-1]) for i, z in enumerate(points))
    else:
        raise ValueError("unknown scale")
    sites = tuple(z*rotate*factor for z in centered)
    length = fsum(abs(z-sites[i-1]) for i, z in enumerate(sites))
    return Layout(n, code, sites, length)


@lru_cache(None)
def catalogue(menu, scale="diameter"):
    states = []
    for n in SIZES:
        if menu == "regular":
            codes = (0,)
        elif menu == "exact":
            codes = tuple(classes(n))
        elif menu == "templates":
            codes = (0, 3, 5)
        else:
            raise ValueError("unknown menu")
        states.extend(layout(n, code, menu, scale) for code in codes)
    return tuple(states)


def size_groups(states):
    groups = defaultdict(list)
    for i, state in enumerate(states):
        groups[state.n].append(i)
    return groups


def founders(states, start="balanced"):
    groups = size_groups(states)
    if start == "balanced":
        return [1 / (len(groups)*len(groups[x.n])) for x in states]
    if start == "one17":
        return [float((x.n, x.code) == (17, 0)) for x in states]
    if start == "layouts":
        return [1/len(states)]*len(states)
    raise ValueError("unknown starting weights")


def proposals(states, bias=False, step=0.05):
    """Sparse row transitions. Rejected moves stay at the same blueprint."""
    if not 0 <= step <= 1/3:
        raise ValueError("invalid proposal rate")
    grouped = size_groups(states)
    rows = []
    for i, x in enumerate(states):
        q = defaultdict(float)
        q[i] = 1 - 3*step
        for n in (x.n-2, x.n, x.n+2):
            targets = grouped.get(n, ())
            if not targets:
                q[i] += step
                continue
            accept = min(1, len(targets)/len(grouped[x.n])) if bias else 1
            q[i] += step*(1-accept)
            for j in targets:
                q[j] += step*accept/len(targets)
        rows.append(tuple((j, w) for j, w in sorted(q.items()) if w))
    return tuple(rows)


def deliveries(x, y):
    """Sum squared distances to the closest surviving producer for each block."""
    # At most the closest three can be lost. Rank once per destination.
    nearest = [sorted((abs(z-v)**2, i) for i, v in enumerate(x.sites))[:4]
               for z in y.sites]
    costs = []
    for i in range(x.n):
        lost = {i, (i+1) % x.n, (i+2) % x.n}
        costs.append(fsum(next(d for d, j in ranking if j not in lost)
                          for ranking in nearest))
    return tuple(costs)


def bills(states, rate=1):
    """One full network per cost. No sharing of bodies, wiring or delivery cost."""
    result = []
    for x in states:
        row = {}
        for j, y in enumerate(states):
            if abs(x.n-y.n) <= 2:
                row[j] = tuple(y.n + y.perimeter + rate*d for d in deliveries(x, y))
        result.append(row)
    return tuple(result)


@lru_cache(None)
def cost_rows(menu, scale, rate):
    return bills(catalogue(menu, scale), rate)


def birth_moments(costs, maximum):
    """Average number of offspring and probability of two, over harvest and shock."""
    if maximum <= 0:
        return 0.0, 0.0
    one = fsum(max(0, 1-c/maximum) for c in costs) / len(costs)
    two = fsum(max(0, 1-2*c/maximum) for c in costs) / len(costs)
    return one + two, two


def kernel(states, q, costs, cap, harvest):
    """Each entry is (child index, expected count, probability of a sibling pair)."""
    matrix = []
    for x, row, bills in zip(states, q, costs):
        maximum = harvest * min(x.n-3, cap)
        entries = []
        for j, weight in row:
            mean, pair = birth_moments(bills[j], maximum)
            if mean:
                entries.append((j, weight*mean, weight*pair))
        matrix.append(tuple(entries))
    return tuple(matrix)


def advance(matrix, masses, survive):
    """One forward step for expected counts and one backward step for survival."""
    nxt = [0.0]*len(matrix)
    alive = []
    for mass, row in zip(masses, matrix):
        p = 0.0
        for j, count, pair in row:
            nxt[j] += mass*count
            p += survive[j]*(count - pair*survive[j])
        alive.append(p)
    return nxt, alive


def run(matrix, initial, horizon=HORIZON):
    masses, survive = list(initial), [1.0]*len(initial)
    for _ in range(horizon):
        masses, survive = advance(matrix, masses, survive)
    return masses, fsum(a*b for a, b in zip(initial, survive))


def aggregate(states, masses):
    total = fsum(masses)
    if total == 0:
        raise ValueError("no descendants, size shares undefined")
    return {n: fsum(masses[i] for i in indices)/total
            for n, indices in size_groups(states).items()}


def composite(n):
    """Reporting only. The cost and transition rules never use this function."""
    return any(n % d == 0 for d in range(2, n))


def fraction(shares):
    return fsum(v for n, v in shares.items() if composite(n))


def experiment(menu, cap, *, scale="diameter", rate=1, bias=False, harvest=12,
               start="balanced", horizon=HORIZON, step=0.05):
    states = catalogue(menu, scale)
    q = proposals(states, bias, step)
    matrix = kernel(states, q, cost_rows(menu, scale, rate), cap, harvest)
    masses, survival = run(matrix, founders(states, start), horizon)
    return aggregate(states, masses), fsum(masses), survival
