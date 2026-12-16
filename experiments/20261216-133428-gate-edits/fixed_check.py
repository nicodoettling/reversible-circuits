"""Global fixed ranks, connected endpoint decoder and explicit success."""
from itertools import product, combinations, permutations
from collections import Counter, defaultdict
from fractions import Fraction as F
from random import Random
from check import emit, identities, evaluate, profile
from fixed import ConnectedRanks, FixedWalk, direct


def connected(n,t):
    words=defaultdict(set)
    labels=tuple(range(n))
    for w in product(combinations(labels,2),repeat=t):
        deg=list(labels)
        for a,b in w:
            x,y=deg[a],deg[b]
            deg=[x if j==y else j for j in deg]
        if len(set(deg))==1:
            words[evaluate(n,w)].add(w)
    source=ConnectedRanks()
    for g in permutations(labels):
        k=source.count(direct.cycle_type(g),t)
        assert k==len(words[g])
        assert {tuple(source.decode(labels,g,t,i)) for i in range(k)}==words[g]
    emit('connected_ranks',n=n,t=t,words=sum(map(len,words.values())),
         endpoints=sum(bool(w) for w in words.values()),table=len(source.table))


def full(n,m):
    words=identities(n,m)
    walk=FixedWalk(n,m)
    source=walk.source
    frequency=Counter(max((len(s) for s,k in profile(n,w)),default=0) for w in words)
    assert source.total==len(words)
    assert Counter(source.maximum)==frequency
    exact=F(sum(source.weight[v]*a for v,a in frequency.items()),len(words))
    assert source.E==exact and F(1,8)<exact*walk.refresh_probability<=F(1,4)
    seen=set()
    for i in range(source.total):
        w=tuple(source.decode(i))
        assert w in words and w not in seen
        seen.add(w)
    assert seen==words
    changes=0
    for seed in [71,991,1543]:
        rng=Random(seed)
        old=profile(n,walk.word)
        for _ in range(500):
            w=tuple(walk.step(rng))
            assert w in words
            new=profile(n,w)
            changes+=new!=old
            old=new
    emit('fixed',n=n,m=m,words=len(words),largest=sorted(frequency.items()),
         profile_changes=changes,E=str(exact),refresh=str(walk.refresh_probability))


def probe(n,m):
    walk=FixedWalk(n,m)
    source=walk.source
    for i in [0,source.total//7,source.total//2,source.total-1]:
        w=source.decode(i)
        assert len(w)==m and evaluate(n,w)==tuple(range(n))
    emit('instance',n=n,m=m,E=str(source.E),bits=walk.bits,
         refresh=str(walk.refresh_probability),counts=source.maximum)


if __name__=='__main__':
    for n,t in [(1,0),(2,2),(3,3),(3,5),(4,4),(4,5),(4,6)]:
        connected(n,t)
    for n,m in [(2,0),(2,6),(3,2),(3,4),(3,6),(4,4),(4,6),(5,6)]:
        full(n,m)
    for n,m in [(5,8),(8,12),(12,16),(50,16),(24,20)]:
        probe(n,m)
    for n in (2,3,4):
        try:
            FixedWalk(n,3)
            raise AssertionError('odd length')
        except ValueError:
            pass
    w=FixedWalk(3,48)
    assert w.source is None
    for seed in [71,991,1543]:
        v=w.draw(Random(seed))
        assert evaluate(3,v)==(0,1,2) and len(v)==48
    emit('dense_dispatch',n=3,m=48,method='EX.5')
