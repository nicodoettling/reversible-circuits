"""Small all-state verification of the guarded triangular updates."""
from itertools import product, permutations
from collections import Counter
import json
from masks import mono,value,ident

def guarded(n,i,S,T,F):
    assert i not in set(S)|set(T) and set(S).isdisjoint(T)
    assert len(F)==1<<len(S) and F[0]==0
    coeff=list(F)
    for k in range(len(S)):
        for mask in range(len(F)):
            if (mask>>k)&1:
                coeff[mask]^=coeff[mask^(1<<k)]
    w=[]
    for mask,y in enumerate(coeff):
        C=(i,)+tuple(c for j,c in enumerate(S) if mask>>j&1)
        for k,t in enumerate(T):
            if y>>k&1:
                w.extend(mono(n,C,t))
    return w

n=5
p=4
tables=[(0,)+tail for tail in product(range(4),repeat=3)]
X=ident(n)
count=0
for S,T in [((0,1),(2,3)),((2,3),(0,1))]:
    for F in tables:
        w=guarded(n,p,S,T,F)
        got=value(w,X)
        for x in X:
            j=sum((x>>s&1)<<i for i,s in enumerate(S))
            expect=x ^ ((x>>p&1)*sum((F[j]>>i&1)<<t for i,t in enumerate(T)))
            assert got[x]==expect
            count+=1
for i,j in permutations((1,2,3),2):
    k=Counter((f[i],f[j]) for f in tables)
    assert len(k)==16 and set(k.values())=={4}
bad=0
for a,b in permutations(range(1,16),2):
    bad+=int(not(a&3) or not(b&3) or (a&3)==(b&3))
assert bad<=3*15*14/4
print(json.dumps(dict(n=n,tables=len(tables),directions=2,assignment_checks=count,
    two_query_histograms=6,ordered_distinct_pairs=15*14,first_projection_bad=bad)))
