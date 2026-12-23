"""Finite exact tests of the spectral and permutation comparisons."""
from collections import Counter
from fractions import Fraction as Q
import importlib.util
from itertools import permutations, product
from pathlib import Path
import json


def load_chain():
    full=Path(__file__).resolve().parents[1]/'20261221-141808-unmarked-clock'/'check.py'
    spec=importlib.util.spec_from_file_location('clock',full)
    clock=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(clock)
    return clock.Chain


def report(**data):
    print(json.dumps(data, sort_keys=True, default=str),flush=True)


def spectral(m):
    chain=load_chain()(m)
    def norm(f):
        return Q(sum(x*x for x in f),chain.n)
    def sqdiff(f,g):
        return norm([x-y for x,y in zip(f,g)])
    tests=0
    for f in [[1]*chain.n, [x.count(1) for x in chain.words],
              [x[0]==x[-1] for x in chain.words],
              [Q((17*i*i+i+7)%13,13) for i in range(chain.n)]]:
        powers=chain.powers(f,6)
        for t in (1,2,3):
            vf=norm(f)-Q(sum(f),chain.n)**2
            g,h=powers[t],powers[2*t]
            g2=chain.powers([x*x for x in g],t)[t]
            f2=chain.powers([x*x for x in f],2*t)[2*t]
            a=sum(z-y*y for z,y in zip(g2,h))/chain.n
            b=sum(u-z for u,z in zip(f2,g2))/chain.n
            e=sqdiff(h,f)
            assert a==norm(g)-norm(h)
            assert b==norm(f)-norm(g)
            assert e==b-a and b*b<=vf*e
            for mask in range(1<<chain.w):
                if any((mask & (mask<<k)) for k in (1,2,3)):
                    continue
                q=f
                for j in range(chain.w):
                    if mask>>j & 1:
                        q=chain.proj(q,j)
                loss=sqdiff(q,f)
                assert loss<=2*e+Q(2*chain.w,t)*b
                tests+=1
    report(test='stationary_smoothing', length=m, words=chain.n, comparisons=tests)


def local(p):
    # Hidden positions are 0 and p+1 to 2p+1. Helpers are chosen outside 0,y.
    # Initial visible letters and y may conflict with every other nonhelper.
    size=2*p+2
    checks=steps=0
    for i in range(1,p+1):
        for y in [0,*range(p+1,size)]:
            avail=[k for k in range(p+1,size) if k!=y]
            for chosen in permutations(avail,i):
                initial=list(range(size))
                a=initial.copy()
                wires={u:{0,1,u+2} for u in a}
                for u in chosen:
                    wires[u]={3*u+100,3*u+101,3*u+102}
                def swap(i,j,physical=False):
                    nonlocal steps
                    if physical:
                        assert abs(i-j)==1
                        assert wires[a[i]].isdisjoint(wires[a[j]])
                    else:
                        assert (i==0 or i>p) and (j==0 or j>p)
                    a[i],a[j]=a[j],a[i]
                    steps+=1
                def exchange(j,z):
                    swap(0,z)
                    for k in range(j):
                        swap(k,k+1,True)
                    for k in range(j-2,-1,-1):
                        swap(k,k+1,True)
                    swap(0,z)
                for j in range(1,i):
                    exchange(j,chosen[j-1])
                exchange(i,chosen[-1])
                exchange(i,y)
                swap(y,chosen[-1])
                for j in range(i-1,0,-1):
                    exchange(j,chosen[j-1])
                initial[i],initial[y]=initial[y],initial[i]
                assert a==initial
                # A repeated non-helper gate is also harmless.
                repeated=[1 if j not in chosen else j+2 for j in range(size)]
                got=[repeated[k] for k in a]
                repeated[i],repeated[y]=repeated[y],repeated[i]
                assert got==repeated
                checks+=1
    report(test='helper_permutations', visible=p, paths=checks, operations=steps)


def involutions(perm):
    m=len(perm)
    v=list(range(m))
    u=v.copy()
    visited=set()
    for x in range(m):
        if x in visited:
            continue
        cycle=[]
        while x not in visited:
            cycle.append(x)
            visited.add(x)
            x=perm[x]
        for j,k in enumerate(cycle):
            v[k]=cycle[-j%len(cycle)]
            u[k]=cycle[(1-j)%len(cycle)]
    assert all(v[v[j]]==u[u[j]]==j and u[v[j]]==perm[j] for j in range(m))
    return v,u


def route(perm,group,cap):
    # A finite check of the abstract batching, independent of the bundle-gap constant.
    slots=list(range(len(perm)))
    hidden=set(range(0,len(perm),group))
    def swap(x,y):
        slots[x],slots[y]=slots[y],slots[x]
    batches=0
    for involution in involutions(perm):
        rows=[]
        for i,j in enumerate(involution):
            if i>=j:
                continue
            if i in hidden and j in hidden:
                swap(i,j)
                continue
            busy={x//group for x in (i,j) if x not in hidden}
            for used,row in rows:
                if used.isdisjoint(busy) and len(row)<cap:
                    used.update(busy)
                    row.append((i,j))
                    break
            else:
                rows.append((busy,[(i,j)]))
        batches+=len(rows)
        for _,row in rows:
            free=hidden-{x for pair in row for x in pair}
            stages=[[],[],[]]
            for x,y in row:
                if x in hidden:
                    x,y=y,x
                if y in hidden:
                    stages[0].append((x,y))
                else:
                    t=free.pop()
                    stages[0].append((x,t))
                    stages[1].append((y,t))
                    stages[2].append((x,t))
            for stage in stages:
                assert len({x//group for x,y in stage})==len({y for x,y in stage})==len(stage)
                for x,y in stage:
                    assert x not in hidden and y in hidden
                    swap(x,y)
    assert all(slots[perm[i]]==i for i in slots)
    return batches


def routing():
    tiny=Counter(route(p,2,2) for p in permutations(range(8)))
    report(test='all_permutations', size=8, total=sum(tiny.values()), batches=dict(tiny))
    for r in (3,7,17,60):
        k=16*r*r
        h=3*k
        assert Q(2*r,k-2)<Q(1,2)
        assert h//k==3
        assert h*(r+1)//(h//k) <= 2*(r+1)*k
        if r<=7:
            m=h*(r+1)
            p=tuple((j+m//2)%m for j in range(m))
            batches=route(p,r+1,h//k)
            assert batches<=4*r+4*k*(r+1)
        else:
            batches=None
        report(test='capacity', r=r, hidden=h, slots=h*(r+1),
               k=k, batch_count=batches, failure_bound=Q(2*r,k-2))
    assert Q(5,2)+Q(13,28)==Q(83,28)<3
    assert 5+Q(13,14)<6


if __name__=='__main__':
    for m in (4,5,6,8):
        spectral(m)
    for p in (1,2,3,4,5):
        local(p)
    routing()
