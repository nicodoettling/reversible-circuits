"""Exact finite checks for common-endpoint histories, equality and separation."""
from collections import Counter
from itertools import product, permutations
from fractions import Fraction as Q
from check_prefix import emit


LETTERS=tuple(product(range(2),repeat=3))


def step(x,k):
    hold,i,t=k
    return x if hold or x not in (i,i+1) else i+t


def apply(x,tape):
    for k in tape:
        x=step(x,k)
    return x


def partial():
    examples=transitions=0
    for b in (0,1):
        for i in range(2):
            for x0 in range(3):
                for x1 in sorted({step(x0,(0,i,a)) for a in range(2)}):
                    start=(x0,x1)[b]
                    observed=Counter()
                    honest=Counter()
                    density=Counter()
                    for a in LETTERS:
                        z=step(start,a)
                        rev=[k for k in LETTERS if k[:2]==a[:2] and step(z,k)==start]
                        bridge=[k for k in LETTERS if ((k[0]==1) if b==0 else
                                     (k[:2]==(0,i) and step(start,k)==x0))]
                        assert rev and bridge
                        for r,t in product(rev,bridge):
                            assert apply(z,(r,t))==x0
                            for u,v in product(LETTERS,repeat=2):
                                y=apply(x0,(u,v))
                                assert apply(start,(a,r,t,u,v))==y
                                weight=Q(1,len(rev)*len(bridge))
                                observed[a,z,step(x0,u),v,y]+=weight
                                density[a,r,t,u,v]+=weight*64
                                transitions+=1
                        for u,v in product(LETTERS,repeat=2):
                            honest[a,z,step(x0,u),v,apply(x0,(u,v))]+=1
                    assert observed==honest and max(density.values())<=64
                    assert sum(density.values())==8**5
                    examples+=1
    emit("reversed prefix and prescribed bridge",states=3,marks=2,
         length=5,p=1,q=1,sides=examples,paths=transitions)


def value(a,b):
    # Every subset of either set of equiprobable histories is tested.
    best=Q()
    boxes=0
    for u,v in product(range(1<<len(a)),range(1<<len(b))):
        x={z for i,z in enumerate(a) if (u>>i)&1}
        y={z for i,z in enumerate(b) if (v>>i)&1}
        if x.isdisjoint(y):
            best=max(best,Q(u.bit_count(),len(a))+Q(v.bit_count(),len(b))-1)
            boxes+=1
    tv=sum(max(Q(a.count(j),len(a))-Q(b.count(j),len(b)),0) for j in set(a))
    assert best==tv
    return best,boxes


def rectangles():
    boxes=0
    tests=0
    for a,b in product(product(range(3),repeat=3),repeat=2):
        if set(a)&set(b):
            d,num=value(a,b)
            boxes+=num
            tests+=1
    emit("all pairs of three-outcome maps on three histories with a collision",
         pairs=tests,disjoint_boxes=boxes)
    a=tuple(step(0,u) for u in LETTERS)
    b=tuple(step(1,u) for u in LETTERS)
    d,num=value(a,b)
    emit("one ordinary attempt from adjacent starts",out0=a,out1=b,
         excess=str(d),disjoint_boxes=num)


def dual():
    # Integrate all quarter-integer thresholds with a private outcome on each side.
    hist=(0,0,1),(1,2,2)
    pairs=[(i,j) for i,a in enumerate(hist[0]) for j,b in enumerate(hist[1]) if a==b]
    values=0
    for row in product(range(5),repeat=6):
        a,b=row[:3],row[3:]
        c=max(a[i]+b[j] for i,j in pairs)
        integral=0
        for t in range(-4,8):
            # Interval midpoint t+1/2 measured in units of 1/4.
            assert all(a[i]<=t or b[j]<c-t for i,j in pairs)
            integral+=sum(x>t for x in a)+sum(x>=c-t for x in b)-3
        assert integral==sum(a)+sum(b)-3*c
        values+=1
    d,num=value(*hist)
    # Any compatible law is supported on the unique pair.
    assert 2*d==Q(4,3)
    emit("threshold integral with missing support",means=values,
         H=str(d),rho="4/3",compatible_pairs=len(pairs))


if __name__=="__main__":
    partial()
    rectangles()
    dual()
