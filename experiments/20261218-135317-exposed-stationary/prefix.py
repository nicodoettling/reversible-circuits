"""Public prefix test. No hidden mask or walk coins used by the detector."""
from boolean import apply, lift, T
from itertools import permutations,product
from collections import Counter
import math,json
from fractions import Fraction
from pathlib import Path

a,b=T(0,1,3),T(1,2,3)
z=T(0,1,2)
u,info=lift(3,[('and',0,1),('and',3,2)])
v,info2=lift(3,[('and',1,2),('and',0,3)])
p=info['start']
assert info==info2 and u[:p]==v[:p] and (u[p],v[p])==(a,b)
cut=(p+3)*49
x,y=3,11
assert apply([a,b],x)==y and apply([a,b],y)==x
for j in [0,1]:
    released=[tuple(map(int,l.split())) for l in Path('world%d.txt'%j).read_text().splitlines()]
    attacked=[a]+([z,z]+u[:p])[::-1]+released[:cut]
    answers=[apply(attacked,i) for i in [x,y]]
    print(json.dumps(dict(case='prefix',world=j,cut=cut,answers=answers,
                          hits=sum(a==b for a,b in zip([x,y],answers)))))

# Track exact transition counts on the three distinguished bits and
# remaining weight. These have the same ordering as wires 0,1,3.
def propagate(n,L,m):
    d=n*math.comb(n-1,2)
    u=Counter({(m,0):1})
    for j in range(L):
        v=Counter()
        for (addr,others),c in u.items():
            w=addr.bit_count()+others
            hold=d
            for i in range(3):
                f=math.comb(w-(addr>>i&1),2)
                if f:v[(addr^(1<<i),others)]+=f*c
                hold-=f
            for wt,amount,flip in [(w,n-3-others,1),(w-1,others,-1)]:
                f=math.comb(wt,2)*amount
                if f:v[(addr,others+flip)]+=f*c
                hold-=f
            if hold:v[(addr,others)]+=hold*c
        u=v
    assert sum(u.values())==d**L
    return u[3,0],u[7,0]
for L in (12,22,128,512):
    U,V=propagate(26,L,3),propagate(26,L,7)
    assert U[1]==V[0]
    gap=Fraction(U[0]+V[1]-U[1]-V[0],2*7800**L)
    ref=next(r for r in map(json.loads,Path('../20261218-132009-single-toffoli-keys/query.jsonl').read_text().splitlines()) if r['n']==26 and r['L']==L)
    assert gap==Fraction(int(ref['num']),int(ref['den']))
    print(json.dumps(dict(case='analytic',L=L,gap=float(gap),num=str(gap.numerator),den=str(gap.denominator))))

def mul(p,q):return tuple(p[i] for i in q)
def inv(p):return tuple(p.index(i) for i in range(len(p)))
G=list(permutations(range(4)))
E=G[0]
def law(x,y,z):
    return Counter((mul(x,r),mul(inv(r),mul(y,s)),mul(inv(s),z)) for r,s in product(G,repeat=2))
ref=law(G[5],G[8],G[11])
g=mul(G[5],mul(G[8],G[11]))
for a,b in product(G[:6],repeat=2):
    assert ref==law(a,b,mul(inv(mul(a,b)),g))
print(json.dumps(dict(case='boundary',size=len(G),encodings=len(ref),factorizations=36)))
