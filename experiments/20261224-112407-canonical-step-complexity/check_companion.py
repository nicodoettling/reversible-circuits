"""Exact source ordering, joint conditional law, and two-output residual."""
import json
from fractions import Fraction as F
from collections import defaultdict, Counter
from itertools import product
from check_roots import front, Heat, emit


def marked(h,x,i,t,force):
    starts = h.lookup[x,i] if force else [x]
    q = h.power({z:int(z in starts) for z in h.words}, t)
    return {z:F(a,len(starts)*h.den**t) for z,a in q.items()}


def projected(p):
    # Three output events give a small exact matrix of test integrals.
    res = [F(0)]*3
    for z,b in p.items():
        res[z[0]]+=b
    return res


def pairs(h,p):
    C = Counter()
    for z,a in p.items():
        if not a:
            continue
        C[z,z]+=a/2
        for j in range(h.w):
            block = h.lookup[z,j]
            for w in block:
                C[z,w]+=a/(2*h.w*len(block))
    for z,w in list(C):
        C[w,z]+=0
    assert sum(C.values())==1
    return C


def evaluate(t):
    x = (1,2,0,0,2)
    u = front(x,1)
    assert u == (0,0,1,2,2)
    h = Heat(3,len(x))
    p = marked(h,u,1,t,False)
    C = pairs(h,p)
    A = marked(h,x,0,t,False)
    B = marked(h,x,0,t,True)
    P = projected(A)
    Q = projected(B)
    mu = [(a+b)/2 for a,b in zip(P,Q)]
    nu = [(a-b)/2 for a,b in zip(P,Q)]
    G = range(3)
    xi = F(0)
    sums = [F(0)]*3
    ties = 0
    vlist = []
    for z,w in C:
        om = (C[z,w]+C[w,z])/2
        assert om>0
        theta = C[z,w]/(2*om)
        assert theta == p[z]/(p[z]+p[w])
        assert z!=w or theta==F(1,2)
        b = 2*theta-1
        xi += om*b*b
        ties+=z==w
        ideal = [theta*a+(1-theta)*c for a,c in zip(P,Q)]
        for j in G:
            assert ideal[j]==mu[j]+b*nu[j]
            sums[j]+=om*ideal[j]
        vlist.append((z,w,om,b,ideal))
    assert sums==mu
    gap=sum(abs(a-b) for a,b in zip(A.values(),B.values()))/2
    emit("last and first", t=t, order_support=len(C), ties=ties,
         full_target_tv=gap, xi=xi)
    for name in ("ideal","independent","shared"):
        def S(z,w,ideal):
            if name=="ideal":
                return ideal
            if name=="independent":
                return mu
            # A public tape in {0,1,2}, a bit sent from the supplied pair,
            # and a randomized receiver, followed by a fixed projection.
            p = [F(0)]*3
            table = {}
            for r,m in product(G,range(2)):
                table[r,m]=[F((r+m)%3==j,3)+F((r-m)%3==j,6) +
                            F((r+2*m)%3==j,2) for j in G]
            for r in G:
                msg=int(z[r]<w[r])
                for j in G:
                    p[j]+=table[r,msg][j]/3
            assert sum(p)==1
            return p
        a = [F(0)]*3
        c = Counter()
        e = Counter()
        tv = F(0)
        for z,w,om,b,ideal in vlist:
            s = S(z,w,ideal)
            rev = S(w,z,[mu[j]-b*nu[j] for j in G])
            U = [(s[j]-rev[j])/2 for j in G]
            tv += om*sum(abs(s[j]-ideal[j]) for j in G)/2
            for j in G:
                a[j]+=C[z,w]*U[j]
            for j,k in product(G,repeat=2):
                c[j,k]+=om*U[j]*U[k]
                e[j,k]+=om*(U[j]-b*nu[j])*(U[k]-b*nu[k])
        for j,k in product(G,repeat=2):
            assert e[j,k]==c[j,k]-a[j]*nu[k]-nu[j]*a[k]+xi*nu[j]*nu[k]
        residual=sum(map(abs,e.values()))
        assert residual<=4*tv
        if name=="ideal":
            assert not residual and not tv
        if name=="independent":
            assert residual==xi*sum(map(abs,nu))**2
        for f in product((F(0),F(1,2),F(1)),repeat=3):
            assert 0<=sum(f[j]*e[j,k]*f[k] for j,k in e)<=residual
        emit("three event residual", t=t, kernel=name, tv=tv, residual=residual)


for t in (0,1,3):
    evaluate(t)
