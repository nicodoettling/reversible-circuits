"""Finite controls for calibrated worst-case prediction and affine isolation."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from json import dumps


def emit(kind,**values):
    print(dumps(dict(test=kind,**values),sort_keys=True))


def calibrate():
    for d in (1,2,4,8,16):
        for i in range(d+1):
            for j in range(i,d+1):
                p,q = Q(i,d),Q(j,d)
                c = (p+q)/2
                t0,t1 = (1-c)/2,1-c/2
                assert 0<=t0<=t1<=1
                correct0 = 1-((1-p)*t0+p*t1)
                correct1 = (1-q)*t0+q*t1
                assert correct0 == correct1 == Q(1,2)+(q-p)/4
        emit("equal guarantees",denominator=d,cases=(d+1)*(d+2)//2)


def isolation(m):
    # Dynamic programming over successive independent affine rows.
    size = 1<<m
    masks = Counter()
    for a,b in product(range(size),range(2)):
        masks[sum(1<<j for j in range(size) if (a&j).bit_count()%2==b)] += 1
    checks = Counter()
    for satisfying in range(1<<size):
        a = satisfying.bit_count()
        k = (a-1).bit_length()+1 if a else 1
        counts = Counter({satisfying:1})
        for row in range(k):
            updates = Counter()
            for u,n in counts.items():
                for v,c in masks.items():
                    updates[u&v] += n*c
            counts = updates
        total = sum(counts.values())
        mean = Q(a,1<<k)
        assert Q(sum(u.bit_count()*n for u,n in counts.items()),total)==mean
        assert Q(sum(u.bit_count()*(u.bit_count()-1)*n for u,n in counts.items()),total)==Q(a*(a-1),4**k)
        prob = Q(sum(n for u,n in counts.items() if u.bit_count()==1),total)
        if a:
            assert prob >= mean-mean**2 >= Q(3,16)
        else:
            assert prob == 0
        for u in counts:
            assert u&satisfying == u
            if u.bit_count()==1:
                pos = u.bit_length()-1
                coords = [(pos>>i)&1 for i in range(m)]
                proposed = sum(b<<i for i,b in enumerate(coords))
                assert (1<<proposed)&satisfying
            if not satisfying:
                assert not any((1<<z)&satisfying for z in range(size))
        checks[k] += 1
    emit("truth sets at chosen hash length",variables=m,cases=sum(checks.values()),
         cutoffs=dict(checks))


def laws(p,q,m):
    support = tuple(product(range(2),repeat=m))
    def pmf(bits,z):
        prob = Q(1)
        for b,o in zip(bits,z):
            r = (p,q,(p+q)/2)[b]
            prob *= (r if o else 1-r)
        return prob
    fair = {z:pmf((2,)*m,z) for z in support}
    assert sum(fair.values())==1
    single = sum((pmf((0,),z)-pmf((2,),z))**2/pmf((2,),z)
                 for z in [(0,),(1,)] if pmf((2,),z))
    worst = Q(0)
    for x in support:
        law = {z:pmf(x,z) for z in support}
        assert sum(law.values())==1
        tv = sum(abs(law[z]-fair[z]) for z in support)/2
        chisq = sum((law[z]-fair[z])**2/fair[z] for z in support if fair[z])
        assert chisq == (1+single)**m-1
        assert 4*tv**2 <= chisq
        assert tv <= m*abs(p-q)/2
        worst = max(worst,tv)
    emit("product mixture",p=str(p),q=str(q),m=m,worst_tv=str(worst),
         single_second_moment=str(1+single))


if __name__=="__main__":
    calibrate()
    for m in (1,2,3):
        isolation(m)
    for m in range(1,5):
        laws(Q(1,2),Q(3,4),m)
        laws(Q(1,4),Q(1,4),m)
        laws(Q(0),Q(1),m)
