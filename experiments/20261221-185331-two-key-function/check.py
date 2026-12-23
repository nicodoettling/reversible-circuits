"""Exhaustive controls for the two-key implication. All channels are finite toys."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from json import dumps
from math import isqrt


def emit(kind, **values):
    print(dumps(dict(test=kind, **values), sort_keys=True))


def affine():
    # One row. All deterministic offsets, two tape bits, four positions.
    cases = 0
    for shift in product(range(4),repeat=4):
        hist = [Counter() for _ in range(6)]
        for a,b,c in product(range(4),repeat=3):
            row = (a,b^a,c^a,a^b^c)
            x = [r^s for r,s in zip(row,shift)]
            for h,(i,j) in zip(hist,((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))):
                h[x[i],x[j]] += 1
        assert all(len(h)==16 and set(h.values()) == {4} for h in hist)
        cases += 1
    emit("affine rows", offsets=cases, columns=4, pairs=6)


def groups():
    # Channel acceptance p0=1/2, p1=3/4. Use the actual midpoint, not 1/2.
    for sign in range(2):
        for v in (1,2,3,4,5,6):
            r = 2**v
            hist = Counter()
            # Random affine output of two bits at each v-bit position.
            for a,b,c in product(range(r),range(r),range(4)):
                count = 0
                for t in range(r):
                    val = ((a&t).bit_count()%2)*2 ^ ((b&t).bit_count()%2) ^ c
                    count += val < 2+sign
                hist[count] += 1
            total = sum(hist.values())
            p = Q(2+sign,4)
            assert sum(Q(k,r)*n for k,n in hist.items()) == total*p
            var = sum((Q(k,r)-p)**2*n for k,n in hist.items())/total
            assert var == p*(1-p)/r
            err = Q(sum(n for k,n in hist.items() if int(Q(k,r)>Q(5,8)) != sign), total)
            assert err <= var*64
            majority = 3*err**2*(1-err)+err**3
            assert majority <= 3*err**2
            emit("group moments", r=r,sign=sign,variance=str(var),error=str(err),
                 majority_three=str(majority))


def tiny_function():
    # Perfectly labeled toy channel with a public redundant tape symbol.
    def array(a,b):
        return tuple((x >> j & 1,(y ^ (t*(j+1))) & 3)
                     for x,y in ((a,b),(b,a)) for j in range(3) for t in range(4))
    for a,b in product(range(8),repeat=2):
        records = array(a,b)
        keys = [sum((sum(records[side*12+4*j+t][0] for t in range(4))>2) << j
                    for j in range(3)) for side in range(2)]
        assert array(*keys) == records and keys == [a,b]
    emit("key indexing and preimage check", cases=64)


def fresh():
    # Two domains, two possible cores each. One 2-bit random cell per core.
    # Condition on both true entries. Simulate an adaptive second query.
    hit = alt = count = 0
    for x,y in product(range(2),repeat=2):
        for f0,f1,g0,g1 in product(range(4),repeat=4):
            f,g = (f0,f1),(g0,g1)
            u,v = f[x],g[y]
            first = (v^u)&1
            second = (f[first]^v)&1
            hit += int(first == x or second == y)
            alt += int(f[1-x] == u and g[1-y] == v)
            count += 1
    assert Q(hit,count)==Q(3,4) and Q(alt,count)==Q(1,16)
    emit("fresh tables", cases=count, query_hit=str(Q(hit,count)), other_pair=str(Q(alt,count)))


def lengths():
    def size(n):
        return 2*n*(1<<isqrt(n))
    indices = list(range(26,10002,2))
    jumps = 0
    for n in indices:
        assert size(n)<size(n+2)<=4*size(n)
        jumps += isqrt(n)!=isqrt(n+2)
    emit("lengths with delta=1/2", widths=len(indices), jumps=jumps)


if __name__ == "__main__":
    affine()
    groups()
    tiny_function()
    fresh()
    lengths()
