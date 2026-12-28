"""Exact controls for dyadic paths, pad coupling and the small local masks."""
import collections
import itertools
import math
import json
from fractions import Fraction as Q
import functools

# The isolated-label argument uses only supports. These triples realize
# repeated letters, a chain of conflicts and distinct commuting names.
supports=[{0,1,2},{2,3,4},{4,5,6},{7,8,9},{10,11,12}]
def disjoint(x,y):
    return not supports[x]&supports[y]
def pairs(w):
    return itertools.combinations(range(len(w)),2)
def split(w):
    nodes=collections.defaultdict(list)
    depth=[0]*len(w)
    def visit(a,b,h):
        for i in range(a,b):
            if depth[i]<h:continue
            if all(j==i or disjoint(w[i],w[j]) for j in range(a,b)):
                nodes[a,b].append(i)
            else:
                depth[i]+=1
        if b>a+1:
            m=(a+b)//2
            visit(a,m,h+1)
            visit(m,b,h+1)
    visit(0,len(w),0)
    return dict(nodes),sum(depth)
def key(w):
    nodes,d=split(w)
    return tuple(sorted((u,tuple(v),tuple(sorted(w[i] for i in v))) for u,v in nodes.items()))
def rep(w):
    counter=0
    def visit(a,b):
        nonlocal counter
        used=set()
        for x in w[a:b]:
            counter+=len(used&supports[x])
            used.update(supports[x])
        if b>a+1:
            m=(a+b)//2
            visit(a,m)
            visit(m,b)
    visit(0,len(w))
    return counter
def switch(w,i):
    assert disjoint(w[i],w[i+1])
    return w[:i]+(w[i+1],w[i])+w[i+2:]


def dyad(b):
    visits=collections.Counter()
    words=collections.Counter()
    paths=0
    for w in itertools.product(range(len(supports)),repeat=b):
        groups,d=split(w)
        assert d<=2*rep(w)
        record=key(w)
        words[record]+=1
        for node,indices in groups.items():
            for i,j in itertools.combinations(indices,2):
                paths+=1
                u=w
                for direction,steps in enumerate([range(i,j),range(j-2,i-1,-1)]):
                    for step in steps:
                        current,_=split(u)
                        labels=[w[t] for t in indices]
                        assert set(labels)=={u[k] for k in current[node]}
                        assert j in current[node]
                        visits[node,u,step,direction]+=1
                        assert visits[node,u,step,direction]<=(node[1]-node[0])*len(indices)
                        u=switch(u,step)
                assert key(u)==record
                assert u==w[:i]+(w[j],)+w[i+1:j]+(w[i],)+w[j+1:]
    for record,k in words.items():
        assert k==math.prod(math.factorial(len(s)) for _,s,_ in record)
    print(json.dumps(dict(kind="dyadic",length=b,words=sum(words.values()),classes=len(words),
                          paths=paths,steps=sum(visits.values()),largest_visits=max(visits.values()))),flush=True)

# Product on three wires, right factor first.
def action(w):
    table=[]
    for x in range(8):
        for t in reversed(w):
            mask=7^(1<<t)
            if (x&mask)==mask:x^=1<<t
        table.append(x)
    return tuple(table)
by=collections.defaultdict(list)
for w in itertools.product(range(3),repeat=4):
    by[action(w)].append(w)
lookup={w:(c,j) for c in by.values() for j,w in enumerate(c)}
@functools.lru_cache(maxsize=131072)
def update(w,r):
    i,a=r
    if i<0:return w
    c,j=lookup[w[i:i+4]]
    return w[:i]+c[(j+a)%len(c)]+w[i+4:]
def apply(w,steps):
    for p in steps:w=update(w,p)
    return w

def pad_test(M,z,prefix):
    starts=M-3
    # Drawn from the support of the same-program coupling. Cyclic shifts
    # here are fixed test fixtures. The identities must hold for every table.
    options=[(-1,0)]+[(s,t) for s in range(starts) for t in (1,3)]
    before=tuple(i%3 for i in range(z))
    after=tuple(2-i%3 for i in range(M-z-4))
    mids=max(by.values(),key=len)
    cases=paths=cross=0
    for schedule in itertools.product(options,repeat=prefix):
        left,right=z,z+4
        external=[]
        interior=[]
        cut=[]
        for i,k in schedule:
            if i<0:continue
            if i+4<=z or i>=z+4:cut.append((i,k))
            if i+4<=left or i>=right:external.append((i,k))
            else:
                interior.append((i,k))
                left=min(left,i)
                right=max(right,i+4)
        line=before+mids[0]+after
        benchmark=apply(line,cut)
        if external and interior:cross+=1
        first=None
        for v in mids:
            word=before+v+after
            g=apply(word,external)
            if first is None:first=g
            assert g[:z]==first[:z] and g[z+4:]==first[z+4:]
            assert action(g[z:z+4])==action(first[z:z+4])
            for s in [None]+interior:
                if s is not None:g=update(g,s)
                assert g[:left]==benchmark[:left] and g[right:]==benchmark[right:]
                paths+=1
            assert g==apply(word,schedule)
            # Pull back a future singleton using a private sequence of permutations.
            suffix=((z,2),(0,1),(M-4,2))
            y=apply(g,suffix)
            h=apply(y,tuple((i,-k) for i,k in reversed(suffix)))
            assert h==g and action(y)==action(word)
            assert h[:left]==benchmark[:left] and h[right:]==benchmark[right:]
            cases+=1
    print(json.dumps(dict(kind="coupling",n=3,M=M,insertion=z,prefix=prefix,laws=len(mids),
                          schedules=len(options)**prefix,simulations=cases,mixed=cross,vertices=paths)),flush=True)

def masks():
    count=retained=shapes=0
    for M,r in [(13,3),(29,4),(33,8),(65,8),(89,11)]:
        slot={}
        for i in range((M-1)//4):
            for j in range(1+4*i,5+4*i):
                slot[j]=(i*r)//((M-1)//4)
        for start in range(M-3):
            for bits in range(1,16):
                D={start+i for i in range(4) if bits>>i&1}
                excluded={slot[j] for j in range(max(1,min(D)-3),min(M,max(D)+4))}
                assert len(excluded)<=4
                for g in range(r):
                    # On the kept event no difference could have been erased.
                    visible={j for j in D if slot.get(j)!=g}
                    if visible:
                        hidden={slot[j] for j in range(max(1,min(visible)-3),min(M,max(visible)+4))}
                        if g not in hidden:
                            assert D==visible
                            retained+=1
                    if g not in excluded:
                        assert D==visible
                        assert all(slot.get(j)!=g for j in range(start,start+4))
                    count+=1
    for n,r in [(9,3),(13,5),(21,6)]:
        for d in (1,2):
            trials=collections.Counter()
            for a in itertools.permutations(range(n),d):
                parts={j%r for j in a}
                if len(parts)==1:trials[parts.pop()]+=1
            for g in range(r):
                length=len(range(g,n,r))
                p=Q(math.perm(length,d),math.perm(n,d))
                assert p==Q(trials[g],math.perm(n,d)) and p>=Q(1,8*r*r)
                for s in range(1,r+1):
                    for allowed in itertools.combinations(range(r),s):
                        if g in allowed:
                            assert p/(8*r*r*p)*s/combination(r-1,s-1)==Q(r,8*r*r*combination(r,s))
                            shapes+=1
    print(json.dumps(dict(kind="active window",trials=count,retained=retained,weights=shapes)))
combination=math.comb
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    for b in (4,5,6,7):dyad(b)
    for M,z,t in ((9,0,3),(10,6,3),(12,4,3),(14,3,3),(17,6,3)):pad_test(M,z,t)
    masks()

