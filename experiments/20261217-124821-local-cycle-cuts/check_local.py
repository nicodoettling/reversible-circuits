"""Literal full-state rows, independent return checks and exact flow tests."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb, lcm
import json
import random

from cuts import tables, counts, thresholds
from local import pair_step, spellings, evaluate, flip, pairs, cycles, support


def literal(n,w):
    out=[]
    for x in range(n):
        for t in reversed(w):
            x=flip(t,x)
        out.append(x)
    return tuple(out)


def words(n,m):
    edges=list(combinations(range(n),2))
    if m==0:
        yield ()
    elif m>0:
        for w in product(edges,repeat=m-1):
            p=literal(n,w)
            last=tuple(i for i,a in enumerate(p) if i!=a)
            if len(last)==2:
                yield w+(last,)


def observations(n,w):
    def kind(z):
        return tuple(sorted(map(len,cycles(literal(n,z),range(n)))))
    blocks=[{i} for i in range(n)]
    for a,b in w:
        hit=[x for x in blocks if a in x or b in x]
        blocks=[x for x in blocks if x not in hit]+[set.union(*hit)]
    comps=tuple(sorted((tuple(sorted(x)),sum(a in x for a,b in w)) for x in blocks))
    assert pairs(w)==sum(len(x)==2 and k==2 for x,k in comps)
    return (tuple(kind(w[:j]) for j in range(len(w)+1)),w,tuple(sorted(Counter(w).items())),
            sum(a==b for a,b in zip(w,w[1:])),comps,
            tuple(kind(w[i:i+h]) for h in range(2,6) for i in range(len(w)-h+1)))


class Bits:
    def __init__(self,tape):
        self.tape=iter(tape)

    def getrandbits(self,k):
        x=next(self.tape)
        assert 0<=x<2**k
        return x


def check(n,m):
    S=set(words(n,m))
    E=list(combinations(range(n),2))
    d=len(E)
    fibers=defaultdict(set)
    for ab in product(E,repeat=2):
        fibers[literal(n,ab)].add(ab)
    qs={w:pairs(w) for w in S}
    hist=Counter(qs.values())
    cols=[Counter(),Counter()]
    flux=Counter()
    adjacency={}
    M=2**max(0,m-2).bit_length()
    D=2**(2*(n-1).bit_length())
    denom=[2*max(1,m-1)*lcm(d,2,3),2*M*D]
    tested=set()
    obs=[set() for _ in range(6)]
    for w in S:
        assert evaluate(n,w)==literal(n,w)==tuple(range(n))
        for seen,z in zip(obs,observations(n,w)):
            seen.add(z)
        row=Counter()
        for i in range(m-1):
            ab=w[i:i+2]
            opts=spellings(n,*ab)
            assert len(set(opts))==len(opts) and set(opts)==fibers[literal(n,ab)]
            dyad=D if ab[0]==ab[1] else 2**(len(opts)-1).bit_length()
            if (i,ab) not in tested and n>2:
                tested.add((i,ab))
                targets=Counter()
                for j in range(dyad):
                    u=list(w)
                    tape=divmod(j,2**(n-1).bit_length()) if ab[0]==ab[1] else (j,)
                    pair_step(u,n,Bits((1,i,*tape)))
                    assert tuple(u[:i]+u[i+2:])==w[:i]+w[i+2:]
                    targets[tuple(u[i:i+2])]+=1
                targets[ab]-=dyad-len(opts)
                assert targets==Counter(opts)
            for cd in opts:
                u=w[:i]+cd+w[i+2:]
                assert u in S
                if u==w:
                    continue
                assert u not in row
                a,b=lcm(d,2,3)//len(opts),D//dyad
                row[u]=(a,b)
                cols[0][u]+=a
                cols[1][u]+=b
                if qs[w]!=qs[u]:
                    assert ab[0]==ab[1]
                    flux[qs[w],qs[u]]+=1
        adjacency[w]=row
        for j in range(2):
            stay=denom[j]-sum(ab[j] for ab in row.values())
            assert 2*stay>=denom[j]
            cols[j][w]+=stay
    for w,row in adjacency.items():
        for u,ab in row.items():
            assert adjacency[u][w]==ab
    for j in range(2):
        assert cols[j]==Counter({w:denom[j] for w in S})
    visited=set()
    todo=[min(S)]
    while todo:
        w=todo.pop()
        if w not in visited:
            visited.add(w)
            todo.extend(adjacency[w])
    assert visited==S
    expected,F=counts(n,m,tables(6))
    assert hist==expected and flux==Counter({k:(m-1)*v for k,v in F.items()})
    for seed in (71,991,1543):
        rng=random.Random(seed)
        u=list(min(S))
        for _ in range(300):
            w=tuple(u)
            pair_step(u,n,rng)
            assert tuple(u)==w or tuple(u) in adjacency[w]
    print(json.dumps(dict(n=n,m=m,words=len(S),edges=sum(map(len,adjacency.values()))//2,
                          q_hist=hist,observation_sizes=list(map(len,obs)),passed=True),sort_keys=True))


if __name__=='__main__':
    for n in range(2,5):
        for m in range(7):
            if m%2:
                assert not list(words(n,m))
            else:
                check(n,m)
    for n,m in [(5,4),(6,4),(5,6),(6,6)]:
        check(n,m)
