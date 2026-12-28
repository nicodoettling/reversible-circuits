"""Exact role-frequency check for the four forced runs."""
from itertools import permutations
from collections import Counter
from fractions import Fraction as Q
from math import comb,ceil
from chamber import emit

def verify(m,n):
    d=n*comb(n-1,2)
    all_gates={(t,min(p,q),max(p,q)) for t,p,q in permutations(range(n),3)}
    assert len(all_gates)==d
    classes={j:{g for g in all_gates if sum(x<m for x in g)==j} for j in range(4)}
    for j in range(4):
        h=[int(i<j) for i in range(3)]
        freq=Counter()
        for i in range(3):
            colors=[h[i],h[i-1],j-h[i]-h[i-1]]
            assert set(colors)<={0,1}
            options=[(t,min(p,q),max(p,q)) for t,p,q in permutations(range(n),3)
                     if [t<m,p<m,q<m]==colors]
            assert options
            freq.update({g:Q(c,3*len(options)) for g,c in Counter(options).items()})
        assert set(freq)==classes[j] and set(freq.values())=={Q(1,len(classes[j]))}
    sizes=list(map(len,classes.values()))
    for K in (4,100,2*n**4,1000000007):
        a=[3*ceil(Q(K*r,3*sizes[0])) for r in sizes]
        a[0]=K
        target=Q(sum(a),d)
        err=max(abs(Q(v,r)-target) for v,r in zip(a,sizes))
        assert err<=3
        emit(wires=n,reserved=m,degree=d,classes=sizes,base=K,runs=a,max_error=str(err))

if __name__=="__main__":
    for m,n in ((3,6),(4,9),(7,12),(3,17),(12,17)): verify(m,n)
