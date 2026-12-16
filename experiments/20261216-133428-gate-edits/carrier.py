"""Finite audits of the path comparison for the uniform endpoint law."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from check import emit, evaluate, identities


def conj(t,x):
    a,b=t
    return tuple(sorted(b if v==a else a if v==b else v for v in x))


def cross(t,S):
    return int((t[0] in S)!=(t[1] in S))


def blank(x,t):
    return x==t or not set(x).intersection(t)


@lru_cache(None)
def forward(S,x,t):
    assert cross(x,S)
    if blank(x,t):
        return [(t,x,0,F(1))]
    if cross(t,S):
        return [(conj(x,t),x,-4,F(1))]
    return [(t,conj(t,x),1,F(1,2)),(conj(x,t),x,1,F(1,2))]


@lru_cache(None)
def backward(S,u,z):
    assert cross(z,S)
    if blank(u,z):
        return [(z,u,F(1))]
    if cross(u,S):
        return [(z,conj(z,u),F(1))]
    return [(conj(u,z),u,F(3,4)),(z,conj(z,u),F(1,4))]


def local(n):
    E=list(combinations(range(n),2))
    hits=Counter()
    for size in range(1,n):
        S=frozenset(range(size))
        C=[e for e in E if cross(e,S)]
        for t in E:
            marginal=Counter()
            for x in C:
                f=forward(S,x,t)
                assert sum(p for _,_,_,p in f)==1
                for u,z,b,p in f:
                    assert evaluate(n,(x,t))==evaluate(n,(u,z))
                    [(q,)]=[(q,) for y,a,q in backward(S,u,z) if (y,a)==(x,t)]
                    assert p/q<=F(2,3)**b
                    marginal[z]+=p
                    hits[b]+=1
            assert marginal==Counter(C)
        for u,z in product(E,C):
            assert sum(q for _,_,q in backward(S,u,z))==1
            for y,a,q in backward(S,u,z):
                assert any((v,r)==(u,z) for v,r,_,_ in forward(S,y,a))
    emit('local_reverse',n=n,scores=dict(hits))


def paths(S,x,w):
    if not w:
        yield (),x,0,F(1),F(1),0
        return
    t=w[0]
    for u,z,b,p in forward(S,x,t):
        q=next(q for y,a,q in backward(S,u,z) if (y,a)==(x,t))
        for out,y,r,f,h,lo in paths(S,z,w[1:]):
            yield (u,)+out,y,b+r,p*f,q*h,min(0,b+lo)


def passage(n,a,k):
    S=frozenset(range(a))
    E=list(combinations(range(n),2))
    C=[e for e in E if cross(e,S)]
    arrivals=Counter()
    count=retained=failures=0
    for w in product(E,repeat=k):
        for x in C:
            for v,z,b,p,q,lo in paths(S,x,w):
                count+=1
                assert p/q<=F(2,3)**b
                assert evaluate(n,(x,)+w)==evaluate(n,v+(z,))
                if lo<0:
                    failures+=1
                    continue
                retained+=1
                arrivals[v,z]+=p*F(3,2)**b
    assert max(arrivals.values())<=1
    emit('passage',n=n,a=a,k=k,tests=count,retained=retained,rejected=failures,
         max_reweighted_column=str(max(arrivals.values())))


def success(n,a,w):
    S=frozenset(range(a))
    C=[e for e in combinations(range(n),2) if cross(e,S)]
    k=len(w)
    total=Counter()
    for x in C:
        total[x,0]=F(1,len(C))
    # Whole-list scores first, allowing negative prefixes.
    for t in w:
        nxt=Counter()
        for (x,r),mass in total.items():
            for _,z,b,p in forward(S,x,t):
                nxt[z,r+b]+=mass*p
        total=nxt
    mean=sum(r*p for (_,r),p in total.items())
    whole=sum(p for (_,r),p in total.items() if 2*n*r>=k)
    assert mean>=F(k,n) and whole>=F(1,2*n)
    # Backward dynamic program: need the minimum not to dip below
    # zero relative to each random starting gap. Track actual scores.
    best=0
    total=Counter()
    for t in reversed(w):
        nxt=Counter()
        if not total:
            total.update({(x,0,0):F(1) for x in C})
        bycolor=defaultdict(list)
        for (x,r,lo),p in total.items():
            bycolor[x].append((r,lo,p))
        for x in C:
            for _,z,b,p in forward(S,x,t):
                for r,lo,q in bycolor[z]:
                    nxt[x,b+r,min(0,b+lo)]+=p*q
        total=nxt
        best+=sum(p for (_,r,lo),p in total.items() if lo>=0 and 2*n*r>=k)
    assert best/len(C)>=whole
    accept=best/(k*len(C))
    assert accept>=F(1,2*k*n)
    return mean,whole,accept


def deficient():
    n,a=4,2
    S=frozenset(range(a))
    internal=[e for e in combinations(range(n),2) if not cross(e,S)]
    C=[e for e in combinations(range(n),2) if cross(e,S)]
    for k,j in [(33,1),(65,2)]:
        trials=0
        minimum=F(1)
        w0=[internal[i%2] for i in range(k)]
        for loc in range(k):
            w=w0.copy()
            for i in range(j):
                w[(loc+i*7)%k]=C[(loc+i)%len(C)]
            assert 16*n*sum(cross(e,S) for e in w)<k*a
            mean,_,prob=success(n,a,w)
            minimum=min(minimum,prob)
            trials+=1
        emit('deficient',n=n,a=a,k=k,words=trials,min_success=str(minimum),
             theoretical=str(F(1,2*k*n)))


def encounters(n,w):
    # All choices of two independent paths starting together.
    active=Counter({(i,i,False):1 for i in range(n)})
    for t in w:
        out=Counter()
        for (a,b,div),p in active.items():
            A=t if a in t else (a,)
            B=t if b in t else (b,)
            for x,y in product(A,B):
                out[x,y,div or x!=y]+=p*(4//(len(A)*len(B)))
        active=out
    meet=F(sum(p for (x,y,div),p in active.items() if x==y and div),n*4**len(w))
    # Independently calculate passage collision total.
    flow=Counter()
    mass=0
    for j,t in enumerate(w):
        mass=2*(mass+flow[t])
        nextflow=Counter({t:2<<j})
        for x,p in flow.items():
            nextflow[x]+=p
            nextflow[conj(t,x)]+=p
        flow=nextflow
    mass=F(mass,1<<len(w))
    assert mass>=meet
    return meet,mass


def collisions():
    for n,k in [(3,6),(4,4)]:
        E=list(combinations(range(n),2))
        data=Counter(encounters(n,w) for w in product(E,repeat=k))
        emit('recollision',n=n,k=k,words=sum(data.values()),
             zero_passage=sum(c for (_,m),c in data.items() if not m),
             min_passage=str(min(m for _,m in data)))
    for n in (3,4,8):
        k=256*n*n.bit_length()
        for w in [[(0,1)]*k,[tuple(sorted((i%n,(i+1)%n))) for i in range(k)]]:
            meet,mass=encounters(n,w)
            assert mass>=meet>=F(1,2*n**3)
            emit('long_collision',n=n,k=k,distinct=len(set(w)),meet=float(meet),
                 average_success=float(mass/comb(k,2)))


def adaptive():
    # A short doubly stochastic operation depending on the marked cut.
    # This tests the sweep interface for each frozen orientation and
    # hold string. It need not have the growth guarantee at small k.
    for n,m,t in [(3,4,3),(4,4,3),(4,6,2)]:
        words=identities(n,m)
        checks=0
        for tape in product(range(n+2),repeat=t):
            outputs=set()
            for w in words:
                seq=list(w)
                marked=set()
                j=0
                for b in tape:
                    if b<n:
                        marked.add(b)
                        continue
                    shift=(sum(v+1 for v in marked)+len(marked)**2)%(m-j)
                    for i in reversed(range(j,j+shift)):
                        x,y=seq[i],seq[i+1]
                        seq[i:i+2]=[y,conj(y,x)]
                    x,y=seq[j][::1 if b==n else -1]
                    if x not in marked and y in marked:
                        marked.add(x)
                    elif x in marked and y not in marked:
                        marked.remove(x)
                        marked.add(y)
                    j+=1
                outputs.add(tuple(seq))
                checks+=1
            assert outputs==words
        emit('adaptive',n=n,m=m,t=t,rows=checks)


if __name__=='__main__':
    for n in range(2,11):
        local(n)
    for n,a,k in [(3,1,6),(4,1,4),(4,2,4)]:
        passage(n,a,k)
    deficient()
    collisions()
    adaptive()
