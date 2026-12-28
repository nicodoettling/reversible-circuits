"""Exact functionality checks for an ordinary alphabet of bits and colors.

No group-based security assumptions enter these checks. Color is an openly
readable residue. Adjusted coordinates complement the even bit and negate
its color. A refill shuffles and adds three free colors, balancing the last.
"""
import itertools as it
import json
from collections import Counter,defaultdict

def emit(**row):
    print(json.dumps(row),flush=True)

def adjust(w,j,m):
    return tuple((1-x,(-a)%m) if (i+j)%2 else (x,a)
                 for i,(x,a) in enumerate(w))

def label(w,m):
    return sum(x for x,a in w),sum(a for x,a in w)%m

def translation(w,m):
    return sum((-1)**i*x for i,(x,a) in enumerate(w)),sum((-1)**i*a for i,(x,a) in enumerate(w))%m

def window(m):
    D=list(it.product(range(2),range(m)))
    classes=defaultdict(set)
    for w in it.product(D,repeat=4):classes[translation(w,m)].add(w)
    multiplicities=Counter()
    for start in range(2):
        for key,words in classes.items():
            W={adjust(w,start,m) for w in words}
            k,t=label(next(iter(W)),m)
            assert all(label(w,m)==(k,t) for w in W)
            assert len(W)==[1,4,6,4,1][k]*m**3
            # One word for every order of bits and every total, plus a
            # direct multiplicity calculation for all remaining roots.
            for bits in {tuple(a for a,x in z) for z in W}:
                z=next(z for z in sorted(W) if tuple(b for b,x in z)==bits)
                C=Counter()
                for perm in it.permutations(z):
                    for add in it.product(range(m),repeat=3):
                        r=add+(-sum(add)%m,)
                        out=tuple((a,(b+x)%m) for (a,b),x in zip(perm,r))
                        C[out]+=1
                assert set(C)==W and len(set(C.values()))==1
                multiplicities[next(iter(C.values()))]+=1
            for z in W:
                assert adjust(z,start,m) in words
                assert sum(1 for _ in it.permutations(z))==24
    emit(check="ordered windows, both phases",colors=m,classes=len(classes),
         words=len(D)**4,multiplicities=multiplicities)

def coverage(m,N):
    starts=tuple(range(N-3))
    counts=Counter()
    # enumerate cover by start sets, checking prefix values and sampled growth
    # directly at each single start
    for b in range(1<<len(starts)):
        used={x for j in starts if b>>j&1 for x in range(j,j+3)}
        covered=len(used)==N-1
        counts[covered]+=1
        if b==(1<<len(starts))-1:assert covered
    def sums(x):
        return tuple(it.accumulate(x,lambda a,b:(a+b)%m))
    checked=0
    for w in it.product(range(m),repeat=N):
        current=sums(w)
        for i in starts:
            C=Counter()
            for a in it.product(range(m),repeat=3):
                new=w[:i]+a+((sum(w[i:i+4])-sum(a))%m,)+w[i+4:]
                final=sums(new)
                assert current[:i]+current[i+3:]==final[:i]+final[i+3:]
                C[final[i:i+3]]+=1
                checked+=1
            assert len(C)==m**3 and set(C.values())=={1}
    emit(check="three overwritten prefixes",colors=m,length=N,
         overwritten=counts[True],incomplete=counts[False],transitions=checked)

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    for p in (2,3,4):window(p)
    for n in (4,5,6,8):coverage(3,n)
