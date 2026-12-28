"""Exact finite checks of the random interleaving and fractional image."""
from collections import Counter
import itertools as it
import math
from fractions import Fraction as F
from check_endpoint import report
from check_boundary import heatbath


def test_buffer():
    step,classes=heatbath()
    word=(0,1,2,0,1,0,0,1,1,2,1,0,2)
    w=len(word)-3
    L=1
    B=4
    alphabet=(None,(0,1),(3,2),(5,3),(9,2))
    def trace(word,seq):
        states=[word]
        prob=F(1)
        for t in seq:
            word,p=step(word,t)
            prob*=p
            states.append(word)
        return states,prob
    count=0
    mass=Counter()
    for I in range(w):
        for seq in it.product(alphabet,repeat=B):
            if None not in seq:
                continue
            comp={I}
            while True:
                left={x[0] for x in seq if x and
                      any(abs(x[0]-i)<=3 for i in comp)}-comp
                if not left:
                    break
                comp|=left
            inside=[x for x in seq if x and x[0] in comp]
            outside=[x for x in seq if not x or x[0] not in comp]
            m=len(inside)
            if m>B-L-1:
                continue
            assert all(abs(x[0]-i)>3 for x in outside if x for i in comp)
            outside.remove(None)
            before=[]
            for a in range(2):
                force=(I,1)
                old,p0=trace(word,([force] if a else [])+list(seq))
                p0*=2*w if a else 1
                for pos in it.combinations(range(L+1,B),m):
                    ins=iter(inside)
                    out=iter(outside)
                    new=tuple((force if a else None) if i==L else
                              next(ins) if i in pos else next(out) for i in range(B))
                    states,p1=trace(word,new)
                    assert old[-1]==states[-1]
                    assert p0/p1==(w if a else 1)
                    before.append(tuple(states[:L+1]))
                    mass[I,a,new,m]+=p0/p1/math.comb(B-L-1,m)
                    count+=1
            assert len(set(before))==1
    for (I,a,new,m),weight in mass.items():
        assert weight<=w*B*F(math.comb(B,m),math.comb(B-L-1,m))
    report("connected schedule and interleaving", width=3, slots=len(word),
           early=B, prefix=L, schedules=w*len(alphabet)**B,
           images_with_multiplicity=count, distinct_images=len(mass),
           max_density=str(max(mass.values())))


def correction():
    theta=F(1,64)
    cases=0
    worst=0
    for a0,a1 in it.product(range(1,5),repeat=2):
        law=((F(a0,5),1-F(a0,5)),(F(a1,5),1-F(a1,5)))
        for drops in it.product((F(0),F(1,2),F(1)),repeat=4):
            for z in range(2):
                p0,p1=law[0][z],law[1][z]
                f0=p0*(1-drops[z])
                f1=p1*(1-drops[2+z])
                original={(a,t):law[a][z]*(1+(-1)**a*t*theta)/4
                          for a in (0,1) for t in (-1,1)}
                new=original.copy()
                for t in (-1,1):
                    new[0,t]-=theta*t*(f0-f1)/4
                residual=sum(t*p for (a,t),p in new.items())
                assert residual==theta*(p0-p1-f0+f1)/2
                for a,t in new:
                    den=original[0,t]+original[1,t]
                    new[a,t]-=t*residual*original[a,t]/(2*den)
                    worst=max(worst,abs(new[a,t]/original[a,t]-1))
                    assert 0<=new[a,t]<=2*original[a,t]
                assert sum(new.values())==sum(original.values())
                assert sum(t*p for (a,t),p in new.items())==0
                cases+=1
    report("both corrections inside the density bounds", theta=str(theta),
           record_cells=cases, largest_density_change=str(worst))


def nodes():
    checks=0
    peak=F(0)
    for r in (1,2,3,5,8,16,24):
        for j in (1,5,128,10000):
            ds=[j*(1+32*i*i) for i in range(r)]
            weights=[math.prod((F(z,z-d) for z in ds if z!=d),start=F(1))
                     for d in ds]
            assert sum(map(abs,weights))<2
            k=r-1
            for i,q in enumerate(weights):
                if i:
                    expected=F(2*math.factorial(k)**2, (1+32*i*i)*
                               math.factorial(k-i)*math.factorial(k+i))
                    assert abs(q)/weights[0]==expected
                assert sum(a*d**i for a,d in zip(weights,ds))==int(i==0)
                checks+=1
            peak=max(peak,sum(map(abs,weights)))
    report("quadratic extrapolation weights", exact_moments=checks,
           largest_norm_rounded=format(float(peak),".10g"))


def marginals():
    for H in (4,8,16):
        paired=Counter()
        mass=Counter()
        for a,t,i,j in it.product(range(2),range(H),range(H+1),range(H-1)):
            k=H if t==0 else H//2
            choices=[(i+p)%(H+1) for p in range(k)]
            choices.extend(H+1+(j+p)%(H-1) for p in range(H-k))
            assert len(set(choices))==H
            for z in choices:
                mass[a,z]+=1
                paired[t,i,j,(a if t else 0)]+=(-1)**(a+(z>H))
        assert not any(paired.values())
        assert len(mass)==4*H and len(set(mass.values()))==1
        report("auxiliary sign rotations", H=H, label_cells=len(mass),
               matched_records=len(paired), subset_points=sum(mass.values()))


if __name__=="__main__":
    marginals()
    test_buffer()
    correction()
    nodes()
