"""Phase-modulated Green-series unranking for a finite amalgam with six hexagon factors."""
from collections import deque
from functools import lru_cache
from math import comb
from secrets import randbits

import hexagon_v2 as hx

owner=hx.owner
lit=owner.lit
old=owner.quotient
cos=old.prior
ROOT=((),0)
DZERO=((),)*6
IDPERM=(tuple(range(3)),)*6


def swap_tag(h,i,j):
    x,y=lit.ID[h,i,j,"I"],lit.ID[h,j,i,"I"]
    return (x,y,x),h,i,j


class Geometry:
    def __init__(self,s,alphabet=range(144),permutation_generators=None):
        self.s=s
        self.alphabet=tuple(sorted(alphabet))
        self.js=tuple(a for a in self.alphabet if a%4!=2)
        self.bs=tuple(a for a in self.alphabet if a%4==2)
        self.reps=cos.subgroup_words(s,self.js)
        self.size=len(self.reps)
        @lru_cache(maxsize=None)
        def locate(w):
            return next(i for i,v in enumerate(self.reps) if cos.short.identity(s,w+v[::-1]))
        self.right={(i,a):locate(w+(a,)) for i,w in enumerate(self.reps) for a in self.js}
        def walk(i,w):
            for a in w:
                i=self.right[i,a]
            return i
        gen=permutation_generators
        if gen is None:
            gen=[swap_tag(h,i,i+1) for h in range(6) for i in (0,1)]
        P={0:IDPERM}
        todo=deque([0])
        while todo:
            p=todo.popleft()
            for word,h,i,j in gen:
                v=walk(p,word)
                q=list(P[p])
                perm=list(q[h])
                perm[i],perm[j]=perm[j],perm[i]
                q[h]=tuple(perm)
                q=tuple(q)
                if v not in P:
                    P[v]=q
                    todo.append(v)
                elif P[v]!=q:
                    raise ArithmeticError("inconsistent block permutation presentation")
        self.trans=[]
        self.coord={}
        for i in range(self.size):
            if i in self.coord:
                continue
            c=len(self.trans)
            self.trans.append(i)
            for p in P:
                self.coord[walk(i,self.reps[p])]=(c,p)
        self.twist={}
        for j,(c,p) in self.coord.items():
            for a in self.bs:
                h,i,k,_=lit.SYMBOLS[a]
                b=lit.ID[h,P[p][h][i],P[p][h][k],"B"]
                if b not in self.bs:
                    raise ValueError("B alphabet must be invariant under the chosen P")
                self.twist[j,a]=b

    def append(self,state,a):
        syllables,j=state
        if a in self.js:
            return syllables,self.right[j,a]
        c,_=self.coord[j]
        b=self.twist[j,a]
        h=b//24
        base=DZERO
        tail=syllables
        if syllables and syllables[-1][0]==c:
            base=syllables[-1][1]
            tail=syllables[:-1]
        part=hx.canonical(base[h]+(hx.tag(b),))
        updated=base[:h]+(part,)+base[h+1:]
        return (tail+((c,updated),) if updated!=DZERO else tail),j

    def value(self,w):
        q=ROOT
        for a in w:
            q=self.append(q,a)
        return q


def zero(k):
    return ((0,)*k,)*k


def diag(values):
    return tuple(tuple(x if i==j else 0 for j in range(len(values)))
                 for i,x in enumerate(values))


def add(a,b,scale=1):
    return tuple(tuple(x+scale*y for x,y in zip(r,t)) for r,t in zip(a,b))


def mul(a,b):
    cols=tuple(zip(*b))
    return tuple(tuple(sum(v*w for v,w in zip(r,c)) for c in cols) for r in a)


class Heat:
    def __init__(self,space,limit):
        self.space,self.l=space,limit
        k=self.k=space.size
        self.z=zero(k)
        self.id=diag((1,)*k)
        self.proj=tuple(diag(tuple(int(space.coord[j][0]==c) for j in range(k)))
                        for c in range(len(space.trans)))
        self.T=tuple(tuple(sum(space.right[i,a]==j for a in space.js)
                           for j in range(k)) for i in range(k))
        self.inv=old.reciprocal(self.dcounts(DZERO))
        first=(0,)+tuple(-x for x in self.inv[1:])
        self.R=[[self.z]*(limit+1) for _ in self.proj]
        self.A=[[self.id]+[self.z]*limit for _ in self.proj]
        for n in range(1,limit+1):
            for c in range(len(self.proj)):
                p=self.proj[c]
                powers=[self.z,p]+[self.z]*(n-1) if n else [self.z]
                r=self.z
                for ell in range(1,n+1):
                    if first[ell]:
                        r=add(r,powers[n],first[ell])
                    if ell<n:
                        powers=self.smul(powers,self.after_slot(c,n),n)
                self.R[c][n]=r
            for c in range(len(self.proj)):
                self.A[c][n]=self.star_step(c,self.A[c],n)
        self.G=[self.id]+[self.z]*limit
        for n in range(1,limit+1):
            self.G[n]=self.star_step(None,self.G,n)

    @lru_cache(maxsize=None)
    def dcounts(self,t):
        joint=(1,)+(0,)*self.l
        for h,hword in enumerate(t):
            alphabet=tuple(hx.tag(a) for a in self.space.bs if a//24==h)
            row=tuple(hx.coefficient(alphabet,n,hword) for n in range(self.l+1))
            joint=tuple(sum(comb(n,j)*joint[n-j]*row[j] for j in range(n+1))
                        for n in range(self.l+1))
        return joint

    def star_step(self,excluded,star,n):
        val=mul(self.T,star[n-1])
        for j in range(1,n+1):
            for i,R in enumerate(self.R):
                if i!=excluded:
                    val=add(val,mul(R[j],star[n-j]))
        return val

    def after_slot(self,c,n):
        return [self.z]+[mul(self.A[c][i],self.proj[c]) for i in range(n)]

    def smul(self,a,b,n):
        ans=[self.z]*(n+1)
        for i,x in enumerate(a[:n+1]):
            if x!=self.z:
                for j,y in enumerate(b[:n+1-i]):
                    if y!=self.z:
                        ans[i+j]=add(ans[i+j],mul(x,y))
        return ans

    @lru_cache(maxsize=None)
    def passage(self,c,target):
        scal=old.convolution(self.dcounts(target),self.inv,self.l)
        slot=self.after_slot(c,self.l)
        powers=[self.id]+[self.z]*self.l
        ans=[self.z]*(self.l+1)
        for ell in range(1,self.l+1):
            powers=self.smul(powers,slot,self.l)
            if scal[ell]:
                ans=[add(x,y,scal[ell]) for x,y in zip(ans,powers)]
        return tuple(ans)

    @lru_cache(maxsize=None)
    def counts(self,q):
        y,j=q
        series=[self.id]+[self.z]*self.l
        for c,target in y:
            series=self.smul(series,self.passage(c,target),self.l)
        return tuple(M[0][j] for M in self.smul(series,self.G,self.l))

    def unrank(self,q,n,rank):
        if not 0<=rank<self.counts(q)[n]:
            raise ValueError("rank outside amalgam fiber")
        result=[]
        for rem in range(n-1,-1,-1):
            for a in self.space.alphabet:
                before=self.space.append(q,a)
                count=self.counts(before)[rem]
                if rank<count:
                    result.append(a)
                    q=before
                    break
                rank-=count
            else:
                raise ArithmeticError("no final-letter interval")
        return tuple(reversed(result))


def native_sample(s,bits=randbits):
    m=36*s
    heat=Heat(Geometry(s),m)
    return heat.unrank(ROOT,m,lit.choice(heat.counts(ROOT)[m],36*s+2,bits))
