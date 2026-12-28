"""Exact boundary checks for the mate, slot polynomials and the two energies."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from collections import Counter
from math import prod
import json
from reduce import action, essential
def emit(**facts):
    print(json.dumps(facts,sort_keys=True),flush=True)

def dot(x,y):
    return 1-2*((x&y).bit_count()%2)
def J(x):
    return ((x & 5)<<1) | ((x & 10)>>1)

def matchings(letters):
    if not letters:
        yield []
        return
    for j in range(1,len(letters)):
        pair=(letters[0],letters[j])
        for tail in matchings(letters[1:j]+letters[j+1:]):
            yield [pair]+tail

def mates():
    vertices=range(16)
    cases=periodic=nonperiodic=0
    for s in range(1,16):
        assert J(J(s))==s and dot(J(s),s)==1
        L=[[i for i in vertices if dot(J(s),i)==a] for a in (1,-1)]
        assert list(map(len,L))==[8,8]
        m0=list(matchings([i for i in L[0] if i not in (0,s)]))
        m1=list(matchings(L[1]))
        assert (len(m0),len(m1))==(15,105)
        for A,B in product(m0,m1):
            pairs=[(0,s)]+A+B
            C={x:i for i,pair in enumerate(pairs) for x in pair}
            assert [v for v in range(1,16) if C[v]==C[0]]==[s]
            assert all((dot(J(s),v)<0)==(C[v]>=4) for v in vertices)
            per=all((x^y)==s for x,y in pairs)
            periodic+=per
            nonperiodic+=not per
            for mask in [0,1,7,15,51,127,255]:
                u=[1-2*((mask>>b)&1) for b in range(8)]
                g=[u[C[v]] for v in vertices]
                walsh=sum(y*dot(J(s),i) for i,y in enumerate(g))
                assert walsh==2*(sum(u[:4])-sum(u[4:]))
                cases+=1
    assert periodic==15 and nonperiodic==23610
    emit(exact_mates=cases,periodic=periodic,nonperiodic=nonperiodic)

def masses():
    cases=zero=0
    for mask in range(256):
        g=[1-2*((mask>>v)&1) for v in range(8)]
        F=[sum(y*dot(i,v) for v,y in enumerate(g)) for i in range(8)]
        assert sum(u*u for u in F)==64
        for l in range(4):
            for p in range(1<<l):
                sq=sum(x*x for x in F[p::1<<l])
                prodval=sum(g[v|a]*g[v|b]*dot(p,a^b) for v in range(0,8,1<<l)
                    for a,b in product(range(1<<l),repeat=2))
                assert sq*(1<<l)==prodval*8
                cases+=1
    # The mate is always {0,1}, mix across the two sides.
    for u in matchings(list(range(2,16))):
        pairs=[(0,1)]+u
        weights=[(dot(J(1),a)+dot(J(1),b))//2 for a,b in pairs]
        zero+=0 in weights
        g=[1-2*(i%3==0) for i in range(8)]
        assert 2*sum(w*f for w,f in zip(weights,g))==sum(
            g[i]*dot(J(1),x) for i,pair in enumerate(pairs) for x in pair)
    emit(prefix_identities=cases,pairings_with_zeros=zero)

def relabel(p):
    val={}
    return tuple(val.setdefault(v,len(val)) for v in p)

def lagrange(xy,t):
    return sum(y*prod(Q(t-u,x-u) for u,z in xy if u!=x) for x,y in xy)
def fall(n,r):
    return prod(range(n-r+1,n+1))
def polys():
    pols=slots=0
    d=4
    for l in range(1,d+1):
        for r in range(1,d+3):
            counts=Counter(relabel(p) for p in product(range(r),repeat=l))
            for p,c in counts.items():
                assert c==fall(r,len(set(p)))
        for p in set(relabel(q) for q in product(range(l),repeat=l)):
            a=len(set(p))
            grid=[(Q(1,r),Q(fall(r,a),r**l)) for r in range(2,d+3)]
            assert lagrange(grid,0)==(l==a)
            pols+=1
    def prob(m,r,p):
        c=Counter(p)
        return Q(prod(m-r*i for i in range(len(c)))*
                 prod(prod(r-j for j in range(1,i)) for i in c.values()),fall(m,len(p)))
    for m in range(4,11):
        for r in range(1,m+1):
            if m%r:continue
            for l in range(1,d+1):
                counts=Counter(relabel([x//r for x in z]) for z in permutations(range(m),l))
                total=fall(m,l)
                for p,c in counts.items():
                    assert Q(c,total)==prob(m,r,p)
                    slots+=1
    # Test extension to a nondivisor at L=8 from genuine larger tables.
    L=8
    for p in set(relabel(q) for q in product(range(d),repeat=d)):
        for r in range(1,9):
            def denom(m):
                return prod(1-Q(i,m) for i in range(d))
            start=(L+r-1)//r
            vals=[(Q(L,m),denom(m)*prob(m,r,p)) for m in range(start*r,(start+d+1)*r,r)]
            assert lagrange(vals,1)==prob(L,r,p)*denom(L)
            pols+=1
    emit(slot_probabilities=slots,interpolation_identities=pols)

def cuts():
    a,b,c,h=(0,2,3),(0,1,4),(1,0,4),(1,2,3)
    words=[((a,b,c,a,b),(h,b,c,b,h)),((b,c,a,b,h),(a,h,b,c,b))]
    for i,(l,r) in enumerate(words):
        assert action(l,5)==action(r,5)
        assert essential(l)==essential(r)==set(range(5))
        emit(cut=i,essential=sorted(essential(l)),action=action(l,5))

if __name__=="__main__":
    cuts()
    polys()
    masses()
    mates()
