"""Second moments without enumerating exponentially many long hosts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import json
from check import literal


def compute(n, m):
    e=tuple(range(n))
    edges=list(combinations(e,2))
    d=len(edges)
    # Exact unnormalised product laws, for the complement left by a pair of masks.
    layers=[Counter({e:1})]
    for _ in range(n**3*m):
        nxt=Counter()
        for p,c in layers[-1].items():
            for a,b in edges:
                q=list(p)
                q[a],q[b]=q[b],q[a]
                nxt[tuple(q)]+=c
        layers.append(nxt)
    h=F(layers[m][e], d**m)
    assert h>=F(factorial(m)//(2**(m//2)*factorial(m//2))*factorial(n)//factorial(n-m),
                2**(m//2)*d**m)
    # Enumerate ordered mask pairs by a DP. Reading the union left to
    # right, a gate goes into either mask or both. Its product on the
    # union is needed for the host's complement count. Empty slots are
    # restored by choosing the entire set of union positions at the end.
    swaps={}
    for p in set(layers[-1]) | set(layers[-2]):
        swaps[p]=[]
        for a,b in edges:
            q=list(p)
            q[a],q[b]=q[b],q[a]
            swaps[p].append(tuple(q))
    states=Counter({(0,0,e,e,e):1})
    both={}
    joint=[]
    for u in range(1,2*m+1):
        next_states=Counter()
        for (i,k,p,q,r),c in states.items():
            for a in range(d):
                x,y,z=swaps[p][a],swaps[q][a],swaps[r][a]
                if i<m:
                    next_states[i+1,k,x,q,z]+=c
                if k<m:
                    next_states[i,k+1,p,y,z]+=c
                if i<m and k<m:
                    next_states[i+1,k+1,x,y,z]+=c
        states=next_states
        if u<m:
            continue
        j=2*m-u
        both[u]={r:c for (i,k,p,q,r),c in states.items() if i==k==m and p==q==e}
        patterns=comb(u,m)*comb(m,j)
        f=F(sum(both[u].values()),patterns*d**u)
        assert f**m<=h**(2*m-j)
        if j<=1:
            assert f==h*h
        joint.append(dict(shared=j,iid_ratio=str(f/h**2)))
    out=[]
    for power in (2,3):
        M=m*n**power
        N0=layers[M][e]
        mean=F(comb(M,m)*layers[m][e]*layers[M-m][e],N0)
        E2=F(sum(comb(M,u)*sum(c*layers[M-u][r] for r,c in tab.items())
                 for u,tab in both.items()),N0)
        # Reversing the complement bijects inverse endpoints.
        assert sum(comb(M,u)*comb(u,m)*comb(m,2*m-u) for u in both)==comb(M,m)**2
        rv=E2/mean**2-1
        assert rv>=0
        out.append(dict(M=M,mean=str(mean),relative_variance=str(rv),cv=float(rv)**0.5))
    return dict(n=n,m=m,joint=joint,hosts=out)


if __name__=='__main__':
    data=[compute(n,m) for n,m in [(2,2),(3,2),(4,2),(4,4)]]
    print(data)
    Path('overlap.json').write_text(json.dumps(data,indent=2)+'\n')
