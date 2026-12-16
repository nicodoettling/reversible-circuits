"""Use only active labels. Time and space polynomial in m and log N."""
from math import comb
from copy import copy
from all_length import Tables
from ranking import encode


def select(n,k,r):
    """Lexicographic k-subset of range(n) by jumps using binomial sums."""
    assert 0<=r<comb(n,k)
    lo=0
    out=[]
    while k:
        left,right=lo,n-k+1
        total=comb(n-lo,k)
        while left+1<right:
            mid=(left+right)//2
            if total-comb(n-mid,k)<=r:
                left=mid
            else:
                right=mid
        r-=total-comb(n-left,k)
        out.append(left)
        lo=left+1
        k-=1
    assert r==0
    return tuple(out)


def subset_index(n,group):
    r=lo=0
    for i,x in enumerate(group):
        k=len(group)-i
        r+=comb(n-lo,k)-comb(n-x,k)
        lo=x+1
    return r


class Compact(Tables):
    def choices(self,q,t,table,part):
        for v,u,w in super().choices(q,t,table,part):
            if part is self.C and v==1:
                continue
            yield v,u,w

    def __init__(self,N,m):
        if N<2 or m<0 or m%2:
            raise ValueError('require N>=2 and nonnegative even m')
        q=min(N,m)
        super().__init__(max(q,2),m)
        self.N=N
        self.reserve=self.reserve if q else 1
        self.rows=[]
        self.total=0
        for j in range(q+1):
            z=self.Z.get((j,m),0)
            if z:
                self.rows.append((j,z,self.total))
                self.total+=z*comb(N,j)
        self.space=self.total*self.reserve
        self.bits=(self.space-1).bit_length()

    def section(self,q,z):
        T=copy(self)
        T.N,T.total=q,z
        T.space=T.total*T.reserve
        T.bits=(T.space-1).bit_length()
        return T

    def decode(self,rank,check=False,with_aux=False):
        if not 0<=rank<self.space:
            return None
        reservoir,r=divmod(rank,self.total)
        for q,z,offset in reversed(self.rows):
            if r>=offset:
                j,k=divmod(r-offset,z)
                group=select(self.N,q,j)
                small,aux=Tables.decode(self.section(q,z),reservoir*z+k,check,True)
                w=tuple((group[x],group[y]) for x,y in small)
                return (w,aux) if with_aux else w
        raise AssertionError('missing interval')

    def encode(self,w,aux=0,check=False):
        group=tuple(sorted({x for t in w for x in t}))
        if any(x<0 or x>=self.N for x in group):
            raise ValueError('label out of range')
        idx={x:i for i,x in enumerate(group)}
        for q,z,offset in self.rows:
            if q==len(group):
                small=tuple((idx[x],idx[y]) for x,y in w)
                j=subset_index(self.N,group)
                rank=encode(self.section(q,z),small,aux)
                reservoir,k=divmod(rank,z)
                r=reservoir*self.total+offset+j*z+k
                if check:
                    assert self.decode(r,True,True)==(tuple(w),aux)
                return r
        raise ValueError('invalid support')
