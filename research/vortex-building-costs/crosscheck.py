"""Second seven-stage bound. Independent grid, recurrence and log evaluator."""
from collections import deque
from fractions import Fraction
from math import lcm

F = Fraction
UNIT = 10**12
N = 16384
H = F(3,400)


def require(ok):
    if not ok:
        raise ArithmeticError('certificate failed')


def neglog(z):
    """Lower integer bound for -UNIT*ln(1-z). Error below 257 units."""
    require(0 <= z <= F(14,25))
    n, d = z.numerator, z.denominator
    term, total = UNIT, 0
    for i in range(1,65):
        term = term*n//d
        total += term//i
    return total


def work(y):
    # y is the reciprocal of margin. Recover resistance R, then spoke size x.
    r = 1-H-1/y
    x = (1-r)/(4*r-1)
    cost = int(F(3,2)*x*UNIT) + 3*neglog(x/(1+x)) + neglog(1-r)
    return cost, cost+1100


def solve(n, brute=False):
    first_u = F(210514,10**6)
    first = 1/(1-1/(1+3*first_u)-H)
    last = F(20,11)
    # Verify that discarding the initial part helps the competitor.
    # ln(3) = ln(2)+ln(3/2).
    require(work(first)[0] > UNIT//2 + neglog(F(1,2)) + neglog(F(1,3)) + 514)
    denom = lcm(first.denominator, last.denominator)*n
    ys = [int((first+(last-first)*i/n)*denom) for i in range(n+1)]
    points = [work(F(y, denom)) for y in ys]
    require(all(ys[i] > ys[i+1] and points[i][1] < points[i+1][0]
                for i in range(n)))
    # An actual intermediate switch anywhere in interval i is credited
    # at its highest possible rate AND its largest starting work.
    # A switch into interval j is charged only up to its smallest work.
    dp = [0]+[None]*n
    for _ in range(7):
        nxt = dp.copy()
        lines = deque()
        for j in range(1,n+1):
            i = j-1
            if dp[i] is not None:
                m, b = ys[i+1], dp[i]-ys[i+1]*points[i+1][1]
                # Sorted slopes. Keep only lines with increasing switch points.
                while len(lines) >= 2:
                    p, t = lines[-2]
                    q, s = lines[-1]
                    if (s-t)*(q-m) < (b-s)*(p-q):
                        break
                    lines.pop()
                lines.append((m,b))
            x = points[j][0]
            while len(lines) >= 2:
                p, t = lines[0]
                q, s = lines[1]
                if p*x+t < q*x+s:
                    break
                lines.popleft()
            cand = lines[0][0]*x + lines[0][1]
            if brute:
                require(cand == min(dp[k] + ys[k+1]*(x-points[k+1][1])
                                    for k in range(j) if dp[k] is not None))
            if nxt[j] is None or cand < nxt[j]:
                nxt[j] = cand
        dp = nxt
    return F(dp[n], UNIT*denom)


if __name__ == '__main__':
    # Power truncation loses < 1 unit, and flooring loses < 4 per term.
    require(UNIT*F(14,25)**65/(65*(1-F(14,25))) < 1)
    solve(64, brute=True)
    t = solve(N)
    require(t > F(21,5))
    print('Seven-stage lower bound, rounded down in billionths:', int(t*10**9))
