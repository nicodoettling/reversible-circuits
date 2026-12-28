"""Audit disjoint interleaving and split points on sparse words."""
from itertools import product,combinations,chain
from sparse import trace,connected,words,forms,emit
from pairs import alphabet
from criterion import groups
from collections import Counter

def components(w,S):
    v=set(S)
    while v:
        a={min(v)}
        v-=a
        pool=set(w[min(a)])
        while True:
            b={i for i in v if not pool.isdisjoint(w[i])}
            if not b:break
            v-=b; a.update(b);pool.update(chain.from_iterable(w[i] for i in b))
        yield tuple(sorted(a))

def rank(w,S):
    return sum(2*len(C)+1-len(set(chain.from_iterable(w[i] for i in C))) for C in components(w,S))

def split(w,b):
    v=[tuple(range(i,min(i+b,len(w)))) for i in range(0,len(w),b)]
    H=set()
    for I in v:
        for G in components(w,I):
            if rank(w,G)>=2:H.update(G)
    g=list(components(w,range(len(w))))
    S=sorted(i for G in g if H.intersection(G) for i in G)
    fillers={G[0] for G in g if len(G)==1}
    choices=[min(fillers.intersection(I)) for I in v if fillers.intersection(I)]
    if len(choices)<len(S):return None
    t=list(w)
    tag=list(range(len(w)))
    for i,j in zip(S,choices):
        t[i],t[j]=t[j],t[i]
        tag[i],tag[j]=tag[j],tag[i]
    for G in g:
        assert [tag.index(i) for i in G]==sorted(tag.index(i) for i in G)
    assert all(rank(t,G)<=1 for I in v for G in components(t,I))
    assert trace(t)==trace(w)
    s=max(chain.from_iterable(w))+1
    assert forms(w,s)==forms(t,s)
    assert sum(a!=b for a,b in zip(w,t))==2*len(S)
    return tuple(t),len(S)

def cuts():
    c=Counter();fail=Counter()
    for m in range(2,5):
        for r in range(min(4,2*m-2)+1):
            for w in words(m,m-1+r):
                if not connected(w):continue
                c[m,r]+=1
                if all(rank(w,range(j))>1 or rank(w,range(j,m))>1 for j in range(m+1)):
                    assert r>=4
                    fail[m,r]+=1
    emit(test="two_part_cut",sizes=[[m,r,x,fail[m,r]]for (m,r),x in sorted(c.items())])

def toy():
    c=Counter();out={}
    for w in product(alphabet,repeat=6):
        z=split(w,2)
        if z is None:c["insufficient"]+=1;continue
        t,k=z;c["moved" if k else "unchanged"]+=1
        key=tuple(forms(t[i:i+2],15) for i in (0,2,4))
        assert out.setdefault(key,trace(w))==trace(w)
    emit(test="toy",counts=dict(c),product_keys=len(out))
    seen=Counter()
    for G,_ in groups():
        for g in G:
            for w in g:
                b=len(w)
                fixed=w+tuple((11+3*i,12+3*i,13+3*i) for i in range(b*b))
                t,k=split(fixed,b)
                assert k==b;seen[b]+=1
    emit(test="exceptional_groups_with_fillers",counts=dict(seen))

if __name__=="__main__":cuts();toy()
