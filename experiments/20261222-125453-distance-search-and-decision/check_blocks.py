"""Exact tensor comparisons, commuting extraction and the overlap inequality."""
from itertools import product
from fractions import Fraction as Q
from math import comb
from check_transfer import add, avg, identity, mm, power, projection, psd, quad
from check import emit, gate, apply


def tensor(A,B):
    return [[x*y for x in row for y in row2] for row in A for row2 in B]


def comparisons():
    # W=4, M=8: two disjoint four-position windows plus three joins.
    # Here each slot block has an abstract 2- or 3-state alphabet.
    for n in (2,3):
        dim=n*n
        I=identity(n)
        P=projection([tuple(range(n))])
        joins=[projection([(i,i+1)]+[(r,) for r in range(dim) if r not in (i,i+1)])
               for i in range(3)]
        full=avg([identity(dim),avg([tensor(P,I),tensor(I,P)]+joins)])
        A=avg([I,P])
        for t in (1,2,4,8):
            S=power(A,t)
            L=tensor(S,S)
            assert L==mm(tensor(S,I),tensor(I,S))
            psd(add(quad(full),quad(L),5*t,-1))
            psd(add(quad(avg([tensor(A,I),tensor(I,A)])),quad(L),2*t,-1))
            emit("tensor bound", states=dim, steps=t, full_windows=5, constant=5*t)


def extraction(word, chunk):
    selected=[]
    for base in range(0,len(word)-chunk+1,chunk):
        possible=[(i,j) for i in range(base,base+chunk)
                  for j in range(i+1,base+chunk)
                  if word[i]==word[j] and
                  all(set(word[i]).isdisjoint(b) for b in word[i+1:j])]
        if possible:
            selected.append(possible[0])
    x=list(word)
    moves=0
    # Bringing a pair forward only permutes positions to its left.
    for z,(i,j) in enumerate(selected):
        for k in range(j-1,i,-1):
            assert set(x[k]).isdisjoint(x[k+1])
            x[k],x[k+1]=x[k+1],x[k]
            moves+=1
        assert x[i]==x[i+1]
        for k in range(i-1,2*z-1,-1):
            x[k:k+3]=[x[k+1],x[k+2],x[k]]
            moves+=1
    r=len(selected)
    assert all(x[2*i]==x[2*i+1] for i in range(r))
    gone={i for pair in selected for i in pair}
    assert [g for i,g in enumerate(word) if i not in gone]==x[2*r:]
    assert moves<=r*(len(word)+chunk)
    if r:
        assert all(apply(x[2*r:],v)==apply(word,v) for v in range(64))
    return r,moves


def chunk_checks():
    A=(gate(0,1,2),gate(3,4,5),gate(1,2,3))
    for k,W in ((3,6),(4,8),(5,7)):
        counts=[0]*(1+W//k)
        steps=0
        for word in product(A,repeat=W):
            r,moves=extraction(word,k)
            counts[r]+=1
            steps+=moves
        emit("chunk extraction", chunk=k, slots=W, words=3**W,
             by_number_of_pairs=counts, legal_moves=steps)
    for n in (6,12,24,64,100,1000):
        d=n*comb(n-1,2)
        p=Q(comb(n-3,3),comb(n,3))
        first=sum(Q(n-t-1,d)*p**t for t in range(n-1))
        pair_cost=Q(comb(comb(n,2),2),d*d)
        # Cases with no intervening letters alone contribute (n-1)/d.
        assert first-pair_cost>0
        emit("two-term inclusion-exclusion", width=n, valid=True)


def overlap():
    hist=[v for v in product(range(5),repeat=3) if sum(v)==4]
    checks=0
    for p,q in product(hist,repeat=2):
        o=sum(min(x,y) for x,y in zip(p,q))
        for f in product(range(2),repeat=3):
            assert sum((x-y)*b for x,y,b in zip(p,q,f))<=4-o
            checks+=1
    emit("overlap coverage", laws=len(hist), estimates=checks)


def dominating_coordinate():
    from math import prod
    hist=[v for v in product(range(5),repeat=3) if sum(v)==4]
    for m in range(1,5):
        cases=0
        for p,q in product(hist,repeat=2):
            h=[min(x,y) for x,y in zip(p,q)]
            rest=[x-y for x,y in zip(p,h)]
            resid=0
            for z in product(range(3),repeat=m):
                true=prod(p[i] for i in z)
                lost=prod(rest[i] for i in z)
                resid+=lost
                exact=lost
                bound=lost
                for j,i in enumerate(z):
                    tail=prod(p[v] for v in z[j+1:])
                    exact+=prod(rest[v] for v in z[:j])*h[i]*tail
                    bound+=prod(p[v] for v in z[:j])*q[i]*tail
                assert true==exact<=bound
                cases+=1
            assert resid==(4-sum(h))**m
        emit("first common coordinate", blocks=m, law_pairs=len(hist)**2,
             pointwise_comparisons=cases)


def mask_sum(row,mask):
    return sum((x for j,x in enumerate(row) if (mask>>j)&1),Q(0))


def reachable(Ps,S,r):
    n=len(Ps[0])
    rows=[]
    for x in range(n):
        live={x} if not S>>x&1 else set()
        for unused in range(r):
            live={z for y in live for p in Ps for z in range(n)
                  if p[y][z] and not S>>z&1}
        rows.append(sum(1<<j for j in live))
    return rows


def cover_table(H,rows):
    # For each retained left set of a root, exactly its neighbors
    # must be deleted on the right. Kernels H describe both branches.
    n=len(H)
    values=[[mask_sum(row,M) for M in range(1<<n)] for row in H]
    nb=[]
    for M in range(1<<n):
        N=0
        for i in range(n):
            if M>>i&1:
                N|=rows[i]
        nb.append(N)
    return [[min(1-values[i][M]+values[j][N] for M,N in enumerate(nb))
             for j in range(n)] for i in range(n)]


def heat_cost(Ps,K,s):
    from math import sqrt, log
    n=len(K)
    costs=[0.0]*n
    A=identity(n)
    for i in range(s+1):
        F=[[sqrt(v) for v in row] for row in A]
        for P in Ps:
            C=mm(P,F)
            for x in range(n):
                costs[x]+=sum((v-w)**2 for v,w in zip(F[x],C[x]))/(s+1)
        if i<s:
            A=mm(K,A)
    assert sum(costs)/n <= 2*len(Ps)*log(n)/(s+1)+1e-12
    for P in Ps:
        for i,j in product(range(n),repeat=2):
            if P[i][j]:
                delta=sum(abs(x-y) for x,y in zip(A[i],A[j]))/2
                assert float(delta) <= sqrt(costs[i])+sqrt(costs[j])+1e-12
    return A


def overlap_table(H):
    return [[sum(map(min,a,b)) for b in H] for a in H]


def surviving():
    n=4
    first=projection([(0,1),(2,3)])
    for name,second in [("path",projection([(0,),(1,2),(3,)])),
                        ("two components",projection([(0,1),(2,),(3,)]))]:
        Ps=[first,second]
        K=avg([identity(n),avg(Ps)])
        for s in (1,8,96):
            A=heat_cost(Ps,K,s)
            # Directly enumerate the fewest state deletions that keep every
            # surviving r-step path within epsilon in terminal TV.
            tv=add([[Q(1)]*n for unused in range(n)],overlap_table(A),1,-1)
            for r in (1,2):
                eps=Q(1,4)
                good=[]
                reach=[reachable(Ps,S,r) for S in range(1<<n)]
                for S,rows in enumerate(reach):
                    if all(tv[x][z]<=eps for x,row in enumerate(rows)
                           for z in range(n) if row>>z&1):
                        good.append(S)
                budget=min(u.bit_count() for u in good)
                allowed=[row for i,row in enumerate(reach) if i.bit_count()<=budget]
                assert budget<n
                tested=0
                for h in (0,1,3):
                    H=power(K,h)
                    lower=overlap_table(H)
                    upper=overlap_table(mm(H,A))
                    costs=[cover_table(H,row) for row in allowed]
                    for planting in product(range(n),repeat=n):
                        def mean(D):
                            return sum(D[i][j] for i,j in enumerate(planting))/n
                        b=min(map(mean,costs))
                        assert mean(lower)-Q(budget,n)<=b<=mean(upper)/(1-eps)
                        tested+=1
                emit("surviving connections", geometry=name, s=s, r=r, h=[0,1,3],
                     epsilon=str(eps), forbidden_words=budget, cases=tested)


if __name__=="__main__":
    comparisons()
    chunk_checks()
    overlap()
    dominating_coordinate()
    surviving()
