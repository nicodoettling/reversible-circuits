"""Finite exact controls for the triple switching and position process."""
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from math import comb
from pathlib import Path
import importlib.util
import json


def load_other(folder):
    full = Path(__file__).resolve().parents[1] / folder / 'check.py'
    spec = importlib.util.spec_from_file_location('clock', full)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


clock = load_other('20261221-141808-unmarked-clock')


def report(**data):
    print(json.dumps(data, sort_keys=True, default=str), flush=True)


def gate(x, i, j):
    return min(x, i), max(x, i), j


def signature(word, n=4):
    # Truth tables encoded in bit-parallel integers.
    v = [table(n, i) for i in range(n)]
    for x, y, z in reversed(word):
        v[z] ^= v[x] & v[y]
    return tuple(v)


@lru_cache(None)
def table(n, i):
    return sum(1<<j for j in range(1<<n) if (j>>i)&1)


def algebra(n):
    patterns = {}
    edges = [Counter(), Counter()]
    color = {gate(x,i,j):(x+i+3*j)%5<2 for x,i,j in permutations(range(n),3)}
    for x, i, j, k in permutations(range(n),4):
        rows = [
            (gate(x,j,k),gate(x,i,k),gate(x,i,j),gate(x,j,i)),
            (gate(x,i,j),gate(x,i,k),gate(x,j,k),gate(x,k,j))]
        for r,(b,c,a,p) in enumerate(rows):
            left,right = (a,b,a),(p,c,p)
            assert signature(left,n) == signature((b,c),n) == signature(right,n)
            assert left not in patterns
            patterns[left] = right
            edges[r][b,c] += 1
    assert all(patterns[y]==x and x!=y for x,y in patterns.items())
    assert all(len(set(e.values()))==1 for e in edges)
    cross = Q(sum(color[x[1]]!=color[y[1]] for x,y in patterns.items()),len(patterns))
    delta = Q(sum(color[a]!=color[b] for a in color for b in color), len(color)**2)
    assert cross >= delta/12
    assert sum((-1)**color[x[1]] for x,y in patterns.items() if color[x[1]]!=color[y[1]]) == 0
    report(test='patterns', n=n, count=len(patterns), directed=[len(e) for e in edges],
           independent_difference=delta, pattern_difference=cross)


def insertion():
    a,b,c,d = gate(0,1,2),gate(0,2,3),gate(4,5,6),gate(7,8,9)
    n=10
    # In a length-four realization with four distinct changed coordinates
    # every control wire at a step is its original or its final truth table.
    # Enumerate target order and all 36 control choices for each target,
    # pruning as soon as the target's final table is wrong.
    nodes = leaves = 0
    for target_word in [(a,b,c,d),(b,a,c,d)]:
        required = signature(target_word,n)
        outputs = []
        init = [table(n, i) for i in range(n)]
        for order in permutations([2,3,6,9]):
            def search(word, v):
                nonlocal nodes, leaves
                if len(word)==4:
                    assert tuple(v)==required
                    outputs.append(tuple(reversed(word)))  # Search applies earliest gate first.
                    leaves += 1
                    return
                z=order[len(word)]
                for x,y in combinations([i for i in range(n) if i!=z],2):
                    nodes += 1
                    toggled = v[z]^(v[x]&v[y])
                    if toggled == required[z]:
                        nxt = v.copy()
                        nxt[z] = toggled
                        search(word+[(x,y,z)], nxt)
            search([],init)
        assert set(outputs)=={x for x in permutations(target_word)
                              if x.index(target_word[0])<x.index(target_word[1])}
    report(test='two_mark_insertion', n=n, checks=nodes, solutions=leaves)


@lru_cache(None)
def gap_trans(state, L=32):
    a,b = state
    points = (0,a,a+b)
    out = Counter()
    starts = {x-j for x in points for j in range(4)}
    out[state] += Q(L-3-len(starts),L-3)
    for i in starts:
        for perm in permutations(range(i,i+4)):
            x,y,z = sorted(perm[t-i] if i<=t<i+4 else t for t in points)
            out[y-x,z-y] += Q(1,24*(L-3))
    assert sum(out.values())==1
    return out


def gap_checks():
    edges = 0
    for a,b in product(range(1,10),repeat=2):
        row = gap_trans((a,b))
        for x,mass in row.items():
            assert gap_trans(x)[a,b]==mass
            edges += 1
        assert min(row[a+1,b],row[a,b+1]) >= Q(1,24*29)
    for r in range(31):
        to=Counter()
        for i in range(r+1):
            to[i+1] += Q(i+1,(r+1)*(r+2))
            to[i] += Q(r+1-i,(r+1)*(r+2))
        assert set(to.values())=={Q(1,r+2)} and sum(to.values())==1
    report(test='gap_symmetry_flow', inspected=81, edges=edges, levels=31)
    f={(1,1):Q(1)}
    theta=Q(7,8)
    total=Counter()
    for j in range(9):
        for x,v in f.items():
            total[x] += theta**j*v
        nxt=Counter()
        for x,v in f.items():
            for y,q in gap_trans(x).items():
                nxt[y] += q*v
        if j==3:
            assert sum(v*v for v in nxt.values()) > 0
            square_return=sum(v*v for v in nxt.values())
        if j==8:
            assert f[1,1]==square_return
            report(test='gap_return', horizon=8, reachable=len(f),
                   return_mass=f[1,1], discounted=total[1,1])
        f=nxt
    rhs=Counter({(1,1):Q(1)})
    for x,v in total.items():
        for y,p in gap_trans(x).items():
            rhs[y] += theta*v*p
    for x,v in f.items():
        rhs[x] -= theta**9*v
    assert rhs==total

def projection():
    m=6
    chain=clock.Chain(m)
    f=[(i*i+17*i+5)%41 for i in range(chain.n)]
    total=0
    for j in (0,1,2,1,0):
        avg=chain.proj(f,j)
        for x,row in enumerate(chain.R[j]):
            for y in row:
                assert f[y]-avg[x]-(f[x]-avg[y]) == f[y]-f[x]
                total += 1
    report(test='projection_identity', length=m, pairs=total)


def reverse_counts(h,m,cap):
    L=h+8
    band=set(range(4,4+h))
    states=list(combinations(sorted(band),3))
    # Killed at exit and graded by number of hits involving two or more marks.
    entries=Counter()
    for x in states:
        for i in range(L-3):
            block=set(range(i,i+4))
            r=len(set(x)&block)
            for locs in combinations(sorted(block),r):
                if not set(locs)<=band:
                    continue
                y=tuple(sorted((set(x)-block)|set(locs)))
                entries[x,y,int(r>=2)] += Q(1,(L-3)*comb(4,r))
    assert all(entries[y,x,k]==v for (x,y,k),v in entries.items())
    # Reverse starts with the number of central meeting windows,
    # forward starts with every possible initial triple.
    weight = {x:sum(set(x)<=set(range(i,i+4))
                    for i in range(5,4+h-4)) for x in states}
    f=Counter({(x,0):Q(1) for x in states})
    g=Counter({(x,0):Q(weight[x]) for x in states})
    def evolve(u):
        v=Counter()
        for (x,y,k),p in entries.items():
            for j in range(cap+1-k):
                v[y,j+k] += p*u[x,j]
        return v
    result=Q(0)
    for _ in range(m):
        forward=sum(v*weight[x] for (x,k),v in f.items())
        reverse=sum(g.values())
        assert forward==reverse
        result += forward/(L-3)/len(states)
        f=evolve(f)
        g=evolve(g)
    assert result>0
    report(test='prefix_reversal', band=h, horizon=m, cap=cap,
           graded_transitions=len(entries), expected_count=result)


if __name__=='__main__':
    for n in (4,5,7,9):
        algebra(n)
    insertion()
    gap_checks()
    projection()
    for h,m,c in [(6,4,0),(7,6,2),(9,9,3)]:
        reverse_counts(h,m,c)
