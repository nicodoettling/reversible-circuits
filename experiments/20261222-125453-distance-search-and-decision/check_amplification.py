"""Deterministic finite checks of spatial amplification in local.tex."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
from check import emit
from check_local import execute, LETTERS


def scan(seq, width, core, h):
    # All starts are zero-based. The current interval is [lo,hi).
    lo=(width-core)//2
    hi=lo+core
    g,l,active=[0],[0],[]
    for i in reversed(range(len(seq))):
        x=seq[i]
        if x>=hi or x+4<=lo:
            l[-1]+=1
            continue
        active.append(i)
        if lo<=x and x+4<=hi:
            g[-1]+=1
            continue
        lo-=3
        hi+=3
        if len(g)==h:
            return None, None, ()
        g.append(0)
        l.append(0)
    return tuple(g),tuple(l),tuple(active[::-1])


def count_law(width, core, h, b):
    a=width-3
    joint=Counter()
    overflow=0
    for v in product(range(a), repeat=b):
        g,l,indices=scan(v,width,core,h)
        if g is None:
            overflow+=1
            continue
        joint[g,l]+=1
        for i in indices:
            assert 3<=v[i] and v[i]+4<=width-3
            assert all(abs(v[i]-v[j])>=4 for j in range(i) if j not in indices)
    for (g,l),cnt in joint.items():
        exp=6**(len(g)-1)
        for j,(r,s) in enumerate(zip(g,l)):
            inner=core+6*j-3
            rest=a-inner-6
            exp*=comb(r+s,r)*inner**r*rest**s
        assert cnt==exp
    assert overflow==sum(comb(b,c)*6**c*(a-6)**(b-c) for c in range(h,b+1))
    # Enumerate every split to ensure no uncounted cases.
    allmass=0
    for c in range(min(h,b+1)):
        for t in product(range(b+1),repeat=2*c+2):
            if sum(t)+c!=b:
                continue
            g,l=t[:c+1],t[c+1:]
            assert joint[g,l]>0
            allmass+=joint[g,l]
    assert allmass+overflow==a**b
    emit("spatial count law", slots=width, core=core, max_crossings=h, internal=b,
         schedules=a**b, count_vectors=len(joint), overflow=overflow)


def two_blocks():
    # Deliberately include updates across the join and in both margins.
    W=22
    events=(0,2,5,8,11,14,18)
    cases=0
    cuts=0
    for x in product(events,repeat=2):
        for y in product(events,repeat=2):
            _,_,ix=scan(x,W,4,2)
            _,_,iy=scan(y,W,4,2)
            for outside in (W-3,W-2,W-1):
                for layout in ("zababab","abzabab","abazbab","bbaazab"):
                    starts=[]; active=[]; counters=Counter()
                    for side in layout:
                        j=counters[side]
                        if side=="z":
                            loc=outside
                        else:
                            use=x if side=="a" else y
                            act=ix if side=="a" else iy
                            loc=use[j] if j<2 else 4
                            loc+=W*(side=="b")
                            if j in act:
                                active.append(len(starts))
                        starts.append(loc)
                        counters[side]+=1
                    extra=[i for i in range(len(layout)) if i not in active]
                    assert all(abs(starts[i]-starts[j])>=4
                               for i in active for j in extra if j<i)
                    w=tuple(LETTERS[(i*i+sum(starts[:i]))%3] for i in range(2*W))
                    shots=[(s,i*i+3*s) for i,s in enumerate(starts)]
                    state=execute(w,[shots[i] for i in active])
                    assert execute(w,shots)==execute(state,[shots[i] for i in extra])
                    for j in (0,1):
                        z=execute(w,[shots[i] for i in active if starts[i]//W==j])
                        assert z[j*W:(j+1)*W]==state[j*W:(j+1)*W]
                        assert z[(1-j)*W:(2-j)*W]==w[(1-j)*W:(2-j)*W]
                        cuts+=1
                    cases+=1
    emit("interleaved slots", cases=cases, extracted_contexts=cuts, slots=2*W)


def hard_population():
    # Enumerate every accepting set for m independent uniform binary inputs.
    # Conditional probabilities have denominator D for the uniform hidden slot.
    for m in (1,2,3,4):
        N=1<<m
        D=m*N//2
        ones=[i.bit_count() for i in range(N)]
        patterns=Counter()
        for mask in range(1<<N):
            count=mask.bit_count()
            right=sum(v for i,v in enumerate(ones) if mask>>i&1)
            left=m*count-right
            patterns[left,right]+=1
        tested=0
        for (u,v),freq in patterns.items():
            assert 0<=u<=D and 0<=v<=D and freq>0
            p=Q(u+v,2*D)
            for l in range(1,D+2):
                bad=Q((u<l)+(v<l),2)
                tau=Q(l,D)
                assert p<=(1-bad)**m+m*tau
                for R in (1,2,7):
                    failure=((1-Q(u,D))**R+(1-Q(v,D))**R)/2
                    assert failure<=bad+(1-min(tau,1))**R
                    tested+=1
            # t is success against a single negative with bit 1 always.
            # The true uniform and negative laws have variation 1/2.
            t=Q(v,D)
            for R in (1,2,7):
                acc=1-((1-Q(u,D))**R+(1-Q(v,D))**R)/2
                negative=1-(1-t)**R
                assert negative<=R*t and abs(acc-negative)<=Q(1,2)
        assert sum(patterns.values())==1<<N
        emit("success sets", intervals=m, events=1<<N,
             conditional_pairs=len(patterns), threshold_tests=tested)


if __name__=="__main__":
    for parameters in ((22,4,2,3),(22,4,2,4),(24,6,2,3),(28,4,3,3)):
        count_law(*parameters)
    two_blocks()
    hard_population()
