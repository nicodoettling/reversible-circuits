"""Section 33 reference sampler with exact rational tests.

Pass a random.Random-style object with uniform randrange. The default
schedule has large asymptotic constants. Compact schedules for finite
checks are explicit parameters, without an asymptotic claim. A trial
returns None on rejection. Products act rightmost first.
"""
from dataclasses import dataclass
from math import comb, factorial as fac, ceil, isqrt
from fractions import Fraction as F
from survivors import (alphabet, direct, schedule, growth, addition, coin,
                       SurvivorTable, tilt, late)
from pathlib import Path
import sys
sys.path.insert(1, str(Path(__file__).resolve().parents[1] /
                       '20261216-130439-length-refresh'))
from refresh import count_table


@dataclass(frozen=True)
class Design:
    n: int
    K: int
    first: int
    t: int
    deadlines: tuple  # (time,required size), increasing from (first,K)
    high: int
    budget: int
    # Zero chooses the general probability bound q<=1.
    rate: F = F(0)

    @property
    def h(self):
        return self.deadlines[-1][1]

    @property
    def tags(self):
        return (self.K,)*self.first+(1,)*(self.t-self.first)

    def D(self,T):
        return 4+self.n*(1-self.rate)**max(0,T-self.h) if self.rate else F(self.n)

    def valid(self):
        if not (1<=self.K<=self.h<=self.high<=self.n and
                0<self.first<=self.deadlines[-1][0]<=self.t-self.budget and
                self.deadlines[0]==(self.first,self.K) and self.budget>0):
            return False
        for (f,k),(g,h) in zip(self.deadlines,self.deadlines[1:]):
            if f>=g or k>=h:
                return False
        if not self.rate:
            return True
        n=self.n
        r=n-self.high
        Z=comb(n,2)+n*self.K
        return (0<self.rate and r*self.rate<1 and
                self.rate*Z<=n-self.h-r and
                4*comb(n-self.h,2)>=n*n and
                self.rate*Z<=self.high+1)

    @staticmethod
    def additive(n):
        """Additive allowance in the corollary. Return None in small degrees."""
        K=isqrt(n)//4
        if not K:
            return None
        u=sum(F(1,i) for i in range(1,n+1))
        v=sum(F(1,i) for i in range(1,ceil(u)+1))
        h=ceil(n/(100*u))
        if h<=K:
            return None
        first=ceil(n*u/4+2*n*v)
        t=ceil(n*u+30*n*v)
        limits=[(first,K)]
        while limits[-1][1]<h:
            f,k=limits[-1]
            interval=sum(F(1,i) for i in range(k,2*k))
            square=(2*n*v)**2*K/k
            z=isqrt(int(square))
            z+=int(z*z<square)
            limits.append((f+ceil((F(1,2)+1/u)*n*interval)+z,min(2*k,h)))
        d=Design(n,K,first,t,tuple(limits),n-int(n/(100*u)),ceil(10*n*v),
                 2*(1-1/u)/n)
        return d if d.valid() else None

    @staticmethod
    def standard(n,eps):
        e=min(F(1,200),F(eps)/21)
        if e<=0:
            raise ValueError('positive fixed slack required')
        rho=e/21
        H=sum(F(1,i) for i in range(1,n+1))
        K=isqrt(int(rho*n))
        h=ceil(rho*n)
        if K<1 or K>=h:
            return None
        first=ceil((F(1,4)+e)*n*H)
        t=ceil((1+6*e)*n*H)
        limits=[(first,K)]
        u=isqrt(int(H))
        u+=int(u*u<H)
        while limits[-1][1]<h:
            f,k=limits[-1]
            interval=sum(F(1,i) for i in range(k,2*k))
            z=ceil((F(1,2)+e)*n*interval)+ceil(F(n*K*u,k))
            limits.append((f+z,min(2*k,h)))
        d=Design(n,K,first,t,tuple(limits),n-int(rho*n),ceil(100*n/rho**2),
                 2*(1-e)/n)
        return d if d.valid() else None


def count_mode(n,tags):
    c=comb(n,2)
    a=[1]
    for k in tags:
        a=[x*k*n+y*c for x,y in zip(a+[0],[0]+a)]
    return max(range(len(a)),key=a.__getitem__),a


def first_hit(steps,h):
    s=0
    for i,x in enumerate(steps,1):
        s+=x
        if s==h:
            return i
    return None


def branch(d,tape):
    for j in range(d.K):
        s,_=schedule(d.n,d.tags,tape,j)
        if sum(s[:d.first])<d.K:
            continue
        for i,(f,h) in enumerate(d.deadlines[1:],1):
            if sum(s[:f])<h:
                return 'deadline',j,i
        T=first_hit(s,d.h)
        if sum(s[:T+d.budget])<d.high:
            return 'late',j,T
        return 'good',j,0
    return 'union',None,0


class ExceptionTable:
    """Size process conditioned on a superset of one failure."""
    def __init__(self,d,kind,j,index):
        self.d,self.j=d,j
        tests={}
        if kind=='union':
            f=d.first
            tests[f]=lambda s:s<d.K**2
        elif kind=='deadline':
            a,k=d.deadlines[index-1]
            f,h=d.deadlines[index]
            tests[a]=lambda s:s>=k
            tests[f]=lambda s:s<h
        else:
            assert kind=='late'
            f=index+d.budget
            tests[index-1]=lambda s:s==d.h-1
            tests[index]=lambda s:s==d.h
            tests[f]=lambda s:s<d.high
        self.f=f
        n=d.n
        self.rows=[]
        tags=d.tags
        for i in reversed(range(f+1)):
            def value(s):
                if i in tests and not tests[i](s):
                    return F(0)
                if i==f:
                    return F(1)
                p=growth(n,s,tags[i],j is None)
                return (1-p)*prev[s]+p*prev[min(n,s+1)]
            prev=[value(s) for s in range(n+1)]
            self.rows.append(prev)
        self.rows.reverse()
        self.prob=self.rows[0][0]

    def draw(self,rng):
        d=self.d
        inside=set()
        tape=[]
        for i,c in enumerate(d.tags[:self.f]):
            s=len(inside)
            p=growth(d.n,s,c,self.j is None)
            inc=coin(p*self.rows[i+1][min(s+1,d.n)]/self.rows[i][s],rng)
            eligible=[(t,x) for t in alphabet(d.n,c)
                      if ((x:=addition(t,inside,self.j,c)) is not None)==inc]
            t,x=eligible[rng.randrange(len(eligible))]
            if inc:
                inside.add(x)
            tape.append(t)
        return tuple(tape)


class Trial:
    def __init__(self,d,m,g,a=None):
        n=d.n
        if not d.valid() or tuple(sorted(g))!=tuple(range(n)):
            raise ValueError('invalid design or endpoint')
        if m<n-len(direct.cycle_type(g)) or (m+n-len(direct.cycle_type(g)))%2:
            raise ValueError('infeasible endpoint')
        self.d,self.m,self.g=d,m,g
        mode,volumes=count_mode(n,d.tags)
        self.a=mode if a is None else a
        if not 0<=self.a<=min(d.t,m):
            raise ValueError('bad swap count')
        self.beta=F(volumes[self.a],sum(volumes))
        self.b=m-self.a
        self.branches={('good',j,0):None for j in range(d.K)}
        ids=[('union',None,0)]
        ids.extend(('deadline',j,i) for j in range(d.K) for i in range(1,len(d.deadlines)))
        ids.extend(('late',j,i) for j in range(d.K)
                   for i in range(d.h,d.deadlines[-1][0]+1))
        _,counts=count_table(n,m)
        self.M=F(1)
        for key in ids:
            row=ExceptionTable(d,*key)
            h=max(0,(m-row.f)//2)
            cap=F(fac(n)*counts[n][h],comb(n,2)**(2*h))
            self.branches[key]=(row,cap)
            self.M=max(self.M,row.prob*cap)
        for T in range(d.h,d.deadlines[-1][0]+1):
            # For fixed T, the latest admissible second hit dominates earlier hits.
            U=T+d.budget
            z=tilt(n,d.tags[U:],d.high,d.D(T))[0][d.high]
            self.M=max(self.M,z)

    def trial(self,rng,diagnostic=None):
        key=tuple(self.branches)[rng.randrange(len(self.branches))]
        if diagnostic is not None:
            diagnostic['tried',key[0]]+=1
        val=self.good(key[1],rng) if key[0]=='good' else self.exceptional(key,rng)
        if val is None:
            return None
        tape,w=val
        if branch(self.d,tape)!=key:
            return None
        result=tuple(t for t in tape if len(t)==2)+w
        assert len(result)==self.m and direct.product(self.d.n,result)==self.g
        if diagnostic is not None:
            diagnostic['hit',key[0]]+=1
        return result

    def good(self,seed,rng):
        d=self.d
        s=0
        steps=[]
        T=None
        for c in d.tags:
            u=int(coin(growth(d.n,s,c),rng))
            s+=u
            steps.append(u)
            if u and s==d.h:
                T=len(steps)
            if s==d.high:
                break
        if (s<d.high or T>d.deadlines[-1][0] or len(steps)>T+d.budget or
                any(sum(steps[:f])<h for f,h in d.deadlines)):
            return None
        D=d.D(T)
        tail,Z=late(d.n,d.tags[len(steps):],d.high,D,rng)
        steps=tuple(steps)+tail
        r=d.n-sum(steps)
        left=list(range(d.n))
        Fset=tuple(sorted(left.pop(rng.randrange(len(left))) for _ in range(r)))
        tab=SurvivorTable(d.n,d.tags,seed,steps,Fset,self.g,self.b)
        if not coin(F(fac(d.n),fac(d.n-r))*tab.q*Z/(D**r*self.M),rng):
            return None
        tape,w=tab.decode(rng.randrange(tab.success))
        return (tape,w) if sum(len(t)==2 for t in tape)==self.a else None

    def exceptional(self,key,rng):
        d=self.d
        row,H=self.branches[key]
        if not coin(row.prob*H/self.M,rng):
            return None
        prefix=row.draw(rng)
        initial=tuple(t for t in prefix if len(t)==2)
        mask=[]
        for c in d.tags[row.f:]:
            p=alphabet(d.n,c)
            t=p[rng.randrange(len(p))]
            mask.append(None if len(t)==2 else t)
        if len(initial)+mask.count(None)!=self.a:
            return None
        goal=direct.mul(direct.inv(direct.product(d.n,initial)),self.g)
        l=self.m-len(initial)
        table=direct.Tail(d.n,l,direct.inv(goal),tuple(range(d.n)))
        if not coin(F(fac(d.n)*table.count,comb(d.n,2)**l)/H,rng):
            return None
        it=iter(table.sample(rng))
        return prefix+tuple(next(it) if t is None else t for t in mask),tuple(it)


def bridge(n,m,g,rng,eps=None):
    if n<2 or tuple(sorted(g))!=tuple(range(n)):
        raise ValueError('invalid degree or endpoint')
    d=Design.additive(n) if eps is None else Design.standard(n,eps)
    if d is None or d.t>m:
        # Exact finite fallback. No fast claim below the length threshold.
        if m<0:
            raise ValueError('negative length')
        tab=direct.Tail(n,m,direct.inv(g),tuple(range(n)))
        if not tab.count:
            raise ValueError('infeasible endpoint')
        return tab.sample(rng)
    run=Trial(d,m,g)
    while True:
        w=run.trial(rng)
        if w is not None:
            return w
