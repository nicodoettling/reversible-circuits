"""Exact small balanced half-image checks for permutation.tex and raw.tex."""
import itertools as it
import math
from collections import Counter
from fractions import Fraction as F
from check_endpoint import report


def mapdata(D):
    R=len(D[0])
    rows=[(a,r,e,(-1)**(a+(e==3)),D[a][r])
          for a,r,e in it.product(range(2),range(R),range(4))]
    N=len(rows)
    signs=[v[-2] for v in rows]
    labels=[v[-1] for v in rows]
    support=sorted(set(labels))
    cells={(z,s):[i for i in range(N) if labels[i]==z and signs[i]==s]
           for z in support for s in (-1,1)}
    images=[]
    for S in it.combinations(range(N),N//2):
        if all(sum(signs[i] for i in S if labels[i]==z)==0 for z in support):
            images.append(S)
    low=tuple(i for i,row in enumerate(rows) if row[2]>=2)
    assert low in images
    return rows,cells,images,low


def check(D):
    rows,cells,images,low=mapdata(D)
    N=len(rows)
    R=len(D[0])
    Z=sorted(set(D[0]+D[1]))
    tv=sum(abs(F(D[0].count(z)-D[1].count(z),R)) for z in Z)/2
    cap=sum(2*min(len(cells[z,s]) for s in (-1,1)) for z in Z)
    assert cap==N*(1-tv/2)
    cell_tv=0
    for z in Z:
        k=D[0].count(z)+D[1].count(z)
        for s in (-1,1):
            t=len(cells[z,s])
            assert t>=k and len(set(low)&set(cells[z,s]))==k
            cell_tv+=t*abs(F(2*k,N*t)-F(1,N))
    assert cell_tv/2==tv/4
    for kind in it.product(range(2),repeat=len(Z)):
        f=dict(zip(Z,kind))
        beta=F(sum(f[z] for z in D[0])-sum(f[z] for z in D[1]),R)
        value=[s*(2*f[z]-1) for a,r,e,s,z in rows]
        baseline=F(sum(value),N)
        assert baseline==beta/2
        for S in images:
            m=F(2*sum(value[i] for i in S),N)
            assert m==0
            assert (2*m-baseline)/6==-beta/12
    fs=0
    for bits in it.product(range(2),repeat=2*len(Z)):
        f={(s,z):bits[2*i+(s==-1)] for i,z in enumerate(Z) for s in (-1,1)}
        gap=F(sum(f[s,z] for a,r,e,s,z in rows)
              -2*sum(f[rows[i][-2:]] for i in low),N)
        native=F(sum(f[1,z]-f[-1,z] for z in D[0])
                 -sum(f[1,z]-f[-1,z] for z in D[1]),2*R)
        assert native==4*gap
        fs+=1
    report("one-call calibration and optimal image mixture", samplers=D,
           tape_points=N, balanced_half_images=len(images), variation=str(tv),
           max_balanced=cap, all_observation_tests=fs)
    return rows,cells,images


def dual(data,exhaust):
    rows,cells,images=data
    N=len(rows)
    Z=sorted(set(z for a,r,e,s,z in rows))
    count=0
    best=F(0)
    if exhaust:
        scores=it.product(range(2),repeat=N)
    else:
        scores=(tuple(F((j*j*i+3*i*i+j*i*i*i+2*j+j**3)%17,16)
                      for i in range(N)) for j in range(17))
    for d in scores:
        # Construct thresholds at the greedy order statistic (not LP code).
        A={key:sorted((d[j] for j in cells[key]),reverse=True)
           for key in cells}
        pairs=sorted(((-a-b,z,i) for z in Z for i,(a,b) in enumerate(
                     zip(A[z,1],A[z,-1]))))
        chosen=pairs[:N//4]
        c=-F(chosen[-1][0],2)
        h={}
        for z in Z:
            k=sum(l==z for _,l,i in chosen)
            pos=A[z,1]
            neg=A[z,-1]
            lo=max(pos[k]-c if k<len(pos) else -1,c-neg[k-1] if k else -1)
            hi=min(pos[k-1]-c if k else 1,c-neg[k] if k<len(neg) else 1)
            assert -1<=lo<=hi<=1
            h[z]=lo
        U=F(sum(d),N)
        J=U-F(2*max(sum(d[i] for i in S) for S in images),N)
        assert J==U+F(2*sum(j for j,z,i in chosen),N)
        assert J==F(sum(s*h[z]-abs(d[i]-c-s*h[z])
                        for i,(a,r,e,s,z) in enumerate(rows)),N)
        p=Counter()
        for i,(a,r,e,s,z) in enumerate(rows):
            p[a,r]+=s*(d[i]-c)/4
        A0=F(sum((-1)**a*h[z] for a,r,e,s,z in rows),N)
        L=F(sum(abs(p[a,r]-h[z]) for a,r,e,s,z in rows),N)
        assert A0/2-L>=J
        scores2=[(1+s*p[a,r])/2 for a,r,e,s,z in rows]
        base2=F(sum(scores2),N)
        # Compute mean at the maximizing S by the same sorting rule.
        D2={key:sorted((scores2[j] for j in cells[key]),reverse=True)
            for key in cells}
        pair2=sorted((a+b for z in Z for a,b in zip(D2[z,1],D2[z,-1])),
                     reverse=True)
        assert base2-F(2*sum(pair2[:N//4]),N)>=(A0/2-L)/2
        best=max(best,J)
        count+=1
    report("sorted dual versus exhaustive balanced images", tape_points=N,
           tests=count, all_binary=exhaust, images=len(images),
           best_advantage=str(best))


def round_weights(y):
    start=tuple(y)
    states=Counter({start:F(1)})
    while any(any(0<w<1 for w in t) for t in states):
        dst=Counter()
        for t,prob in states.items():
            idx=[j for j,w in enumerate(t) if 0<w<1]
            if not idx:
                dst[t]+=prob
                continue
            i,j=idx[:2]
            left,right=min(t[i],1-t[j]),min(1-t[i],t[j])
            for val,p in ((-left,right/(left+right)),
                          (right,left/(left+right))):
                u=list(t)
                u[i]+=val
                u[j]-=val
                dst[tuple(u)]+=p*prob
        states=dst
    assert sum(states.values())==1
    for u in states:
        assert sum(u)==sum(y)
    for k in range(len(y)+1):
        for subset in it.combinations(range(len(y)),k):
            avg=sum(prob*math.prod(u[j] for j in subset)
                    for u,prob in states.items())
            bound=math.prod(y[j] for j in subset)
            assert avg<=bound and (k>1 or avg==bound)
    return states


def rounding():
    y=[F(j,7) for j in range(1,7)]
    mix=round_weights(y)
    for q in range(1,4):
        tv=F(0)
        for seq in it.product(range(6),repeat=q):
            mass=sum(p*math.prod(x[i] for i in seq) for x,p in mix.items())
            original=math.prod(y[i] for i in seq)
            tv+=abs(mass-original)
            if len(set(seq))==q:
                assert mass<=original
        tv=tv/(2*3**q)
        assert tv<=F(math.comb(q,2),3)
        report("pairwise rounding and product law", queries=q, size=6,
               fractional=[str(z) for z in y], rounded_sets=len(mix),
               variation=str(tv))


if __name__=="__main__":
    for D in [((0,),(0,)),((0,),(1,)),((0,0),(0,1)),((0,1),(1,2))]:
        dual(check(D),len(D[0])==1)
    rounding()
