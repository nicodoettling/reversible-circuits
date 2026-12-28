"""Literal, deterministic audit of small components and exact inertia with rational numbers."""
from collections import Counter, defaultdict
from functools import reduce
from itertools import permutations, product, combinations
from fractions import Fraction
from operator import mul
from pathlib import Path
import csv
import json
from sharp import letters, permutation, compose


def rows(name):
    return [json.loads(x) for x in Path(name + ".jsonl").read_text().splitlines()]


def emit(**k):
    print(json.dumps(k), flush=True)


def aggregates():
    for n in (3, 4):
        graph, *parts = rows(f'graph{n}')
        spectrum = rows('spectrum3') if n == 3 else rows('spectrum4s') + rows('spectrum4l')
        bins = [r for r in spectrum if 'bin' in r]
        assert sum(p['classes'] for p in parts) == sum(r['components'] for r in bins) == graph['components']
        words = len(letters(n)) ** 9
        assert sum(p['mass'] for p in parts) == sum(r['words'] for r in bins) == graph['words'] == words
        assert sum(r['checked'] for r in bins) == sum(p['representative_classes'] for p in parts)
        k = max(r['bin'] for r in bins)
        assert k == (3 if n == 3 else 14)
        full = rows(f'full{n}')
        h = next(r for r in full if 'full_components' in r)
        rec = [r for r in full if 'full_mass' in r]
        assert sum(r['full_mass'] for r in rec) == words
        assert sum(r['original_classes'] for r in rec) == graph['components']
        assert sum(r['full_classes'] for r in rec) == h['full_components']
        assert h['verified_windows'] == 2*words
        emit(check="batches", width=n, words=words, classes=graph['components'],
             full=h['full_components'], worst=k, worst_ppm=max(r['worst_ppm'] for r in bins))
    counts = []
    for path in ('deletion.csv', 'deletion_truth.csv'):
        with open(path) as f:
            counts.append({(int(r["len"]),int(r["hidden"])): (int(r["tested"]),int(r["no_deletion"]))
                           for r in csv.DictReader(f)})
    assert counts[0] == counts[1]
    assert all(v[1]==0 for (ell,h),v in counts[0].items() if h>1)
    emit(check="deletion", buckets=len(counts[0]), checked=sum(v[0] for v in counts[0].values()),
         exceptions_one=sum(v[1] for v in counts[0].values()), exceptions_two_or_more=0)


def posets():
    for read in rows('ideals')[:5]:
        n = read['n']
        pts = range(n)
        all_pairs = list(combinations(pts, 2))
        perms = [(p,{(a,b) for a,b in combinations(p,2)}) for p in permutations(pts)]
        examples = first_checks = last_checks = 0
        for bits in product(range(2),repeat=len(all_pairs)):
            pairs = set(x for x,b in zip(all_pairs,bits) if b)
            if any((a,d) not in pairs for a,b in pairs for c,d in pairs if b==c):
                continue
            examples += 1
            L = [p for p,s in perms if pairs<=s]
            D = max(n-1-sum(i in e for e in pairs) for i in pts)
            for i in range(1,n+1):
                prefixes = defaultdict(list)
                for p in L:
                    prefixes[frozenset(p[:i])].append(p)
                for A,subs in prefixes.items():
                    for x in set(p[0] for p in L).intersection(A):
                        first_checks += 1
                        assert sum(p[0]==x for p in L)*len(subs)*(i+D) >= sum(p[0]==x for p in subs)*len(L)*i
                    for y in set(p[-1] for p in L)-A:
                        last_checks += 1
                        l = sum(p[-1]==y for p in subs)*len(L)
                        r = sum(p[-1]==y for p in L)*len(subs)
                        assert r*(n-i-D)<=l*(n-i)<=r*n
        assert (examples,first_checks,last_checks)==tuple(read[x] for x in ('orders','first_checks','last_checks'))
        emit(check="posets", size=n, orders=examples, first=first_checks, last=last_checks)


def decode(n,code):
    active = [x for x in range(2**n) if x.bit_count()>=2]
    p = list(range(2**n))
    for j,x in enumerate(active):
        p[x] = active[(code>>(4*j))&15]
    assert len(set(p)) == len(p)
    return tuple(p)


def inv(p):
    return tuple(map(p.index,range(len(p))))


def prod(w):
    return reduce(compose,w)


def components(n,words):
    # Each word has two records and two exterior-pinned omitted window fibers.
    adj = defaultdict(Counter)
    joins = defaultdict(set)
    for w in words:
        l = (0,prod(w[:4]),prod(w[4:8]),w[8])
        r = (1,w[0],prod(w[1:5]),prod(w[5:9]))
        adj[l][r]+=1
        adj[r][l]+=1
        for i in (2,3):
            joins[(i, w[:i],w[i+4:],prod(w[i:i+4]))].add(l)
    def partition(graph):
        seen = {}
        parts = []
        for root in graph:
            if root in seen:
                continue
            d = {root}
            todo = [root]
            while todo:
                for x in graph[todo.pop()]:
                    if x not in d:
                        d.add(x)
                        todo.append(x)
            seen.update(dict.fromkeys(d,len(parts)))
            parts.append(d)
        return seen,parts
    ids,parts = partition(adj)
    other = {i:set() for i in range(len(parts))}
    for v in joins.values():
        level = set(ids[x] for x in v)
        for i in level:
            other[i].update(level)
    _,full = partition(other)
    return [dict((x,adj[x]) for x in part) for part in parts],full,len(joins)


def inertia(adj,k):
    # Exact rational Schur complements. No directed rounding or numerical guesses.
    # Stopping after two negatives suffices to classify the threshold.
    names = {x:i for i,x in enumerate(sorted(adj))}
    b = {i: {names[y]:Fraction(-c) for y,c in adj[x].items()} for x,i in names.items()}
    for x,i in names.items():
        b[i][i] = Fraction((2**k-1)*sum(adj[x].values()),2**k)
    negative = 0
    peak = 0
    while b:
        i = min((i for i in b if b[i][i]),key=lambda j:len(b[j]))
        row = b.pop(i)
        pivot = row.pop(i)
        peak = max(peak,pivot.numerator.bit_length())
        if pivot<0:
            negative+=1
            if negative==2:
                break
        for j,c in row.items():
            del b[j][i]
            q = c/pivot
            for t,e in row.items():
                if j<=t:
                    val = b[j].get(t,0)-q*e
                    if val or t==j:
                        b[j][t]=b[t][j]=val
                    else:
                        b[j].pop(t,None)
                        b[t].pop(j,None)
    return negative,peak


def three():
    n=3
    g = [permutation(h,n) for h in letters(n)]
    parts,full,joins=components(n,product(g,repeat=9))
    graph = rows('graph3')[0]
    assert len(parts)==len(full)==graph['components']==12
    assert sum(map(len,parts))==graph['left']+graph['right']
    assert sum(len(k) for p in parts for k in p.values())==2*graph['edges']
    assert sum(sum(k.values()) for p in parts for k in p.values())==2*3**9
    assert joins==next(t['refill_fibers'] for t in rows('full3') if 'refill_fibers' in t)
    for p in parts:
        assert inertia(p,3)[0]==1
    emit(check="literal",width=3, products=len(parts), windows=joins, words=3**9, inertia_1_over_8_ok=len(parts))


def four():
    n=4
    g = [permutation(h,n) for h in letters(n)]
    table = defaultdict(list)
    for q in product(g,repeat=4):
        table[prod(q)].append(q)
    assert len(table)==6673
    for code in (3334930014790,3463796001040):
        target = decode(4,code)
        def select():
            for d,starts in table.items():
                prefix = compose(inv(d),target)
                for c in g:
                    rest = compose(prefix,c)
                    for a,b in product(starts,table.get(rest,[])):
                        w = a+b+(c,)
                        assert prod(w)==target
                        yield w
        parts,full,fibers=components(n,select())
        largest=max(parts,key=len)
        emit(check="literal",width=4, code=code, components=len(parts),full_components=len(full),
             largest=len(largest), omitted_fibers=fibers, max_pieces=max(map(len,full)),
             words=sum(sum(k.values()) for p in parts for k in p.values())//2)
        if code==3334930014790:
            assert len(largest)==1219
            for k,expected in [(13,2),(14,1)]:
                neg,bits=inertia(largest,k)
                assert neg==expected
                emit(check="exact_inertia", width=4, code=code, threshold_exp=k, negatives_capped=neg,
                     max_pivot_numerator_bits=bits)


if __name__=="__main__":
    aggregates()
    posets()
    three()
    four()
