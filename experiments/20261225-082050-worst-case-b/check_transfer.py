"""Exact checks for the linearization and the entropy sampler."""
from collections import Counter
import itertools as it
import math
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from check_endpoint import report


def calc(q,mode):
    P=(F(0),F(1,4),F(0),F(3,4),F(0))
    Q=(F(1,4),F(1,3),F(1,3),F(1,12),F(0))
    tv=sum(abs(u-v) for u,v in zip(P,Q))/2
    assert sum(P)==sum(Q)==1
    mu=Counter()
    v=Counter()
    c=F(0)
    trans=[]
    for seed in range(4):
        for ans in it.product((-1,1),repeat=q):
            w=F(1,4*2**q)
            prev=seed
            queries=[]
            for j,a in enumerate(ans):
                z=(prev**2+seed+mode*j+2*mode)%5
                queries.append(z)
                prev=(prev+a+j+z)%7
            o=(-1)**((sum(queries)+prev+mode*seed)%2)
            trans.append((w,queries,ans,o))
            c+=w*o
            for z,a in zip(queries,ans):
                mu[z]+=w/q
                v[z]+=o*a*w/q
    R=[(u+w+2*mu[z])/4 for z,(u,w) in enumerate(zip(P,Q))]
    h=[(u-w)/(4*R[z]) if R[z] else F(0)
       for z,(u,w) in enumerate(zip(P,Q))]
    g=sum((x-y)*t for x,y,t in zip(P,Q,h))/2
    assert g>=tv**2/2 and sum(R)==1
    assert all(abs(t)<=1 for t in h)
    for lam in ([F(1)] if q==1 else [F(1,2*q),F(1,2048*q*q)]):
        total=F(0)
        val=F(0)
        for w,queries,ans,o in trans:
            weight=w*math.prod(1+lam*a*h[z] for a,z in zip(ans,queries))
            val+=weight*o
            total+=weight
        m=c+q*lam*sum(v[z]*t for z,t in enumerate(h))
        assert total==1 and abs(val-m)<=2*q*q*lam**2
        if q==1:
            assert val==m
        # The two tags and all conditional U,V means.
        joint=[(F(1,2),F(1),c/2)]
        joint+=[(w/2,h[z],q*lam*v[z]/(2*w))
                for z,w in enumerate(R) if w]
        assert sum(a*b*w for w,a,b in joint)==m/4
        with localcontext() as ctx:
            ctx.prec=80
            def dec(x):
                return D(x.numerator)/D(x.denominator)
            def entropy(x):
                p=(1+dec(x))/2
                return -(p*p.ln()+(1-p)*(1-p).ln())/D(2).ln()
            delta=F(1,256)
            ed=sum(dec(w)*(entropy(delta*(a-b))-entropy(delta*(a+b)))
                   for w,a,b in joint)
            assert abs(ed-dec(2*delta*delta*m/4)/D(2).ln())<=dec(64*delta**4)
        report("fair transcript, adaptive weights, entropy difference",
               calls=q,rule=mode,transcripts=len(trans),lambda_value=str(lam),
               gap=str(g),tv=str(tv),residual=str(abs(val-m)),
               entropy_difference_rounded=format(ed,".8g"))


if __name__=="__main__":
    for q in (1,2,4,8):
        for m in (1,2):
            calc(q,m)
