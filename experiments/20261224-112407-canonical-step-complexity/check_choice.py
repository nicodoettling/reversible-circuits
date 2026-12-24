"""A fixed threshold, reference pair, and missing-weight calibration checks."""
from fractions import Fraction as Q
from itertools import permutations
from collections import Counter
from check_step import emit


def coverage():
    tests=0
    for n in range(4,14):
        weights=[2**(n-i-1) for i in range(1,n)]+[1]
        assert sum(weights)==2**(n-1)
        for j in range(1,n-2):
            c={0}
            for i,w in enumerate(weights):
                if i!=j:
                    c={a+t*w for a in c for t in (-1,0,1)}
            r=2**(n-1)-weights[j]
            assert c==set(range(-r,r+1))
            tests+=len(c)
    emit("grid",n=[4,13],targets=tests)


def reference(M,T):
    states=list(permutations(range(M),2))
    K={}
    avoid={}
    for s in states:
        row=Counter()
        safe=Counter()
        row[s]=safe[s]=Q(1,2)
        for j in range(M-3):
            both=all(j<=a<j+4 for a in s)
            for p in permutations(range(j,j+4)):
                t=tuple((p[a-j] if j<=a<j+4 else a) for a in s)
                row[t]+=Q(1,48*(M-3))
                if not both:
                    safe[t]+=Q(1,48*(M-3))
        K[s]=row
        avoid[s]=safe
    def advance(vec,kernel):
        ans=Counter()
        for u,w in vec.items():
            for z,k in kernel[u].items():
                ans[z]+=w*k
        return ans
    traj={u:Q(2,M*(M-1)) for u in states if u[0]<u[1]}
    kept=traj
    for _ in range(T):
        traj=advance(traj,K)
        kept=advance(kept,avoid)
    h=sum(x for (a,b),x in traj.items() if a<b)-Q(1,2)
    assert h>0 and 2*h==sum(kept.values())
    emit("reference",slots=M,lag=T,states=len(states),bias=float(h))


def bounds():
    for k in (6,12,24):
        n,j=4*k,k
        lam=Q(1,2**j)
        h=Q(1,7)
        u=Q(1,2**(n-1))
        err=Q(1,2**(3*k))
        margin=(err+h*u)/lam
        count=0
        for num in range(-99,100):
            g=Q(num,198)
            for default in (-1,1):
                a,b=Q(-1,2),Q(1,2)
                for _ in range(n):
                    t=(a+b)/2
                    z=round(-lam*t/(u*h))
                    assert abs(z)*u<=1-lam
                    honest=lam*g+z*u*h
                    answer=(honest>0) if abs(honest)>=err else default>0
                    if answer:
                        a=max(a,t-margin)
                    else:
                        b=min(b,t+margin)
                    assert a<=g<=b
                assert b-a<2**(-k)
                count+=1
        emit("noisy sign",copies=n,index=j,tests=count)


if __name__=="__main__":
    coverage()
    for M in (4,5,7):
        reference(M,M**3)
    bounds()
