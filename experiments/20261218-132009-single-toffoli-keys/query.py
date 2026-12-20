"""One query to the exposed permutation. Exact integer state propagation."""
from math import comb,log2
from fractions import Fraction
from collections import Counter
import json
from masks import gates

def propagate(n,L,start,full=False):
    letter_count=n*comb(n-1,2)
    if full:
        gs=gates(n)
    v=Counter({start:1})
    for _ in range(L):
        new=Counter()
        for x,mass in v.items():
            if not mass: continue
            if full:
                for g in gs:
                    new[g[x]]+=mass
                continue
            far=x>>3
            wt=(x&7).bit_count()+far
            changes=0
            for i in range(3):
                d=comb(wt-((x>>i)&1),2)
                new[x^(1<<i)]+=mass*d
                changes+=d
            down=far*comb(wt-1,2)
            up=(n-3-far)*comb(wt,2)
            if down: new[x-8]+=mass*down
            if up: new[x+8]+=mass*up
            new[x]+=mass*(letter_count-changes-down-up)
        v=new
    assert sum(v.values())==letter_count**L
    return [v[3],v[7]]

def rates(n,L):
    h=comb(n,2)
    d=h*(n-2)
    x,y=[propagate(n,L,z) for z in [3,7]]
    if n<=7:
        assert [x,y]==[propagate(n,L,z,True) for z in [3,7]]
    assert x[1]==y[0]
    p=Fraction(x[0]+y[1],2*d**L)
    q=Fraction(x[1]+y[0],2*d**L)
    lower=(1-Fraction(2,h)-Fraction(1,d))**L
    assert L%2==0 and p-q>=lower
    print(json.dumps(dict(n=n,L=L,baseline=float(p),shift=float(q),gap=float(p-q),
        lower=float(lower),num=str((p-q).numerator),den=str((p-q).denominator),
        full_cross_check=n<=7),sort_keys=True))
for n in range(3,8):
    for L in (0,2,4,10):
        rates(n,L)
for L in (12,22,128,512):
    rates(26,L)
n=26
print(json.dumps(dict(n=n,L=n**4,log2_lower=n**4*log2(1-2/comb(n,2)-1/(comb(n,2)*(n-2))))))
