"""Projection relations on five positive gates and on all source overlaps."""
import itertools
from fractions import Fraction as Q
import json
from collections import Counter
from math import comb, prod


def mm(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


roots=[0,1,Q(1,16),Q(1,4),Q(1,36),Q(9,16)]



def check_poly(B,rr=roots):
    n=len(B)
    z=[[Q(i==j) for j in range(n)] for i in range(n)]
    for r in rr:
        z=mm(z,[[x-r*(i==j) for j,x in enumerate(row)] for i,row in enumerate(B)])
    return z


def source():
    for r in range(1,4):
        for k in range(4+r+1):
            # Literal subsets, count the first and last r samples.
            cnt=Counter()
            for ones in itertools.combinations(range(4+r),k):
                p=tuple(int(i in ones) for i in range(4+r))
                cnt[p[:r],p[-r:]]+=1
            lhs=sorted(set(x for x,y in cnt))
            mat=[[Q(cnt[x,y],sum(cnt[x,t] for t in lhs)) for y in lhs] for x in lhs]
            back=mm(mat,mat)
            assert all(v==0 for row in check_poly(back) for v in row)
            if r==1:
                assert all(v==0 for row in check_poly(back,roots[:3]) for v in row)
            print(json.dumps(dict(check="source",r=r,k=k,dimension=len(mat),weight=sum(cnt.values()))))


def physical():
    # 1 uses controls 0,1 and target 2. Successive targets feed the next.
    gates=[(0,1,2),(2,3,4),(4,5,6),(6,7,8),(9,10,11)]
    bits=12
    size=1<<bits
    base=[((1<<size)-1)//((1<<(1<<i))+1)<<(1<<i) for i in range(bits)]
    def truth(p):
        wires=base[:]
        for j in reversed(p):
            x,y,z=gates[j]
            wires[z]^=wires[x]&wires[y]
        return tuple(wires)
    target=truth([0,2,1,3,4])
    changed={}
    for i,j in itertools.combinations(range(bits),2):
        inp=(1<<i)+(1<<j)
        out=sum(((v>>inp)&1)<<z for z,v in enumerate(target))
        if out!=inp:changed[i,j]=out^inp
    assert changed=={(i,j):1<<z for i,j,z in gates}
    words=[p for p in itertools.permutations(range(5)) if truth(p)==target]
    assert len(words)==25
    assert all(p.index(0)<p.index(1)>p.index(2)<p.index(3) for p in words)
    C=Counter((p[0],p[-1]) for p in words)
    counts=[[C[u,v] for v in (1,3,4)] for u in (0,2,4)]
    assert counts==[[3,3,2],[6,3,3],[3,2,0]]
    def refill(f,j):
        return [sum(v for q,v in zip(words,f) if q[j]==p[j])/sum(q[j]==p[j] for q in words) for p in words]
    f=[{1:Q(2,3),3:Q(-1),4:Q(0)}[p[-1]] for p in words]
    assert sum(v*v for v in f)/25==Q(8,15)
    assert refill(refill(refill(f,-1),0),-1)==[v/64 for v in f]
    mismatch=prod(Q(1,64)-r for r in roots)
    assert mismatch
    value=prod(Q(1,64)-r for r in roots[:3])*Q(8,15)
    assert value>Q(1,4096)
    print(json.dumps(dict(check="physical",n=bits,states=size,orders=120,valid=len(words),counts=counts,
        norm="8/15",eigenvalue="1/64",polynomial=str(mismatch),parallel=str(value))))


if __name__=="__main__":
    source()
    physical()
