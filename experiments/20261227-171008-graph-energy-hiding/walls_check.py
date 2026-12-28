"""Check both star products and all six-letter disconnected classes."""
from sparse import trace,commute,forms,emit
from itertools import permutations,combinations,chain
from math import factorial
from collections import Counter
import json

def letters(n):
    return tuple((t,i,j) for t in range(n) for i in range(n) for j in range(i+1,n)
                 if t!=i and t!=j)

def g(t,a,b):return t,min(a,b),max(a,b)

def poly(w):
    return frozenset(forms(w,1+max(chain.from_iterable(w))))

def count(parts):
    labels=list(range(len(parts)))
    for i,v in enumerate(parts):
        for j in range(i):
            if parts[j]&v:
                old=labels[j];new=labels[i]
                labels=[new if x==old else x for x in labels]
    return len(set(labels))

def teststar(kind,k,l):
    z,u,v=0,1,2
    R=(g(v,z,u),g(z,u,v))[kind]
    leaves=tuple((g(z,a,a+1),g(a,z,a+1))[kind] for a in range(3,3+2*(k+l),2))
    n=2*(k+l)+3
    target=poly(leaves[:k]+(R,)+leaves[k:]+(R,))
    # Try every possible doubled letter on these names and every order.
    words=set()
    trials=0
    for A in letters(n):
        if A in leaves:continue
        for seq in permutations(leaves):
            for i,j in combinations(range(k+l+2),2):
                w=seq[:i]+(A,)+seq[i:j-1]+(A,)+seq[j-1:]
                trials+=1
                if poly(w)==target:
                    assert A==R and j-i==l+1 and set(w[i+1:j])==set(leaves[k:])
                    words.add(w)
    assert len(words)==factorial(k+1)*factorial(l)
    graphcounts={}
    for h in range(2,k+l+3):
        vertex=[{(i,w[:i]+w[i+h:]) for i in range(len(w)-h+1)} for w in words]
        val=count(vertex)
        assert val==(2**k if h<=l+2 else 1)
        graphcounts[h]=val
    emit(kind=kind,external=k,inside=l,tests=trials,representations=len(words),components=graphcounts)

def eq(a,b):return poly(tuple(a))==poly(tuple(b))

def check_sweep(t,i,j):
    # A R B1 ... Bs R -> R B1 ... Bs R A using the spare pair.
    A=t[i]
    R=t[i+1]
    if t[j]!=R:return None
    if not all(eq((R,A,R,x),(x,R,A,R)) for x in t[i+2:j]):return None
    return trace(t[:i]+t[i+1:j+1]+(A,)+t[j+1:])

def disconnected(rows):
    hist=Counter()
    for r in rows:
        if 'groups4' not in r:continue
        pieces=[{tuple(map(tuple,w)) for w in group} for group in r['groups4']]
        graph=[set() for _ in pieces]
        for j,p in enumerate(pieces):
            for w in p:
                for t in set(permutations(w)):
                    if trace(t)!=w:continue
                    for a,b in combinations(range(len(t)),2):
                        if b-a<4:continue
                        y=check_sweep(t,a,b)
                        if y is None:continue
                        other=next(j for j,p in enumerate(pieces) if y in p)
                        if other==j:continue
                        graph[j].add((j,other));graph[other].add((j,other))
        hist[(len(pieces),r['parts5'],count(graph))]+=1
        if count(graph)!=1:emit(open_class=r,unjoined=count(graph))
    emit(sectors=[list(k)+[v] for k,v in sorted(hist.items())])

def large():
    events=0
    for kind in (0,1):
        for k,l in [(1,1),(3,7),(2,20),(64,127)]:
            z,u,v=0,1,2
            R=(g(v,z,u),g(z,u,v))[kind]
            leaves=tuple((g(z,a,a+1),g(a,z,a+1))[kind] for a in range(3,3+2*(k+l),2))
            A=leaves[0]
            t=(R,R,A,R)+leaves[k:]+(R,)
            for j in range(l):
                i=j+1
                step=t[i:i+4]
                nxt=step[3:]+step[:3]
                assert eq(step,nxt)
                t=t[:i]+nxt+t[i+4:]
                events+=1
            assert t==(R,)+leaves[k:]+(R,A,R,R)
    emit(verified_local_steps=events)
if __name__=="__main__":
    for kind in (0,1):
        for s in range(1,5):
            for l in range(1,s+1):teststar(kind,s-l,l)
    large()
    disconnected(map(json.loads,open("eleven.jsonl")))
