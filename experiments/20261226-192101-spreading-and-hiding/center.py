"""Verify the marked centering on all local record pairs in tiny positive-Toffoli examples."""
from erasure import eye,product,linear,projects,matrix,mult
from records import action,blocks,minus,psd
from fractions import Fraction as Q
import itertools
import json
from collections import Counter

def chain(cell,local,records):
    n=len(cell)
    classes=blocks([records[t] for t in cell])
    record={i:a for a,c in enumerate(classes) for i in c}
    I=eye(n)
    J=projects(classes)
    ref=[projects(blocks([g[i] for i in cell])) for g in local]
    w=len(ref)
    K=linear((Q(1,2),I),*[(Q(1,2*w),r) for r in ref])
    def confined(D):
        return matrix([[D[i][j] if record[i]==record[j] and i!=j
                   else 1-sum(D[i][t] for t in classes[record[i]] if t!=i) if i==j else 0
                   for j in range(n)] for i in range(n)])
    S=confined(K)
    assert S==linear((Q(1,2),I),*[(Q(1,2*w),confined(r0)) for r0 in ref])
    assert product(S,J)==J
    counts=Counter(cells=1,words=n,records=len(classes))
    if S!=I and S!=J:counts["ties_with_mixing"]+=1
    H=4
    KJ=mult(K,J)
    A=linear(*[(Q(1,H),m) for m in (I,S,mult(S,S),mult(S,S,S))])
    aq=mult(A,K,J)
    full=mult(S,S,S,S,K,J)
    Y=mult(K,K,K)
    res=mult(J,K,J)
    p=[]
    for r in ref:
        q=mult(r,J)
        corr=mult(minus(I,confined(r)),aq)
        p.append(linear((1,q),(-H,corr)))
    assert linear((Q(1,2),J),*[(Q(1,2*w),v) for v in p])==full
    for i,r in enumerate(ref):
        alt=mult(r,Y)
        for a,b in itertools.combinations(range(len(classes)),2):
            h=[[int((record[x],z)==(a,b))-int((record[x],z)==(b,a)) for z in range(len(classes))]
               for x in range(n)]
            f=[sum(p[i][x][j]*h[x][record[j]] for j in range(n)) for x in range(n)]
            assert all(abs(v)<=1+H for v in f)
            for x in range(n):
                assert sum(r[x][y]*f[y] for y in range(n))==0
                counts["row_tests"]+=1
            if any(f):counts["active_contrasts"]+=1
            for y in range(n):
                assert sum(f[x]*alt[x][y] for x in range(n) if f[x])==0
                counts["remote_tests"]+=1
    # Check that the averaged transition is constant on each input class.
    for r in ref:
        for x in range(n):
            for y in range(n):
                for k in classes[record[x]]:
                    assert res[x][y]==res[k][y]
    return counts

def main():
    W=list(itertools.product(range(3),repeat=5))
    cells=blocks(map(action,W))
    local=[[(w[:i],action(w[i:i+4]),w[i+4:]) for w in W] for i in range(2)]
    for name,key in [("products",local[1]),("full",W),("first two",[w[:2] for w in W])]:
        stats=Counter()
        for cell in cells:
            stats+=chain(cell,local,key)
        print(json.dumps(dict(kind="marked centering",n=3,M=5,H=4,observation=name,**stats)),flush=True)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    main()

