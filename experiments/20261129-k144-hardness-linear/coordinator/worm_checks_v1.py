"""Exact finite stationary and absolute endpoint checks for unequal native arms."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
import platform
import random

from clock_checks_v1 import eval_half
from grid_checks_v1 import predicted
import worm_grid_v2 as worm


def value(columns,mask):
    s=0
    for i,c in enumerate(columns):
        if mask>>i&1:
            s^=c
    return s


def weight(counts,mask):
    v=1
    for i,arms in enumerate(counts):
        v*=arms[mask>>i&1]
    return v


def detailed():
    cols=[3,6,5,12,10,9]
    arms=[(5,1),(3,2),(4,4),(7,1),(2,1),(3,1)]
    states=[m for m in range(1<<len(cols)) if value(cols,m).bit_count()<=2]
    pi={m:weight(arms,m) for m in states}
    steps={}
    for m in states:
        row=Counter()
        row[m]+=Fraction(1,2)
        for i in range(8):
            if i>=len(cols):
                vals=iter((1,i))
                q,_=worm.worm_step(cols,arms,m,value(cols,m),lambda width:next(vals))
                row[q]+=Fraction(1,16)
                continue
            den=1<<(arms[i][0]-1).bit_length()
            for z in range(den):
                vals=iter((1,i,z))
                q,b=worm.worm_step(cols,arms,m,value(cols,m),lambda width:next(vals))
                assert b==value(cols,q)
                row[q]+=Fraction(1,16*den)
        assert sum(row.values())==1
        steps[m]=row
    for m in states:
        for q,v in steps[m].items():
            assert pi[m]*v==pi[q]*steps[q][m]
    parts=Counter()
    for m in range(1<<len(cols)):
        parts[value(cols,m)]+=weight(arms,m)
    assert max(parts.values())==parts[0]
    return [len(states),sum(q!=m for m,row in steps.items() for q in row),parts[0]]


def local_flags():
    class Triangle:
        columns=(3,6,5)
        edges=(0,1,2)
        kernel=(7,)
        @staticmethod
        def syndrome(mask):
            return value(Triangle.columns,mask)
        @staticmethod
        def lift(syndrome,free):
            return (0,1,2,3)[(0,3,6,5).index(syndrome)] ^ (7 if free else 0)
    table=Triangle()
    cols=[c for _ in range(2) for c in table.columns for _ in range(2)]
    arms=[(3,2)]*len(cols)
    initial,updated=Counter(),Counter()
    successful=0
    for m in range(1<<len(cols)):
        if value(cols,m):
            continue
        w=weight(arms,m)
        initial[m]=4*w
        for payload in range(4):
            q=worm.program(table,m,payload,2)
            updated[q]+=w
            assert value(cols,q)==0
            if len(worm.flags(table,m))>=2:
                successful+=1
                coords=table.lift(table.syndrome(worm.first_row_mask(q,3)),0)
                assert coords==payload
    assert initial==updated and successful
    return [len(initial),successful,sum(initial.values())]


def native():
    table=worm.GridTemplate(2)
    mask=0
    n=len(table.edges)
    for i in worm.forest_indices(table):
        mask|=(1<<(2*i))|(1<<(2*n+2*i+1))
    probes=[(1,1,1,1,1,1),(1<<38,2,1<<19,1,1,1),(2,1<<19,1,1<<19,1,1)]
    variations=[]
    for payload in range(8):
        rng=random.Random(173312+payload)
        q=worm.program(table,mask,payload,3)
        row=worm.first_row_mask(q,n)
        targets=worm.flags(table,q)[:3]
        coords=table.lift(table.syndrome(row),0)
        assert sum((coords>>i&1)<<j for j,i in enumerate(targets))==payload
        w=worm.emit(table,q,worm.TwoMarkArms(),342,rng.getrandbits,True)
        for p in probes:
            assert eval_half(19,w[:len(w)//2],p)==predicted(19,table,row,p)
            assert eval_half(19,w,p)==p
        variations.append([payload,row,len(w)])
    calls=[]
    for s,seed in product((15,448),(19777,28892,38932)):
        rng=random.Random(seed)
        w=worm.sample(s,rng.getrandbits)
        p=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
        assert len(w)==36*s and eval_half(s,w,p)==p
        calls.append([s,seed,len(w)])
    return [variations,calls]


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"detailed":detailed(),
                      "flags":local_flags(),"native":native()},indent=2))
