"""Finite behavior of the implicit chain, without reading the whole rank in step."""
from collections import Counter
import json
from random import Random
from codebook import Grouped
from walk import make_cursor,exact
from check_grouped import counts
from check_cursor import Tape
from check_sampler import SEEDS


def jump(n,m):
    S=Grouped(n,m)
    w=((0,1),)*m
    r=S.encode(w)
    x=make_cursor(S,r)
    T=1<<(S.bits-x.h)
    # Choose the highest possible number of isolated pairs for this suffix.
    for (q,v),start,end in reversed(list(S.intervals())):
        h=(start-r%T+T-1)//T
        if h*T+r%T<end:
            break
    assert q>0
    best=None
    for u in range(h,min(h+100,(end-1-r%T)//T+1)):
        y=make_cursor(S,r)
        y.step(Tape(1,1,u,y.digits[0],u))
        assert x.digits==y.digits and x.head!=y.head and y.read()==u*T+r%T
        out=S.decode(y.read())
        assert counts(out)==(q,v)
        changed=sum(a!=b for a,b in zip(w,out))
        best=max(best or (0,), (changed,u,out))
        if changed==m:
            break
    changed,u,out=best
    row=dict(n=n,m=m,L=x.L,bits=S.bits,head_bits=x.h,old=x.head,new=u,changed=changed,
             old_profile=[0,2],new_profile=[q,v],new_word=out)
    if n==100 and m==20:
        assert changed==m and q>7
        # The finite nonthreshold cut studied in Section 37.
        inside={0,1,2,3,4,5,7}
        entries=[(a,b) for (j,_),a,b in S.intervals() if j not in inside]
        assert 2*sum(b-a for a,b in entries)>S.space
        bound=sum((b-a)//T for a,b in entries)/(1<<x.h)
        row.update(conditional_exit_bound=bound,unconditional_exit_bound=bound/4)
    print(json.dumps(row,sort_keys=True),flush=True)


def check(n,m,trials):
    S=Grouped(n,m)
    for rev in (False,True):
        for seed in SEEDS:
            rng=Random(seed)
            x=make_cursor(S,S.encode(((0,1),)*m),reversible=rev)
            length=Counter()
            profiles=Counter()
            for _ in range(trials):
                t=exact(x,rng)
                length[t]+=1
                assert x.position()==x.L
                r=x.read()
                assert r<S.space
                w,aux=S.decode(r,False,True)
                assert S.encode(w,aux)==r
                profiles[counts(w)]+=1
                y=make_cursor(S,r,x.phase,rev)
                assert x.flags==y.flags
            print(json.dumps(dict(n=n,m=m,L=x.L,seed=seed,trials=trials,reversible=rev,
                  min_steps=min(length),max_steps=max(length),sum_steps=sum(t*k for t,k in length.items()),
                  profiles=[[q,v,k] for (q,v),k in sorted(profiles.items())]),sort_keys=True),flush=True)


if __name__=='__main__':
    for n,m in [(6,6),(10,8),(100,20),(196,28),(1200,80)]:
        jump(n,m)
    for n,m,trials in [(3,4,48),(4,4,48),(4,6,48),(6,8,36),(100,20,16),(2**256,12,5)]:
        check(n,m,trials)
