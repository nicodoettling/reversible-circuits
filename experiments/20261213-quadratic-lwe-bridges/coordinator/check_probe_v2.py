"""C1P v2 controls. Use the live authorized bounded wrapper."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
from random import Random

import c1_probe_v2 as cp
from c1_law_v1 import Model, tag, complete, clock_ok, endpoint, rank
from check_replay_v1 import write_report, source


def fixed_bits(values):
    seq = iter(values)

    def take(width):
        x = next(seq)
        assert 0 <= x < (1 << width)
        return x
    return take


def tiny_fiber():
    m = Model(1,1,2)
    digits = [1, *range(7)]
    idx = complete(m,2,1,tuple(range(7)))
    plan = cp.layout(m,idx)
    assert plan and plan.rho == 3
    # Explicit binary support by directly acting on all 8 data points.
    def accepts(vals):
        for v,z,out in product(range(2),repeat=3):
            a,x,y = v,z,out
            for i,c in zip(reversed(idx),reversed(vals)):
                if i < 2:
                    a ^= c
                elif i in (2,4):
                    y ^= c*x
                elif i in (3,5):
                    x ^= c
                else:
                    y ^= c
            if (a,x,y) != (v,z,out):
                return False
        return True
    good = {vals for vals in product(range(2),repeat=14) if accepts(vals)}
    assert len(good) == 1024
    laws = {}
    for stat in (True,False):
        hist = Counter()
        for first in product(range(2),repeat=6):
            header,early,cells = cp.server(m,2,fixed_bits(digits+list(first)),stat)
            assert header[0] == idx
            for second in product(range(2),repeat=4 if stat else 10):
                late = cp.client(m,header,cells.__getitem__,fixed_bits(second),stat)
                word = cp.assemble(m,idx,early,late)
                A,B,X,Y = cp.project(m,word)
                assert Y == cp.dot(B,X,2) and header[1] == A
                hist[tuple(c for _,c in word)] += 1
        # q=2 binomial differences are fair modulo 2.
        assert set(hist)==good and len(set(hist.values()))==1
        laws[str(stat)] = [len(hist),sum(hist.values()),min(hist.values())]
    return dict(indices=idx,rho=plan.rho,controls=laws)


def rank_cases():
    rows = []
    for k in (1,2,3,7,9,10):
        m = Model.at(k)
        for r in (2,3,33,65):
            fallback = tuple(range(m.p))*r
            assert cp.layout(m,fallback) is None
            assert rank(m,fallback)==m.a*(2*r-1)
            off = fallback[1:]+fallback[:1]
            assert cp.layout(m,off).rho == m.a*(2*r-1)
            t = 2*m.a*m.k
            idx = complete(m,r,0,tuple(range(m.p))+tuple(t+m.a*(j%2)
                            for j in range((r-2)*m.p)))
            dim = rank(m,idx)
            if dim > 8*m.a*r:
                assert cp.layout(m,idx) is None
            rows.append([k,r,rank(m,fallback),dim,8*m.a*r])
    assert any(dim>limit for _,_,_,dim,limit in rows)
    return rows


def run(k,seed,stat,r=None):
    m = Model.at(k)
    if r is None:
        r = m.L//m.p
    header, early, cells = cp.server(m,r,source(seed),stat)
    idx,A = header
    plan = cp.layout(m,idx)
    assert len(cells)==cp.capacity(m,len(idx))
    second = seed if isinstance(seed,str) else seed+1500
    trace = []
    def read(addr):
        assert 0<=addr<len(cells)
        trace.append(addr)
        return cells[addr]
    late = cp.client(m,header,read,source(second),stat)
    assert not (early.keys() & late.keys()) and len(early)+len(late)==r*m.p
    word = cp.assemble(m,idx,early,late)
    assert word == cp.sample(k,source(seed),source(second),length=r*m.p,statistical=stat)
    assert len(word)==r*m.p and endpoint(m,word)==endpoint(m,())
    assert clock_ok(m,idx)
    dim = 0
    if plan:
        mat,B,X,Y = cp.project(m,word)
        assert mat==A and sum(x*y for x,y in zip(X,B))%m.q==Y
        dim = rank(m,idx)
        assert plan.rho == dim
        if stat:
            assert trace == list(range(dim))
        else:
            assert len(trace) == (dim//m.a)*(k+len(list(cp.ranges(m))))+dim%m.a
            stream = source(second)
            for block in range(dim//m.a):
                s = [stream(m.w) for _ in range(k)]
                for i in range(m.a):
                    e = sum(stream(1)-stream(1) for _ in range(k.bit_length()**2))
                    val = sum(A[i*k+j]*s[j] for j in range(k))
                    assert X[block*m.a+i] == (val+e)%m.q
    else:
        assert not trace and word==tuple((j,0) for j in range(m.p))*r
    return dict(k=k, seed=seed,client=second,stat=stat,L=len(word),D=len(cells),
                rho=dim,T=len(trace),hash=sha256(repr(word).encode()).hexdigest())


def witness():
    m = Model.at(2)
    A = tuple((13*j+7)%m.q for j in range(8))
    B = (9,3,200,7,17,121,55,18,173,29)
    tab = cp.table(m,A,B,cp.capacity(m,66))
    for seed in ("zeros","max",37,5001):
        X,desc = cp.draw_view(m,A,len(B),source(seed))
        assert cp.witnessed(m,X,desc,tab.__getitem__)==cp.dot(B,X,m.q)
    # All signed patterns, including extremes in the first block.
    secret = (7,17)
    cases = 0
    for e in product(range(-4,5),repeat=4):
        X = tuple((e[i]+sum(A[2*i+j]*secret[j] for j in range(2)))%256 for i in range(4))
        assert cp.witnessed(m,X,[(secret,e)],tab.__getitem__)==cp.dot(B[:4],X,256)
        cases += 1
    return dict(patterns=cases,rows=B,matrix=A,additional_tapes=["zeros","max",37,5001])


def regressions():
    F = Fraction
    clipped = F(1,2)
    assert clipped > (2-1)-(2-1)  # 2u, random half correct, u=1
    zero = sum(b*x%4==0 for b,x in product(range(4),repeat=2))
    assert zero==8 and sum((-1)**(x*2) for x in range(4))==4
    # Conditional simulation of a repeated public A, not independent A's.
    def mass(A, genuine, x):
        if not genuine:
            return F(1,4)
        return F(sum((A*s+u-v)%4==x for s,u,v in product(range(4),range(2),range(2))),16)
    accept = [sum(F(1,4)*mass(A,i>0,x)*mass(A,i>1,x)
                  for A,x in product(range(4),repeat=2)) for i in range(3)]
    assert accept[0]==accept[1]<accept[2]
    # Two active slots and two padded zeros, full signed difference.
    assert sum((accept[i]-accept[i-1])/4 for i in (1,2)) == (accept[2]-accept[0])/4
    return dict(clipped_invalid=str(clipped),false_budget=0,zero_guess_q4=zero,
                order_two_gram=4,public_matrix_two_column_collision=list(map(str,accept)))


if __name__ == "__main__":
    rows = [run(k,s,stat) for k,s,stat in product((1,2),(37,5001,"zeros","max"),(True,False))]
    rows += [run(4,s,False,17) for s in (37,5001)]
    write_report(dict(tiny=tiny_fiber(), ranks=rank_cases(), programs=rows,
                      regressions=regressions(), witnesses=witness()))
