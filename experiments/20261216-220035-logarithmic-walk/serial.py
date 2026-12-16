"""Directed sorted-transfer walk with one bounded operation per step.

The numerical model counts fixed-size limb times O(log(N+m))-bit
multiplier as O(log(N+m)) bit work. All arrays are allocated at setup.
No arbitrary-size rank arithmetic or tape decoding is atomic in step().
"""
from fractions import Fraction as F
from math import comb, factorial, ceil
from records import Records

BITS = 30
MASK = (1<<BITS)-1


def split(x):
    out = []
    while x:
        out.append(x&MASK)
        x >>= BITS
    return tuple(out)


class Tables:
    """One integer row per (remaining symbols, outside size)."""
    def __init__(self,source):
        n = source.n
        self.n,self.m,self.T,self.bits = n,source.m,source.T,source.bits
        self.rows = [None]
        self.space = 1+(source.bits+BITS-1)//BITS
        power = 1
        for s in range(1,source.T):
            power *= source.D
            b,z = source.params[min(s,len(source.params)-1)]
            fac = tuple(b.denominator+j*b.numerator for j in range(n))
            # Product of the 2n small factors is bounded by H.
            H = (n*fac[-1])**n
            col = []
            for r in range(n):
                g = sum(comb(n,k)*comb(r,k)*z**k for k in range(r+1))
                A = F(power,factorial(n)*b.denominator**n)*g
                shift = 1+(A.denominator*H).bit_length()//BITS
                data = split(ceil((1<<(BITS*shift))*A))
                self.space = max(self.space,len(data)+1+H.bit_length()//BITS,shift+1)
                col.append((shift,data))
            self.rows.append((fac,col))


class Walk:
    """At phase zero the only variable data are the displayed gates.

    One random hold bit per step. A trial reads only its fresh randomness
    and the immutable tables and endpoint. On success a single reference
    swap changes the display. The subsequent cleanup has fixed length.
    """
    def __init__(self,tables,g,word,rng):
        self.tab,self.g,self.rng = tables,tuple(g),rng
        self.n,self.m,self.T = tables.n,tables.m,tables.T
        self.active,self.pending = list(word),[None]*self.m
        d = list(range(self.n))
        if len(word)!=self.m:
            raise ValueError('wrong word length')
        for a,b in word:
            if not 0<=a<b<self.n:
                raise ValueError('bad swap')
            d[a],d[b] = d[b],d[a]
        if tuple(d)!=self.g:
            raise ValueError('wrong endpoint')
        self.size,self.order,self.sorted,self.P,self.L,self.deck = (
            [0]*self.n for _ in range(6))
        self.record = [None]*self.T
        self.index,self.width = [0]*tables.space,[0]*tables.space
        self.shift = 0
        self.busy = False
        self.work = None

    def _multiply(self,f):
        carry = 0
        for i in range(self.tab.space):
            u = self.width[i]*f+carry
            self.width[i],carry = u&MASK,u>>BITS
            yield
        assert not carry

    def _width(self,s):
        if not s:
            self.shift = 0
            for i in range(self.tab.space):
                self.width[i] = int(i==0)
                yield
            return
        for j in range(self.n):
            self.sorted[j] = self.size[self.order[j]]
            yield
        for j in range(1,self.n):
            for i in range(j,0,-1):
                a,b = self.sorted[i-1],self.sorted[i]
                if a<b:
                    self.sorted[i-1],self.sorted[i] = b,a
                yield
        fac,col = self.tab.rows[s]
        self.shift,data = col[self.n-self.sorted[0]]
        for k in range(self.tab.space):
            self.width[k] = data[k] if k<len(data) else 0
            yield
        for j in range(self.n):
            yield
            for k in range(1,self.sorted[j]+1):
                yield from self._multiply(fac[j])
                yield from self._multiply(k)

    def _digit(self,i):
        j = i+self.shift
        return self.width[j] if j<self.tab.space else 0

    def _take(self):
        for i in reversed(range(self.tab.space)):
            a,b = self.index[i],self._digit(i)
            yield
            if a!=b:
                if a<b:
                    return True
                break
        borrow = 0
        for i in range(self.tab.space):
            u = self.index[i]-self._digit(i)-borrow
            self.index[i],borrow = u&MASK,int(u<0)
            yield
        assert not borrow
        return False

    def _child(self,s):
        # Sort by size and break ties with the permanent name.
        for j in range(self.n):
            self.order[j] = j
            yield
        for j in range(1,self.n):
            for k in range(j,0,-1):
                a,b = self.order[k-1],self.order[k]
                if self.size[a]<self.size[b]:
                    self.order[k-1],self.order[k] = b,a
                yield
        for t in range(self.n):
            j = self.order[t]
            if not self.size[j]:
                break
            yield from self._width(s)
            for p in range(self.n):
                yield
                if self.P[p]==j:
                    for q in range(p+1,self.n):
                        yield
                        if self.P[q]==j and (yield from self._take()):
                            return p,q,False
            for i in range(self.n):
                yield
                if self.size[i]<self.size[j] or (self.size[i]==self.size[j] and i>=j):
                    for p in range(self.n):
                        yield
                        if self.P[p]==j and (yield from self._take()):
                            return p,p,False
            for u in range(t):
                i = self.order[u]
                self.size[i]+=1
                self.size[j]-=1
                yield from self._width(s)
                for p in range(self.n):
                    yield
                    if self.P[p]==j:
                        for x in range(self.n):
                            yield
                            if self.L[x]==j and (yield from self._take()):
                                self.P[p],self.L[x] = i,i
                                return p,x,True
                self.size[i]-=1
                self.size[j]+=1
        return None

    def _trial(self):
        left = self.tab.bits
        for i in range(self.tab.space):
            if left:
                k = min(left,BITS)
                self.index[i] = self.rng.getrandbits(k)
                left -= k
            yield
        for i in range(self.n):
            self.P[i] = self.L[i] = i
            self.size[i] = 1
            self.deck[i] = self.g[i]
            yield
        for s in reversed(range(self.T)):
            r = yield from self._child(s)
            if r is None:
                return False
            self.record[s] = r
            yield
        for i in range(self.n):
            yield
            if self.P[i]!=self.L[self.deck[i]]:
                return False
        w = self.m
        for s in range(self.T):
            p,q,transfer = self.record[s]
            if transfer:
                for i in range(self.n):
                    yield
                    if self.deck[i]==q:
                        q = i
                        break
                else:
                    raise ArithmeticError('label missing')
            if p!=q:
                if not w:
                    return False
                w-=1
                self.pending[w] = (min(p,q),max(p,q))
                self.deck[p],self.deck[q] = self.deck[q],self.deck[p]
            yield
        return w==0

    def _clean(self):
        for row in (self.size,self.order,self.sorted,self.P,self.L,self.deck,
                    self.record,self.index,self.width,self.pending):
            value = None if row is self.record or row is self.pending else 0
            for i in range(len(row)):
                row[i] = value
                yield
        self.shift = 0

    def advance(self):
        """One productive tick. Return a Boolean only at a decision."""
        if self.work is None:
            self.work = self._trial()
        try:
            next(self.work)
        except StopIteration as result:
            if self.busy:
                self.work,self.busy = None,False
            else:
                if result.value:
                    self.active,self.pending = self.pending,self.active
                self.work,self.busy = self._clean(),True
                return result.value
        return None

    def step(self):
        return self.advance() if self.rng.getrandbits(1) else None
