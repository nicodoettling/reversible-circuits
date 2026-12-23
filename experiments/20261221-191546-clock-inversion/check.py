"""Exact controls for clock-to-inversion reductions."""
from fractions import Fraction as Q
from itertools import product
from json import dumps
from pathlib import Path
from math import isqrt, comb
import importlib.util

file = Path(__file__).resolve().parents[1] / '20261221-141808-unmarked-clock' / 'check.py'
spec = importlib.util.spec_from_file_location('clockproof',file)
clockproof = importlib.util.module_from_spec(spec)
spec.loader.exec_module(clockproof)


def emit(case,**data):
    print(dumps(dict(test=case,**data),sort_keys=True))


def clock():
    c = clockproof.Chain(5)
    for lag in (1,2,3,5):
        h = [[int((j*7+3*i+j*j)%17<6) for j in range(c.n)] for i in range(c.w)]
        g = [Q(int((j*5+j*j)%13<5)) for j in range(c.n)]
        powers = c.powers(g,9*lag)
        diff = [[z-b for z,b in zip(u,c.proj(u,i))] for i,u in enumerate(h)]
        for i in range(c.w):
            assert not any(c.proj(diff[i],i))
            for block in c.blocks[i]:
                # Predecessor and second independent redraw conditional on a successor.
                assert sum(h[i][x]-h[i][y] for x in block for y in block)==0
        def dot(a,b):
            return sum(x*y for x,y in zip(a,b))/c.n
        def gap(t):
            return sum(dot(h[i], [u-v for u,v in zip(powers[t],c.proj(powers[t],i))])
                       for i in range(c.w))/c.w
        def inc(t,j):
            # Extend the first word independently from a pair at lag t.
            return sum(dot(powers[t],c.powers(d,j*lag)[-1]) for d in diff)/(2*c.w)
        left = [inc(lag,j) for j in range(7)]
        right = [inc(2*lag,j) for j in range(7)]
        for j in range(7):
            assert 2*left[j]==gap((1+j)*lag)
            assert 2*right[j]==gap((2+j)*lag)
        for r in range(1,8):
            a = sum(left[:r])*2/r
            b = sum((left[j]-right[j])*2*(r-1-j)/r for j in range(r))
            assert a+b==gap(lag)
        emit("stationary sibling and weighted telescope",lag=lag,words=c.n,
             maximum_r=7,initial_gap=str(gap(lag)))


def encoding():
    # A finite two-bit input with a parity image, two one-bit tapes per bit.
    # Candidate preimages include the alternate encoding even for ordinary outputs.
    def encode(row,flag,tapes,copy):
        image = row[0]^row[1]
        data = tuple(row[i//2]&v for i,v in enumerate(tapes)) if flag else copy
        return image,data
    legal = {}
    ordinary = {}
    count = 0
    for row in product(range(2),repeat=2):
        for flag in range(4):
            for tape in product(range(2),repeat=4):
                for copy in product(range(2),repeat=4):
                    y = encode(row,flag,tape,copy)
                    legal.setdefault(y,set()).add(row)
                    if flag:
                        ordinary.setdefault(y,set()).add(row)
                    count += 1
    for y,rows in legal.items():
        assert rows=={x for x in product(range(2),repeat=2) if x[0]^x[1]==y[0]}
        for x in rows:
            assert encode(x,0,(0,)*4,y[1])==y
    emit("arbitrary key preimages",inputs=count,images=len(legal),ordinary=len(ordinary),
         alternate_only_answers=sum(len(rows-ordinary.get(y,set())) for y,rows in legal.items()))


def rows():
    for t in (1,2,3,8,16):
        for a,b in [(Q(0),Q(1)),(Q(1,4),Q(1,2)),(Q(1,2),Q(1,2))]:
            c = (a+b)/2
            errors = []
            for label,p in enumerate((a,b)):
                masses = [comb(t,k)*p**k*(1-p)**(t-k) for k in range(t+1)]
                assert sum(masses)==1
                assert sum(v*(Q(k,t)-p)**2 for k,v in enumerate(masses))==p*(1-p)/t
                errors.append(sum((v for k,v in enumerate(masses) if (Q(k,t)>c)!=label),Q()))
            emit("midpoint and iid variance",r=t,a=str(a),b=str(b),errors=list(map(str,errors)))


def lengths():
    # delta=1/2, replication exponent=1/4. Check integer jumps.
    def parameters(n):
        l = n*(1<<isqrt(n))
        r = 1<<isqrt(isqrt(n))
        m = l**8
        return m,r,m*r*r
    for n in range(26,10002,2):
        m,r,size = parameters(n)
        mm,rr,nextsize = parameters(n+2)
        assert m<mm<=m*4**8 and r<=rr<=2*r
        assert size<nextsize<=size*4**9
        assert n + m + m*r*(r//2) <= size
        assert isqrt(r)**2 <= r < (isqrt(r)+1)**2
    emit("polynomially related input lengths",widths=4988,delta="1/2")


if __name__=="__main__":
    clock()
    encoding()
    rows()
    lengths()
