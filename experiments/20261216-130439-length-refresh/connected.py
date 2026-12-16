"""Small connected components. Each block contains a sorted tuple of cycle sizes."""
from functools import lru_cache
from itertools import combinations
from math import comb
from collections import Counter


def move(state, i, j, a, b, d=None):
    """Join cycles a,b in blocks i,j or split cycle a at d."""
    parts = list(state)
    left = list(parts.pop(i))
    if i != j:
        assert i>j
        right = list(parts.pop(j))
        size = left.pop(a)+right.pop(b)
        left.extend(right)
        left.append(size)
    elif d is None:
        assert a>b
        size = left.pop(a)+left.pop(b)
        left.append(size)
    else:
        size = left.pop(a)
        left.extend((d,size-d))
    return tuple(sorted(parts + [tuple(sorted(left))]))


@lru_cache(maxsize=16384)
def edges(state):
    row = Counter()
    for i,block in enumerate(state):
        for a,s in enumerate(block):
            for d in range(1,s//2+1):
                row[move(state,i,i,a,a,d)] += s if 2*d<s else s//2
            for j in range(i+1):
                for b,t in enumerate(state[j]):
                    if i!=j or a>b:
                        row[move(state,i,j,a,b)] += s*t
    assert sum(row.values())==comb(sum(map(sum,state)),2)
    return tuple(row.items())


class Connected:
    def __init__(self):
        self.memo = {}

    def count(self, state, length):
        """Iterative memoization avoids a recursion limit on long words."""
        stack = [(state,length)]
        while stack:
            key = stack[-1]
            if key in self.memo:
                stack.pop()
                continue
            q,r = key
            dist = sum(sum(p)-len(p) for p in q)
            # Merging two exposed support blocks has to increase distance.
            if r < dist+2*(len(q)-1) or (r-dist)%2 or r==0:
                self.memo[key] = int(r==0 and dist==0 and len(q)==1)
                continue
            for nxt,_ in edges(q):
                if (nxt,r-1) not in self.memo:
                    stack.append((nxt,r-1))
                    break
            else:
                self.memo[key] = sum(t*self.memo[nxt,r-1] for nxt,t in edges(q))
        return self.memo[state,length]

    def size(self, v, r):
        return self.count(((1,),)*v,r)

    def decode(self, labels, r, rank):
        v = len(labels)
        p = list(range(v))
        blocks = list(range(v))
        word = []
        for left in reversed(range(r)):
            for a,b in combinations(range(v),2):
                p[a],p[b] = p[b],p[a]
                src,dst = blocks[a],blocks[b]
                new = [dst if x==src else x for x in blocks]
                size = self.count(shape(p,new),left)
                if rank<size:
                    blocks = new
                    word.append((labels[a],labels[b]))
                    break
                rank -= size
                p[a],p[b] = p[b],p[a]
            else:
                raise ValueError('bad connected rank')
        assert rank==0 and p==list(range(v)) and len(set(blocks))==1
        return tuple(word)


def shape(p,blocks):
    parts = {}
    seen = set()
    for i in range(len(p)):
        if i not in seen:
            t = i
            s = 0
            while t not in seen:
                seen.add(t)
                s += 1
                t = p[t]
            parts.setdefault(blocks[i],[]).append(s)
    return tuple(sorted(tuple(sorted(t)) for t in parts.values()))
