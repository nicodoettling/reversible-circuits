"""Exact identity-fiber checks of the one-square positional preparation."""
import itertools
import json
import platform
import subprocess
from collections import Counter
from fractions import Fraction


def swap(p,a):
    p=list(p);i,j=a;p[i],p[j]=p[j],p[i];return tuple(p)


def evaluate(n,w):
    p=tuple(range(n))
    for a in w:p=swap(p,a)
    return p


def conjugate(a,b):
    def f(i):return b[1] if i==b[0] else b[0] if i==b[1] else i
    return tuple(sorted(map(f,a)))


def run(n,m):
    edges=list(itertools.combinations(range(n),2));d=len(edges);e=tuple(range(n))
    words=[w for w in itertools.product(edges,repeat=m) if evaluate(n,w)==e]
    pairs=list(itertools.combinations(range(m),2));hits=Counter();stage_checks=0
    for i,j in pairs:
        schedule=list(range(j-1,-1,-1))+list(range(i,-1,-1))
        images={w:w for w in words}
        for k in schedule:
            nxt={}
            for original,w in images.items():
                a,b=w[k:k+2];z=w[:k]+(b,conjugate(a,b))+w[k+2:]
                assert evaluate(n,z)==e;nxt[original]=z
            assert len(set(nxt.values()))==len(words)
            images=nxt;stage_checks+=1
        for original,z in images.items():
            a,b=original[i],original[j]
            c=conjugate(a,b)
            assert z[:2]==(c,conjugate(b,c))
            assert (z[0]==z[1])==(a==b)
            hits[original]+=z[0]==z[1]
    minimum=min(Fraction(hits[w],len(pairs)) for w in words)
    bound=Fraction(m-d,d*(m-1));assert minimum>=bound
    if m>=2*d:assert minimum>=Fraction(1,2*d)
    return dict(check='one_square_preparation',N=n,m=m,identity_words=len(words),position_pairs=len(pairs),stationary_stage_checks=stage_checks,min_success=str(minimum),collision_bound=str(bound),status='passed')


if __name__=='__main__':
    print(json.dumps(dict(check='environment',python=platform.python_version(),commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),command='python3 -B experiments/20261214-143553-fixed-word-coupling/verify_preparation.py',seed=None,dependencies='standard library only')),flush=True)
    for n,m in [(3,4),(4,4),(4,6),(3,6),(2,2),(2,4)]:print(json.dumps(run(n,m),sort_keys=True),flush=True)
