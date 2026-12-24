"""Exact tests of transport with a quotient that is not Markov."""
from contextlib import redirect_stdout
import io
import json
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import exp

with redirect_stdout(io.StringIO()):
    from check_records import H, lam, real, n

Q={(a,b):lam[1][a,b]*n/H[a] for a,b in product(H,repeat=2)}


def emit(case, **vals):
    print(json.dumps(dict(case=case, **vals), sort_keys=True))


def tv(p,q):
    return sum(abs(p[x]-q[x]) for x in set(p)|set(q))/2


def conductance(t):
    old,target=lam[t+1],lam[t]
    flow=Counter()
    for (a,b,_,c),m in real(t+1,False).items():
        flow[a,b,c]+=m
    assert all(sum(flow[a,b,c] for b in H)==old[a,c] for a,c in old)
    assert all(sum(flow[a,b,c] for a in H)==target[b,c] for b,c in target)
    moves={}
    proposals=0
    for a,c in product(H,repeat=2):
        law=Counter({a:F(1)})
        for b in H:
            x,y=target[a,c]*Q[a,b],target[b,c]*Q[b,a]
            if x+y and a!=b:
                lazy_move=Q[a,b]*y/(2*(x+y))
                law[b]+=lazy_move
                law[a]-=lazy_move
                assert target[a,c]*lazy_move==x*y/(2*(x+y))
                assert target[a,c]*lazy_move>=min(x,y)/4
                proposals+=1
        moves[a,c]=law
        assert min(law.values())>=0 and sum(law.values())==1

    def apply(law):
        out=Counter()
        for (a,c),m in law.items():
            for b,u in moves[a,c].items():
                out[b,c]+=m*u
        return out

    assert apply(target)==target
    delta=F(1,36)
    bad=0
    for (a,b,c),m in flow.items():
        if a==b:
            continue
        if min(Q[a,b],Q[b,a])<delta or old[a,c]>4*target[a,c]:
            bad+=m
        else:
            assert m*delta<=16*target[a,c]*moves[a,c][b]
    assert sum(m for (a,c),m in old.items() if m>4*target[a,c])<=2*exp(-(t+1)/8)
    q=old
    for i in range(24):
        q=apply(q)
        f={s:int(q[s]>target[s]) for s in moves}
        h=f
        for _ in range(i+1):
            h={(a,c):sum(m*h[b,c] for b,m in row.items()) for (a,c),row in moves.items()}
        form=sum(m*target[a,c]*(h[a,c]-h[b,c])**2
                 for (a,c),row in moves.items() for b,m in row.items())/2
        diff=sum(m*(h[a,c]-h[b,c]) for (a,b,c),m in flow.items())
        assert diff==tv(q,target)
        assert max(0,diff-bad)**2*delta<=32*form
        assert form*(2*(i+1)+1)<=1
    emit("transport",lag=t,proposals=proposals,bad=str(bad),TV_start=float(tv(old,target)),
         TV_end=float(tv(q,target)),one_step_checks=i+1)


def fallback(T):
    delta=F(1,5)
    large=lam[T]
    tracked=lam[T]
    lost=0
    for l in range(T,0,-1):
        next_law=Counter()
        lower=Counter()
        for (a,c),mass in large.items():
            for b in H:
                next_law[b,c]+=mass*Q[a,b]
        for (a,b,_,c),mass in real(l,False).items():
            if Q[a,b] < delta:
                lost+=mass
            elif mass:
                lower[b,c]+=tracked[a,c]*mass/lam[l][a,c]
        assert all(next_law[s]>=delta**(T-l+1)*v for s,v in lower.items())
        assert sum(lower.values())>=1-lost
        large,tracked=next_law,lower
    joined=sum(large[x,x] for x in H)
    assert joined>=delta**T*sum(tracked.values())>0
    emit("fallback",duration=T,joined=str(joined),submass=str(sum(tracked.values())))


if __name__=="__main__":
    for t in range(9):
        conductance(t)
    for T in (1,3,7):
        fallback(T)
