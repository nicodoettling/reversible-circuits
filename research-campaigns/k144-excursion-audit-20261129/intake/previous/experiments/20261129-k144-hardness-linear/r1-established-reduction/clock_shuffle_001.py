"""Active G-bearing commuting clocks, sorted residual, and weighted necklace code."""
from functools import lru_cache
from math import comb,factorial,isqrt
from secrets import randbits

from composed_001 import Geometric
import necklace_001 as necklace
import structural_001 as kernel
import syndrome_001 as dsd
from quotient_001 import prior


def header(h,i,j):
    """Eij((BA)G(BA)), written beginning with an actual G literal."""
    ops=prior.literal
    k=3-i-j
    def p(i,j):
        return ops.shear(h,i,j,("B","A"))
    inner=ops.comm((ops.ID[h,j,k,"G"],),p(i,j))
    return ops.comm(inner,p(k,j))


@lru_cache(maxsize=None)
def linear_identity(s,w):
    if not w:
        return True
    h=w[0]//24
    if any(a//24!=h or a%4==3 for a in w):
        raise ValueError("one constant-coefficient axis required")
    for i in range(3*s):
        pt=tuple(1<<i if j==h else 1 for j in range(6))
        if prior.apply_point(s,w,pt)!=pt:
            return False
    return True


def clean_nong(s,w):
    stack=()
    for a in w:
        stack+=(a,)
        for n in range(len(stack),0,-1):
            if linear_identity(s,stack[-n:]):
                stack=stack[:-n]
                break
    return stack


@lru_cache(maxsize=None)
def control(s,h):
    w=header(h,1,2)+header(h,2,1)[::-1]
    parts=[]
    since=[]
    for a in w:
        if a%4==3:
            parts.extend(clean_nong(s,tuple(since)))
            parts.append(a)
            since=[]
        else:
            since.append(a)
    parts.extend(clean_nong(s,tuple(since)))
    assert parts[0]%4==3 and parts[-1]%4==3
    return tuple(parts)


def clock(s,h,bit):
    d=control(s,h)
    u=kernel.INDEX[h,1,2,"B"]
    v=kernel.INDEX[h,1,2,"I"]
    l=kernel.INDEX[h,2,1,"I"]
    central=(u,l,v) if bit else (u,v,l,v)
    return d+central+d[::-1]


class Free:
    states=(0,)
    def __init__(self,d):
        self.tops=(None,)+tuple(range(d))
    def step(self,p,top,a):
        return (-1,None,0) if top==a else (1,a,0)


class Shuffle:
    """Two time-ordered independent uniform multiset permutations."""
    def __init__(self,r,d,prefix=()):
        if r<0 or d<2 or len(prefix)>2*r*d or any(not 0<=a<d for a in prefix):
            raise ValueError("invalid balanced shuffle")
        first=(0,(0,)*d)
        order=[first]
        idx={first:0}
        self.edges=[]
        for phase,counts in order:
            pos=phase*r*d+sum(counts)
            row=[]
            for a in range(d):
                if counts[a]>=r or (pos<len(prefix) and prefix[pos]!=a):
                    continue
                fresh=tuple(x+(j==a) for j,x in enumerate(counts))
                nxt=(1,(0,)*d) if phase==0 and min(fresh)==r else (phase,fresh)
                if nxt not in idx:
                    idx[nxt]=len(order)
                    order.append(nxt)
                row.append((a,idx[nxt],1))
            self.edges.append(row)
        end=(1,(r,)*d)
        self.start=0
        self.cap=2*r*d
        self.finals={} if end not in idx else {idx[end]:1}
        if not r:
            self.finals={0:1}


class RegularNecklace(necklace.Chart):
    def __init__(self,r,d,prefix=()):
        self.size=d
        self.alphabet=tuple(range(d))
        self.r=r
        self.degree=2*r*d
        self.prefix=tuple(prefix)
        self.source=Shuffle(r,d,prefix)
        self.transfer=Geometric(Free(d),self.source)
        self.identity=self.transfer.eye
        self.F=self.transfer.F
        self.G=self.transfer.G
        self.end=max(self.source.finals,default=0)
        counts=[0]*len(self.source.edges)
        counts[0]=1
        for i,row in enumerate(self.source.edges):
            for a,j,w in row:
                counts[j]+=counts[i]*w
        self.total=sum(counts[j]*w for j,w in self.source.finals.items())

    def close(self,mat):
        return self.transfer.close(mat,0,False)

    def count_ge(self,k,threshold):
        if k==0:
            return self.close(self.identity) if threshold<=0 else 0
        return super().count_ge(k,threshold)

    def unrank(self,rank):
        k,neck,within=self.locate(rank)
        fixed=self.prefix
        for _ in range(len(fixed),self.degree):
            for a in self.alphabet:
                probe=RegularNecklace(self.r,self.size,fixed+(a,))
                count=probe.exact(k,neck)
                if within<count:
                    fixed+=(a,)
                    break
                within-=count
            else:
                raise AssertionError("impossible balanced cyclic rank")
        return fixed


def active(s):
    if s<15:
        raise ValueError("s>=15 required")
    r=s//100
    return r,isqrt((r>>12)//3)


def from_challenge(s,h,y,bits=randbits):
    r,k=active(s)
    if len(h)!=k or not 0<=y<1<<k or any(not 0<=u<1<<(2*k) for u in h):
        raise ValueError("incorrect DSD input")
    width=2*k*k+k
    if not r:
        return ()
    if width:
        chart=RegularNecklace(r,6)
        val=y
        for row in reversed(h):
            val=(val<<(2*k))|row
        lo=(val*chart.total)>>width
        hi=((val+1)*chart.total)>>width
        if hi<=lo:
            return ()
        sequence=chart.unrank(lo+kernel.bounded(hi-lo,s,bits))
    else:
        def shuffle():
            arr=[i for i in range(6) for _ in range(r)]
            for i in range(len(arr)-1,0,-1):
                j=kernel.bounded(i+1,s,bits)
                arr[i],arr[j]=arr[j],arr[i]
            return tuple(arr)
        sequence=shuffle()+shuffle()
    banks=tuple(tuple(bits(1) for _ in range(r)) for h in range(6))
    def encode(seq,back):
        ct=[0]*6
        out=[]
        for j in seq:
            pos=r-1-ct[j] if back else ct[j]
            word=clock(s,j,banks[j][pos])
            out.extend(word[::-1] if back else word)
            ct[j]+=1
        return tuple(out)
    return encode(sequence[:6*r],False)+encode(sequence[6*r:],True)


def sample(s,bits=randbits,planted=True):
    r,k=active(s)
    h=tuple(bits(2*k) for _ in range(k))
    if planted:
        t=2*k//16
        e=dsd.weight_mask(2*k,t,kernel.bounded(comb(2*k,t),s,bits))
        y=dsd.syndrome(h,e)
    else:
        y=bits(k)
    witness=from_challenge(s,h,y,bits)
    assert len(witness)%2==0 and len(witness)<=36*s
    return witness+(0,)*(36*s-len(witness))
