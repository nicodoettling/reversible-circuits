"""Exhaustive completions, arbitrary tree slots and the uniform correction."""
from collections import Counter
from itertools import permutations, combinations
from math import comb, log
from fractions import Fraction as F
from random import Random
from check import emit, identities, evaluate, profile
from tree_walk import swap, cycles, completions, volume, decode, multiplicity, step, Global
from jump import tree_positions, conjugate
from refresh import count_table


def all_suffixes(v,R):
    labels=tuple(range(v))
    rows={p:int(cycles(p)==(v,)) for p in permutations(labels)}
    entries=0
    for i in range(R+1):
        for p,k in rows.items():
            assert completions(cycles(p),i)==k
            entries+=1
        if i<R:
            rows={p:sum(rows[swap(p,t)] for t in combinations(labels,2)) for p in rows}
    emit('suffix',v=v,max_r=R,entries=entries,from_id=rows[labels])


def greedy_ranks(v,w):
    slots=tree_positions(w)
    t=len(w)
    pulled=list(w)
    for i,j in enumerate(slots):
        for k in reversed(range(i,j)):
            a,b=pulled[k:k+2]
            pulled[k:k+2]=(b,conjugate(a,b))
    rem=pulled[v-1:]
    k=0
    for i in range(t):
        k+=i in slots
        assert len(tree_positions(rem[:i+1-k]))<=k


def connected(v,t):
    labels=tuple(range(v))
    words={w for w in identities(v,t) if len(tree_positions(w))==v-1}
    z=volume(v,t)
    pairs=set()
    counts=Counter()
    for i in range(z):
        w,S=decode(v,t,i)
        assert w in words and (w,S) not in pairs
        assert len(tree_positions(tuple(w[j] for j in S)))==v-1
        assert evaluate(v,w)==labels
        counts[w]+=1
        pairs.add((w,S))
    assert set(counts)==words
    for w in words:
        greedy_ranks(v,w)
        assert multiplicity(v,w)==counts[w]==sum(
            len(tree_positions(s))==v-1 for s in combinations(w,v-1))
    dist=Counter(counts.values())
    for i in dist:
        # Exact diagonal holds and symmetry on each class of directed edges.
        hold=1-sum(F((dist[j]-(i==j))*j,2*z)*min(1,F(i,j)) for j in dist)
        assert hold>=F(1,2)
        for j in dist:
            assert F(j,2*z)*min(1,F(i,j))==F(i,2*z)*min(1,F(j,i))
    x=(t-2*v+4)*2**(v-2)
    assert min(dist)<=x
    emit('connected',v=v,t=t,words=len(words),codes=z,multiplicities=sorted(dist.items()),
         gap_if_nontrivial=str(F(min(dist)*len(words),2*z)))
    for seed in [71,991,1543]:
        w=min(words)
        rng=Random(seed)
        for _ in range(500):
            w=step(v,w,rng)
            assert w in words


def obstruction():
    C,_=count_table(32,144)
    for v in [4,8,12,16,24,32]:
        for t in [2*v-2,4*v,2*v*v.bit_length()]:
            if t>144:
                continue
            w=tuple((0,i) for i in range(1,v) for _ in range(2))+((0,1),)*(t-2*v+2)
            assert evaluate(v,w)==tuple(range(v))
            x=(t-2*v+4)*2**(v-2)
            assert multiplicity(v,w)==x
            z=volume(v,t)
            N=C[v][t//2]
            assert N*x<=z
            emit('concentrated',v=v,t=t,connected=N,codes=z,trees=x,
                 log2_inv_upper_gap=(log(2*z)-log(N*x))/log(2))


def global_cases(n,m):
    walk=Global(n,m)
    words=identities(n,m)
    ratios=Counter()
    for w in words:
        ratios[walk.ratio(w)]+=1
    assert sum(x*k for x,k in ratios.items())==len(words)==walk.Z[n][m//2]
    for x in ratios:
        for y in ratios:
            assert x*min(1,y/x)==y*min(1,x/y)
    changed=0
    for seed in [71,991,1543]:
        w=min(words)
        rng=Random(seed)
        for _ in range(500):
            v=walk.step(w,rng)
            assert v in words
            changed+=profile(n,v)!=profile(n,w)
            w=v
    emit('global',n=n,m=m,count=len(words),min_L=str(min(ratios)),
         distinct=len(ratios),weighted_profile_changes=changed)


if __name__=='__main__':
    for v in range(2,7):
        all_suffixes(v,9)
    for v,t in [(2,2),(2,6),(3,4),(3,6),(4,6)]:
        connected(v,t)
    try:
        volume(4,4)
        raise AssertionError('short connected length accepted')
    except ValueError:
        pass
    obstruction()
    for n,m in [(2,0),(2,6),(3,2),(3,4),(3,6),(4,4),(4,6),(5,6)]:
        global_cases(n,m)
