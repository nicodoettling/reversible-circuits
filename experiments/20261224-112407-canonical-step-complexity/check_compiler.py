"""Enumeration for the two-width insertion and recovery of marked stages."""
from collections import Counter
from fractions import Fraction as F
import itertools as it
import json


def log(**fields):
    print(json.dumps(fields,sort_keys=True))


# Three positive Toffolis. Control order is immaterial.
def image(word):
    outputs=[]
    for i in range(8):
        v=i
        for g in word[::-1]:
            if (v|(1<<g))==7:
                v^=1<<g
        outputs.append(v)
    return tuple(outputs)


def slide(word,p):
    assert word[p-1] is not None
    a,b,c=word[p-1:p+2]
    assert b==c
    return word[:p-1]+(b,c,a)+word[p+2:]


def cancellation():
    n=0
    for m in (1,2,4,5):
        for W in it.product(range(3),repeat=m):
            w=W+W[::-1]
            for j in range(m):
                for p in range(m+j-1,2*j,-1):
                    q=slide(w,p)
                    assert image(w)==image(q)
                    w=q
                    n+=1
                assert w[2*j]==w[2*j+1]
    log(case="compiler inverse",slides=n)


def extraction(M,h):
    stages=Counter()
    released=Counter()
    failed=0
    for word in it.product(range(3),repeat=M):
        rec=tuple((p,word[p]) for p in range(0,M-1,2) if word[p]==word[p+1])[:h]
        if len(rec)<h:
            failed+=1
            q=((word[0]+1)%3,)+word[1:]
            assert image(q)!=image(word)
            continue
        fixed={p+i for p,_ in rec for i in (0,1)}
        suffix=tuple(g for i,g in enumerate(word) if i not in fixed)
        assert image(suffix)==image(word)
        x=word
        s=0
        def verify():
            key=(rec,s,x)
            stages[key]+=1
            assert tuple(g for i,g in enumerate(x) if i not in fixed)==suffix
            assert image(x)==image(word)
        verify()
        for j,(p,_) in enumerate(rec):
            for i in range(p,2*j,-1):
                q=slide(x,i)
                assert i in fixed and i+1 in fixed and i-1 not in fixed
                k=min(i-1,M-4)
                assert image(q[k:k+4])==image(x[k:k+4])
                fixed.remove(i+1)
                fixed.add(i-1)
                x=q
                s+=1
                verify()
        assert fixed==set(range(2*h))
        assert x[2*h:]==suffix
        released[rec]+=1
    assert max(stages.values())==1 and sum(released.values())+failed==3**M
    log(case="extract",M=M,pairs=h,stages=len(stages),records=len(released),fallback=failed)


def outer():
    # Abstract all Boolean truth tables on up to three inputs, with a work
    # selector and pattern. Paths in the toy model are within one product.
    for k in (0,1,2,3):
        count=0
        for truth in it.product([0,1],repeat=2**k):
            for z in range(4):
                support={(i,w,x,s,t,source) for i in range(4) for x in range(2**k)
                         for w,s,t,source in it.product([0,1],repeat=4)
                         if i==z and truth[x] and w==0 and s==t==source==1}
                assert len(support)==sum(truth)
                assert all(row[0]==z for row in support)
                count+=1
        log(case="controls",inputs=k,patterns=4,cases=count)
    checks=0
    for i,j in it.combinations_with_replacement(range(13),2):
        a,b=F(j,12),F(i,12)
        for t in (a,b):
            base=(a+b)/2
            success=t*(1-base)+(t*base+(1-t)*(1-base))/2
            if t==b:
                success=1-success
            assert success==F(1,2)+(a-b)/4
            checks+=1
    log(case="comparison",cases=checks)


if __name__=="__main__":
    cancellation()
    for M,h in [(4,2),(5,1),(7,2),(9,2)]:
        extraction(M,h)
    outer()
