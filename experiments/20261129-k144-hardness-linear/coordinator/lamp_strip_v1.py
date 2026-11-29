"""Actual K144 lamp-strip transition recognition and counted bridge controls."""
from collections import defaultdict
from itertools import product
from secrets import randbits

import clock_fiber_v1 as clock
from erased_near_v2 import finite, short_identity
from strip_euler_v1 import Arc, StripRanks

STEP=clock.POS
LAMP=clock.LAMPS[0]+clock.LAMPS[1]
TILE=120


def shift_clock(k):
    return (STEP if k>=0 else STEP[::-1])*abs(k)


def matrix(s,pair,steps):
    x,y=pair
    def shift(z):
        return (z>>1)|((z&1)<<(s-1))
    if steps>=0:
        for _ in range(steps):
            x,y=x^shift(x^y),x^y
    else:
        for _ in range(-steps):
            x,y=x^shift(y),x^y^shift(y)
    return x,y


def span_basis(columns):
    pivots={}
    for i,value in enumerate(columns):
        label=1<<i
        while value:
            p=value.bit_length()-1
            if p not in pivots:
                pivots[p]=(value,label)
                break
            vec,m=pivots[p]
            value^=vec
            label^=m
        if not value:
            raise ValueError("dependent charge vectors")
    return pivots


def decompose(pivots,value):
    mask=0
    while value:
        row=pivots.get(value.bit_length()-1)
        if row is None:
            return None
        value^=row[0]
        mask^=row[1]
    return mask


def simultaneous_ones(rows):
    pivots={}
    for value in rows:
        target=1
        while value:
            p=value.bit_length()-1
            if p not in pivots:
                pivots[p]=(value,target)
                break
            vec,b=pivots[p]
            value^=vec
            target^=b
        if not value and target:
            raise ValueError("inconsistent lamp probes")
    out=0
    for p,(row,b) in sorted(pivots.items()):
        if ((row&out).bit_count()%2)!=b:
            out|=1<<p
    return out


class ChargeTest:
    def __init__(self,s,r,head):
        if s<15 or not 0<=head<=r or r>s//32:
            raise ValueError("unsupported nonwrapping strip")
        self.s,self.r,self.head=s,r,head
        columns,rows=[],[]
        for j in range(r+1):
            exp=j-head
            a,b=matrix(s,(1,1),exp)
            columns.append(a|(b<<s))
            row=0
            for bit in range(2*s):
                v=((1<<bit)&((1<<s)-1),(1<<bit)>>s)
                row|=(matrix(s,v,-exp)[0]&1)<<bit
            rows.append(row)
        self.columns=span_basis(columns)
        self.probe=(1,1|(simultaneous_ones(rows)<<s),1,1,1,1)

    def transition(self,word,dest):
        s,p=self.s,self.head
        move=dest-p
        if abs(move)>len(word):
            return None
        pure=word+shift_clock(-move)
        result=finite.c.apply_point(s,pure,self.probe)
        if result[0]&((1<<s)-1)!=1 or result[1:]!=self.probe[1:]:
            return None
        mask=decompose(self.columns,result[0]>>s)
        if mask is None:
            return None
        expected=[]
        for j in range(self.r+1):
            if (mask>>j)&1:
                k=j-p
                if abs(k)>5*len(word)+1:
                    return None
                expected.extend(shift_clock(k)+LAMP+shift_clock(-k))
        if not short_identity(s,pure+tuple(reversed(expected))):
            return None
        return mask


def full_transitions(s,r,length,alphabet=tuple(range(144))):
    """The default streams all actual literal blocks. Its constant is enormous."""
    tests=[ChargeTest(s,r,p) for p in range(r+1)]
    by=[defaultdict(list) for _ in tests]
    for w in product(alphabet,repeat=length):
        for p,test in enumerate(tests):
            for q in range(max(0,p-length),min(r,p+length)+1):
                mask=test.transition(w,q)
                if mask is not None:
                    by[p][q,mask].append(w)
                    break
    return [tuple(Arc(q,mask,tuple(words)) for (q,mask),words in bucket.items())
            for bucket in by]


def parity_loop(h):
    i=clock.INDEX[h,0,1,"I"]
    j=clock.INDEX[h,1,2,"I"]
    z=clock.INDEX[h,0,2,"I"]
    return (i,j,i,j,z)


def certified_transitions(r):
    """A small, algebraically certified subdictionary for actual finite runs."""
    tbl=[]
    for p in range(r+1):
        arcs=[]
        for q in range(max(0,p-1),min(r,p+1)+1):
            for bit in range(2):
                core=shift_clock(q-p)+(LAMP if bit else ())
                room=TILE-len(core)
                labels={core+(0,)*room}
                if room>=10:
                    labels.add(core+parity_loop(2)+parity_loop(3)+(0,)*(room-10))
                arcs.append(Arc(q,(1<<q) if bit else 0,tuple(sorted(labels))))
        tbl.append(tuple(arcs))
    return tbl


def counted_sample(s,arcs,tile,final,bits):
    m=36*s
    quotient,remainder=divmod(m,tile)
    cases=[]
    total=0
    for p,out in enumerate(final):
        for arc in out:
            if arc.target!=0:
                continue
            ranks=StripRanks(arcs,quotient,start=0,end=p,charge=arc.mask)
            size=ranks.count*len(arc.labels)
            if size:
                cases.append((size,ranks,arc.labels))
                total+=size
    if not total:
        raise ValueError("empty prescribed strip law")
    rank=clock.weighted_rank(total,18*s,bits)
    for size,table,tails in cases:
        if rank<size:
            prefix,tail=divmod(rank,len(tails))
            word=table.unrank(prefix)+tails[tail]
            if len(word)!=m:
                raise ArithmeticError("wrong tile length")
            return word
        rank-=size
    raise ArithmeticError("missing global rank")


def sample(s,bits=randbits,full=False):
    if s<15:
        raise ValueError("s outside M1")
    r=s//32
    remainder=(36*s)%TILE
    if full:
        arcs=full_transitions(s,r,TILE)
        final=full_transitions(s,r,remainder)
    else:
        arcs=certified_transitions(r)
        final=[(Arc(p,0,((0,)*remainder,)),) for p in range(r+1)]
    return counted_sample(s,arcs,TILE,final,bits)
