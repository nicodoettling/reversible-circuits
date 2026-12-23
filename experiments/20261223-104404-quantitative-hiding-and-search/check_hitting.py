"""Exact pattern placement paths with three-wire gates."""
from check_prefix import emit
from itertools import product, combinations
from functools import lru_cache
from collections import Counter
from math import comb


@lru_cache(maxsize=None)
def key(word):
    x = tuple(range(8))
    for a in word[::-1]:
        x = tuple(z ^ ((1<<a) if z | (1<<a)==7 else 0) for z in x)
    return x


def plan(m,S):
    buf = [i if i in S else None for i in range(m)]
    steps = []
    while any(v is not None for v in buf):
        j = next(i for i in range(len(buf)-1)
                 if (buf[i] is None) != (buf[i+1] is None))
        z = buf[j] if buf[j] is not None else buf[j+1]
        steps.append((j,z))
        del buf[j:j+2]
    return steps[::-1]


def route(x,pairs,prescribed,steps):
    m = len(x)
    w = list(x)
    path = [x]
    def push(i,values):
        w[i:i+len(values)] = values
        k = min(i,m-4)
        after = tuple(w)
        before = path[-1]
        assert before[:k]==after[:k] and before[k+4:]==after[k+4:]
        assert key(before[k:k+4])==key(after[k:k+4])
        path.append(after)
    for k,j in enumerate(pairs):
        assert w[j]==w[j+1]
        while j>2*k:
            push(j-1,(w[j],w[j],w[j-1]))
            j-=1
    for t,(gap,z) in enumerate(steps):
        j=2*(len(steps)-1-t)
        push(j,(prescribed[z],)*2)
        for _ in range(gap):
            push(j,(w[j+2],w[j],w[j]))
            j+=1
    assert all(w[i]==v for i,v in prescribed.items())
    assert key(tuple(w))==key(x)
    assert len(path)-1<=2*len(pairs)*(m+1)
    return path
def run():
    assignments = targets = edges = 0
    for m in range(4,13):
        for r in range(1,1+m//2):
            for S in combinations(range(m),r):
                w = [-1]*(m-2*r)
                for pos,z in plan(m,S):
                    w[pos:pos]=[z,z]
                assert all(w[z]==z for z in S)
                assignments += 1
    emit("positions including touching slots and full pairing", sets=assignments)
    paths = again = 0
    for m in (4,5,6):
        alphabet = range(3)
        for r in range(1,1+m//2):
            starts = []
            for x in product(alphabet,repeat=m):
                hits = [j for j in range(0,m-1,2) if x[j]==x[j+1]]
                if len(hits)>=r:
                    starts.append((x,hits[:r]))
            for S in combinations(range(m),r):
                steps = plan(m,S)
                for vals in product(alphabet,repeat=r):
                    counts = Counter()
                    decoder = set()
                    for x,sites in starts:
                        route_words = route(x,sites,dict(zip(S,vals)),steps)
                        paths += 1
                        for t,(a,b) in enumerate(zip(route_words,route_words[1:])):
                            if a==b:
                                again += 1
                                continue
                            code = (a,tuple(sites),tuple(x[i] for i in sites),t)
                            assert code not in decoder
                            decoder.add(code)
                            counts[a,b]+=1
                            edges += 1
                    assert max(counts.values(),default=0)<=2*r*(m+1)*comb(m//2,r)*3**r
                    targets+=1
    emit("actual three-wire Toffoli paths", patterns=targets, paths=paths,
         edits=edges, self_steps=again)


if __name__ == "__main__":
    run()
