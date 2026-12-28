"""Audit the single binary decision and the middle-half bracketing rule."""
from fractions import Fraction as Q
from decimal import Decimal as D,getcontext
from itertools import product
from math import comb
from chamber import emit

getcontext().prec=110

def q4(t):
    return 1/(1+3*t.exp())

def threshold(root,digits,grid,idx,policy):
    eps=D(2)**(-digits)
    p=q4(root)
    lo,hi=0,2**grid
    S=D(hi)
    rounds=wrong=0
    worst=D(0)
    while hi-lo>8*eps*S:
        length=hi-lo
        l=lo+(length+3)//4
        r=hi-(length+3)//4
        assert r-l+1>=eps*S
        at=(l,(l+r)//2,r)[(rounds+idx)%3] if idx==2 else (l,r)[idx]
        t=D(at)/S
        gap=t*(q4(t)-p)
        run=gap>0
        if abs(gap)<eps*eps:
            old=run
            run=[False,True,not old][policy]
            wrong+=int(old!=run)
        if run:lo=at
        else:hi=at
        rounds+=1
        worst=max(worst,D(lo)/S-root,root-D(hi)/S)
        assert t>=2*eps and worst<=6*eps
        assert 4*(hi-lo)<=3*length
    err=abs(q4(D(lo+hi)/(2*S))-p)
    assert err<=3*eps
    return rounds,wrong,err/eps,worst/eps

def balance():
    # Deterministic two-row instance. Naive uniform proposals need not
    # preserve the sign when the number of choices varies by row.
    examples=0;bad=0;largest=0
    for a,b in product([2,4,8],repeat=2):
        for i,j in product(range(9),repeat=2):
            for wa in range(1,8):
                w=Q(wa,8)
                delta=[Q(1,a)-Q(i,8),Q(1,b)-Q(j,8)]
                beta=w*delta[0]+(1-w)*delta[1]
                if beta<=0:continue
                examples+=1
                naive=w*delta[0]/a+(1-w)*delta[1]/b
                if naive<0:bad+=1;largest=max(largest,beta)
                correct=w*delta[0]/a*Q(a,8)+(1-w)*delta[1]/b*Q(b,8)
                assert correct==beta/8
    emit(test="two_rows",counts=[2,4,8],grid=8,positive=examples,
         naive_negative=bad,biggest_reversed_gap=str(largest))

if __name__=="__main__":
    balance()
    for digits in [5,8,12,24,52,80]:
        grid=2*digits+3
        roots=[D(j)/32 for j in range(33)]+[D(2)**(-digits)*j/4 for j in range(1,41)]
        roots=[r for r in roots if 0<=r<=1]
        rows=[threshold(r,digits,grid,i,p) for r,i,p in product(roots,range(3),range(3))]
        emit(test="decision",epsilon_bits=digits,offer_bits=grid,checks=len(rows),
             max_rounds=max(v[0] for v in rows),wrong_answers=sum(v[1] for v in rows),
             largest_error_in_epsilon=float(max(v[2] for v in rows)),
             largest_exclusion_in_epsilon=float(max(v[3] for v in rows)))
