"""Green-series decoder for J * product_h FreeInvolutions(B_h).

The full J table is finite uniformly in s, with impractical constants.
Specifying smaller literal subalphabets enables faithful finite checks.
"""
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"r2-distributional-construction"))
import cosets_v2 as prior


def convolution(a,b,n):
    ans=[0]*(n+1)
    for i,x in enumerate(a[:n+1]):
        if x:
            for j,y in enumerate(b[:n+1-i]):
                ans[i+j]+=x*y
    return tuple(ans)


def reciprocal(a):
    if a[0]!=1:
        raise ValueError("expected a unit power series")
    result=[1]
    for i in range(1,len(a)):
        result.append(-sum(a[j]*result[i-j] for j in range(1,i+1)))
    return tuple(result)


def tree_counts(degree,n):
    table=[[0]*(n+2) for _ in range(n+1)]
    table[0][0]=1
    for j in range(1,n+1):
        table[j][0]=degree*table[j-1][1]
        for distance in range(1,j+1):
            table[j][distance]=table[j-1][distance-1]+(degree-1)*table[j-1][distance+1]
    return table


class Quotient:
    def __init__(self,s,alphabet=range(144)):
        self.s=s
        self.alphabet=tuple(sorted(set(alphabet)))
        if s<15 or not self.alphabet or not all(0<=a<144 for a in self.alphabet):
            raise ValueError("bad M1 parameters")
        self.js=tuple(a for a in self.alphabet if a%4!=2)
        self.bs=tuple(a for a in self.alphabet if a%4==2)
        self.reps=prior.subgroup_words(s,self.js)
        self.jleft={}
        for a in self.js:
            for i,word in enumerate(self.reps):
                candidate=(a,)+word
                self.jleft[a,i]=next(j for j,rep in enumerate(self.reps)
                                     if prior.short.identity(s,candidate+rep[::-1]))
        self.dzero=((),)*6
        self.degrees=tuple(sum(a//24==axis for a in self.bs) for axis in range(6))

    def prepend(self,a,q):
        if a%4!=2:
            old=q[0][1] if q and q[0][0]==0 else 0
            tail=q[1:] if old else q
            h=self.jleft[a,old]
            return ((0,h),)+tail if h else tail
        old=q[0][1] if q and q[0][0]==1 else self.dzero
        tail=q[1:] if old!=self.dzero else q
        axis=a//24
        part=old[axis]
        part=part[1:] if part and part[0]==a else (a,)+part
        updated=old[:axis]+(part,)+old[axis+1:]
        return ((1,updated),)+tail if updated!=self.dzero else tail

    def value(self,word):
        q=()
        for a in reversed(word):
            if a not in self.alphabet:
                raise ValueError("letter outside subalphabet")
            q=self.prepend(a,q)
        return q


class Fiber:
    def __init__(self,space,limit):
        if limit<0:
            raise ValueError("negative length")
        self.space=space
        self.limit=limit
        l=limit
        self.trees=tuple(tree_counts(d,l) for d in space.degrees)
        table=[[0]*(l+1) for _ in space.reps]
        table[0][0]=1
        for j in range(1,l+1):
            for at,row in enumerate(table):
                row[j]=sum(table[space.jleft[a,at]][j-1] for a in space.js)
        self.jcounts=table
        self.returns=(tuple(table[0]),self.dcounts((0,)*6))
        self.inv=tuple(reciprocal(g) for g in self.returns)
        primitive=tuple((0,)+tuple(-c for c in inv[1:]) for inv in self.inv)
        r=[[0]*(l+1) for _ in range(2)]
        a_series=[[0]*(l+1) for _ in range(2)]
        powers=[[[0]*(l+1) for _ in range(l+1)] for _ in range(2)]
        for i in range(2):
            a_series[i][0]=1
            for power in powers[i]:
                power[0]=1
        for n in range(1,l+1):
            for i in range(2):
                r[i][n]=sum(primitive[i][k]*powers[i][k-1][n-k] for k in range(2,n+1))
            for i in range(2):
                seq=a_series[i]
                seq[n]=sum(r[1-i][j]*seq[n-j] for j in range(1,n+1))
                for k in range(1,l+1):
                    powers[i][k][n]=sum(seq[j]*powers[i][k-1][n-j] for j in range(n+1))
        self.powers=powers
        self.green=reciprocal((1,)+tuple(-r[0][j]-r[1][j] for j in range(1,l+1)))

    @lru_cache(maxsize=None)
    def dcounts(self,distances):
        l=self.limit
        if any(r>l for r in distances):
            return (0,)*(l+1)
        joint=(1,)+(0,)*l
        for table,r in zip(self.trees,distances):
            joint=tuple(sum(comb(n,j)*joint[n-j]*table[j][r] for j in range(n+1))
                        for n in range(l+1))
        return joint

    @lru_cache(maxsize=None)
    def passage(self,i,key):
        l=self.limit
        counts=self.jcounts[key] if i==0 else self.dcounts(key)
        factor_first=convolution(counts,self.inv[i],l)
        powers=self.powers[i]
        return tuple(sum(factor_first[k]*powers[k][n-k] for k in range(n+1))
                     for n in range(l+1))

    def counts(self,q):
        values=self.green
        for kind,syllable in q:
            key=syllable if kind==0 else tuple(map(len,syllable))
            values=convolution(values,self.passage(kind,key),self.limit)
        return values

    def unrank(self,q,length,rank):
        if not 0<=length<=self.limit or not 0<=rank<self.counts(q)[length]:
            raise ValueError("rank or length outside quotient fiber")
        word=[]
        for remaining in range(length-1,-1,-1):
            for letter in self.space.alphabet:
                after=self.space.prepend(letter,q)
                size=self.counts(after)[remaining]
                if rank<size:
                    word.append(letter)
                    q=after
                    break
                rank-=size
            else:
                raise ArithmeticError("missing rank interval")
        if q:
            raise ArithmeticError("wrong terminal quotient")
        return tuple(word)

    def sample(self,q,length,getbits):
        total=self.counts(q)[length]
        if not total:
            raise ValueError("empty length fiber")
        width=(total-1).bit_length()
        for _ in range(18*self.space.s):
            rank=getbits(width)
            if rank<total:
                return self.unrank(q,length,rank)
        return self.unrank(q,length,0)

    def bulk_ratio(self,q,m):
        if m%2 or not 0<=2*m<=self.limit:
            raise ValueError("fiber limit must cover the even clock band")
        d=len(self.space.alphabet)
        counts=self.counts(q)
        numerator=counts[m]*d**m
        denominator=sum(counts[j]*d**(2*m-j) for j in range(m,2*m+1,2))
        return numerator,denominator

    def thin_and_lift(self,source,m,getbits):
        s=self.space.s
        precision=2*18*s+(m+1).bit_length()
        scale=1<<precision
        for _ in range(18*s*(m//2+1)):
            candidate=source()
            numerator,denominator=self.bulk_ratio(candidate,m)
            if not numerator or not denominator:
                continue
            threshold=(scale*numerator+denominator-1)//denominator
            if getbits(precision)<threshold:
                return self.sample(candidate,m,getbits)
        return (self.space.alphabet[0],)*m
