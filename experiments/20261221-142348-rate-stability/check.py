"""Finite exact identities for hidden rate signs. No attack or security estimates."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import factorial as fac
from pathlib import Path
import importlib.util
import json
import sys


file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof', file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str), flush=True)


def plus(a,b,r=1):
    return [x+r*y for x,y in zip(a,b)]


def scale(a,r):
    return [x*r for x in a]


def sign(s):
    return int(s>0)-int(s<0)


def weights(d, p0):
    return [Q(2*d*(-1)**(j-1)*fac(d)**2, j*fac(d-j)*fac(d+j))/p0
            for j in range(1,d+1)]


def interpolation():
    for d in (1,2,3,4,8,17,31):
        for p0 in (Q(1), Q(1,10*d)):
            a = weights(d,p0)
            for k in range(1,2*d,2):
                assert sum(x*(j*p0/d)**k for j,x in enumerate(a,1)) == int(k==1)
            assert max(map(abs,a)) <= 2*d/p0
        report(test='interpolation', D=d, powers=2*d)


def majority():
    cases = 0
    for m in range(1,13):
        for k in range(1,m+1):
            means = [0]*m
            c = 0
            for bits in product((-1,1), repeat=m):
                z = sum(bits[:k])
                c += abs(z)
                for i in range(m):
                    means[i] += bits[i]*sign(z)
            assert c>=2**m
            assert means == [c//k]*k+[0]*(m-k)
            cases += 1
    report(test='majority',sets=cases)


def environment(m,t):
    # Test the operator identities on a full invariant fiber, using all signed biases.
    chain = clockproof.Chain(m)
    cells = defaultdict(list)
    for i,x in enumerate(chain.words):
        cells[clockproof.signature(x)].append(i)
    cell = min(cells.values(), key=len)
    idx = {x:i for i,x in enumerate(cell)}
    w = chain.w
    groups = [[[idx[j] for j in b] for b in blocks if b[0] in idx]
              for blocks in chain.blocks]

    def proj(v,i):
        out = [None]*len(cell)
        for b in groups[i]:
            mean = Q(sum(v[j] for j in b),len(b))
            for j in b:
                out[j] = mean
        return out

    def change(v,sigma):
        rv = [Q(0)]*len(v)
        for i,k in enumerate(sigma):
            if k:
                rv = plus(rv,plus(proj(v,i),v,-1),Q(k,2*w))
        return rv

    def K(v):
        return plus(v,change(v,[1]*w))

    def apply(v,sg,p):
        return plus(K(v),change(v,sg),p)

    D = t+1
    p0 = Q(1,10*t)
    a = weights(D,p0)
    v = [Q((5*x*x+7*x+1)%19-8) for x in cell]
    u = v
    for _ in range(t):
        u = K(u)
    checks = 0
    for phase in range(min(4,w)):
        mask = [int(i%4==phase) for i in range(w)]
        k = sum(mask)
        c = Q(sum(abs(sum(r)) for r in product((-1,1),repeat=k)), k*2**k)
        # Uniform fixed rate perturbation.
        s = v
        for _ in range(t):
            s = apply(s, mask, p0)
        left = plus(plus(apply(s,mask,p0),K(u),-1),apply(plus(s,u,-1),mask,p0),-1)
        assert left==scale(change(u,mask),p0)
        # Sign-averaged law evaluated at all grid points.
        lhs = [Q(0)]*len(cell)
        for sg in product((-1,1),repeat=w):
            b = sign(sum(x*y for x,y in zip(sg,mask)))
            if b==0:
                continue
            for j,q in enumerate(a,1):
                p = j*p0/D
                s = v
                for _ in range(t):
                    s = apply(s,sg,p)
                # The last two multiplications are performed independently.
                one = apply(s,sg,p)
                two = K(s)
                lhs = plus(lhs,plus(one,two,-1),b*q/2**w)
                checks += len(cell)
        assert lhs == scale(change(u,mask),c)
        for i in range(w):
            if mask[i]:
                for j in range(w):
                    if mask[j]:
                        assert proj(proj(v,i),j)==proj(proj(v,j),i)
    report(test='rate_operator',m=m,T=t,states=len(cell),directions=w,entries=checks)


def reflection():
    n = 0
    for m in (4,5,6,8):
        chain = clockproof.Chain(m)
        rev = {i:chain.words.index(x[::-1]) for i,x in enumerate(chain.words)}
        for i in range(chain.w):
            for x in range(chain.n):
                f = {rev[v] for v in chain.R[i][x]}
                assert f == set(chain.R[chain.w-1-i][rev[x]])
                n += 1
    report(test='reflection',words_with_mark=n)


def runs():
    cases = 0
    for T in (1,2,3):
        for m in range(T,11):
            for p in (Q(0), Q(1,10*T), Q(1,2), Q(1)):
                fail = mass = changes = 0
                for seq in product((0,1),repeat=m):
                    k = sum(seq)
                    prob = p**k*(1-p)**(m-k)
                    mass += prob
                    changes += prob*k
                    if not any(not any(seq[j:j+T]) for j in range(m-T+1)):
                        fail += prob
                assert mass==1 and changes==m*p
                assert fail <= (1-(1-p)**T)**(m//T)
                cases += 1
    report(test='clean_run',cases=cases)


if __name__ == '__main__':
    report(test='metadata', version=sys.version.split()[0], seed=None,
           base_commit='2fd03c2d382715024983f6dbe1bc3a86f889259d')
    interpolation()
    majority()
    for m,t in ((4,3),(5,3),(6,2),(8,1)):
        environment(m,t)
    reflection()
    runs()
