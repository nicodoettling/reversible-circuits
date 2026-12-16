"""All random-bit branches, with literal transition and rank checks."""
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction as F
import json
from random import Random
from stack import stack_step


def emit(kind,**x):
    print(json.dumps(dict(test=kind,**x),sort_keys=True),flush=True)


def evaluate(n,w):
    p=list(range(n))
    for a,b in w:
        p[a],p[b]=p[b],p[a]
    return tuple(p)


def identities(n,r):
    if r<0 or r%2:
        return set()
    rows=defaultdict(list)
    for w in product(combinations(range(n),2),repeat=r//2):
        rows[evaluate(n,w)].append(w)
    return {a+b[::-1] for vals in rows.values() for a,b in product(vals,repeat=2)}


def profile(n,w):
    blocks=list(range(n))
    for a,b in w:
        x,y=blocks[a],blocks[b]
        blocks=[x if c==y else c for c in blocks]
    pieces=Counter(blocks[a] for a,b in w)
    assert all(v%2==0 for v in pieces.values())
    return tuple(sorted((tuple(i for i in range(n) if blocks[i]==c),v//2)
                        for c,v in pieces.items()))


def heavy(n,w):
    return sum(k for _,k in profile(n,w) if k>=2)


class Need(Exception):
    pass


class Tape:
    def __init__(self,choices):
        self.items=iter(choices)
    def getrandbits(self,b):
        x=next(self.items,None)
        if x is None:
            raise Need(b)
        assert 0<=x<1<<b
        return x


def row(n,cap,w):
    weights=Counter()
    todo=[((),F(1))]
    while todo:
        tape,prob=todo.pop()
        try:
            v=tuple(stack_step(list(w),n,cap,Tape(tape)))
        except Need as e:
            count=1<<e.args[0]
            todo.extend((tape+(u,),prob/count) for u in range(count))
        else:
            weights[v]+=prob
    assert sum(weights.values())==1 and weights[w]>=F(1,2)
    return weights


def check(n,cap):
    states=set().union(*(identities(n,r) for r in range(0,cap+1,2)))
    rows={w:row(n,cap,w) for w in sorted(states)}
    expected=F(1,8*(1<<(2*(n-1).bit_length())))
    top=Counter()
    prof={w:profile(n,w) for w in states}
    y={w:sum(k for _,k in a if k>=2) for w,a in prof.items()}
    edge_counts=Counter()
    for w,d in rows.items():
        dest=w+((0,1),)*(cap-len(w))
        top[dest]+=1
        assert dest in states
        if len(w)<cap:
            for a in combinations(range(n),2):
                assert d[w+(a,a)]==expected
        for v,q in d.items():
            assert v in states and rows[v][w]==q
            if len(v)!=len(w):
                assert q==expected and abs(len(v)-len(w))==2
                edge_counts['length']+=1
            if v!=w and len(v)==len(w):
                diff=[i for i in range(len(w)) if v[i]!=w[i]]
                assert len(diff)==2 and diff[1]==diff[0]+1
                edge_counts['level']+=1
                if prof[v]!=prof[w]:
                    edge_counts['orbit']+=1
            assert abs(y[v]-y[w])<=6
        assert evaluate(n,w)==tuple(range(n))
    assert max(top.values())==cap//2+1
    todo=[()]
    seen=set(todo)
    while todo:
        for v in rows[todo.pop()]:
            if v not in seen:
                todo.append(v)
                seen.add(v)
    assert seen==states
    count=Counter((len(w),y[w]) for w in states)
    emit('uniform_union',n=n,R=cap,size=len(states),directions=dict(edge_counts),
         top=max(top.values()),layers=[[a,b,v] for (a,b),v in sorted(count.items())],
         minimum=str(min((p for w in rows for v,p in rows[w].items() if v!=w),default=F(1))))


if __name__=='__main__':
    for n,R in [(2,0),(2,6),(3,2),(3,4),(3,6),(4,4),(4,6)]:
        check(n,R)
    for n in (2,3,4):
        try:
            stack_step([],n,3,Random(0))
            raise AssertionError('odd cap accepted')
        except ValueError:
            pass
    for seed in [71,991,1543]:
        rng=Random(seed)
        for n,R in [(3,4),(4,6),(10,32),(30,124)]:
            w=[]
            moves=Counter()
            for _ in range(5000):
                r=len(w)
                stack_step(w,n,R,rng)
                assert len(w)%2==0 and len(w)<=R and evaluate(n,w)==tuple(range(n))
                moves[len(w)-r]+=1
            emit('replay',seed=seed,n=n,R=R,changes=dict(moves))
