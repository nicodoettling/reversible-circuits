"""Exact global positive-Toffoli identity sampling by weighted rejection.

A gate is (control1, control2, target) with zero-based wires. Words are
written in product order, with the rightmost gate acting first. See
global.pdf for the sparse expected-time guarantee. This reference
implementation uses no table proportional to 2**n or even to n.
"""
from functools import lru_cache
from itertools import accumulate
from math import comb, factorial
from bisect import bisect_right
from random import SystemRandom
import argparse
import json


def falling(b,a):
    x=1
    for i in range(a):
        x*=b-i
    return x


@lru_cache(maxsize=None)
def count_repeated(b,a):
    if a==0:
        return 1
    if b<=0 or a==1:
        return 0
    return b*sum(comb(a-1,j-1)*count_repeated(b-1,a-j)
                 for j in range(2,a+1))


@lru_cache(maxsize=None)
def count_passive(n,h,u):
    return sum(comb(u,v)*h**(u-v)*count_repeated(n,v)
               for v in range(u+1))


def combination(b,a,rank):
    """Increasing colex subset of [0,b) by a zero-based rank."""
    out=[]
    for i in range(a,0,-1):
        lo,hi=i-1,b
        while hi-lo>1:
            mid=(lo+hi)//2
            if comb(mid,i)<=rank:
                lo=mid
            else:
                hi=mid
        out.append(lo)
        rank-=comb(lo,i)
        b=lo
    assert rank==0
    return out[::-1]


def draw_label(rank,used):
    for old in sorted(used):
        if old<=rank:
            rank+=1
    return rank


class Digits:
    """Consume mixed-radix digits. Every digit range is an exact count."""
    def __init__(self,index):
        self.index=index

    def take(self,radix):
        self.index,answer=divmod(self.index,radix)
        return answer

    def subset(self,n,k):
        return combination(n,k,self.take(comb(n,k)))

    def weighted(self,weights):
        # Split this digit into an outcome and its conditional rank.
        index=self.take(sum(weights))
        for i,w in enumerate(weights):
            if index<w:
                self.index=self.index*w+index
                return i
            index-=w
        raise AssertionError("no option")

    def repeated(self,b,a):
        out=[None]*a
        slots=list(range(a))
        used=[]
        while slots:
            size=len(slots)
            label=draw_label(self.take(b),used)
            used.append(label)
            j=2+self.weighted([comb(size-1,i-1)*count_repeated(b-1,size-i)
                               for i in range(2,size+1)])
            selected={0}|{i+1 for i in self.subset(size-1,j-1)}
            for i in selected:
                out[slots[i]]=label
            slots=[slot for i,slot in enumerate(slots) if i not in selected]
            b-=1
        return out


def feasible(n,m):
    if m<0 or n<0:
        raise ValueError("use nonnegative n and m")
    return m==0 or (n>=3 and (m%2==0 or (n>=4 and m>=5)))


def is_identity(word):
    """Symbolically verify an arbitrary valid list in 2**len(read) trials."""
    all_controls={u for a,b,_ in word for u in (a,b)}
    read=sorted({u for a,b,t in word if t in all_controls for u in (a,b)})
    for assignment in range(1<<len(read)):
        fixed={x:(assignment>>i)&1 for i,x in enumerate(read)}
        flips=set()
        terms=set()
        for a,b,t in reversed(word):
            if t in all_controls:
                if (fixed[a]^(a in flips)) and (fixed[b]^(b in flips)):
                    flips.symmetric_difference_update((t,))
            else:
                # A nonfixed control has value x_i XOR its flip bit.
                def monomials(x):
                    if x in fixed:
                        return [()] if fixed[x]^(x in flips) else []
                    return [(),(x,)] if x in flips else [(x,)]
                for left in monomials(a):
                    for right in monomials(b):
                        terms.symmetric_difference_update(((t,left+right),))
        if flips or terms:
            return False
    return True


class IdentitySampler:
    """Draw independent exact samples. Runtime may be large outside the theorem."""
    def __init__(self,n,m):
        if not feasible(n,m):
            raise ValueError("empty positive-Toffoli identity class")
        self.n,self.m=n,m
        self.entries=[]
        if m==0:
            self.total=1
            return
        N=comb(n,2)
        for h in range(1,min(N,m//2)+1):
            s=m-2*h
            a=(factorial(m)//(2**h*factorial(h)*factorial(s))
               *falling(N,h)*h**s)
            for j in range(h+1):
                for t in range(s+1):
                    w=(a*comb(h,j)*comb(s,t)*n**(h-j)
                       *count_repeated(2*h,2*j+t)*count_passive(n,h,s-t))
                    if w:
                        self.entries.append((h,j,t,w))
        self.ends=list(accumulate(w for h,j,t,w in self.entries))
        self.total=self.ends[-1]

    def decode(self,index):
        """One proposal. Return None on rejection or the accepted identity."""
        if index<0 or index>=self.total:
            raise IndexError(index)
        n,m=self.n,self.m
        if not m:
            return ()
        group=bisect_right(self.ends,index)
        h,j,t,_=self.entries[group]
        s=m-2*h
        z=Digits(index-(self.ends[group-1] if group else 0))
        left=z.subset(m,2*h)
        extras=sorted(set(range(m))-set(left))
        primary=[]
        ids=[None]*m
        for i in range(h):
            a=left.pop(0)
            b=left.pop(z.take(len(left)))
            ids[a]=ids[b]=i
            primary.append((a,b))
        used,ctrl=[],[]
        for i in range(h):
            label=draw_label(z.take(comb(n,2)-i),used)
            used.append(label)
            ctrl.append(tuple(combination(n,2,label)))
        for pos in extras:
            ids[pos]=z.take(h)
        wires=sorted({x for pair in ctrl for x in pair})
        active=set(z.subset(h,j))
        active_slots={extras[i] for i in z.subset(s,t)}
        target=[None]*m
        for i,(a,b) in enumerate(primary):
            if i in active:
                active_slots.update((a,b))
            else:
                target[a]=target[b]=z.take(n)
                if target[a] in wires:
                    return None
        old=sorted({x for x in target if x is not None})
        labels=z.repeated(2*h,2*j+t)
        for pos,r in zip(sorted(active_slots),labels):
            if r>=len(wires) or ids[pos] not in active:
                return None
            target[pos]=wires[r]
        rest=sorted(set(extras)-active_slots)
        u=len(rest)
        v=z.weighted([comb(u,x)*h**(u-x)*count_repeated(n,x) for x in range(u+1)])
        new=set(z.subset(u,v))
        fresh=iter(z.repeated(n,v))
        for i,pos in enumerate(rest):
            if i in new:
                dest=next(fresh)
                if dest in wires or dest in old:
                    return None
            else:
                r=z.take(h)
                if r>=len(old):
                    return None
                dest=old[r]
            target[pos]=dest
        assert z.index==0
        for i,(a,b) in enumerate(primary):
            positions=[x for x in range(m) if ids[x]==i]
            if i in active:
                first=[x for x in positions if x in active_slots][:2]
            else:
                if any(sum(target[x]==t0 for x in positions)%2
                       for t0 in {target[y] for y in positions}):
                    return None
                first=[x for x in positions if target[x]==target[positions[0]]][:2]
            if first!=[a,b]:
                return None
        if any(t in ctrl[i] for t,i in zip(target,ids)):
            return None
        word=tuple(ctrl[i]+(t,) for i,t in zip(ids,target))
        return word if is_identity(word) else None

    def sample(self,rng=None):
        rng=SystemRandom() if rng is None else rng
        while True:
            result=self.decode(rng.randrange(self.total))
            if result is not None:
                return result


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("n",type=int)
    p.add_argument("m",type=int)
    args=p.parse_args()
    print(json.dumps(IdentitySampler(args.n,args.m).sample()))
