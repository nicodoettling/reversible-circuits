"""Finite exact controls for the planted graph comparisons."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
import importlib.util
import json
from pathlib import Path


def report(**record):
    print(json.dumps(record, sort_keys=True, default=str))


def checker():
    path=Path(__file__).resolve().parents[1]/"20261221-141808-unmarked-clock"/"check.py"
    spec=importlib.util.spec_from_file_location('clock',path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Chain(5)


def verify_color():
    # A two-start analog with one start of each color, on all 243 states.
    chain=checker()
    x=[Q((i*i+17*i+5)%13,13) for i in range(chain.n)]
    def step(v,b):
        return [Q(z+y,2) for z,y in zip(v,chain.proj(v,b))]
    for m in (1,2,3,5):
        laws=[[Q()]*chain.n for _ in range(2)]
        covariance=[Q()]*chain.n
        for seq in product((0,1), repeat=m):
            v=x
            for b in reversed(seq):
                v=step(v,b)
            for i,z in enumerate(v):
                covariance[i]+=z*Q(sum(1-2*b for b in seq),m*2**m)
                for b in (0,1):
                    laws[b][i]+=z*Q(seq.count(b),m*2**(m-1))
        assert all((u-y)/2==z for u,y,z in zip(*laws,covariance))
        assert all((u+y)/2==z for u,y,z in zip(*laws,chain.powers(x,m)[m]))
        report(test="conditioned_time",m=m,words=chain.n)


def graph(p,a,edges):
    h=1+max(max(e) for e in edges)
    assert 0<=p-a<=p+a<=1
    marginal=Counter()
    for sigma in product((-1,1),repeat=h):
        law=[p+a*sigma[i]*sigma[j] for i,j in edges]
        for x in product((0,1),repeat=len(edges)):
            mass=Q(1,2**h)
            for b,z in zip(x,law):
                mass*= z if b else 1-z
            marginal[x]+=mass
    assert sum(marginal.values())==1
    def null(x):
        return p**sum(x)*(1-p)**(len(x)-sum(x))
    tv=sum(abs(q-null(x)) for x,q in marginal.items())/2
    if len(edges)==h-1:
        assert tv==0
    if h==3 and len(edges)==3:
        assert sum(q*(x[0]-p)*(x[1]-p)*(x[2]-p) for x,q in marginal.items())==a**3
    report(test='graph', p=p,a=a, edges=edges,tv=tv)


def covariance_checks():
    checks=0
    for p,a in [(Q(1,2),Q(1,5)),(Q(1,4),Q(1,4)),(Q(1,2),Q())]:
        for signs in product((-1,1),repeat=3):
            mass=[p+a*signs[0]*signs[1],p+a*signs[1]*signs[2]]
            moment=sum((x-p)*(y-p)*(mass[0] if x else 1-mass[0])*
                       (mass[1] if y else 1-mass[1]) for x,y in product((0,1),repeat=2))
            assert moment==a*a*signs[0]*signs[2]
            checks+=1
    report(test='two_step_mean',checks=checks)


def derivative():
    cases=0
    for r in range(1,5):
        for signs in product((-1,1),repeat=r):
            for t in (Q(-3,4),Q(),Q(2,7)):
                p,d=Q(2,5),Q(1,5)
                ps=[p+t*s*d for s in signs]
                total=der=Q()
                means=[[Q(),Q()] for _ in range(r)]
                for x in product((0,1),repeat=r):
                    if (sum((j+7)*b for j,b in enumerate(x))%5)>=2:
                        continue
                    w=Q(1)
                    for b,u in zip(x,ps):
                        w*=u if b else 1-u
                    total+=w
                    for j,b in enumerate(x):
                        v=w/(ps[j] if b else 1-ps[j])
                        means[j][b]+=v
                        der+=d*signs[j]*(1 if b else -1)*v
                assert der==sum(s*d*(g[1]-g[0]) for s,g in zip(signs,means))
                assert sum(u*(1-u)*(g[1]-g[0])**2 for u,g in zip(ps,means))<=total*(1-total)
                cases+=1
    report(test='star_derivative',cases=cases)


def padding():
    for alpha,eta,delta in [(Q(1,32),Q(1,8),Q(1,4)),(Q(1,13),Q(1,4),Q(1,2)),
                             (Q(1,5),Q(3,4),Q(4,5))]:
        assert 3*alpha < eta < delta
        for k in (3,6,9,13):
            n=(2**k)**alpha.denominator
            S=(2**k)**alpha.numerator
            assert S**alpha.denominator==n**alpha.numerator
            assert S**3<=2*n**4+5
            assert n<=(S+2)**(int(2/alpha)+1)
        report(test="scales",alpha=alpha,eta=eta,delta=delta)


if __name__=="__main__":
    verify_color()
    for p,a in [(Q(1,2),Q(1,3)),(Q(1,4),Q(1,4)),(Q(1,3),Q())]:
        for E in [[(0,1),(1,2),(2,3)],[(0,1),(0,2),(0,3)],
                  [(0,1),(1,2),(2,0)],list(combinations(range(4),2))]:
            graph(p,a,E)
    covariance_checks()
    derivative()
    padding()
