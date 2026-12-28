"""Deterministic checks for the local path comparison, interleavings and killed powers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product, combinations
import json
from math import factorial,log,prod,comb


def check_paths():
    for k in range(2,10):
        labels = list(range(k))
        loads = Counter()
        for i,j in combinations(labels,2):
            a=labels.copy()
            path=[*range(i,j),*range(j-2,i-1,-1)]
            for h in path:
                a[h],a[h+1]=a[h+1],a[h]
                loads[h]+=len(path)
            a[i],a[j]=a[j],a[i]
            assert a==labels
        assert max(loads.values())<=2*k**3
        assert ((k-2)/k*((log(k-1)+3)/(k-1))+(log(k)+3)/k**2<=(log(k)+3)/k)
        print(json.dumps(dict(test="transposition_path",k=k,max_load=max(loads.values()))))


def check_fiber():
    # Component labels are distinct sets of actual wires. Within one component,
    # even equal gates retain their prescribed order.
    words = [
        ((0,1,2),(0,1,2),(3,4,5),(3,4,6),(7,8,9)),
        ((0,1,2),(3,4,5),(6,7,8),(9,10,11),(0,2,1),(3,4,5),(3,6,9)),
        ((0,1,2),(3,4,5),(6,7,8),(9,10,11),(12,13,14),(15,16,17)),
        ((0,1,2),(0,2,1),(0,1,2),(0,1,2))]
    for word in words:
        k=len(word)
        color=list(range(k))
        for a,b in combinations(range(k),2):
            if not set(word[a]).isdisjoint(word[b]):
                earlier,later=sorted((color[a],color[b]))
                color=[earlier if c==later else c for c in color]
        groups={c:tuple(w for i,w in enumerate(word) if color[i]==c) for c in set(color)}
        def read(p):
            k=Counter()
            out=[]
            for a in p:
                c=color[a]
                out.append(groups[c][k[c]])
                k[c]+=1
            return tuple(out)
        hist=Counter()
        for p in permutations(range(k)):
            w=read(p)
            hist[w]+=1
            for j in range(k-1):
                q=list(p)
                q[j],q[j+1]=q[j+1],q[j]
                u=list(w)
                if color[p[j]]!=color[p[j+1]]:
                    assert set(u[j]).isdisjoint(u[j+1])
                    u[j],u[j+1]=u[j+1],u[j]
                assert read(q)==tuple(u)
        multi=prod(factorial(len(w)) for w in groups.values())
        assert len(hist)*multi==factorial(k) and set(hist.values())=={multi}
        print(json.dumps(dict(test="interleaving",k=k,groups=list(map(len,groups.values())),
                              multiplicity=multi,words=len(hist))))


def restriction():
    # A finite symmetric mixture of projections. Good classes have size 3,
    # and are joined to an omitted singleton by the other projection.
    states=range(7)
    a=[(0,1,2),(3,4,5),(6,)]
    b=[(0,3),(1,4,6),(2,5)]
    def transition(i,j):
        return Q(i==j,2)+sum(Q(1,4*len(c)) for c in a+b if i in c and j in c)
    t=[[transition(i,j) for j in states] for i in states]
    assert all(sum(row)==1 for row in t)
    def step(v,kill):
        return [sum(t[i][j]*v[j] for j in states) if i<6 or not kill else Q() for i in states]
    ntests=0
    for x in states:
        v=[Q(i==x) for i in states]
        u=v[:6]+[Q()]
        for time in range(12):
            assert all(y<=z for y,z in zip(u,v)) and sum(u)<=1
            w=step(u,True)
            s=sum(y*y for y in u)
            assert sum(y*y for y in w)<=sum(y*z for y,z in zip(u,w))<=s
            if s:
                e=0.0
                for c in a[:2]:
                    mass=sum(u[i]**2 for i in c)
                    e+=sum(float(u[i]**2)*log(3*u[i]**2/mass) for i in c if u[i])
                assert e+1e-12>=float(s)*log(3*s)
                ntests+=1
            u=w
            v=step(v,False)
    print(json.dumps(dict(test="killed_norm",states=7,nonzero=ntests,steps=12)))


def forests(n,b):
    support=[sum(1<<j for j in c) for c in combinations(range(n),3)]
    pairs=list(combinations(range(b),2))
    hist=Counter()
    for w in product(support,repeat=b):
        key=sum(1<<a for a,(i,j) in enumerate(pairs) if w[i]&w[j])
        hist[key]+=1
    valid=[]
    tails=Counter()
    for mask in range(1<<len(pairs)):
        comp=list(range(b))
        for a,(i,j) in enumerate(pairs):
            if mask>>a&1:
                old=comp[i]
                comp=[comp[j] if v==old else v for v in comp]
        counts=Counter(comp)
        rank=b-len(counts)
        assert prod(factorial(r) for r in counts.values())<=b**rank
        tails[rank]+=hist[mask]
        if rank==mask.bit_count():
            valid.append(mask)
    m=len(support)
    hit=Q(m-comb(n-3,3),m)
    assert hit<=Q(9,n)
    for mask in valid:
        num=sum(c for w,c in hist.items() if w&mask==mask)
        assert Q(num,m**b)==hit**mask.bit_count()
    for k in range(1,b):
        assert Q(sum(tails[i] for i in range(k,b)),m**b)<=comb(len(pairs),k)*hit**k
    print(json.dumps(dict(test="forest",width=n,chunk=b,words=m**b,forests=len(valid),rank=tails)))


if __name__=="__main__":
    check_paths()
    check_fiber()
    restriction()
    forests(6,4)
    forests(10,3)

