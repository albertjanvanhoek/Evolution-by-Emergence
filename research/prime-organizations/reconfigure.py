"""Constructive three-prime check. Entries are bits indexed by CRT coordinates."""
from itertools import product


def box(p, q, r):
    return product(range(p), range(q), range(r))


def path_to_zero(bits, p=3, q=5, r=7):
    """Yield the homogeneous lines flipped by the descent in ACCESS.md."""
    a = dict(bits)
    if set(a) != set(box(p, q, r)) or not set(a.values()) <= {0, 1}:
        raise ValueError("expected a full binary box")

    def flip(line):
        if len({a[cell] for cell in line}) != 1:
            raise ArithmeticError("line is not constant")
        for cell in line:
            a[cell] ^= 1
        return line

    # A(i,j,k) - A(i,j,0) = u_i(k) - v_j(k).
    u, v = [[0]*r for _ in range(p)], [[0]*r for _ in range(q)]
    for k in range(1, r):
        for i in range(p):
            u[i][k] = a[i, 0, k] - a[i, 0, 0]
        for j in range(q):
            v[j][k] = u[0][k] - a[0, j, k] + a[0, j, 0]
        low = min(h[k] for h in u+v)
        for h in u+v:
            h[k] -= low
    if any(a[i, j, k] - a[i, j, 0] != u[i][k] - v[j][k]
           for i, j, k in box(p, q, r)):
        raise ValueError("inconsistent layer signatures")

    for k in range(1, r):
        while (top := max(h[k] for h in u+v)):
            _, side, idx = min((sum(h), side, idx)
                               for side, rows in enumerate((u, v))
                               for idx, h in enumerate(rows) if h[k] == top)
            line = ([(idx, j, k) for j in range(q)] if side == 0
                    else [(i, idx, k) for i in range(p)])
            for i, j, _ in line:
                if a[i, j, k] == side:
                    yield flip([(i, j, z) for z in range(r)])
            yield flip(line)
            (u, v)[side][idx][k] -= 1

    for i, j in product(range(p), range(q)):
        if a[i, j, 0]:
            yield flip([(i, j, z) for z in range(r)])
    if any(a.values()):
        raise ArithmeticError("failed to reach zero")
