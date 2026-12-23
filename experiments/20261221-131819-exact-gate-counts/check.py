"""Deterministic controls for the gate-count projection proof."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb
import json
import sys


def report(**items):
    print(json.dumps(items,sort_keys=True,default=str),flush=True)


def gate(x,i,j):
    assert len({x,i,j})==3
    return (min(x,i),max(x,i),j)


def table(n,word):
    a=list(range(1<<n))
    for x,i,j in reversed(word):
        mask=(1<<x)|(1<<i)
        a=[s^(1<<j) if s&mask==mask else s for s in a]
    return tuple(a)


def moves(n):
    d=n*comb(n-1,2)
    for typ in (1,2):
        pairs=Counter()
        relays=defaultdict(set)
        left=Counter()
        right=Counter()
        for x,i,j,h in permutations(range(n),4):
            if typ==1:
                b,c,a,u=gate(x,j,h),gate(x,i,h),gate(x,i,j),gate(x,j,i)
            else:
                b,c,a,u=gate(x,i,j),gate(x,i,h),gate(x,j,h),gate(x,h,j)
            assert table(n,[a,b,a])==table(n,[b,c])==table(n,[u,c,u])
            pairs[b,c]+=1
            relays[b].add(a)
            left[a,b,a]+=1
            right[u,c,u]+=1
        assert left==right and set(left.values())=={1} and len(left)==2*d*(n-3)
        assert set(pairs.values())=={typ}
        assert len(relays)==d and {len(v) for v in relays.values()}=={2*(n-3)}
        report(test="native_relays",n=n,kind=typ,d=d,edges=len(pairs),
               triples=len(left),state_checks=len(left)*(1<<n))


def compositions(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for rest in compositions(n-i,k-1):
                yield (i,)+rest


def planting(d,s):
    lo,hi,cnt=Q(d),Q(0),0
    for v in compositions(s,d):
        mass=Q(d*sum(c*(c-1) for c in v),s*(s-1))
        lo,hi,cnt=min(lo,mass),max(hi,mass),cnt+1
        assert mass>=Q(s-d,s-1)>=Q(1,2)
    assert cnt==comb(s+d-1,d-1)
    report(test="plant",d=d,s=s,profiles=cnt,min_ratio=lo,max_ratio=hi)


def projection():
    # Three-wire case checks the projection identities only. The two
    # relay templates have four distinct wires and are tested separately.
    n=3
    letters=[gate(a,b,c) for (a,b) in combinations(range(n),2)
             for c in range(n) if c not in (a,b)]
    tables={w:table(n,w) for w in product(letters,repeat=4)}
    words=list(product(letters,repeat=8))
    full=[table(3,w) for w in words]
    def groups(inside):
        cells=defaultdict(list)
        for i,w in enumerate(words):
            key=tuple(tables[w[j:j+4]] for j in inside),tuple(
                x for j,x in enumerate(w) if not any(k<=j<k+4 for k in inside))
            cells[key].append(i)
        for c in cells.values():
            assert len({full[j] for j in c})==1
        return list(cells.values())
    def apply(cells,f):
        g=[0]*len(words)
        for cell in cells:
            value=sum(f[i] for i in cell)/len(cell)
            for i in cell:
                g[i]=value
        return g
    def loss(f,g):
        return sum((x-y)**2 for x,y in zip(f,g))
    one,two,both=groups([0]),groups([4]),groups([0,4])
    constant=groups([])  # singleton partition, for checking product preservation
    assert len(constant)==len(words)
    expo=defaultdict(list)
    for j,w in enumerate(words):
        expo[w[:4]].append(j)
    profiles=list(compositions(8,3))
    lookup=[tuple(w.count(t) for t in letters) for w in words]
    vectors=[tuple(int(v==p) for v in profiles) for p in profiles]
    vectors.extend([tuple(1 for _ in profiles),tuple(i*i%13 for i in range(len(profiles)))])
    for vec in vectors:
        mapping=dict(zip(profiles,map(Q,vec)))
        f=[mapping[v] for v in lookup]
        g=apply(one,f)
        h=apply(two,g)
        assert h==apply(both,f)==apply(one,apply(two,f))
        assert loss(f,g)+loss(g,h)==loss(f,h)
        assert 2*loss(f,apply(expo.values(),f))>=loss(f,apply([range(len(f))],f))
        vals={}
        for i,w in enumerate(words):
            key=w[:4],tuple(sorted(w[4:]))
            assert vals.setdefault(key,g[i])==g[i]
    report(test="projections",n=3,length=8,words=len(words),vectors=len(vectors),
           single_cells=len(one),double_cells=len(both))


def centers(w):
    # Reverse the actual finite schedule. Holds have w times one start's weight.
    total=Counter()
    weight=0
    for s in product(range(w+1),repeat=w):
        seen=set()
        c=[]
        for j in reversed(s):
            if j:
                if j not in seen:
                    c.append(j)
                seen.update(range(j-3,j+4))
        assert all(abs(a-b)>=4 for a,b in combinations(c,2))
        u=w**s.count(0)
        weight+=u
        total.update({j:u for j in c})
    assert weight==(2*w)**w
    for j in range(1,w+1):
        h=min(j+3,w)-max(j-3,1)+1
        assert Q(total[j],weight)==(1-(1-Q(h,2*w))**w)/h
    report(test="last_centers",w=w,schedules=(w+1)**w)


def moments(d):
    def dot(u,v):
        return sum(a*b for a,b in zip(u,v))
    def apply(A,x):
        return [dot(row,x) for row in A]
    def centered(x):
        return [t-Q(sum(x),d) for t in x]
    def add(x,y,t=1):
        return [a+t*b for a,b in zip(x,y)]
    a=centered([i*i for i in range(d)])
    objects=[]
    v=centered([i%2 for i in range(d)])
    objects.append([[x*y for x in v] for y in v])
    objects.append([[int(i==j)-Q(1,d) for j in range(d)] for i in range(d)])
    objects.append(add_matrix(objects[0],objects[1]))
    objects.append([[Q(0)]*d for i in range(d)])
    tests=0
    cross=0
    settings=0
    for A in objects:
        diag=[A[j][j] for j in range(d)]
        mean_diag=sum(diag)/d
        frob=sum(dot(row,row) for row in A)
        def eval_poly(x):
            return dot(x,a)+dot(x,apply(A,x))
        outputs=[]
        for s in range(5):
            r=centered([j+int(j==s%d) for j in range(d)])
            g=add(add(a,apply(A,r),2),centered(diag),2)
            scores=[]
            for draws in product(range(d),repeat=s):
                counts=centered([draws.count(i) for i in range(d)])
                scores.append(eval_poly(add(r,counts,2)))
            mu=sum(scores)/len(scores)
            variance=sum((x-mu)**2 for x in scores)/len(scores)
            assert mu==eval_poly(r)+4*s*mean_diag
            assert variance==Q(4*s,d)*dot(g,g)+Q(64*comb(s,2),d*d)*frob
            outputs.append((mu,s,g,r))
            tests+=len(scores)
            settings+=1
        for (m1,s1,g1,r1),(m2,s2,g2,r2) in product(outputs,repeat=2):
            diff=add(r1,r2,-1)
            assert m1-m2==dot(add(g1,g2),diff)/2-2*dot(centered(diag),diff)+4*(s1-s2)*mean_diag
            cross+=1
    report(test="moments",d=d,draws=tests,formula_cases=settings,comparisons=cross)


def add_matrix(A,B):
    return [[x-2*y for x,y in zip(u,v)] for u,v in zip(A,B)]


if __name__=="__main__":
    report(test="metadata",version=sys.version.split()[0],seed=None,
           base_commit="2fd03c2d382715024983f6dbe1bc3a86f889259d")
    for n in (4,5,6,7,8,9):
        moves(n)
    for d,s in ((2,3),(3,5),(3,7),(4,7),(5,9),(6,11),(7,13)):
        planting(d,s)
    for w in range(1,7):
        centers(w)
    projection()
    for d in (3,4,5):
        moments(d)
