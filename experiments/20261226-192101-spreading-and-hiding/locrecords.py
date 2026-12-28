"""Shared wire-name selectors, six-slot guards and short-node interpolation."""
from collections import Counter
import itertools as it
import math
from fractions import Fraction as Q
from colors import gate,emit,support
from critical import interp
def select():
    # Partial overlap of two ordered lists, all sizes up to three.
    cases=constraints=0
    n=8
    for m in (1,2,3):
        a=tuple(range(m))
        for t in (0,1,2,3):
            if m+t>4:continue
            for b in it.permutations(range(m+t),t):
                union=list(dict.fromkeys(a+b))
                d=len(union)
                for wants in it.product(range(2),repeat=m+t):
                    def good(x,c):
                        return ((x not in a or wants[a.index(x)]==c%2)
                            and (x not in b or wants[m+b.index(x)]==c//2%2))
                    options={x:[c for c in range(n) if good(x,c)] for x in union}
                    # Try first greedy, then backtracking when n is too small
                    # for the asymptotic greedy rule.
                    greedy=[]
                    for x in union:
                        left=[c for c in options[x] if c not in greedy]
                        if not left:break
                        greedy.append(left[0])
                    trial=[p for p in it.permutations(range(n),d) if all(good(x,c) for x,c in zip(union,p))]
                    assert trial
                    if d<=n//4:assert tuple(greedy)==trial[0]
                    else:assert len(set(trial[0]))==d
                    hits=sum(p==trial[0] for p in it.permutations(range(n),d))
                    assert hits==1
                    # extra retention probability (n)_d / n^(m+t)
                    assert Q(hits,math.perm(n,d))*Q(math.perm(n,d),n**(m+t))==Q(1,n**(m+t))
                    constraints+=1
                cases+=1
    emit(check="all bit constraints in small overlapping selectors",width=n,list_choices=cases,
         bit_patterns=constraints)
def commute(a,b):
    return a[2] not in b[:2] and b[2] not in a[:2]
def canonical(w):
    # Independent trace invariant. Retain the multiset and the ordered words on
    # every two distinct noncommuting letters.
    types=sorted(set(w))
    positions={g:[] for g in types}
    for i,g in enumerate(w):positions[g].append(i)
    order=[]
    for a,b in it.combinations(types,2):
        if not commute(a,b):order.append((a,b,tuple(g for g in w if g==a or g==b)))
    return tuple(sorted(Counter(w).items())),tuple(order)
def remove(w,guards=()):
    cnt=Counter(w)
    labels={a for a,r in cnt.items() if r==2 and all(set(a).isdisjoint(b) for b in w+guards if a!=b)
            and a not in guards}
    return len(labels),tuple(a for a in w if a not in labels)
def regular(full,lo,hi):
    return min(len(support(full[i:i+6])) for i in range(lo-5,hi))>=17
def tests():
    # Two literal neighbors and a 30-letter middle block with six raw slots at each end.
    b=30
    lo=12
    hi=lo+b
    N=hi+12
    letters=[gate(3*i,3*i+1,3*i+2) for i in range(N)]
    q=gate(250,251,252)
    count=Counter()
    for r,s in ((18,24),(20,28),(22,35)):
        for t in (None,11,14,18,22,32,41):
            x=letters.copy()
            x[s]=x[r]
            if t is not None:
                if t in (r,s) or t+1 in (r,s):continue
                h,j=x[t],x[t+1]
                x[t+1]=gate(h[2],j[1],j[2])
                assert not commute(h,x[t+1])
            x=tuple(x)
            assert regular(x,lo,hi)
            def expose(z):
                y=z[lo+6:hi-6]
                cnt,res=remove(y,z[lo-6:lo+6]+z[hi-6:hi+6])
                assert cnt==1
                return cnt,res
            hidden=list(x)
            hidden[s]=hidden[r]=q
            assert expose(x)==expose(tuple(hidden))
            assert regular(tuple(hidden),lo,hi)
            # Adjacent interchanges preserving every directed dependency.
            # Choose all six possible cut offsets and permute a whole six-slot
            # piece crossing either boundary. Inside, also exchange a commuting
            # pair in each internal piece, including the hidden copies.
            for off in range(6):
                starts=list(range(off,N-5,6))
                for i in starts:
                    if not (i<lo<i+6 or i<hi<i+6):continue
                    internal=[h for h in starts if lo<=h and h+6<=hi]
                    base=list(x)
                    for h in internal:
                        for k in range(h,h+5):
                            if commute(base[k],base[k+1]):
                                base[k],base[k+1]=base[k+1],base[k]
                    assert canonical(base[lo:hi])==canonical(x[lo:hi])
                    old=canonical(x[i:i+6])
                    for u in it.permutations(x[i:i+6]):
                        if canonical(u)!=old:continue
                        y=base.copy()
                        y[i:i+6]=u
                        original=remove(tuple(y[lo:hi]))
                        cnt,rest=expose(x)
                        view=list(x)
                        view[i:i+6]=u
                        visible=tuple(view[lo:lo+6])+rest+tuple(view[hi-6:hi])
                        cc,res=remove(visible)
                        assert cc+cnt==original[0]
                        # Every chosen word has the same isolated pair at fixed
                        # complementary names, no other equal pair is inserted.
                        assert canonical(res)==canonical(original[1])
                        count["compatible_crossings"]+=1
                        if t is not None:count["with_dependency"]+=1
                        if base!=list(x):count["internal_reorders"]+=1
            count["records"]+=1
    # Failure at a second repeated wire.
    x=letters.copy()
    x[24]=x[23]
    assert not regular(x,lo,hi)
    emit(check="all boundary-piece orders on selected raw neighbors, actual gates",**count)
def interpolation():
    cases=terms=0
    for q in range(2,20):
        for h in (0,1,4,50,1800,10**9):
            c=interp(list(range(q)),-h)
            assert sum(map(abs,c))<=Q(12*(h+q),q)**(q-1)
            for d in range(q):
                assert sum(x*j**d for j,x in enumerate(c))==(-h)**d
                terms+=1
            cases+=1
    emit(check="consecutive-node weights",parameters=cases,moments=terms)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    select()
    interpolation()
    tests()
