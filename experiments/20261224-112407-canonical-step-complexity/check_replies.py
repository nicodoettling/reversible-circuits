"""Exact checks for one-address implications."""
import itertools as it
import json
from fractions import Fraction as F


def emit(**row):
    print(json.dumps(row,sort_keys=True))


def lin(p,z):
    return sum(a*b for a,b in zip(p,z))


def tv(p,q):
    return sum(abs(x-y) for x,y in zip(p,q))/2


def trim(p,z,d):
    order=sorted(range(len(p)),key=lambda i:z[i])
    t=list(p)
    r=d
    for i in reversed(order):
        if not r:
            break
        m=min(r,t[i])
        t[i]-=m
        r-=m
    t[order[0]]+=d
    assert min(t)>=0 and sum(t)==1 and tv(t,p)<=d
    return tuple(t)


def trimming():
    for m,n in [(2,8),(3,3),(4,2)]:
        laws=[tuple(F(x,n) for x in row) for row in it.product(range(n+1),repeat=m)
              if sum(row)==n]
        tables=list(it.product([F(0),F(1,3),F(1)],repeat=m))
        for d in [F(11,100),F(1,3)]:
            count=0
            for z in tables:
                move={p:trim(p,z,d) for p in laws}
                back={p:trim(p,[-x for x in z],d) for p in laws}
                cuts=sorted(set(z))
                for p,q in it.product(laws,repeat=2):
                    bounded=0
                    for a,b in zip(cuts,cuts[1:]):
                        s=[int(x>a) for x in z]
                        left=lin(p,s)
                        right=lin(q,s)
                        assert lin(move[p],s)==max(0,left-d)
                        assert lin(back[q],s)==min(1,right+d)
                        bounded+=(b-a)*max(0,left-right-2*d)
                    assert lin(move[p],z)-lin(back[q],z)<=bounded
                    count+=1
            emit(case="tail transfer",letters=m,radius=str(d),comparisons=count)


def parity():
    for p,q in [(F(1),F(0)),(F(1,2),F(1,2)),(F(89,100),F(0)),(F(2,7),F(5,9))]:
        a=(p,1-p)
        b=(q,1-q)
        d=tv(a,b)
        for t in range(1,8):
            assert tv(a,b)==d**t
            if t==7:
                break
            # Direct parity recursion for probabilities of bits under
            # each input label, for output letter zero or one.
            first=(p,1-p)
            second=(q,1-q)
            c=tuple((x*v+y*w)/2 for x,y in zip(first,second) for v,w in zip(a,b))
            e=tuple((y*v+x*w)/2 for x,y in zip(first,second) for v,w in zip(a,b))
            assert sum(c)==sum(e)==1
            a,b=c,e
        emit(case="parity",p=str(p),q=str(q),max_power=7)


def lists():
    for n in [64,1024,65536,2**32]:
        t=(n-1).bit_length()
        assert 4*F(22,100)**t*n<1
        assert F(89,100)**(4*t)*n>=1
        assert F(21,100)/2-F(1,10)-F(1,1000)==F(1,250)
        assert F(95,100)*F(99,100)>F(2,3)
        emit(case="constants",width=n,first_length=t)


if __name__=="__main__":
    trimming()
    parity()
    lists()
