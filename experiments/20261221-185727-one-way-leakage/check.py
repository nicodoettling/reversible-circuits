"""Exact controls for ordinary preimage equivalence and planted hashing."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from json import dumps
from math import isqrt


def emit(kind, **values):
    print(dumps(dict(test=kind, **values), sort_keys=True))


def bits(m):
    return product((0,1), repeat=m)


def h(x):
    return x[0] ^ x[1] ^ x[2]


def channel(b,u):
    return int(u < 2+b)


def check_function():
    # 3 key bits, 2 selector bits, one two-coin trial per bit, 3 copy bits.
    tapes = tuple(product(range(4),repeat=3))
    def obs(x,t):
        return tuple(channel(i,u) for i,u in zip(x,t))
    def f(x,j,t,v):
        return h(x), v if j==0 else obs(x,t)
    game = Counter()
    ans = Counter()
    witnesses = {}
    for x in bits(3):
        for t in tapes:
            game[h(x),obs(x,t)] += 1
            for j in range(4):
                for v in bits(3):
                    y = f(x,j,t,v)
                    ans[y] += 1
                    witnesses.setdefault(y,set()).add(x)
    for (tag,y),count in ans.items():
        assert witnesses[tag,y] == {x for x in bits(3) if h(x)==tag}
        for z in witnesses[tag,y]:
            assert f(z,0,(0,0,0),y) == (tag,y)
        assert count == 3*8*game[tag,y]+4*len(tapes)
    emit("any preimage including second encoding", images=len(ans),
         inputs=sum(ans.values()), key_answers=4)


def total_variation(p,q):
    return sum(abs(p[k]-q[k]) for k in set(p)|set(q))/2


def check_leakage(p,q):
    # Compare one fixed key coordinate repeated, all Boolean tests by TV.
    a = abs(q-p)/2
    for l in (1,2,4,8):
        def law(r):
            return Counter({u:r**sum(u)*(1-r)**(l-sum(u)) for u in bits(l)})
        blind = law((p+q)/2)
        d0,d1 = law(p),law(q)
        assert max(total_variation(a0,blind) for a0 in (d0,d1)) <= l*a
        errors = [sum(prob for u,prob in d.items()
                      if int(Q(sum(u),l)>(p+q)/2) != label)
                  for label,d in enumerate((d0,d1))]
        if a:
            assert max(errors) <= 1/(4*l*a*a)
        emit("repeated observations", p=str(p),q=str(q),l=l,
             errors=list(map(str,errors)), excess=str(a),
             max_gap=str(max(total_variation(d,blind) for d in (d0,d1))))


def check_hash():
    # Enumerate all affine restrictions via distributions on output tuples.
    # H is linear and the comparison right-hand side is independently uniform.
    for d in (1,2,3):
        size = 1 << d
        for k in range(d+1):
            ranks = Counter()
            for mat in product(range(size), repeat=k):
                outputs = tuple(sum((((v & row).bit_count() & 1)<<i)
                                    for i,row in enumerate(mat))
                                for v in range(size))
                ranks[outputs] += 1
            cases = 0
            for support in range(1,1<<size):
                cnt = support.bit_count()
                second,dist,hit = Q(),Q(),Q()
                for row,mult in ranks.items():
                    weight = Q(mult,size**k)
                    bins = Counter(row[i] for i in range(size) if support>>i & 1)
                    l2 = sum(v*v for v in bins.values())
                    second += weight*(Q(l2,cnt**2)-Q(1,2**k))
                    dist += weight*Q(sum(abs(bins[i]*(2**k)-cnt)
                                          for i in range(2**k)),2*cnt*2**k)
                    hit += weight*Q(len(bins),2**k)
                assert second == (1-Q(1,2**k))/cnt
                assert dist**2 <= Q(2**k,4*cnt)
                assert hit <= Q(cnt,2**k)
                cases += 1
            emit("planted hash moments and uniform-target union bound",d=d,k=k,
                 cases=cases, matrices=sum(ranks.values()))


def check_bits():
    # Compare the public-bit pair, including its finite-channel TV exactly.
    p,q = (Q(1,4),Q(1,2),Q(1,4)),(Q(0),Q(1,4),Q(3,4))
    laws = []
    for b in range(2):
        law = Counter()
        for r,i in product(range(2),range(3)):
            j = r^b
            law[r,i] = (3*(p,q)[j][i]+(p,q)[1-j][i])/8
        laws.append(law)
        assert sum(law.values()) == 1
    assert total_variation(*laws) == sum(abs(a-b) for a,b in zip(p,q))/4
    for r,i in laws[0]:
        assert laws[0][r,i] == laws[1][1-r,i] > 0
    emit("symmetric record", tv=str(total_variation(*laws)), atoms=6)


def lengths():
    def size(n):
        return (n*(1<<isqrt(n)))**12
    for n in range(26,2000,2):
        assert size(n)<size(n+2)<=4**12*size(n)
        assert max(t for t in (n-2,n,n+2) if size(t)<=size(n+2)-1) == n
    emit("lengths and last padded index", widths=987)


if __name__ == "__main__":
    check_function()
    check_leakage(Q(1,2),Q(3,4))
    check_leakage(Q(1,4),Q(1,4))
    check_leakage(Q(0),Q(1))
    check_hash()
    check_bits()
    lengths()
