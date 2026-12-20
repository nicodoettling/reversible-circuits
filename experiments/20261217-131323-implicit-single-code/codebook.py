"""One identity word, one recycled register. Only used at setup and readout."""
import sys
from pathlib import Path
from math import comb, factorial
from copy import copy

BASE = Path(__file__).resolve().parents[1] / '20261216-224903-all-length'
sys.path.insert(0,str(BASE))
from compact import Compact, select, subset_index
from all_length import Tables, promote, shrink, permute
from ranking import perm_id, split_components, pack, subset_id
from cycles import graph, read, marking, marking_index, convert, Decorated


def explain(v,word,digit,check):
    """Inverse of Section 36 promote, with the original upper decorations."""
    t=len(word)
    j,s=divmod(digit,factorial(v))
    j,mask=divmod(j,1<<t)
    G=graph(v,word,mask,permute(v,s))
    D=convert(Decorated(G,True,marking(G,True,j)),check)
    lower,mask,s=read(D.G,check)
    h=sum(x==y for x,y in lower)
    bits=(marking_index(D.G,D.active)<<(h//2))+D.bits
    bits=(bits<<h)+D.dummy
    bits=(bits<<(t-h))+mask
    rows=split_components(v-1,lower)
    high,colors=divmod(bits,1<<len(rows))
    return lower,rows,colors,high*factorial(v-1)+perm_id(s)


class Codebook(Compact):
    """The rank is top_index * reserve + register. Word labels start at 0."""
    def __init__(self,N,m):
        super().__init__(N,m)
        self.old_bits=self.bits
        self.reserve=(factorial(min(N,m))<<(3*m//2)) if self.total>1 else 1
        self.space=self.total*self.reserve
        self.bits=(self.space-1).bit_length()

    def decode(self,rank,check=False,with_aux=False):
        if not 0<=rank<self.space:
            raise ValueError('rank outside codebook')
        if self.space==1:
            w=((0,1),)*self.m
            return (w,0) if with_aux else w
        top,pool=divmod(rank,self.reserve)
        q,z,offset=next(row for row in reversed(self.rows) if row[2]<=top)
        subset,index=divmod(top-offset,z)
        group=select(self.N,q,subset)
        out=[None]*self.m
        size=self.reserve
        stack=[('open',q,self.m,index,None)]
        while stack:
            kind,v,t,payload,caller=stack.pop()
            if kind=='open':
                tag=caller is not None
                if tag and v==1:
                    assert t==payload==0
                    continue
                if tag:
                    assert size%v==0
                    size//=v
                    pool,d=divmod(pool,v)
                    payload=payload*v+d
                children,held,colors=self.unpack(v-int(tag),t,payload,tag)
                buf=[None]*t if tag else out
                for pos,a in held:
                    buf[pos]=(a,a)
                if tag:
                    stack.append(('close',v,t,(buf,colors,len(children)),caller))
                for g,slots,r in reversed(children):
                    stack.append(('open',len(g),len(slots),r,(buf,g,slots)))
            else:
                buf,colors,c=payload
                D=shrink(v,t)
                assert size%(D//v)==0
                quotient,extra=divmod(pool,D//v)
                w,digit=promote(v,buf,colors,c,extra,check,True)
                pool=quotient*D+digit
                size*=v
                assert 0<=pool<size
                parent,g,slots=caller
                for j,(a,b) in zip(slots,w,strict=True):
                    parent[j]=(g[a],g[b])
        assert size==self.reserve and 0<=pool<size and None not in out
        word=tuple((group[x],group[y]) for x,y in out)
        return (word,pool) if with_aux else word

    def encode(self,w,aux=0,check=False):
        w=tuple(w)
        if len(w)!=self.m or not 0<=aux<self.reserve or any(not 0<=a<b<self.N for a,b in w):
            raise ValueError('invalid length, transposition or auxiliary digit')
        group=tuple(sorted({x for t in w for x in t}))
        q=len(group)
        idx={x:i for i,x in enumerate(group)}
        small=tuple((idx[x],idx[y]) for x,y in w)
        p=list(range(q))
        for a,b in small:
            p[a],p[b]=p[b],p[a]
        if p!=list(range(q)):
            raise ValueError('endpoint must be identity')
        if self.space==1:
            return 0
        pool,size=aux,self.reserve
        result=[None]
        stack=[('open',q,small,result,0)]
        while stack:
            kind,v,payload,parent,i=stack.pop()
            tag=parent is not result
            if kind=='open':
                word=payload
                if tag and v==1:
                    assert not word
                    parent[i]=0
                    continue
                if tag:
                    D=shrink(v,len(word))
                    assert size%D==0
                    quotient,digit=divmod(pool,D)
                    word,rows,colors,extra=explain(v,word,digit,check)
                    assert 0<=extra<D//v
                    pool=quotient*(D//v)+extra
                    size//=v
                else:
                    rows=split_components(v,word)
                    colors=0
                ranks=[None]*len(rows)
                stack.append(('close',v,(word,rows,ranks,colors),parent,i))
                # Stack order deliberately reverses the forward sibling order.
                for j,(g,slots,child) in enumerate(rows):
                    stack.append(('open',len(g),child,ranks,j))
            else:
                word,rows,ranks,colors=payload
                r=pack(self,v-int(tag),word,rows,ranks,colors,tag)
                if tag:
                    r,d=divmod(r,v)
                    pool=pool*v+d
                    size*=v
                    assert 0<=pool<size
                parent[i]=r
        assert size==self.reserve
        _,z,offset=next(row for row in self.rows if row[0]==q)
        top=offset+subset_index(self.N,group)*z+result[0]
        rank=top*self.reserve+pool
        if check:
            assert self.decode(rank,True,True)==(w,aux)
        return rank


def remove_pair(labels,slots,partner,positions):
    x=labels.pop(0)
    y=labels.pop(partner)
    a,b=select(len(slots),2,positions)
    j=slots.pop(b)
    i=slots.pop(a)
    return (x,y),(i,j)


class Grouped(Codebook):
    """Intervals of ranks with fixed numbers of isolated pairs and used labels."""
    def choices(self,q,t,table,part):
        for v,u,w in super().choices(q,t,table,part):
            if part is self.C and (v,u)==(2,2):
                continue
            yield v,u,w

    def __init__(self,N,m):
        if N<2 or m<0 or m%2:
            raise ValueError('require N>=2 and nonnegative even m')
        Q=min(N,m)
        Tables.__init__(self,max(Q,2),m)
        self.N=N
        self.total=0
        self.layout={}
        factor=1
        for q in range(Q//2+1):
            if q:
                factor*=(2*q-1)*comb(m-2*q+2,2)
            for v in range(2*q,Q+1):
                z=self.Z.get((v-2*q,m-2*q),0)
                if z:
                    ways=comb(N,v)*comb(v,2*q)*factor*z
                    self.layout[q,v]=(self.total,ways,z)
                    self.total+=ways
        self.reserve=(factorial(Q)<<(3*m//2)) if self.total>1 else 1
        self.space=self.total*self.reserve
        self.bits=(self.space-1).bit_length()

    def intervals(self):
        for key,(a,w,z) in self.layout.items():
            yield key,a*self.reserve,(a+w)*self.reserve

    def residual(self,v,m,z):
        T=copy(self)
        T.N,T.m,T.total=v,m,z
        T.rows=[(v,z,0)]
        T.space=z*self.reserve
        return T

    def decode(self,rank,check=False,with_aux=False):
        if not 0<=rank<self.space:
            raise ValueError('rank outside codebook')
        if self.space==1:
            return Codebook.decode(self,rank,check,with_aux)
        top,pool=divmod(rank,self.reserve)
        for (q,v),(start,count,z) in self.layout.items():
            if start<=top<start+count:
                break
        else:
            raise AssertionError('missing profile')
        index,j=divmod(top-start,comb(self.N,v))
        group=select(self.N,v,j)
        index,j=divmod(index,comb(v,2*q))
        free=[group[i] for i in select(v,2*q,j)]
        others=sorted(set(group)-set(free))
        slots=list(range(self.m))
        out=[None]*self.m
        for _ in range(q):
            index,partner=divmod(index,len(free)-1)
            index,pos=divmod(index,comb(len(slots),2))
            edge,(i,j)=remove_pair(free,slots,partner,pos)
            out[i]=out[j]=edge
        T=self.residual(len(others),len(slots),z)
        w,a=Codebook.decode(T,index*self.reserve+pool,check,True)
        for j,(x,y) in zip(slots,w,strict=True):
            out[j]=(others[x],others[y])
        return (tuple(out),a) if with_aux else tuple(out)

    def encode(self,w,aux=0,check=False):
        w=tuple(w)
        if self.space==1:
            return Codebook.encode(self,w,aux,False)
        if len(w)!=self.m or not 0<=aux<self.reserve or any(not 0<=a<b<self.N for a,b in w):
            raise ValueError('invalid length, transposition or auxiliary digit')
        group=tuple(sorted({i for t in w for i in t}))
        v=len(group)
        idx={x:i for i,x in enumerate(group)}
        small=tuple((idx[x],idx[y]) for x,y in w)
        rows=split_components(v,small)
        pairs=[(g,pos) for g,pos,_ in rows if len(g)==len(pos)==2]
        q=len(pairs)
        if (q,v) not in self.layout:
            raise ValueError('invalid profile')
        start,_,z=self.layout[q,v]
        free=sorted(i for g,_ in pairs for i in g)
        others=sorted(set(range(v))-set(free))
        idx={x:i for i,x in enumerate(others)}
        slots=list(range(self.m))
        digits=[(comb(self.N,v),subset_index(self.N,group)),
                (comb(v,2*q),subset_index(v,free))]
        for (a,b),pos in pairs:
            partner=free.index(b)-1
            j=subset_id(slots,pos)
            digits.extend([(len(free)-1,partner),(comb(len(slots),2),j)])
            edge,where=remove_pair(free,slots,partner,j)
            assert edge==(a,b) and where==pos
        rest=tuple((idx[small[j][0]],idx[small[j][1]]) for j in slots)
        T=self.residual(len(others),len(slots),z)
        index,pool=divmod(Codebook.encode(T,rest,aux,False),self.reserve)
        for radix,d in reversed(digits):
            index=index*radix+d
        r=(start+index)*self.reserve+pool
        if check:
            assert self.decode(r,True,True)==(w,aux)
        return r
