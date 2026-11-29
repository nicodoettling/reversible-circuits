"""Phase-adaptive orbit labels with native high-row frame navigation."""
from collections import deque
from functools import lru_cache
from itertools import permutations, product
import syllable_cyclic_v1 as cy
am=cy.am
E=(1,2,4)
ONE=(E,)*6


def image(a,b):
    out=0
    for i in range(3):
        if (b>>i)&1:
            out^=a[i]
    return out


def mult(a,b):
    return tuple(image(a,v) for v in b)


@lru_cache(maxsize=1)
def high_words():
    words={E:()}
    pending=deque([E])
    while pending:
        g=pending.popleft()
        for i,j in permutations(range(3),2):
            h=list(g)
            h[j]^=h[i]
            h=tuple(h)
            if h not in words:
                words[h]=words[g]+((i,j),)
                pending.append(h)
    return words


def color(g):
    return tuple(tuple(sorted(a)) for a in g)


def orbit(j,x):
    seq=set()
    while x not in seq:
        seq.add(x)
        x=color(tuple(mult(a,b) for a,b in zip(j,x)))
    return frozenset(seq)


def high(w):
    cur=list(ONE)
    for k in w:
        h,i,j,c=am.lit.SYMBOLS[k]
        if c=="B":
            raise ValueError("only J frame representatives have a constant high action")
        if c=="I":
            rows=list(cur[h])
            rows[j]^=rows[i]
            cur[h]=tuple(rows)
    return tuple(cur)


class Marks:
    def __init__(self,j):
        self.axes={}
        self.frames=[]
        words=high_words()
        bases=tuple(sorted({tuple(sorted(g)) for g in words}))
        for h in range(6):
            done=False
            for other in product(bases,repeat=5):
                # Each element is an unordered physical basis, lifted in increasing order.
                for g in words:
                    x=other[:h]+(g,)+other[h:]
                    after=list(g)
                    after[2]^=after[1]
                    y=x[:h]+(tuple(after),)+x[h+1:]
                    right=orbit(j,color(y))
                    if color(x) in right or any(t in self.axes for t in right):
                        continue
                    self.axes.update((t,h) for t in right)
                    self.frames.append(tuple(am.lit.ID[v,i,k,"I"]
                                      for v,w in enumerate(x) for i,k in words[w]))
                    done=True
                    break
                if done:
                    break
            if not done:
                raise ArithmeticError("no new high-orbit crossing")

    def menu(self,h):
        b=am.lit.ID[h,0,1,"B"]
        i=am.lit.ID[h,1,2,"I"]
        tail=am.lit.ID[h,0,2,"B"]
        x=self.frames[h]
        return x+(b,i,b,i,tail)+x[::-1]

    def read(self,raw):
        # Ordinary unbased walk can be read directly while retaining its current J frame.
        G=list(ONE)
        out=[]
        for a in raw:
            h,i,j,c=am.lit.SYMBOLS[a]
            if c=="I":
                now=list(G[h])
                now[j]^=now[i]
                G[h]=tuple(now)
            if c=="B" and self.axes.get(color(G))==h:
                out.append(h)
        return tuple(out)

    def read_y(self,geo,y):
        out=[]
        for c,val in y:
            h=self.axes.get(color(high(geo.reps[geo.trans[c]])))
            if h is not None and len(val[h])%2:
                out.append(h)
        return tuple(out)
