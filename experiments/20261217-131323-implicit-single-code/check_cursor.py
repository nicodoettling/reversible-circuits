"""Enumerate the actual lazy kernels, hidden phases, and successful passages."""
from collections import Counter
from fractions import Fraction
from itertools import product
from copy import copy
import json
from walk import Cursor


class Tape:
    def __init__(self,*args):
        self.values=iter(args)
    def getrandbits(self,k):
        x=next(self.values)
        assert 0<=x<1<<k
        return x


def clone(x):
    y=copy(x)
    y.digits=x.digits.copy()
    y.flags=x.flags.copy()
    return y


def check_state(y,V,w,h):
    r=y.read()
    assert 0<=r<V
    z=Cursor(V,w,h,r,y.phase,y.reversible)
    assert y.flags==z.flags and y.head==z.head and y.digits==z.digits
    return r,y.phase


def rows(V,w,h,rev):
    x=Cursor(V,w,h,reversible=rev)
    L=x.L
    phases=L+1 if rev else 2*L
    K=1<<x.h
    D=2 if rev else 1<<x.pbits
    scale=2*D*K*K*(1<<w)
    allrows={}
    cols=Counter()
    for r,p in product(range(V),range(phases)):
        x=Cursor(V,w,h,r,p,rev)
        row=Counter()
        y=clone(x)
        assert y.step(Tape(0))
        row[check_state(y,V,w,h)]+=scale//2
        for bit,weight in [(0,1),(1,D-1)]:
            if rev:
                q=p+(1 if bit else -1)
                move=0<=q<=L
            else:
                q=(p+1)%(2*L) if bit else (-p)%(2*L)
                move=bool(bit)
            if not move:
                y=clone(x)
                assert y.step(Tape(1,bit))
                assert (y.read(),y.phase)==(r,q if not rev else p)
                row[check_state(y,V,w,h)]+=weight*scale//(2*D)
                continue
            j=min(q,2*L-q)
            a=min(x.position(),j)
            n=w if a else x.first
            # Independent integer rank oracle for the three coordinates.
            tail=1<<(max(1,(V-1).bit_length())-x.h)
            place=1<<(w*(L-a-1))
            for u,d,v in product(range(K),range(1<<n),range(K)):
                y=clone(x)
                y.step(Tape(1,bit,u,d,v))
                val=r
                for unit,radix,proposal in [(tail,K,u),(place,1<<n,d),(tail,K,v)]:
                    a1=val+(proposal-(val//unit)%radix)*unit
                    if a1<V:
                        val=a1
                assert (y.read(),y.phase)==(val,q)
                row[check_state(y,V,w,h)]+=weight*(1<<(w-n))
        assert sum(row.values())==scale and row[r,p]>=scale//2
        allrows[r,p]=row
        cols.update(row)
    states=set(allrows)
    assert cols==Counter({s:scale for s in states})
    if rev:
        assert all(allrows[y][x]==v for x,row in allrows.items() for y,v in row.items())
    todo=[(0,0)]
    visited=set()
    while todo:
        t=todo.pop()
        if t not in visited:
            todo.extend(allrows[t])
            visited.add(t)
    assert visited==states
    return len(states)


def passage(V,w,h,backtrack):
    c=Cursor(V,w,h)
    L=c.L
    path=list(range(L+1))
    if backtrack:
        assert L>=3
        path[3:3]=[1,2]
    K=1<<c.h
    T=1<<(max(1,(V-1).bit_length())-c.h)
    norm=1
    dist={r:Counter({r:1}) for r in range(V)}
    for i,j in zip(path,path[1:]):
        n=w if min(i,j) else c.first
        norm*=K*K*(1<<n)
        trans={}
        for r in range(V):
            x=Cursor(V,w,h,r,i,True)
            counts=Counter()
            for u,d,v in product(range(K),range(1<<n),range(K)):
                y=clone(x)
                if y.edge(j,u,d,v):
                    counts[y.read()]+=1
            trans[r]=counts
        for r,row in dist.items():
            nxt=Counter()
            for a,x in row.items():
                for b,y in trans[a].items():
                    nxt[b]+=x*y
            dist[r]=nxt
    prob=Fraction(c.cap,K)*Fraction(K-1,K)**(2*len(path)-4)*Fraction(V,K*T)
    for row in dist.values():
        assert len(row)==V and len(set(row.values()))==1
        assert Fraction(sum(row.values()),norm)==prob
    return str(prob)


if __name__=='__main__':
    for V,w,h in [(2,1,1),(3,2,2),(4,1,1),(5,1,1),(7,1,2),(8,1,1),
                  (9,1,1),(13,1,1),(15,2,2),(17,1,2),(19,2,2),(31,1,2),
                  (32,2,2),(33,2,2),(37,1,1),(48,1,2),(65,2,2),(96,2,2)]:
        L=Cursor(V,w,h).L
        print(json.dumps(dict(V=V,w=w,h=h,L=L,persistent=rows(V,w,h,False),
              reversible=rows(V,w,h,True),event=passage(V,w,h,False),
              retrace=passage(V,w,h,True) if L>=3 else None),sort_keys=True),flush=True)
