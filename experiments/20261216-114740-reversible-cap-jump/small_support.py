"""Full-support identity words. Rightmost first. Exact integer counts."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb


@lru_cache(maxsize=None)
def transitions(shape):
    out = Counter()
    # Indexed cycles avoid any symmetry factors.
    for i, a in enumerate(shape):
        for j in range(i):
            rem = shape[:j]+shape[j+1:i]+shape[i+1:]
            out[tuple(sorted(rem+(a+shape[j],)))]+=a*shape[j]
        for k in range(1, a//2+1):
            rem = shape[:i]+shape[i+1:]
            out[tuple(sorted(rem+(k,a-k)))]+=a if 2*k<a else a//2
    return tuple(out.items())


class Tables:
    def __init__(self):
        self.table = {}

    def count(self, shape, r):
        stack = [(shape, r)]
        while stack:
            state = stack[-1]
            p, l = state
            dist = sum(p)-len(p)
            if state in self.table:
                stack.pop()
            elif l==0 or l<dist or (l-dist)%2:
                self.table[state]=int(l==dist==0)
            else:
                for q,_ in transitions(p):
                    if (q,l-1) not in self.table:
                        stack.append((q,l-1))
                        break
                else:
                    self.table[state]=sum(a*self.table[q,l-1] for q,a in transitions(p))
        return self.table[shape,r]

    def required(self, shape, r, missing):
        assert shape[:missing]==(1,)*missing
        return sum((-1)**i*comb(missing,i)*self.count(shape[i:],r)
                   for i in range(missing+1))

    def size(self, n, r, s):
        d = comb(s,2)
        f = self.required((1,)*s,r,s)
        assert f%d==0
        return comb(n,s)*(d//2)*(f//d)

    def decode(self, labels, r, s, code, choose):
        d = comb(s,2)
        f = self.required((1,)*s,r,s)
        code, rest = divmod(code,f//d)
        code, first = divmod(code,d//2)
        sub = choose(labels,s,code)
        edges = tuple(combinations(sub,2))
        p = {i:i for i in sub}
        unused = set(sub)
        w = []
        for j in range(r):
            for a,b in (edges if j else (edges[first],)):
                p[a],p[b]=p[b],p[a]
                todo = set(sub)
                cycles = []
                while todo:
                    x = next(iter(todo))
                    l = 0
                    while x in todo:
                        todo.remove(x)
                        x = p[x]
                        l+=1
                    cycles.append(l)
                mass = self.required(tuple(sorted(cycles)),r-j-1,len(unused-{a,b}))
                if rest<mass:
                    unused.difference_update((a,b))
                    w.append((a,b))
                    break
                rest-=mass
                p[a],p[b]=p[b],p[a]
            else:
                raise ValueError('rank outside full-support code')
        assert not unused and rest==0 and all(p[x]==x for x in p)
        return tuple(w)
