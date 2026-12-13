"""Hand examples for the accounting note only. No adaptation or lineage model."""
from itertools import product


def need(test):
    if not test:
        raise AssertionError("accounting example failed")


def optional_loads(harvest, capacity, demand):
    """Enumerate all whole units sent from the collector to the workshop."""
    a, b = demand
    possible = set()
    for sent in range(min(harvest, capacity)+1):
        for x in range(harvest-sent-a+1):
            for y in range(sent-b+1):
                possible.add((x,y))
    return possible


def copies(harvest, capacity, demand):
    a,b = demand
    return max(n for n in range(1+harvest//(a+b))
               if (0,0) in optional_loads(harvest,capacity,(n*a,n*b)))


def main():
    old, pair, transition = (4,2), (1,4), (4,4)
    before = optional_loads(10,4,old)
    after = optional_loads(10,4,pair)
    need((0,2) in before-after and (5,0) in after-before)
    need((max(x+y for x,y in before),max(x+y for x,y in after)) == (4,5))
    need((max(y for x,y in before),max(y for x,y in after)) == (2,0))
    need(not optional_loads(7,4,transition))
    need(all(optional_loads(7,4,c) for c in (old,pair)))
    need(optional_loads(10,4,transition))
    need(optional_loads(10,8,old) < optional_loads(10,8,pair))
    need(optional_loads(10,3,old) and not optional_loads(10,3,pair))
    cases = {(10,3):(1,0), (10,4):(1,1), (10,8):(1,2), (12,4):(2,1)}
    for (h,m),expected in cases.items():
        result = tuple(copies(h,m,c) for c in (old,pair))
        need(result == expected)
        print('Harvest',h,'delivery capacity',m,'complete bills A and AB',result)
    for h,m,c in product(range(13),range(9),(old,pair,transition)):
        feasible = {(x,y) for x,y in product(range(h+1),repeat=2)
                    if sum(c)+x+y <= h and c[1]+y <= m}
        need(feasible == optional_loads(h,m,c))
        need(copies(h,m,c) == min(h//sum(c),m//c[1]))
    print('Two-site accounting identities agree in 351 integer cases.')


if __name__ == '__main__':
    main()
