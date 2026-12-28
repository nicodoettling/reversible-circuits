"""Evaluate the equal-prior decision reduction on fixed local graph measurements."""
import sys,json
from itertools import product
from fractions import Fraction as Q
from decimal import Decimal as D,getcontext
from chamber import emit
from readwork import estimate
from measure import interpolate
getcontext().prec=100

def identities():
    grid=[Q(2*u+1,8) for u in range(4)]
    variance=sum((2*u-1)**2 for u in grid)/4
    for k in range(1,5):
        h=2**(k-1).bit_length()
        sets=list(product(grid,repeat=k))
        for f in product(range(2),repeat=k):
            for i in range(k):
                score=sum((2*u[i]-1)*sum((2*v-1)*b for v,b in zip(u,f)) for u in sets)/(2*h*len(sets))
                assert score==variance*f[i]/(2*h)
        emit(test="identity",k=k,tables=len(sets),tests=2**k,checks=k*2**k,variance=str(variance))

def witness(row,j):
    # Recover the unnormalized four probabilities in ONE physical window
    # by cancelling 3 successive common-window denominators.
    S=2**row['P']
    p=[Q(1)]
    for i in range(j-8,j-5):
        a,b=row['posterior_pairs'][i]
        assert S/4<a<3*S/4 and S/4<b<3*S/4
        p.append(p[-1]*Q(b*(S-a),a*(S-b)))
    q=[x/sum(p) for x in p]
    assert all(v<u for v,u in zip(q,q[1:]))
    den=row['lower_column_units']
    tol=512*(Q(4*row['max_column_error_units'],den)+Q(1,S))
    return q,tol

def signs(prob,tol,bits):
    # Public coefficients u=1/2+(e[r+1]-e[r]-t*(e[2]-e[1]))/8
    # plus a common half-grid shift if required. The initial prior is fair.
    # Return only the two active answers at each round.
    response=[]
    margin=Q(1)
    for r in (0,2):
        def answer(t):
            nonlocal margin
            a=[Q(1,2)]*4
            a[r+1]+=Q(1,8);a[r]-=Q(1,8)
            a[2]-=t/8;a[1]+=t/8
            assert min(a)>=Q(1,8) and max(a)<=Q(7,8)
            gap=sum(u*(p-Q(1,4)) for p,u in zip(prob,a))
            margin=min(margin,abs(gap))
            return gap>0
        lo,hi=Q(1,2),Q(3,2)
        assert answer(lo) and not answer(hi)
        seq=[]
        for i in range(bits):
            mid=(lo+hi)/2
            seq.append(answer(mid))
            if seq[-1]:lo=mid
            else:hi=mid
        response.append(seq)
    return response,margin/tol

def decode(pair,bits,j,J):
    # All data from the probability calculation have been replaced by two bit strings.
    a,b=[D(1)/2+sum(D(int(v))/2**(i+1) for i,v in enumerate(p[:bits]))+D(1)/2**(bits+1) for p in pair]
    return estimate({j-1:-a,j:D(0),j+1:D(1),j+2:1+b},j,J)

def series(data):
    case=data[0]['case']
    L=data[0]['L'];h=data[0]['cap']
    for rate in [30,32,36,39,42,45]:
        idx=[rate*row['N']//100+1 for row in data]
        records=[signs(*witness(row,j-1),128) for row,j in zip(data,idx)]
        for bits in ([12,16,20,24,28,32,36,40,48,64,96,128] if rate==36 else [128]):
            for J in ([0,8,26] if bits==128 else [8]):
                vals=[decode(pair,bits,j,J) for (pair,_),j in zip(records,idx)]
                z=None if None in vals else interpolate(vals)
                out=dict(case=case,decisions_per_ratio=bits,centile=rate,J=J,expected=h,without=L,
                         min_gap_over_bound_128=float(min(m for _,m in records)))
                if z:
                    p,w=z
                    emit(**out,estimate=float(p*L),error=float(abs(p*L-h)),rounded=round(p*L),
                         coefficient_sum=float(w),all_nodes=True)
                else:emit(**out,all_nodes=False)
if __name__=="__main__":
    identities()
    for file in sys.argv[1:]:
        series(list(map(json.loads,open(file))))
