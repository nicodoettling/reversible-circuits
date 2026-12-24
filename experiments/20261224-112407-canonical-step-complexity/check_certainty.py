"""Check bounded interleavings and exact local edits by target tags."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
import json
from check_roots import Heat, emit


def g(t,a=0,b=1):
    return min(a,b),max(a,b),t


def tag(t=0):
    return g(t,20,21)


def doublet(a):
    return [a,a]


def encode(word):
    L = []
    for i in range(len(word)+1):
        a,b = word[i-1][2] if i>0 else 0, word[i][2] if i<len(word) else 0
        L.extend(doublet(tag(a))+16*[tag()]+doublet(tag(b)))
        if i<len(word):
            L.append(word[i])
    return L+7*[tag()]


def same(u,v):
    # The test letters may use gaps in their wire indices.
    assert len(u)==len(v)
    wires = sorted(set(sum(u+v,())))
    z = {x:i for i,x in enumerate(wires)}
    def act(a,w):
        for i,j,k in reversed(w):
            a ^= ((a>>z[i]) & (a>>z[j]) & 1)<<z[k]
        return a
    assert all(act(a,u)==act(a,v) for a in range(1<<len(z)))


def counts(letters,lo,hi):
    # Exact recursion over downsets of the wire precedence poset.
    # Record the maximum inversion distance across all linear extensions.
    n=len(letters)
    chains={}
    deps=[]
    for j,u in enumerate(letters):
        req=0
        for a in u:
            if a in chains:
                req|=1<<chains[a]
            chains[a]=j
        deps.append(req)

    @lru_cache(None)
    def rec(setbits):
        if setbits==0:
            return 1,0
        k=n-setbits.bit_count()
        count=0
        maxinv=0
        pending=setbits
        while pending:
            b=pending&-pending
            j=b.bit_length()-1
            pending-=b
            if setbits&deps[j]:
                continue
            assert k==j or lo<=k<hi and lo<=j<hi
            ext,inv=rec(setbits^b)
            count+=ext
            maxinv=max(maxinv,inv+(setbits&(b-1)).bit_count())
        assert count>0
        return count,maxinv
    ans=rec((1<<n)-1)
    rec.cache_clear()
    return ans


def check(old,new,left,right):
    same(old,new)
    prefix=left+old+right
    result=left+new+right
    start=len(left)*21
    end=start+104
    x=encode(prefix)
    final=encode(result)
    maxext=0
    mx=0
    steps=0
    memo={}

    def observe():
        nonlocal maxext,mx
        s=tuple(x)
        if s not in memo:
            memo[s]=counts(s,start,end)
        count,inv=memo[s]
        maxext=max(maxext,count)
        mx=max(mx,inv)
        assert inv<=406

    def change(j,newletters):
        nonlocal steps
        if newletters==x[j:j+len(newletters)]:
            return
        assert 2<=len(newletters)<=4
        same(tuple(x[j:j+len(newletters)]),tuple(newletters))
        x[j:j+len(newletters)]=newletters
        steps+=1
        observe()

    observe()
    assert maxext==1
    for b in (start,end-20):
        for i,u in enumerate(old+new):
            change(b+2+2*i,doublet(tag(u[2])))
    flips=[]
    for j in range(3):
        for h in range(10):
            # j+1 data items stand in front of this pair.
            idx=start+20+20*j+j+1+2*h
            for _ in range(j+1):
                assert x[idx]==x[idx+1] and x[idx][0]==20
                flips.append((idx-1,x[idx-1:idx+2]))
                change(idx-1,x[idx:idx+2]+[x[idx-1]])
                idx-=1
    assert x[end-24:end-20]==old
    change(end-24,new)
    for idx,_ in reversed(flips):
        change(idx,[x[idx+2]]+x[idx:idx+2])
    for j in range(3):
        b=start+21+j*21
        for i in range(10):
            change(b+2*i,final[b+2*i:b+2*i+2])
    for b in (start+18,end-20):
        change(b,final[b:b+2])
    for b in (start,end-20):
        for j in range(1,9):
            change(b+2*j,final[b+2*j:b+2*j+2])
    assert x==final and memo[tuple(x)]==(1,0)
    emit("bounded orders", old=old,new=new,left=len(left),right=len(right),
         steps=steps, distinct_words=len(memo), largest_fiber=maxext, max_swaps=mx)


def odds():
    h=Heat(3,5)
    y=(1,2,0,0,1)
    for t in (0,1,2,5,11):
        p=h.power({z:int(z==y) for z in h.words},t)
        zero=positive=0
        minimum=F(1)
        for x,j in h.lookup:
            block=h.lookup[x,j]
            forced=F(sum(p[z] for z in block),len(block))
            if forced==0:
                assert not p[x]
                continue
            theta=p[x]/(p[x]+forced)
            if theta==0:
                zero+=1
            else:
                positive+=1
                minimum=min(minimum,theta,1-theta)
        mass=sum(F(sum(p[z] for z in h.lookup[x,j]),len(h.lookup[x,j]))
                 for x,j in h.lookup if p[x]==0)/(h.w*h.den**t)
        assert mass<=F(1,2**t)
        emit("marked support", lag=t, impossible=zero, positive=positive,
             least_posterior=minimum, forced_only_mass=mass)


if __name__=="__main__":
    a,b,c,d=map(g,(2,3,4,5))
    u,v=g(8,6,7),g(11,9,10)
    check([a,b,c,d],[d,c,b,a],[],[])
    check([a,a,c,c],[u,u,v,v],[b],[d])
    check([a,a,a,a],[u,v,u,v],[b,c],[])
    check([a,b,b,c],[a,c,u,u],[],[d])
    odds()
