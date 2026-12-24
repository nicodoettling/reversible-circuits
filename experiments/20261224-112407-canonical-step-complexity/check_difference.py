"""Exact finite checks of the five-sample Statistical Difference reduction."""
from check_roots import emit
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, prod

D=2**14
delta=F(1,2**26)
a=sum(comb(5,i)*F(3,5)**i*F(2,5)**(5-i) for i in range(3,6))
assert a==F(68256,100000)
assert 1-a+3*D*delta<F(319,1000)
x,y=1-F(68,100*D),1-F(32,100*D)
assert y**2>x and 10000*a>6801 and 10000*(1-a+3*D*delta)<3199
assert 10**3*comb(5,3)<=D
emit("numerical margins",majority=a,rejected_bound=1-a+3*D*delta,strict=y*y-x)

# Finite alphabet y with three symbols, separated laws on opposite ends.
p0=[1-delta,delta,F(0)]
p1=[delta,1-delta,F(0)]
subsets=list(combinations(range(5),3))
samples=list(product(range(3),repeat=5))
def compare(q):
    p=s=overlap=F(0)
    for w in samples:
        z=prod(q[x] for x in w)
        if z==0:
            continue
        r=sum(prod((p0 if i in chosen else q)[v] for i,v in enumerate(w))
              for chosen in subsets)/len(subsets)
        if sum(q[v]<=10*p0[v] for v in w)>=3:
            assert D*r>=z
        overlap+=min(z,D*r)
    return overlap

for j,P in enumerate((p0,p1)):
    tracked=[]
    for a0 in range(11):
        for a1 in range(11-a0):
            q=[F(a0,10),F(a1,10),1-F(a0+a1,10)]
            if q[j]<F(3,5):
                continue
            assert all(sum(x*y for x,y in zip(P,bits))<F(9,10) or
                       sum(x*y for x,y in zip(q,bits))>=F(3,5)
                       for bits in product(range(2),repeat=3))
            val=compare(q)
            if j==0:
                assert val>=a
            else:
                assert val<=1-a+3*D*delta
            tracked.append(val)
    emit("overlap times D",label=j,laws=len(tracked),minimum=min(tracked),maximum=max(tracked))

# Parity calculation for all Bernoulli pairs at this resolution.
for l in (1,2,3,4):
    cases=0
    for i,j in product(range(6),repeat=2):
        ps=[F(i,5),F(j,5)]
        distance=F(0)
        for bits in product(range(2),repeat=l):
            v=F(0)
            for lab in product(range(2),repeat=l):
                v+=(-1)**sum(lab)*prod(ps[r] if s else 1-ps[r]
                                        for r,s in zip(lab,bits))
            distance+=abs(v)/2**l
        assert distance==abs(ps[0]-ps[1])**l
        cases+=1
    emit("parity",power=l,pairs=cases)
