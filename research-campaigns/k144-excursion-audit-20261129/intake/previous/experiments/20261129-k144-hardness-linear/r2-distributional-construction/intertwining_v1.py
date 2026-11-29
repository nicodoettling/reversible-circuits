"""Exact carry-table vs short-literal comparison, and two-row graph sampler."""
from collections import Counter
from functools import lru_cache
from secrets import randbits

import carry_bank_v1 as bank
import cosets_v2 as c
import currents_v1 as lit

short=c.short


@lru_cache(maxsize=None)
def high_keys(s,k):
    if not 0<=k<s:
        raise ValueError("k must be below the native block width")
    first,second=1,0
    basis=[]
    mask=(1<<s)-1
    for _ in range(k):
        # D=e02(B)e20(I) on (block0,block2).
        second ^= first
        first ^= (second>>1) | ((second&1)<<(s-1))
        basis.append((first&mask)>>(s-k))
    # L_b's first application bit receives the highest power D^k.
    keys=[0]
    for vector in reversed(basis):
        keys.extend([a^vector for a in keys])
    if len(set(keys))!=1<<k:
        raise ArithmeticError("noninjective carry addresses")
    return tuple(keys)


def single_point(s,k,z,p):
    if 0 in p or not (p[0]>>s&1 and p[5]>>s&1):
        return p
    mask=(1<<s)-1
    target=(p[2]+p[4]-p[1]-p[3])&mask
    if target&1:
        return p
    plane=c.apply_point(s,bank.DRIVE*k,p)[5]&mask
    diff=plane^target
    if diff & (((1<<(s-k))-1)^1):
        return p
    address=high_keys(s,k).index(diff>>(s-k))
    return (p[0]^(z>>address&1),*p[1:])


def literal_path(f,s,word,fields):
    for a in reversed(word):
        h,i,j,coef=lit.SYMBOLS[a]
        delta=short.coefficient_bits(f,s,coef,fields[h][j*s:(j+1)*s],fields,h)
        out=fields[h].copy()
        for col,v in enumerate(delta):
            out[i*s+col]=f.xor(col,out[i*s+col],v)
        fields=fields.copy()
        fields[h]=out
    return fields


def compact_target(f,s,k,z,fields):
    # -C = x2+x4-x1-x3 = x2+x4+~x1+~x3+2 in the low s-bit ring.
    target=short.add_mod(f,s,fields[2][:s],fields[4][:s])
    for axis in (1,3):
        target=short.add_mod(f,s,target,[-b for b in fields[axis][:s]])
    two=[-1]*s
    two[1]=1
    target=short.add_mod(f,s,target,two)
    plane=literal_path(f,s,bank.DRIVE*k,fields)[5][:s]
    diff=[f.xor(i,x,y) for i,(x,y) in enumerate(zip(plane,target))]
    high=diff[s-k:]
    included=f.var(s-1)
    for b,key in enumerate(high_keys(s,k)):
        failure=[-var if key>>i&1 else var for i,var in enumerate(high)]
        f.require(*failure,included if z>>b&1 else -included)
    # any_bits enumerates local columns from zero; this cut begins at column 1,
    # producing only distance-one neighbor links if its helper states use j-1.
    middle=short.any_bits(f,s,diff[1:s-k])
    active=f.both(s-1,included,-middle)
    active=f.both(s-1,active,-target[0])
    active=f.both(s-1,active,fields[0][s])
    active=f.both(s-1,active,fields[5][s])
    output=[row.copy() for row in fields]
    output[0][0]=f.xor(0,fields[0][0],active)
    return output


def formula(s,k,z,word,point=None):
    f=short.Formula()
    fields=[[f.var(i%s) for i in range(3*s)] for h in range(6)]
    for h,row in enumerate(fields):
        f.require(short.any_bits(f,s,row))
        if point is not None:
            for i,v in enumerate(row):
                f.require(v if point[h]>>i&1 else -v)
    actual=literal_path(f,s,word,fields)
    expected=compact_target(f,s,k,z,fields)
    diffs=[f.xor(i%s,a,b) for old,new in zip(actual,expected)
           for i,(a,b) in enumerate(zip(old,new))]
    f.require(short.any_bits(f,s,diffs))
    return f


class Comparator:
    def __init__(self,s,k):
        self.s,self.k=s,k
        self.probes=[bank.point(s,k,b) for b in range(1<<k)]

    @lru_cache(maxsize=None)
    def raw_equal(self,z,word):
        word=short.cancel(word)
        if not word:
            return z==0
        if not z:
            return short.identity(self.s,word)
        for p in self.probes:
            if c.apply_point(self.s,word,p)!=single_point(self.s,self.k,z,p):
                return False
        return not short.satisfiable(formula(self.s,self.k,z,word))

    def equal(self,left,right):
        z,u=left
        y,v=right
        return self.raw_equal(z^y,short.cancel(u+v[::-1]))


def profiled_banks(s,k,masks,pad):
    """Each descriptor is a charge vector then a short residual factor."""
    w=[]
    desc=[(0,())]
    z=0
    tail=()
    def emit(a):
        nonlocal tail
        tail=tail[:-1] if tail and tail[-1]==a else tail+(a,)
        w.append(a)
        desc.append((z,tail))
    def tree(level,addr,mask):
        nonlocal z,tail
        if level==k:
            saved=tail
            active=mask>>addr&1
            for a in (bank.carry.base_word() if active else (0,)*88):
                emit(a)
            if active:
                z^=1<<addr
            tail=saved
            desc[-1]=(z,tail)
            return
        for bit,g in enumerate(bank.EDGES):
            for a in g[::-1]:
                emit(a)
            tree(level+1,addr|(bit<<level),mask)
            for a in g:
                emit(a)
    for mask in masks:
        if mask<0 or mask.bit_length()>1<<k:
            raise ValueError("oversized charge")
        tree(0,0,mask)
        if tail:
            raise ArithmeticError("bank left an unclosed tree spine")
    for _ in range(pad):
        emit(0)
    return tuple(w),desc


def path_current(s,k,word,states,cmp=None):
    cmp=Comparator(s,k) if cmp is None else cmp
    reprs=[]
    names=[]
    for state in states:
        for i,old in enumerate(reprs):
            if state==old or cmp.equal(state,old):
                break
        else:
            i=len(reprs)
            reprs.append(state)
        names.append(i)
    return Counter(zip(names,word,names[1:])),names[-1]


def real_graph(s,bits=randbits):
    k,n=bank.schedule(s)
    pad=36*s-3*(104*n-16)
    cmp=Comparator(s,k)
    rows=[]
    for _ in range(2):
        z,y=bits(n),bits(n)
        w,states=profiled_banks(s,k,(z,y,z^y),pad)
        graph,end=path_current(s,k,w,states,cmp)
        if end!=0:
            raise ArithmeticError("bank path failed to close")
        rows.append(lit.canonical(0,graph))
    # Both rows have their own canonical names, paired only at zero.
    return 0,tuple(rows)


def extract(s,terminal,rows,bits=randbits):
    if terminal!=0:
        return (0,)*(36*s)
    return lit.euler_word(lit.canonical(0,rows[0]),s,bits)


def sample(s,bits=randbits):
    terminal,rows=real_graph(s,bits)
    return extract(s,terminal,rows,bits)
