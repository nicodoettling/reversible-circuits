"""Exact fixed-start probabilities and two-word decomposition on genuine Toffolis."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, lcm
import json


def emit(case, **data):
    print(json.dumps(dict(case=case, **data), default=str, sort_keys=True))


def gates(n):
    gs = []
    for z in range(n):
        for a,b in combinations([i for i in range(n) if i!=z],2):
            gs.append(tuple(x ^ (((x>>a)&(x>>b)&1)<<z) for x in range(1<<n)))
    return gs


def word_product(gs, letters):
    out = tuple(range(len(gs[0])))
    for s in reversed(letters):
        out = tuple(gs[s][x] for x in out)
    return out


def prefix(x, q):
    return all(x[i]==x[i+1] for i in range(0,2*q,2))


def front(x, q):
    pairs = [i for i in range(0,len(x)-1,2) if x[i]==x[i+1]]
    if len(pairs)<q:
        return None
    sel = {i+j for i in pairs[:q] for j in (0,1)}
    return tuple(x[i] for i in sorted(sel))+tuple(a for i,a in enumerate(x) if i not in sel)


def decomposition(n,m,q):
    gs = gates(n)
    d = len(gs)
    fibers = defaultdict(list)
    exceptional = good = 0
    for x in product(range(d),repeat=m):
        y = front(x,q)
        if y is None:
            exceptional += 1
        else:
            assert prefix(y,q) and front(y,q)==y
            assert Counter(x)==Counter(y)
            assert word_product(gs,x)==word_product(gs,y)
            fibers[y].append(x)
            good += 1
    counts = Counter()
    for y, fiber in fibers.items():
        l = 0
        for j in range(2*q,m-1,2):
            if y[j]==y[j+1]:
                break
            l += 1
        N = comb(l+q,q)
        assert len(fiber)==N<=comb(m//2,q)
        counts[N]+=1
        mass = Counter()
        if N==1:
            mass[y] = F(1)
        else:
            for v in fiber:
                if v==y:
                    continue
                mass[y]+= F(1, N*(N-1))
                mass[v]+= F(N-1,N*(N-1))
        assert set(mass)==set(fiber) and all(v==F(1,N) for v in mass.values())
    assert exceptional+good==d**m
    assert len(fibers)==d**(m-q)
    emit("two roots", n=n, length=m, q=q, total=d**m, exceptional=exceptional,
         histogram=dict(counts))


class Heat:
    def __init__(self,n,m):
        self.n, self.m = n,m
        gs = gates(n)
        self.d = d = len(gs)
        self.words = list(product(range(d),repeat=m))
        self.w = m-3
        self.window = {t:word_product(gs,t) for t in product(range(d),repeat=4)}
        self.cells = []
        self.lookup = {}
        for j in range(self.w):
            block = defaultdict(list)
            for x in self.words:
                block[x[:j],self.window[x[j:j+4]],x[j+4:]].append(x)
            for cell in block.values():
                for x in cell:
                    self.lookup[x,j]=cell
            self.cells.append(list(block.values()))
        self.scale = lcm(*(len(c) for phase in self.cells for c in phase))
        self.den = 2*self.w*self.scale

    def apply(self,p):
        v = {x:a*(self.den//2) for x,a in p.items()}
        for phase in self.cells:
            for cell in phase:
                nxt = sum(p[x] for x in cell)*(self.scale//len(cell))
                for x in cell:
                    v[x]+=nxt
        assert sum(v.values())==sum(p.values())*self.den
        return v

    def power(self,p,t):
        for _ in range(t):
            p = self.apply(p)
        return p

    def positive(self,t,q):
        # For B={y in A: K^t(y,A)<=a} check pi(B)<=a, all attained a.
        A = {x:int(prefix(x,q)) for x in self.words}
        a = self.power(A,t)
        D = self.den**t
        c = sorted(a[x] for x in self.words if A[x])
        assert all((i+1)*D<=v*len(self.words) for i,v in enumerate(c))
        assert len(c)==self.d**(self.m-q)
        emit("PSD recurrence", n=self.n, length=self.m, q=q, lag=t,
             prefixes=len(c), smallest=str(F(c[0],D)), largest=str(F(c[-1],D)))

    def row(self,y,t):
        p = self.power({x:int(x==y) for x in self.words},t)
        windows = atoms = 0
        for j, phase in enumerate(self.cells):
            for cell in phase:
                total = sum(p[x] for x in cell)
                if not total:
                    continue
                forced = F(total,len(cell))
                windows+=1
                counts = [Counter() for _ in range(5)]
                for x in cell:
                    for h in range(5):
                        counts[h][x[j:j+h]] += p[x]
                ref = next(x for x in cell if p[x])
                theta0 = p[ref]/(p[ref]+forced)
                for x in cell:
                    if not p[x]:
                        continue
                    atoms+=1
                    theta = p[x]/(p[x]+forced)
                    prod = F(1)
                    for h in range(4):
                        prod *= F(counts[h+1][x[j:j+h+1]],counts[h][x[j:j+h]])
                    assert prod == F(p[x],total)
                    assert (1-theta0)*theta/(theta0*(1-theta)) == F(p[x],p[ref])
        emit("one gate chain rule", n=self.n,length=self.m, lag=t, y=y,
             active_windows=windows, positive_marked_events=atoms)

    def adjoint(self,t):
        # Check both directions of the marked experiment via an exact table.
        base = {x:self.power({y:int(y==x) for y in self.words},t) for x in self.words}
        distinct = 0
        for x in self.words:
            for y in self.words:
                assert base[x][y]==base[y][x]
                for j in range(self.w):
                    cell = self.lookup[x,j]
                    f = sum(base[v][y] for v in cell)
                    a = sum(base[y][v] for v in cell)
                    assert f==a
                    distinct+= f!=base[x][y]*len(cell)
        emit("reverse marking",n=self.n,length=self.m,lag=t,
             events=len(self.words)**2*self.w,different=distinct)


if __name__=="__main__":
    for m in (5,6,9):
        for q in range(1,m//2+1):
            decomposition(3,m,q)
    decomposition(4,4,1)
    h = Heat(3,5)
    h.adjoint(3)
    h = Heat(3,7)
    for lag in (0,1,3,7,30):
        for q in (1,2,3):
            h.positive(lag,q)
        h.row((0,0,1,1,0,2,1),lag)
    h = Heat(4,4)
    h.positive(4,1)
    h.positive(4,2)
    h.row((0,0,5,7),4)
