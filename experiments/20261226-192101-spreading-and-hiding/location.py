"""Exact checks for the single first-start color. Deterministic."""
from fractions import Fraction as Q
import itertools as it
import math
from collections import Counter
import json
from erasure import eye,linear,product,mult,projects,norm
from records import action,blocks,minus,psd
from colors import gate,table,support,emit
from bias import steps

def power(D,t):
    X=eye(len(D))
    for _ in range(t):
        X=product(X,D)
    return X

def position():
    words=list(it.product(range(3),repeat=5))
    cells=blocks(map(action,words))
    groups=[[(w[:i],action(w[i:i+4]),w[i+4:]) for w in words] for i in range(2)]
    checks=zero=positive=0
    for cell in cells:
        n=len(cell)
        I=eye(n)
        L=[projects(blocks([g[i] for i in cell])) for g in groups]
        K=linear((Q(1,2),I),*[(Q(1,4),U) for U in L])
        D=[linear((Q(1,2),I),(Q(1,2),U)) for U in L]
        assert linear(*[(Q(1,2),U) for U in D])==K
        for t in (0,1,5):
            H=power(K,t)
            cond=[product(R,H) for R in D]
            assert linear(*[(Q(1,2),B) for B in cond])==product(K,H)
            for R in D:
                g=minus(product(R,H),product(H,K))
                if any(norm(row) for row in g):positive+=1
                else:zero+=1
                for l in (1,2,4):
                    lhs=minus(product(power(R,l),H),product(H,power(K,l)))
                    rhs=linear(*[(1,mult(power(R,j),g,power(K,l-1-j))) for j in range(l)])
                    assert lhs==rhs
                    checks+=1
    assert positive
    emit(check="first scheduled location contrast and opposite-side telescoping",
         width=3,length=5,words=len(words),identities=checks,nonzero=positive,zero=zero)
def six():
    words=list(it.product(range(3),repeat=6))
    cells=blocks(map(action,words))
    groups=[[(w[:i],action(w[i:i+4]),w[i+4:]) for w in words] for i in range(3)]
    counts=Counter()
    for cell in cells:
        n=len(cell)
        I=eye(n)
        L=[projects(blocks([g[i] for i in cell])) for g in groups]
        B=linear(*[(Q(1,3),U) for U in L])
        assert all(product(P,P)==P for P in L)
        unseen=set(range(n))
        components=[]
        while unseen:
            first=unseen.pop()
            comp={first}
            todo=[first]
            while todo:
                u=todo.pop()
                for v in range(n):
                    if v in unseen and B[u][v]>0:
                        comp.add(v)
                        unseen.remove(v)
                        todo.append(v)
            components.append(comp)
        J=projects(components)
        assert all(mult(J,P)==J for P in L)
        psd(B)
        for c in (1,2,4,8,16,32,64,128,256):
            try:
                psd(linear((1,I),(-1,B),(-Q(1,c),minus(I,J))))
                counts[c]+=len(components)
                break
            except AssertionError:pass
        else:raise AssertionError
    emit(check="six-slot local Poincare comparison by rational elimination",
         width=3,length=6,words=len(words),product_classes=len(cells),components_by_inverse_gap_bound=counts)
def partition(n):
    def extend(prefix):
        if len(prefix)==n:
            if min(Counter(prefix).values())>=2:
                yield prefix
            return
        for i in range(2+max(prefix,default=-1)):
            yield from extend(prefix+(i,))
    yield from extend(())
def pairings(m):
    # For identity words label targets first. Include all distinct control pairs.
    # No cyclic or reversal symmetry is assumed and both orders of fresh controls work.
    for t,p in it.product(partition(m),repeat=2):
        nt=max(t)+1
        np=max(p)+1
        if nt+2*np<6:continue
        def extend(pairs,w):
            k=len(pairs)
            if w+2*(np-k)<6:return
            if k==np:
                yield tuple(pairs[j]+(z,) for j,z in zip(p,t))
                return
            forbidden={x for x,y in zip(t,p) if y==k}
            for a,b in it.combinations(range(w+2),2):
                if a>w or b==w+1 and a!=w:continue
                if a in forbidden or b in forbidden or (a,b) in pairs:continue
                yield from extend(pairs+[(a,b)],max(w,b+1))
        yield from extend([],nt)
def can_collect(word):
    # Strip a pair after bringing it adjacent by commutations along a linear arc.
    if not word:return True
    for i,j in it.combinations(range(len(word)),2):
        a,b,c=word[i]
        if word[i]!=word[j]:continue
        if all(z not in (a,b) and c not in (x,y) for x,y,z in word[i+1:j]):
            if can_collect(word[:i]+word[i+1:j]+word[j+1:]):return True
    return False
def identity():
    for m in (4,5,6):
        trials=0
        counts=Counter()
        for w in pairings(m):
            trials+=1
            if table(w)!=table((),support(w)):continue
            assert can_collect(w)
            counts[len(support(w))]+=1
        emit(check="complete linear-order identity patterns using at least six names",
             length=m,tries=trials,collectable_by_width=counts)
def outside():
    # Two independent external controls and targets. Allow up to two
    # arbitrary essential pairs and targets on the three essential names.
    # This boundary test fixes the essential dimension only.
    for m in (5,6):
        trials=hits=0
        parts=[x for x in it.product(range(3),repeat=m)
                if min(x.count(0),x.count(1))>=2 and 2 in x]
        idx=[[(3,4)],[(5,6)],[(0,1),(0,2),(1,2)]]
        tags=[[7],[8],[0,1,2]]
        initial=table((),range(9))
        # One externally targeted internal command has no companion to cancel
        # it when outside controls are set to zero.
        for pcs,ts in it.product(parts,repeat=2):
            options=[[(a,b,t) for a,b in idx[p] for t in tags[j] if t not in (a,b)]
                     for p,j in zip(pcs,ts)]
            for w in it.product(*options):
                trials+=1
                restricted=tuple(g for g in w if g[0]<3 and g[2]<3)
                want=table(restricted,range(9))
                if want==initial:continue
                if table(w,range(9))!=want:continue
                assert all((p==2)==(j==2) for p,j in zip(pcs,ts))
                assert all(k%2==0 for (a,b,t),k in Counter(w).items() if t>=3)
                hits+=1
        emit(check="all placements with three essential and six inessential names in two disjoint pairs and targets",
             length=m,placements=trials,nonidentity_matches=hits)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    position()
    six()
    identity()
    outside()
