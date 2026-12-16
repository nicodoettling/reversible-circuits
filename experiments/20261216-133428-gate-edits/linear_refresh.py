"""Section 33 linear slack. Actual prefix tilting and two survivor rates.

The asymptotic constant is large. Use explicit compact designs only for
finite checks. The envelope certificate concerns exactness, independently
of the asymptotic waiting-time estimates.
"""
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, factorial as fac, ceil, isqrt
from long_refresh import count_mode, first_hit
from survivors import direct, alphabet, growth, schedule, coin, SurvivorTable


def envelope(x):
    answer=F(1)
    for k in direct.cycle_type(x):
        answer*=1+F(1,16**k)
    return answer


def certified(n,b):
    if b<0:
        return False
    if n<=4 and b>=1:
        # Sup-norm contraction from one swap.
        return fac(n)<=8*comb(n,2)
    large=F(0)
    for j in range(1,n):
        s=sum(comb(j,k)**2*fac(j-k)*F((n-j)**2+j*k,n*n)**b
              for k in range(1,min(j,n-j)+1))
        if 8*j>=n:
            large+=comb(n,j)**2*s
        elif comb(n,j)*s>F(1,32**j):
            return False
    return large<=1


def cycle_order(g):
    visited=set()
    for a in range(len(g)):
        if a in visited:
            continue
        i=a
        while i not in visited:
            visited.add(i)
            yield i,i==a,g[i]==a
            i=g[i]


def binary_step(state,c,first,last):
    size,same,start,prev=state
    if first:
        start=c
    return (size+c,same+c*prev+int(last)*start*c,
            0 if last else start,0 if last else c)


def counts(n,i,f):
    layer=[int(z==i) for z in range(i+1)]
    layers=[layer]
    for _ in range(f):
        row=[0]*(i+1)
        for z in range(max(2*i-n,0),i+1):
            up=(i-z)**2
            down=z*(n-2*i+z)
            row[z]=(comb(n,2)-up-down)*layer[z]+down*layer[z-1]
            if up:
                row[z]+=up*layer[z+1]
        layers.append(row)
        layer=row
    return layers


class Prefix:
    """Ordered swaps tilted by the marked-subset sum B(P^-1 g)."""
    def __init__(self,g,f):
        self.n=n=len(g)
        self.g,self.f=g,f
        self.order=list(cycle_order(g))
        self.rows=[{(0,0,0,0):1}]
        for _,first,last in self.order:
            row=defaultdict(int)
            for s,k in self.rows[-1].items():
                for c in range(2):
                    row[binary_step(s,c,first,last)]+=k
            self.rows.append(dict(row))
        self.layers=[counts(n,i,f) for i in range(n+1)]
        self.keys=list(self.rows[-1])
        self.weights=[self.rows[-1][k]*16**(n-k[0])*self.layers[k[0]][f][k[1]]
                      for k in self.keys]
        self.Z=F(sum(self.weights),16**n*comb(n,2)**f)

    def decode(self,index):
        if not 0<=index<sum(self.weights):
            raise IndexError('bad tilted prefix index')
        for s,w in zip(self.keys,self.weights,strict=True):
            if index<w:
                break
            index-=w
        i,j=s[:2]
        index//=16**(self.n-i)
        rank,code=divmod(index,self.layers[i][self.f][j])
        D=set()
        for level in reversed(range(self.n)):
            a,first,last=self.order[level]
            choices=[(old,c,w) for old,w in self.rows[level].items() for c in range(2)
                     if binary_step(old,c,first,last)==s]
            for old,c,w in choices:
                if rank<w:
                    s=old
                    if c:
                        D.add(a)
                    break
                rank-=w
            else:
                raise ArithmeticError('binary subset rank')
        target={self.g[a] for a in D}
        assert len(D)==i and len(D & target)==j and not rank
        word=[]
        for t in reversed(range(self.f)):
            for edge in alphabet(self.n,0):
                E=set(edge)
                new=D^E if len(D&E)==1 else D
                w=self.layers[i][t][len(new&target)]
                if code<w:
                    D=new
                    word.append(edge)
                    break
                code-=w
            else:
                raise ArithmeticError('subset transport rank')
        assert D==target and code==0
        return tuple(reversed(word))

    def draw(self,rng):
        return self.decode(rng.randrange(sum(self.weights)))


@dataclass(frozen=True)
class Linear:
    n:int
    K:int
    first:int
    t:int
    f:int
    h:int
    high:int
    budget:int
    area:int
    u:F

    @property
    def tags(self):
        return (self.K,)*self.first+(1,)*(self.t-self.first)

    @staticmethod
    def standard(n):
        A=10**6
        u=sum(F(1,i) for i in range(1,n+1))
        L=n*u
        k=isqrt(n)//4
        h=ceil(F(n,64))
        high=n-n//64
        Z=comb(n,2)+n*k
        rate=2*(1-3/u)/n
        weak=F(9,5*n)
        if (not 1<=k<h<high<n or rate<=F(3,2*n) or
                rate*Z>n-n/u or weak*Z>n-h-(n-high) or
                4*comb(n-h,2)<n*n):
            return None
        return Linear(n,k,ceil(L/4+A*n),int(L+4*A*n),ceil(L/2+3*A*n),
                      h,high,A*n,n*n,u)

    def weight(self,T,r):
        if not self.u:  # compact checks use the universal tuple bound
            return F(self.n**r)
        rate=2*(1-3/self.u)/self.n if r<=self.n/self.u else F(9,5*self.n)
        factor=16 if r<=self.n/self.u else 1
        return (4+factor*self.n*(1-rate)**(T-self.h))**r

    def times(self,seq):
        T=first_hit(seq,self.h)
        U=first_hit(seq,self.high)
        if (sum(seq[:self.first])<self.K or T is None or U is None
                or T>self.f-self.budget or U>T+self.budget
                or sum((T-1-i)*s for i,s in enumerate(seq[:T]))>self.area):
            return None
        return T,U

    def winner(self,tape):
        # The first f symbols suffice for all tests.
        for seed in range(self.K):
            seq,_=schedule(self.n,self.tags[:self.f],tape[:self.f],seed)
            if sum(seq[:self.first])>=self.K:
                return seed if self.times(seq) else None
        return None

    def rows(self,T,U):
        row={s:self.weight(T,self.n-s) for s in range(self.high,self.n+1)}
        out=[row]
        for c in reversed(self.tags[U:]):
            row={s:z+growth(self.n,s,c)*(row[min(self.n,s+1)]-z)
                 for s,z in row.items()}
            out.append(row)
        return list(reversed(out))


class LinearTrial:
    def __init__(self,d,m,g,mode=None):
        self.d,self.m,self.g=d,m,g
        n=d.n
        if not (1<=d.first<=d.f-d.budget<d.f<=d.t and d.f<=m and
                1<=d.K<d.h<d.high<=n and tuple(sorted(g))==tuple(range(n))
                and certified(n,m-d.f)):
            raise ValueError('invalid milestones, endpoint or envelope')
        a,volumes=count_mode(n,d.tags)
        self.a=a if mode is None else mode
        if not 0<=self.a<=min(d.t,m):
            raise ValueError('infeasible count')
        self.beta=F(volumes[self.a],sum(volumes))
        self.pref=Prefix(g,d.f)
        self.M=max(F(1),8*self.pref.Z)
        for T in range(d.h,d.f-d.budget+1):
            # For given T the last U maximizes each survivor tail. Use
            # all U because the terminal weight is piecewise in r.
            for U in range(T,min(d.f,T+d.budget)+1):
                self.M=max(self.M,d.rows(T,U)[0][d.high])

    def exceptional(self,rng):
        d=self.d
        mask=[]
        for c in d.tags:
            symbols=alphabet(d.n,c)
            t=symbols[rng.randrange(len(symbols))]
            mask.append(None if len(t)==2 else t)
        if mask.count(None)!=self.a:
            return None
        w=self.pref.draw(rng)
        it=iter(w)
        pre=tuple(next(it) if a is None else a for a in mask[:d.f])
        if d.winner(pre) is not None:
            return None
        x=direct.mul(direct.inv(direct.product(d.n,w)),self.g)
        b=self.m-d.f
        table=direct.Tail(d.n,b,direct.inv(x),tuple(range(d.n)))
        z=F(fac(d.n)*table.count,comb(d.n,2)**b)
        if coin(self.pref.Z*z/(self.M*envelope(x)),rng):
            return w+tuple(table.sample(rng))
        return None

    def good(self,seed,rng):
        d=self.d
        seq=[]
        s=0
        for c in d.tags[:d.f]:
            inc=int(coin(growth(d.n,s,c),rng))
            seq.append(inc)
            s+=inc
            if s==d.high:
                break
        times=d.times(seq)
        if not times:
            return None
        T,U=times
        rows=d.rows(T,U)
        Z=rows[0][s]
        for j,c in enumerate(d.tags[U:]):
            p=growth(d.n,s,c)*rows[j+1][min(s+1,d.n)]/rows[j][s]
            inc=int(coin(p,rng))
            seq.append(inc)
            s+=inc
        r=d.n-s
        left=list(range(d.n))
        exterior=tuple(sorted(left.pop(rng.randrange(len(left))) for _ in range(r)))
        tab=SurvivorTable(d.n,d.tags,seed,tuple(seq),exterior,self.g,self.m-self.a)
        if not coin(F(fac(d.n),fac(d.n-r))*tab.q*Z/(d.weight(T,r)*self.M),rng):
            return None
        tape,w=tab.decode(rng.randrange(tab.success))
        if sum(len(t)==2 for t in tape)!=self.a or d.winner(tape)!=seed:
            return None
        return tuple(t for t in tape if len(t)==2)+w

    def trial(self,rng):
        j=rng.randrange(1+self.d.K)
        return self.exceptional(rng) if j==self.d.K else self.good(j,rng)


def linear_bridge(n,m,g,rng):
    if (n<2 or tuple(sorted(g))!=tuple(range(n)) or
            m<n-len(direct.cycle_type(g)) or (m+n-len(direct.cycle_type(g)))%2):
        raise ValueError('infeasible endpoint')
    d=Linear.standard(n)
    if d is None or m<d.t or not certified(n,m-d.f):
        return direct.Tail(n,m,direct.inv(g),tuple(range(n))).sample(rng)
    run=LinearTrial(d,m,g)
    while True:
        w=run.trial(rng)
        if w is not None:
            return w
