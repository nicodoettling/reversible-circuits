"""Exact three-record posterior with one symmetric slot report."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm
from functools import lru_cache
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    from check_native import rec, emit


def experiment(t):
    # Letter 0 is disjoint from letter 1, so its slot can vary at one record.
    m=5
    words=list(product(range(3),repeat=m))
    f4=defaultdict(list)
    for x in product(range(3),repeat=4):
        f4[tuple(x.count(i)%2 for i in range(3))].append(x)
    s=lcm(*(len(g) for g in f4.values()))
    den=2*(m-3)*s
    rows={}
    fibers=defaultdict(list)
    plus=defaultdict(list)
    one=Counter()
    for x in words:
        fibers[rec(x)].append(x)
        if x[2]==0:
            plus[rec(x)].append(x)
        row=Counter({x:den//2})
        for i in range(m-3):
            block=f4[tuple(x[i:i+4].count(a)%2 for a in range(3))]
            for u in block:
                row[x[:i]+u+x[i+4:]]+=s//len(block)
        rows[x]=row
        for y,k in row.items():
            one[rec(x),rec(y)]+=k
    assert all(one[b,a]==h for (a,b),h in one.items())
    pairs=0
    mixed=0
    for (a,b),j in one.items():
        w=F(j,len(fibers[a])*len(fibers[b]))
        total=sum(w for p in fibers[a] for q in fibers[b] if p[2]==0 and q[2]==0)
        assert total==j*F(len(plus[a]),len(fibers[a]))*F(len(plus[b]),len(fibers[b]))
        pairs+=1
        mixed+=0<total<j
    emit("prior",lag=t, supported=pairs, mixed=mixed)
    for y in ((0,2,1,0,1),(2,0,2,1,2),(1,0,0,1,2)):
        c=rec(y)
        pc={x:int(rec(x)==c) for x in words}
        for _ in range(t):
            pc={x:sum(pc[z]*v for z,v in rows[x].items()) for x in words}
        totals=Counter()
        yes=Counter()
        for (a,b),j in one.items():
            q=F(j,den*len(fibers[a]))
            for p in fibers[a]:
                for z in fibers[b]:
                    v=F(pc[p],len(fibers[c])*den**t)*q/len(fibers[b])
                    if p[2]==0 and z[2]==0:
                        yes[a,b]+=v
                    totals[a,b]+=v
        assert sum(totals.values())==1
        different=0
        informative=0
        for (a,b),j in one.items():
            if not (yes[a,b]+yes[b,a]):
                continue
            g,h=F(len(plus[a]),len(fibers[a])),F(len(plus[b]),len(fibers[b]))
            p,q=(F(sum(pc[x] for x in plus[w]),len(plus[w])*den**t) for w in (a,b))
            om=(yes[a,b]+yes[b,a])/2
            assert om==F(j,2*den*len(fibers[c]))*g*h*(p+q)
            theta=yes[a,b]/(2*om)
            assert theta==p/(p+q)
            pure=totals[a,b]/(totals[a,b]+totals[b,a])
            different+=pure!=theta
            informative+=theta!=F(1,2)
        emit("posterior",lag=t, representative=y, yes_mass=sum(yes.values()),
             changed=different,nonhalf=informative)


def extensions(w,slot=None):
    pred=[]
    last={}
    for i,gate in enumerate(w):
        pred.append(sum(1<<j for j in {last[a] for a in gate if a in last}))
        for a in gate:
            last[a]=i
    @lru_cache(None)
    def count(done):
        i=done.bit_count()
        if i==len(w):
            return 1
        return sum(count(done|(1<<j)) for j,g in enumerate(w)
                   if not (1<<j)&done and pred[j]&done==pred[j] and
                   (i!=slot or g[2]==99))
    return count(0)


def seal():
    a,b,c,d=(0,1,2),(3,4,5),(6,7,8),(9,10,11)
    u,v,h=(12,13,2),(12,13,5),(12,13,99)
    for i,L in enumerate(([a,b,u,v],[a,b,b,a,u,v],[u,v,a,b,v,u])):
        for j,R in enumerate(([c,d,c],[h,d,c,a],[a,b,c,h])):
            w=L+[h,h]+R
            count=extensions(w,len(L))
            assert count==extensions(L+[h])*extensions([h]+R)
            assert count>0
            emit("position",left=i,right=j,full=extensions(w),restricted=count)


if __name__=="__main__":
    for t in (0,1,4):
        experiment(t)
    seal()
