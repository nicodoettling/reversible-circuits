"""Enumerate four-letter gate equality patterns, with exact Boolean ANFs.
No dependence on a finite sample from the walk. Standard Python only.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations, product
from math import factorial, comb
from check import emit, apply
import sys


def patterns(min_wires):
    """Restricted growth up to names, allowing both orders for fresh controls."""
    def recurse(word, n):
        if len(word) == 4:
            yield word, n
            return
        if n+3*(4-len(word))<min_wires:
            return
        for j in range(n+1):
            t=max(n,j+1)
            for a in range(t+1):
                if a==j:
                    continue
                q=max(t,a+1)
                for b in range(a+1,q+1):
                    if b==j:
                        continue
                    v=max(q,b+1)
                    if v+3*(3-len(word))<min_wires:
                        continue
                    yield from recurse(word+((a,b,j),), v)
    yield from recurse((),0)


def anf(word,n):
    x=[{1<<i} for i in range(n)]
    for a,b,j in reversed(word):
        carry=set()
        for u,v in product(x[a],x[b]):
            carry.symmetric_difference_update([u|v])
        x[j] ^= carry
    return tuple(tuple(sorted(S^{1<<i})) for i,S in enumerate(x))


def commute(g,h):
    return g[2] not in h[:2] and h[2] not in g[:2]


def reduce_word(word):
    # Every substitution is directly a commutation or equal-pair cancellation.
    out=[]
    for g in word:
        for i in range(len(out)-1,-1,-1):
            if out[i]==g or not commute(g,out[i]):
                break
        else:
            i=-1
        if i>=0 and out[i]==g:
            out.pop(i)
        else:
            out.append(g)
    return tuple(out)


@lru_cache(maxsize=400000)
def normal(w):
    # Lexicographically first order consistent with noncommuting letters.
    if not w:
        return ()
    g,i=min((g,i) for i,g in enumerate(w) if all(commute(h,g) for h in w[:i]))
    return (g,)+normal(w[:i]+w[i+1:])


def names(word):
    return frozenset(i for g in word for i in g)


def colors(table):
    n=len(table)
    active=0
    for i,terms in enumerate(table):
        if terms:
            active |= (1<<i)
            for t in terms:
                active |= t
    classes={i:0 for i in range(n) if active>>i & 1}
    edges=[(j,tuple(z for z in classes if t>>z & 1))
           for j,terms in enumerate(table) for t in terms]
    while classes:
        new=defaultdict(list)
        for j,tail in edges:
            sig=tuple(sorted(classes[b] for b in tail))
            new[j].append((0,sig))
            for x in tail:
                new[x].append((1,classes[j],sig))
        feats={i:(classes[i],tuple(sorted(new[i]))) for i in classes}
        rank={f:i for i,f in enumerate(sorted(set(feats.values())))}
        nxt={i:rank[f] for i,f in feats.items()}
        if len(set(classes.values()))==len(rank):
            classes=nxt
            break
        classes=nxt
    groups=defaultdict(list)
    for i,v in classes.items():
        groups[v].append(i)
    return [groups[c] for c in sorted(groups)], edges


def convert_word(w,rank):
    return tuple((min(rank[a],rank[b]),max(rank[a],rank[b]),rank[j]) for a,b,j in w)


def labeled(table,w):
    # Iterate all assignments of consecutive names within color classes.
    groups,edges=colors(table)
    active={v for g in groups for v in g}
    assert names(w) == active, (table,w,active)
    for blocks in product(*(permutations(g) for g in groups)):
        r={v:i for i,v in enumerate(x for g in blocks for x in g)}
        mapped=tuple(sorted((r[j],sum(1<<r[z] for z in tail)) for j,tail in edges))
        yield mapped,normal(convert_word(w,r))


@lru_cache(maxsize=None)
def bit_tables(n):
    return [sum((1<<x) for x in range(1<<n) if (x>>i)&1) for i in range(n)]


def check_direct(word, table):
    """Bit-parallel permutation of every Boolean state, independent of ANF."""
    data=bit_tables(len(table))
    vals=data[:]
    for a,b,j in reversed(word):
        vals[j]^=vals[a]&vals[b]
    for j,S in enumerate(table):
        changed=vals[j]^data[j]
        for mon in S:
            assert mon
            term=-1
            while mon:
                low=mon & -mon
                term &= data[low.bit_length()-1]
                mon-=low
            changed ^= term
        assert changed==0


def multiplicity(word):
    used=set()
    f=0
    for a,b,j in word:
        used.add(j)
        f+=int(a not in used and b not in used)
        used.update((a,b))
    # If both controls were fresh there are two indistinguishable name orders.
    return factorial(len(used))//(1<<f)


def inclusion(w):
    return sum((-1)**(w-i)*comb(w,i)*(i*comb(i-1,2))**4 for i in range(3,w+1))


def enumerate_counts(cut):
    classes={}
    examples=[]
    for w in range(12,cut-1,-1):
        seen=Counter()
        for word,n in patterns(w):
            if n!=w:
                continue
            seen["patterns"]+=1
            seen["labeled_count"]+=multiplicity(word)
            r=reduce_word(word)
            table=anf(word,n)
            check_direct(word,table)
            assert table==anf(r,n)
            if len(r)!=len(word):
                seen["pair_reductions"]+=1
            if len(names(r)) < w:
                seen["unused_after_reductions"]+=1
            seen["irreducible_length_"+str(len(r))]+=1
            for key,order in labeled(table,r):
                seen["relabelings"]+=1
                if key not in classes:
                    classes[key]=order
                    seen["new_tables"]+=1
                elif classes[key]!=order:
                    seen["inequivalent_traces"]+=1
                    if len(examples)<5 and (classes[key],order) not in examples:
                        examples.append((classes[key],order))
        assert seen["labeled_count"]==inclusion(w)
        emit("four-gate support", wires=w, cumulative_tables=len(classes),**seen)
        if examples:
            assert w==7
            for a,b in examples:
                assert a!=b and normal(a)==a and normal(b)==b
                assert len(a)==len(b)==4 and names(a)==names(b)
                assert all(apply(a,z)==apply(b,z) for z in range(1<<w))
            emit("distinct trace examples", pairs=examples, wires=w)
            break
        sys.stdout.flush()


if __name__=="__main__":
    enumerate_counts(int(sys.argv[1]) if len(sys.argv)>1 else 7)
