"""Exact rational controls for one exterior-bit recovery."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import comb, prod
from check_prefix import emit


def no_hits():
    checks=zero=0
    for d in range(2,6):
        alphabet=range(d)
        # Basis functions on an arbitrary subset of two of the three positions.
        for k in range(3):
            for actual in product(alphabet,repeat=2):
                for argument in product(alphabet,repeat=k):
                    def term(v):
                        return prod(-d*(v[i]==argument[i])+Q(d,d-1) for i in range(k))
                    result=sum(term(v) for v in product(alphabet,repeat=2)
                               if all(a!=b for a,b in zip(actual,v)))/Q(d**2)
                    assert result==Q(d-1,d)**(2-k)*(actual[:k]==argument)
                    checks+=1
                    zero+=result==0
    emit("No-hit inversion on literal basis and arbitrary true tuples",cases=checks,zero=zero)


def conditional():
    checks=0
    for d in range(2,5):
        sets=[list(range(c)) for c in range(1,d+1)]
        for m in [1,2,3]:
            # Exact reference law allowing all alphabet values for every actual
            # tuple drawn from possibly different product subsets.
            for sizes in product(range(1,d+1),repeat=m):
                hits={True:0,False:0}
                fresh=hit_sum=nohit_sum=0
                for a in product(*(sets[s-1] for s in sizes)):
                    count=0
                    for v in product(range(d),repeat=m):
                        b=any(x==y for x,y in zip(a,v))
                        count+=b
                        hits[b]+=1
                        score=sum((i+1)*(x+2*y)**2 for i,(x,y) in enumerate(zip(a,v)))
                        fresh+=score
                        if b:
                            hit_sum+=score
                        else:
                            nohit_sum+=score
                    assert count==d**m-(d-1)**m
                total=sum(hits.values())
                r=1-Q(d-1,d)**m
                assert Q(hits[True],total)==r
                assert Q(fresh,total)-r*Q(hit_sum,hits[True])==(1-r)*Q(nohit_sum,hits[False])
                checks+=1
    emit("Conditional reference law including singleton actual classes",cases=checks)


def majority(z):
    return 1 if sum(z)>=0 else -1


def votes():
    n=0
    for u in range(7):
        denom=2**(2*u)
        for k in range(2*u+1):
            c=Q(sum(majority(z)*prod(z[:k]) for z in product([-1,1],repeat=2*u)),denom)
            if k:
                j=(k-1)//2
                expected=Q(comb(2*u-1,u)*comb(u-1,j)*(-1)**(j+(k-1)%2),
                           2**(2*u-1)*comb(2*u-1,k-1))
            else:
                expected=Q(comb(2*u,u),denom)
            assert c==expected and abs(c)*(2*u+1)**(k+1)>=1
            n+=1
    emit("All majority weight classes through twelve votes",classes=n)


def flips():
    n=0
    for r in [0,2,4,6]:
        signs=list(product([-1,1],repeat=r))
        for k in range(r+1):
            for s in combinations(range(r),k):
                chi=lambda z:prod(z[i] for i in s)
                c=sum(majority(z)*chi(z) for z in signs)
                for b in signs:
                    assert sum(majority(tuple(x*y for x,y in zip(b,e)))*chi(e)
                               for e in signs)==c*chi(b)
                    n+=1
    emit("Candidate exchange on every set and vote vector",cases=n)


if __name__=="__main__":
    no_hits()
    conditional()
    votes()
    flips()
