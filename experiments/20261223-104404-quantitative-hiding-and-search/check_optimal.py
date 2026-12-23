"""Exact finite checks of the positive-gate comparison and layer decomposition."""
from itertools import combinations, permutations
from math import comb
from fractions import Fraction
import json


def row(n,k,x):
    return sum(1 << i for i,c in enumerate(combinations(range(n),k))
               if all((x >> j) & 1 for j in c))


def triple_check(n,k):
    active = [x for x in range(1 << n) if x.bit_count() >= k]
    v = [row(n,k,x) for x in active]
    assert 0 not in v and len(set(v)) == len(v)
    tests = 0
    for a,b,c in combinations(v,3):
        assert a ^ b ^ c
        tests += 1
    print(json.dumps(dict(width=n,controls=k,triples=tests),sort_keys=True))


def reflect(p):
    left,right,seen = [], [], set()
    for x in range(len(p)):
        if x in seen:
            continue
        cyc = []
        while x not in seen:
            cyc.append(x)
            seen.add(x)
            x = p[x]
        for j,a in enumerate(cyc):
            if a < cyc[-j]:
                right.append((a,cyc[-j]))
            b = cyc[(1-j)%len(cyc)]
            if a < b:
                left.append((a,b))
    return left,right


def layers(invol):
    out = [[],[]]
    assert not len(invol) % 2
    for (a,b),(c,d) in zip(invol[::2],invol[1::2]):
        out[0].append((a,c,d))
        out[1].append((a,c,b))
    return out


def evaluate(n, seq):
    p = list(range(n))
    for layer in seq:
        f = {a:c[(i+1)%3] for c in layer for i,a in enumerate(c)}
        assert len(f) == 3*len(layer)
        p = [f.get(x,x) for x in p]
    return tuple(p)


def decomposition(n):
    count, longest = 0,0
    for p in permutations(range(n)):
        l,r = reflect(p)
        if (len(l)+len(r))%2:
            continue
        mid = []
        if len(l)%2:
            (a,b),(c,d) = l.pop(), r.pop()
            common = set((a,b)) & set((c,d))
            if not common:
                mid = layers([(a,b),(c,d)])
            elif len(common)==1:
                t, = common
                x, = set((a,b))-common
                y, = set((c,d))-common
                mid = [[(t,y,x)]]
        seq = layers(r)+mid+layers(l)
        assert len(seq) <= 6 and evaluate(n,seq) == p
        longest = max(longest,sum(map(bool,seq)))
        count += 1
    print(json.dumps(dict(points=n,even=count,max_layers=longest),sort_keys=True))


def guard_check(k):
    def op(x,controls,target):
        return x ^ (int(all(x >> j & 1 for j in controls)) << target)
    a = list(range(k))
    target, spare, aux = k+2,k+3,k+4
    if k==2:
        u,v,w = (a,spare),([spare,k],aux),([aux,k+1],target)
        seq = [u,v,w,v,u,v,w,v]
    else:
        seq = [(a,spare),([spare,k,k+1] + a[:k-3],target)]*2
    relation = [(a,spare),([spare]+a[1:],target)]*2
    for x in range(1 << (k+5)):
        for path,controls in ((seq,a+[k,k+1]),(relation,a)):
            y = x
            for cs,t in path:
                assert t not in cs and len(set(cs))==len(cs)==k
                y = op(y,cs,t)
            assert y == op(x,controls,target)
    n = max(k+14,4*k+3)
    p = Fraction(comb(n-3*k-3,k),2**(3*k)*comb(n,k))
    lower = p/(216*(k*comb(n-k,k)+420**2*(4*(n-k)+128)))
    active = sum(comb(n,j) for j in range(k,n+1))
    upper = Fraction(active,(active-1)*comb(n,k))
    assert 0 < lower < upper < 1
    print(json.dumps(dict(k=k,states=1 << (k+5),width_bound=n,
                          lower=str(lower),upper=str(upper)),sort_keys=True))


for n,k in [(5,2),(6,2),(7,2),(8,2),(8,3),(8,4),(8,5)]:
    triple_check(n,k)
for n in range(3,10):
    decomposition(n)
for k in range(2,8):
    guard_check(k)
