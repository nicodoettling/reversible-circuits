"""Audit small sections with a forced entrance and exit and a mobile disjoint occurrence."""
from itertools import combinations,permutations
from collections import Counter
from native import letter,polynomial,newlayout,commute,emit

def section(a,q):
    f=newlayout()
    active=[f() for _ in range(a)]
    r,v=f(),f()
    z,p,t,w=[[f() for _ in range(q)] for _ in range(4)]
    S=[letter(h,r,f()) for h in z]
    V=[letter(v,h,f()) for h in t]
    L=[];R=[]
    assert q<=a<=q*q
    for i,x in enumerate(active):
        k=i%q;j=(k+i//q)%q
        L.append(letter(x,z[k],p[j]))
        R.append(letter(t[k],x,w[j]))
    return tuple(S+L),tuple(R+V),active,letter(f(),f(),f())

def reachability(gates):
    reach=[set() for _ in gates]
    for i,g in enumerate(gates):
        for j,h in enumerate(gates[:i]):
            if not commute(g,h):reach[i].update({j}|reach[j])
    assert all(0 in r for r in reach[1:]) and len(reach[-1])==len(gates)-1

def rank_pass(base,limit):
    good=[];cnt=0
    for s in range(1,limit+1):
        for u in combinations(base,s):
            cnt+=1
            q=set().union(*u)
            assert len(q)>=2*s
            if s<4:good.append((q,2*s+2))
    return cnt,good

def test(a,q,project=False):
    L,R,U,X=section(a,q)
    total,groups=rank_pass(L+R,4)
    seen=0;good=[]
    for S in combinations(U,3):
        seen+=1
        if all(len(x.union(S))>=m for x,m in groups):good.append(S)
    # Fresh gate reading the exit and a gate writing the entry.
    entry=next(iter(set(L[0][1:]) & set(L[1][1:]))) if q>1 else L[0][1]
    core=()
    if good:
        for S in good[:6]:
            candidate=tuple(core)+(letter(*S),)
            if all(len(set().union(*u,S))>=2*len(u)+2
                   for k in range(1,4) for u in combinations(L+R+core,k)):
                core=candidate
    word=L+core+R
    reachability((letter(entry,500,501),)+word+(letter(502,R[-1][0],503),))
    counts=Counter()
    if project:
        for g in combinations(word,3):
            identical={}
            for w in permutations(g+(X,)):
                u=tuple(x for x in w if x!=X)
                label=tuple((a,b) for a,b in combinations(g,2) if not commute(a,b) and u.index(a)<u.index(b))
                v=tuple(sorted(polynomial(w).items()))
                item=identical.setdefault(v,(label,Counter()))
                assert item[0]==label
                item[1][w.index(X)]+=1
            for label,freq in identical.values():
                assert len(freq)==4 and len(set(freq.values()))==1
                counts["products"]+=1
                counts["simultaneous_order_changes"]+=int(freq[0]>1)
            counts["triples"]+=1
    emit(active=a,q=q,helpers=len(L)+len(R),subsets=total,triple_candidates=seen,
         legal_supports=len(good),inserted=len(core),projection=counts)

if __name__=="__main__":
    for a,q in [(1,1),(3,2),(4,2),(6,3),(8,4),(9,3),(12,4),(16,4),(20,6)]:
        test(a,q,a<=9)
