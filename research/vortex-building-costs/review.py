"""Post-review checks. Retain the original five-site prices, clock and grant."""
from fractions import Fraction as F
from itertools import product
from network import Cost, ZERO, ONE, det, need
from persistence import STAR, H, P, interval
from fractional import K, ROUTE, T
from transfer import B, TARGET

HALF = F(1, 2)
PAIRS = ('12', '13', '23')


def inspect(extra):
    """Weighted cofactors. An addition to 04 is on top of the original unit."""
    lap = [[ZERO]*5 for _ in range(5)]
    for edges in (dict.fromkeys(STAR, ONE), extra):
        for pair, g in edges.items():
            need(isinstance(g, F) and 0 <= g and (pair == '04' or g <= 1))
            i, j = map(int, pair)
            lap[i][i] += g
            lap[j][j] += g
            lap[i][j] -= g
            lap[j][i] -= g

    def minor(removed):
        keep = [i for i in range(5) if i not in removed]
        return det([[lap[i][j] for j in keep] for i in keep])

    tau = minor([0])
    R = {pair: minor(list(map(int, pair)))/tau for pair in ('04',)+PAIRS}
    work = Cost(sum(extra.values(), ZERO)/2, tau)
    fee = H*sum(v > 0 for v in extra.values())
    return R, work, fee


def can_finish(d, end):
    """Buy just d out of the grant, wait, then install the rest in one purchase."""
    first, cost, fee = inspect({'04': d})
    need(interval(cost)[1] < K[0] and end['04'] == d)
    r, work, fees = inspect(end)
    need(r['04']+fees <= P)
    rate = 1-first['04']-fee
    need(rate > 0 and interval(work)[0] > K[1])
    wait = (interval(work)[1]-K[0])/rate
    need(wait < T)
    return wait


def direct():
    # The review uses one extra fee whenever the paid link is strengthened.
    for d, dollars, pair in [(ZERO, 3535, 116), (HALF, 2485, 148), (ONE, 1757, 182)]:
        n = 3+(d > 0)
        u = (1/(P-n*H)-1-d)/3
        x = u/(1-u)
        graph = {'04': d, '14': x, '24': x, '34': x}
        r, work, fees = inspect(graph)
        need(r['04']+fees == P and r['12'] == 2*(1-u))
        lo, hi = interval(work)
        need(F(2*dollars-1,2000) < lo <= hi < F(2*dollars+1,2000))
        need(abs(r['12']-F(pair,100)) < F(1,200))
        print('symmetric', d, 'outlay', f'{work.value():.8f}', 'R12', r['12'])
        if d:
            need(can_finish(d, graph) < (F(2679,1000) if d == HALF else F(319,1000)))

    # Any solvent configuration under d <= 1 costs more than the grant.
    lower = Cost(F(11,18), F(20,9)*F(11,9))
    need(interval(lower)[0] > K[1])
    g = {'04': ONE, '34': F(1,3)}
    R, price, fee = inspect(g)
    need(price == Cost(F(2,3), F(3)) and R['04'] == F(4,9))
    need(R['12'] == 2 and R['13'] == R['23'] == F(16,9))
    need(R['04']+fee == F(4,9)+2*H < P)
    elapsed = F(1,6)/(HALF-H)
    need(elapsed == F(200,597) and elapsed < T)
    need(can_finish(ONE, g) < F(336,1000))
    need(interval(Cost(3*H+TARGET/2,1+2*TARGET))[0] > B)
    print('one asymmetric purchase after waiting', elapsed, 'R12', R['12'])

    R, work, fee = inspect({'04': F(5,4)})
    need(interval(work)[1] < K[0] and R['04']+fee < P)
    need(all(R[e] == 2 for e in PAIRS))
    print('direct only, no wait, cost', f'{work.value():.8f}')


def fee_artifact():
    # A deliberately wasteful policy tests the rule charging retained links
    # before the probe. Never assume a planner would choose it in practice.
    y, x = F(1,10000), F(2,19)
    graph = {'04': ONE, '14': x, '24': x, '34': x, '12': y}
    r, _, fees = inspect(graph)
    need(fees == 5*H and r['04']+fees == P)
    need(can_finish(ONE, graph) < F(375,1000))
    need(interval(Cost(3*H+(TARGET-y)/2,1+(TARGET-y)*2/(1+2*y)))[0] > B)
    for e in PAIRS:
        remaining = TARGET-graph.get(e,ZERO)
        trial = Cost(fees+H+remaining/2, 1+r[e]*remaining)
        need(interval(trial)[0] > B)
        print('retention before removal', e, f'{trial.value():.8f}')
    # Dropping the small link before the fee would permit all three.
    del graph['12']
    r, _, fees = inspect(graph)
    for e in PAIRS:
        need(interval(Cost(fees+H+TARGET/2,1+r[e]*TARGET))[1] < B)


def upkeep():
    u = ROUTE[-1]
    t = TARGET
    a = Cost(t/2,1+2*t)
    b = Cost(t/2,1+2*(1-u)*t)
    operating = (P-1/(1+3*u))/3
    budget = interval(Cost(B).minus(b))
    equal = interval(a.minus(b))
    for title, (lo, hi), digits in [
            ('fixed route, ongoing solvency', (operating,operating), 2546),
            ('fixed probe, budget exhausted', tuple(x/4 for x in budget), 18736),
            ('fixed probe, costs equal', tuple(x/3 for x in equal), 26266)]:
        need(F(digits,10**6) < lo <= hi < F(digits+1,10**6))
        print(title, f'{float(lo):.9f}')
    need(operating > H and (P-F(2,5))/3 == F(1,60))
    need(4*F(1,10) > B)
    # Crossing of the largest affordable sizes at B, holding both graphs fixed.
    # At the base boundary h=B-C_base(t), the final trial costs
    # C_final(t)+4h, strictly decreasing in t at this substitution.
    def difference(t):
        A = Cost(t/2,1+2*t)
        D = Cost(t/2,1+2*(1-u)*t)
        return interval(Cost(3*B).plus(D).minus(Cost(4*A.a,A.r**4)))
    lo, hi = F(9725945,10**8), F(9725946,10**8)
    need(difference(lo)[0] > 0 > difference(hi)[1])
    need(F(23626,10**6) < B-interval(Cost(hi/2,1+2*hi))[1])
    need(B-interval(Cost(lo/2,1+2*lo))[0] < F(23627,10**6))
    print('largest affordable sizes cross between 0.023626 and 0.023627')


def service():
    # A separate operational comparison on intact networks. No work law used.
    q = 1/P-1-ONE
    x = q/(3-q)
    saving = x/(1+2*x)
    need(q == F(2,9) and x == F(2,25) and saving == F(2,29))
    need(2-saving+7*H < F(39,20))
    for i in '123':
        r, _, _ = inspect({i+'4': x})
        need(all(r[e] == (2-saving if i in e else 2) for e in PAIRS))
    # Least capacities at which one pair, then every pair, may be unchanged.
    d1 = 1/(P-2*H)-1-HALF
    d2 = 1/(P-H)-1
    need(d1 == F(133,178) and d2 == F(221,179))
    g = {'04':d1, '34':ONE}
    r, _, fees = inspect(g)
    need(r['04']+fees == P and r['12'] == 2 and r['13'] == r['23'] < 2)
    need(can_finish(d1,g) < 2)
    r, w, fees = inspect({'04':d2})
    need(r['04']+fees == P and all(r[p] == 2 for p in PAIRS))
    need(interval(w)[1] < K[0])
    print('direct capacity thresholds for gross savings', d1, d2)
    # All boundary choices absent/full and an intermediate spoke size.
    # This is a finite sanity check of the general inequality in REVIEW.md.
    count = 0
    for d, a, b, c in product((ZERO,HALF,ONE),repeat=4):
        for ys in product((ZERO,ONE),repeat=3):
            graph = dict(zip(('04','14','24','34')+PAIRS,(d,a,b,c)+ys))
            r, _, fees = inspect(graph)
            if r['04'] <= P:
                count += 1
                need(sum(r[p]+fees < F(39,20) for p in PAIRS) >= 2)
    need(count == 382)
    print('operational bound, grid cases with R04 <= 0.45', count)


if __name__ == '__main__':
    direct()
    fee_artifact()
    upkeep()
    service()
