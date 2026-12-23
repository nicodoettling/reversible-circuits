"""Finite controls for the SAT margin and the clean quantum search identities."""
from fractions import Fraction as Q
from itertools import product
from check_prefix import emit


def isolation():
    cases=0
    for a in range(1,4):
        # Exhaustive table of affine maps for each dimension. Row masks
        # and witness sets are both recorded as bit sets over the domain.
        full=(1<<(1<<a))-1
        counts={full:1}
        for j in range(1,a+2):
            new={}
            for m in range(2<<a):
                kernel=sum(1<<x for x in range(1<<a)
                           if ((m&x).bit_count()^(m>>a))&1==0)
                for s,c in counts.items():
                    new[kernel&s]=new.get(kernel&s,0)+c
            counts=new
            total=1<<((a+1)*j)
            assert sum(counts.values())==total
            for ws in range(1,full+1):
                n=ws.bit_count()
                if not 2*n<=1<<j<4*n:
                    continue
                ps={r:Q(sum(c for s,c in counts.items()
                          if (s&ws).bit_count()==r),total) for r in range(n+1)}
                e=sum(c*r for r,c in ps.items())
                e2=sum(c*r*(r-1) for r,c in ps.items())
                assert e==Q(n,1<<j) and e2==Q(n*(n-1),1<<(2*j))
                assert ps[1]>=e-e2>=Q(1,8)
                cases+=1
    emit("Isolation, every nonempty set on one to three bits",cases=cases)


def margin():
    checks=zero=0
    grid=[Q(i,8) for i in range(9)]
    for p0,p1 in product(grid,repeat=2):
        g=abs(p0-p1)
        if not g:
            continue
        mid=(p0+p1)/2
        omega=g/8
        sign=1 if p0>p1 else -1
        for offset in [-1,0,1]:
            theta=mid+offset*g/16
            assert 0<=theta<=1
            for s,p in enumerate([p1,p0]):
                for e in [-1,0,1]:
                    b=min(1,max(0,p+e*omega))
                    diff=(b-theta)/2
                    assert (2*s-1)*sign*diff>=g/8
        for u in range(3):
            for v in range(1<<u):
                for errors in product([-1,1],repeat=1<<u):
                    amp=0
                    for r,e in enumerate(errors):
                        z=(v&r).bit_count()%2
                        p=p0 if z else p1
                        b=min(1,max(0,p+e*omega))
                        y=mid-b
                        assert (1-2*z)*y*(p0-p1)>=g*g/4
                        amp+=(1-2*z)*y
                    amp/=1<<u
                    assert amp**2/(16*(u+1))>=g*g/(256*(u+1))
                    checks+=1
                    zero+=v==0
    emit("Unknown orientation and all extremal signed Fourier errors",
         grid_points=9,amplitudes=checks,zero_witness=zero)


def padding():
    cases=0
    for dim in [1,2,5,8,13]:
        for power in [8,17,31,80]:
            for n in [2**power-2,2**power]:
                for a in [n**dim,(n+2)**dim-1]:
                    assert n**dim<=a<(n+2)**dim
                    # E exponent 1/2 and SAT exponent 1/(4D).
                    assert n**(2*dim)>a
                    cases+=1
    emit("Even width padding at both ends of each interval",cases=cases)


if __name__=="__main__":
    isolation()
    margin()
    padding()
