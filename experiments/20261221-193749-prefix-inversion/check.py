"""Exhaustive controls for inversion from one designated hard prefix pair."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
import json


def emit(case, **data):
    print(json.dumps(dict(test=case, **data),sort_keys=True))


def balls():
    for t in (0,1,2,3):
        n = 2*t+3
        implicit = [set([i]) for i in range(n)]
        for _ in range(t):
            implicit = [implicit[max(i-1,0)] | implicit[i] | implicit[min(i+1,n-1)]
                        for i in range(n)]
        different = 0
        for a,b in product(range(n),repeat=2):
            assert bool(implicit[a]&implicit[b])==(abs(a-b)<=2*t)
            for y in implicit[a]|implicit[b]:
                choices = [c for c,u in enumerate([a,b]) if y in implicit[u]]
                assert choices
                if abs(a-b)>2*t:
                    assert len(choices)==1
                    different += 1
        emit('line opening distance',attempts=t,vertices=n,forced_openings=different)


def hybrids():
    # A row is designated with probability p, otherwise both symbols are public.
    # Given the candidate pair, the hidden bit is fair and the observed bit has
    # crossover q. The modified law uses source bit 0 for each designated row.
    for p,q in product((Q(1,2),Q(1,5)),(Q(0),Q(1,3),Q(1,2))):
        for j in (1,2,3,4):
            masks = Counter()
            for S in product(range(2),repeat=j):
                k = sum(S)
                masks[k] += p**k*(1-p)**(j-k)
            ideal = sum(masks[k]*Q(1,2**k) for k in masks)
            assert ideal==(1-p/2)**j
            assert sum(k*masks[k] for k in masks)==j*p
            # Maximize over all joint decision rules on k bits by grouping observations.
            succ = Q(0)
            for k,wt in sorted(masks.items()):
                words = list(product(range(2),repeat=k))
                for a in range(k+1):
                    prob = {}
                    for x,y in product(words,repeat=2):
                        bad = sum(y[i]!=(0 if i<a else x[i]) for i in range(k))
                        prob[x,y] = Q(1,2**k)*q**bad*(1-q)**(k-bad)
                    best = sum(max(prob[x,y] for x in words) for y in words)
                    if a==0:
                        succ += wt*best
                    else:
                        assert abs(best-before)<=1-2*q
                    before = best
                assert best==Q(1,2**k)
            assert succ==(1-p*q)**j and succ<=ideal+j*p*(1-2*q)
            emit('hybrid optimum',rows=j,p=str(p),crossover=str(q),
                 true=str(succ),modified=str(ideal))


def selectors():
    # Synthetic deterministic encodings with many-to-one h. Test both implications.
    bits = tuple(product(range(2),repeat=2))
    for variant in (0,1,2):
        def output(x,u,r,v):
            h = (sum(x)+variant*x[0])%2
            arr = tuple(i^j for i,j in zip(x,r)) if any(u) else v
            return h,arr
        checked = 0
        for x,u,r,v in product(bits,repeat=4):
            h,y = output(x,u,r,v)
            for xp in bits:
                lifted = output(xp,(0,0),(0,0),y)==(h,y)
                assert lifted==(output(xp,u,r,v)[0]==h)
                checked += 1
        emit('any preimage',variant=variant,comparisons=checked)


def parameters():
    for a,b in ((1,2),(1,3),(2,5),(3,4)):
        prev = 0
        for n in range(26,202,2):
            t = 0
            while (t+1)**b<=n**a:
                t += 1
            N = n*(1<<t)
            if prev:
                assert prev<N<=4*prev
            prev=N
        emit('padding',delta=f'{a}/{b}',widths=88,max_length=prev)
    for t in (30,60,90):
        # n=2^(2t), delta=1/2, l=floor(sqrt(2^t)).
        ell=1<<(t//2)
        logd_bound=6*t
        logJ_lower=((1<<t)+2*t)//4-1
        logJp=logJ_lower-1-2*ell*logd_bound
        assert logJp>0
        emit('worst-case pair probability',log_width=2*t,logJp_lower=logJp)
    for t in (1,2,3,7):
        # Eigenvalue-by-eigenvalue check for the lag telescope with lazy spectrum.
        for j in range(33):
            v=Q(j,32)
            assert v**t-v**(2*t)==sum((1-v)*v**(t+i) for i in range(t))
        emit('lag telescope',horizon=t,lambdas=33)


if __name__=="__main__":
    balls()
    hybrids()
    selectors()
    parameters()
