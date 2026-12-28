"""Independent checks for residual reduced products at lengths 5 through 9."""
from functools import lru_cache
from collections import Counter
import json
from itertools import combinations
import sys

@lru_cache(maxsize=32)
def variables(n):
    ones=(1<<(1<<n))-1
    return tuple((ones//((1<<(1<<i))+1))<<(1<<i) for i in range(n))

def action(word,n):
    x=list(variables(n))
    for t,i,j in reversed(word):
        x[t]^=x[i]&x[j]
    return tuple(x)

def names(word):
    return {i for g in word for i in g}

def essential(word):
    n=max(names(word))+1
    x=variables(n)
    out=action(word,n)
    delta=[a^b for a,b in zip(x,out)]
    return {i for i in range(n) if delta[i] or
            any((d^(d<<(1<<i)))&x[i] for d in delta)}

def same(a,b):
    if a==b:return True
    n=max(names(a+b))+1
    return action(a,n)==action(b,n)

def compressed(w):
    # Deleting one of the returned pairs is an abbreviation for sliding it to the reserve.
    if len(w)<=3:return w
    for i,g in enumerate(w):
        for j in range(i+1,len(w)):
            if w[j]!=g:continue
            u=w[i+1:j]
            if j-i<=4 and same((g,)+u,u+(g,)):
                return compressed(w[:i]+u+w[j+1:])
    # Try all reorderings of each local product when direct removals fail.
    if len(w)==7:
        for i in range(4):
            u=w[i:i+4]
            for j,g in enumerate(u):
                v=u[:j]+u[j+1:]
                for z in [(g,)+v,v+(g,)]:
                    a=w[:i]+z+w[i+4:]
                    if u!=z and same(u,z):
                        for l in range(6):
                            if a[l]==a[l+1]:
                                return compressed(a[:l]+a[l+2:])
    return w

def classify(w,e):
    if not e:return 'identity'
    if len(w)==5:return 'five'
    pure=tuple(g for g in w if set(g)<=e)
    other=tuple(g for g in w if set(g).isdisjoint(e))
    if len(pure)+len(other)==len(w) and other and same(other,()):
        if len(other)==5:return 'separate relay'
        if len(other)==8:return 'separate eight'
        if len(other)==6 and len(pure)==1:return 'separate six'
    if len(w)==7:
        if len(e)==3:
            for t in sorted(e):
                g=(t,*sorted(e-{t}))
                if same(w,(g,)):return 'single gate'
        if len(compressed(w))<=3:return 'remove pairs'
        v=(w[1],w[0])+w[2:]
        if same(w[:2],v[:2]) and len(compressed(v))<=3:return 'swap then remove pairs'
    return 'unclassified'

def read(filename):
    seen=0
    counts=Counter()
    for line in open(filename):
        row=json.loads(line)
        if 'g' not in row:
            assert row['survivors']==seen
            assert row['offset']==0 and row['stride']==1
            return counts
        w=tuple(map(tuple,row['g']))
        assert all(t not in (i,j) and i<j for t,i,j in w)
        e=essential(w)
        assert sum(1<<j for j in e)==row['essential_mask']
        assert len(names(w)-e)==row['free']
        kind=classify(w,e)
        if kind=='unclassified':print(w,e,file=sys.stderr)
        counts[kind]+=1
        seen+=1
    assert False,'missing final count'
if __name__=="__main__":
    for f in sys.argv[1:]:
        c=read(f)
        print(json.dumps(dict(file=f,classification=c),sort_keys=True),flush=True)
