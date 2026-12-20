"""Audit collision, degree, lost-label and suffix claims on small words."""
from collections import Counter
from itertools import product
from math import comb
from fractions import Fraction as F
import json

from local import braid, fold, evaluate, support, flip, pairs
from check_local import words


def representative(w):
    names={}
    return tuple(tuple(sorted(names.setdefault(z,len(names)) for z in t)) for t in w)


def audit(w):
    r=len(w)
    V=support(w)
    v=len(V)
    R=D=F(0)
    losses={}
    for i in range(r):
        for j in range(i+1,r):
            for tape in product((0,1),repeat=j-i-1):
                x=w[i]
                out=[]
                hits=0
                carrier=[x]
                for t,bit in zip(w[i+1:j],tape):
                    hits+=len(set(t)&set(x))==1
                    a,x=braid(x,t,bit)
                    out.append(a)
                    carrier.append(x)
                if x!=w[j]:
                    continue
                missing=V-support(w[:i]+tuple(out)+w[j+1:])
                mass=F(1,2**len(tape))
                if not missing:
                    R+=mass
                else:
                    D+=mass
                    z,=missing
                    assert all(z in t for t in carrier)
                    assert [i,j]==[k for k,t in enumerate(w) if z in t][::sum(z in t for t in w)-1]
                    mark=(i,j,tuple(carrier),hits)
                    old,prob=losses.get(z,(mark,F(0)))
                    assert old==mark
                    losses[z]=(mark,prob+mass)
    for mark,prob in losses.values():
        assert prob==F(1,2**mark[-1])
    repeats=0
    q=Counter()
    for tape in product((0,1),repeat=r):
        f=fold(w,tape)
        assert evaluate(v,f)==tuple(range(v))
        repeats+=sum(comb(n,2) for n in Counter(f).values())
        deg=Counter(z for t in f for z in t)
        for z in V:
            x=z
            visits=[]
            for i,(t,b) in enumerate(zip(w,tape)):
                if x in t:
                    visits.append(i)
                if b:
                    x=flip(t,x)
            assert len(visits)==deg[z]
            for a,i in enumerate(visits):
                for h in range(1,len(visits)-a):
                    q[h]+=1
    assert F(repeats,2**r)==R+D
    for h in range(1,r):
        # A uniformly started particle hits either endpoint with mass 1/v.
        mean=F(q[h],2**(r+1)*r)
        a,b=h*h*v*D/(r*r),F(v,2**h)+v*R/r
        assert max(0,mean*mean-a-b)**2 <= 4*a*b
    return R,D


if __name__=='__main__':
    for n,r in [(3,4),(4,6),(5,6),(3,8)]:
        seen=set()
        lost=retained=only_loss=0
        for w in words(n,r):
            if pairs(w):
                continue
            u=representative(w)
            if u in seen:
                continue
            seen.add(u)
            R,D=audit(u)
            lost+=D>0
            retained+=R>0
            only_loss+=R==0
        print(json.dumps(dict(n=n,r=r,tested=len(seen),loss=lost,retaining=retained,
                              only_loss=only_loss,passed=True),sort_keys=True),flush=True)
