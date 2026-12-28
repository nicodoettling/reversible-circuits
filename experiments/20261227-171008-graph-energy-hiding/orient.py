"""Exact integer checks on the graph of orientations.
No optimization or logarithm routines are invoked.
"""
from itertools import combinations,product,permutations
from collections import Counter
from math import prod,factorial
from sparse import emit

def cubic(n,edges=()):
    """
    Degree-fill in increasing vertex order. Extend only to larger vertices.
    """
    d=Counter(i for e in edges for i in e)
    i=next((x for x in range(n) if d[x]<3),n)
    if i==n:
        yield edges
        return
    for new in combinations([a for a in range(i+1,n) if d[a]<3],3-d[i]):
        yield from cubic(n,edges+tuple((i,q) for q in new))

def rename(edges,p):
    return tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in edges))

def weight(S,H):
    k=len(S)
    ans=H**k
    if k>=2:
        ans+=sum((H-abs(i-j))*H**(k-2) for i,j in combinations(S,2))
    if k==3:ans+=2*(H-max(S)+min(S))
    return ans

def local():
    for H,shifts in ((5,(0,1,2)),(41,(0,16,32)),(64,(0,16,32))):
        for k in range(4):
            for S in combinations(shifts,k):
                total=0
                for a in product(*(range(v,v+H) for v in S)):
                    total+=prod(factorial(z) for z in Counter(a).values())
                assert total==weight(S,H)
                emit(test="local",H=H,offsets=S,placements=H**k,literal_count=total)

def test(n,edges):
    H=1024*n
    m=len(edges)
    cut=max(sum(bits[i]!=bits[j] for i,j in edges) for bits in product(range(2),repeat=n))
    assigned=Counter()
    slots=[]
    for i,j in edges:
        slots.append((16*assigned[i],16*assigned[j]))
        assigned[i]+=1;assigned[j]+=1
    assert min(assigned.values())==max(assigned.values())==3
    best,count,volume,topS=0,0,0,0
    for a in product([0,1],repeat=m):
        S=[[] for _ in range(n)]
        for pair,weights,y in zip(edges,slots,a):S[pair[y]].append(weights[y])
        J=sum(len(v)*(len(v)-1)//2 for v in S)
        assert J==m-sum(len(v) in (1,2) for v in S)
        W=prod(weight(v,H) for v in S)
        assert H**m<=W<2*H**m
        # (1+1/H)^(J-1/4) < W/H^m < (1+1/H)^(J+1/4)
        l=4*J-1;h=l+2
        if l>=0:assert W**4*H**l>(H+1)**l*H**(4*m)
        assert W**4*H**h<(H+1)**h*H**(4*m)
        if W>best:best,count,topS=W,1,J
        elif W==best:
            assert J==topS
            count+=1
        volume+=W
    assert topS==cut
    emit(test="orientation",n=n,graph=edges,H=H,orders=volume,components=2**m,
         cases_max=count,maximum=best,max_cut=cut,readout=topS)

if __name__=="__main__":
    local()
    for n in (4,6,8):
        seen=set();count=0;all_shapes=0
        for g in cubic(n):
            all_shapes+=1
            if g in seen:continue
            seen.update(rename(g,p) for p in permutations(range(n)))
            count+=1
            test(n,g)
        assert len(seen)==all_shapes
        emit(test="coverage",n=n,labeled=all_shapes,unlabeled=count)
