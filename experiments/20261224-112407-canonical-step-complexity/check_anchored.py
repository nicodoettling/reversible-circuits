"""Fixed-record density comparison and resolution of extreme likelihoods."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import lcm
from contextlib import redirect_stdout
import io
with redirect_stdout(io.StringIO()):
    from check_native import rec, glue, emit


def experiment(t):
    # Three commuting letters. The record distinguishes only some swaps.
    m=5
    words=list(product(range(3),repeat=m))
    f4=defaultdict(list)
    for x in product(range(3),repeat=4):
        f4[tuple(x.count(i)%2 for i in range(3))].append(x)
    s=lcm(*(len(g) for g in f4.values()))
    den=2*(m-3)*s
    rows={}
    fibers=defaultdict(list)
    one=Counter()
    for x in words:
        fibers[rec(x)].append(x)
        row=Counter({x:den//2})
        for i in range(m-3):
            block=f4[tuple(x[i:i+4].count(a)%2 for a in range(3))]
            for u in block:
                row[x[:i]+u+x[i+4:]]+=s//len(block)
        rows[x]=row
        for y,k in row.items():
            one[rec(x),rec(y)]+=k
    assert all(one[b,a]==h for (a,b),h in one.items())
    # Row classification is conducted at several fixed remote records.
    for y in ((0,0,1,1,2),(0,1,0,1,2),(2,2,2,2,2)):
        c=rec(y)
        pc={x:int(rec(x)==c) for x in words}
        for _ in range(t):
            pc={x:sum(pc[z]*v for z,v in rows[x].items()) for x in words}
        P={a:F(sum(pc[x] for x in group),len(group)*den**t)
           for a,group in fibers.items()}
        R=F(sum(pc[x] for x in words if x[0]==x[1] and x[2]==x[3]),den**t*len(fibers[c]))
        if not R:
            continue
        joint=Counter()
        for x in words:
            if x[0]==x[1] and x[2]==x[3]:
                joint[x[:4],rec(x[4:])]+=F(pc[x],den**t*len(fibers[c]))/R
        assert sum(joint.values())==1
        ratio=F(0)
        E=F(0)
        cases=0
        for (prefix,z),prob in joint.items():
            if not prob:
                continue
            b0=prob*len(fibers[c])*R
            assert b0==F(pc[prefix+next(x[4:] for x in words if rec(x[4:])==z)],den**t)
            a=glue(rec(prefix),z)
            E+=prob*P[a]/b0
            assert P[a]*m**4>=b0
            for second in f4[0,0,0]:
                b=glue(rec(second),z)
                assert one[a,b]>0
                omega=F(one[a,b],2*den*len(fibers[c]))*(P[a]+P[b])
                if P[a]+P[b]:
                    forward=F(one[a,b],den*len(fibers[c]))*P[a]
                    assert forward/(2*omega)==P[a]/(P[a]+P[b])
                    ratio=max(ratio,prob/omega)
                    cases+=1
        assert E<=9/R
        emit("fixed remote record", lag=t, y=y, root_fiber=len(fibers[c]),
             prefix_return=R, comparisons=cases, mean_ratio=E,
             maximum_density=ratio)


def thresholds(u):
    ts=range(-12*u,12*u+1)
    prior=lambda i:F(2)**i/(1+F(2)**i)
    assert sum(map(prior,ts))*2==len(ts)
    vals=[F(0),F(1)]+[1-prior(i) for i in range(-16*u,16*u+1)]
    count=0
    for theta in vals:
        for i in ts:
            w=1-prior(i)
            f=theta*(1-w)
            b=(1-theta)*w
            assert 2*(f+b)>=F(2)**(-12*u)
            both=f/(f+b)
            s1=theta*prior(i)
            s2=(1-theta)*(1-prior(i))
            assert both==s1/(s1+s2)
            if 0<theta<1:
                assert ((1-both)/both)*F(2)**i==(1-theta)/theta
            count+=1
    emit("calibration",u=u, cases=count, grid=len(ts),endpoint_scores=2)


if __name__=="__main__":
    for t in (0,1,4):
        experiment(t)
    for u in (1,3,7):
        thresholds(u)
