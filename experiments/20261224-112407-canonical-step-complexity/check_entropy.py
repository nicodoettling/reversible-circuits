"""Exact finite checks for the entropy and range version of the converse."""
import itertools as it
import math
from collections import Counter
from fractions import Fraction as F
from check_selector import log


def minimax():
    # Finite game of two tests, each useful on a different high description.
    row = ((F(1), F(0), F(1,4)), (F(0), F(1), F(1,4)))
    alphas=[F(i,40) for i in range(41)]
    pure=[tuple(x-y for x in r[:2] for y in r[2:]) for r in row]
    least=max(min(a*x+(1-a)*y for x,y in zip(*pure)) for a in alphas)
    greatest=min(max(abs(p*x+(1-p)*y) for x,y in pure) for p in alphas)
    assert least==greatest==F(1,4)
    threshold=F(3,8)
    for h in range(3):
        q=(row[0][h]+row[1][h])/2
        assert (1 if h<2 else -1)*(q-threshold)==least/2
    log(case="finite minimax",grid=len(alphas),value=str(least))


def high(d):
    # A sampler with an atom of weight 1/2 and Shannon entropy (d+1)/2.
    for r in [1,2,4,9]:
        bad=F(1,2**r)
        assert bad<=F(3,4)**r
        mass=F()
        collision=F()
        for light in range(1,r+1):
            count=math.comb(r,light)*2**((d-1)*light)
            atom=F(1,2**(d*light+r-light))
            assert atom**4<=F(1,2**d)
            mass+=atom*count
            collision+=atom*atom*count
        assert mass==1-bad
        assert (collision/mass**2)**4<=F(16,2**d)
    log(case="shannon",bits=d,heavy="1/2",entropy=str(F(d+1,2)),powers=[1,2,4,9])


def low():
    n=0
    for table in it.product(range(3),repeat=5):
        supp=Counter(table)
        for power in (1,2,3):
            D=5**power
            groups=Counter(it.product(table,repeat=power))
            assert len(groups)==len(supp)**power
            assert sum(F(x,D)*F(1,x) for x in groups.values())==F(len(groups),D)
        n+=1
    log(case="conditional collisions",tables=n,powers=[1,2,3])


def orders():
    # alpha=1/16, beta=1/32, gamma=1/4, K=2, b=80, A=82.
    for z in [2,3,7,10]:
        p=2**(2*z)
        n=p**16
        t=n**2
        d=p**80
        D=p**84
        j=d//8
        k=D-j//2
        stretch=j+k-D
        count=(D+stretch-1)//stretch
        assert count*stretch>=D and (count-1)*stretch<D
        assert k+p**3-D<=-d//32
        assert (d//4-t)//2>4*n
        assert p**4-p**3>=p**3
        assert p**2//4-2**z-2>=p
        assert F(3,4)**4<F(1,2)
        assert 2**z>math.ceil(2**(z/2))+1
        log(case="orders",log_width=32*z,log_index=2*z,steps_doubling=count)


if __name__=="__main__":
    minimax()
    for d in [8,12,16,24,64]:
        high(d)
    low()
    orders()
