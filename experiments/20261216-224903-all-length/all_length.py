"""Uniform identity words by one-label removal.

All labels start at zero. Products act rightmost first. Exact decisions
use integers only. Python is an auditable full-trial implementation.
A trial is divided into small steps in the clock theorem.
"""
from math import comb, factorial
from cycles import graph,read,marking,Decorated,convert,forest,marking_index


def subset(items,k,rank):
    """Fixed lexicographic k-subset."""
    assert 0<=rank<comb(len(items),k)
    out=[]
    for i,x in enumerate(items):
        if not k:
            break
        w=comb(len(items)-i-1,k-1)
        if rank<w:
            out.append(x)
            k-=1
        else:
            rank-=w
    assert k==rank==0
    return tuple(out)


def permute(n,rank):
    pool=list(range(n))
    out=[]
    while pool:
        rank,j=divmod(rank,len(pool))
        out.append(pool.pop(j))
    assert not rank
    return tuple(out)


def shrink(v,t):
    """Number of extra marks for each upper connected word."""
    g=t//2-v+1
    assert g>=0 and t%2==0
    return factorial(v)<<(t+g)


def promote(n,lower,colors,c,extra,check=False,with_digit=False):
    """Fill all remaining free bits of a lower graph, then add a label.

    lower uses n-1 labels, colors is a c-bit integer. The separate
    extra index is uniform on (n-1)! times 2^(t+g).
    """
    t=len(lower)
    h=sum(x==y for x,y in lower)
    g=t//2-n+1
    assert h%2==0 and 0<=colors<1<<c
    assert 0<=extra<(factorial(n-1)<<(t+g))
    extra,s=divmod(extra,factorial(n-1))
    digits=(extra<<c)+colors
    digits,mask=divmod(digits,1<<(t-h))
    digits,dummy=divmod(digits,1<<h)
    digits,bits=divmod(digits,1<<(h//2))
    G=graph(n-1,lower,mask,permute(n-1,s))
    if check:
        assert len(forest(G)[0])==g+c-h//2
    D=Decorated(G,False,marking(G,False,digits),dummy,bits)
    U=convert(D,check)
    word,mask,sinks=read(U.G,check)
    if check:
        assert len(forest(U.G)[0])==g and convert(U,True)==D
        assert all(x<y for x,y in word)
    if with_digit:
        pool=list(range(n))
        s=0
        place=1
        for x in sinks:
            s+=place*pool.index(x)
            place*=len(pool)
            pool.remove(x)
        high=(marking_index(U.G,U.active)<<t)+mask
        return word,high*factorial(n)+s
    return word


class Tables:
    def __init__(self,N,m):
        if N<2 or m<0 or m%2:
            raise ValueError('require N>=2 and nonnegative even m')
        self.N,self.m=N,m
        self.C={(1,0):1}
        self.T={}
        self.A={(0,0):1}
        self.Z={(0,0):1}
        for q in range(1,N+1):
            for t in range(0,m+1,2):
                if q>1:
                    a=self.A[q-1,t]
                    self.C[q,t],r=divmod(a,q)
                    assert not r
                self.T[q,t]=sum(w for _,w in self.tag_counts(q,t))
            for table,part in ((self.A,self.T),(self.Z,self.C)):
                for t in range(0,m+1,2):
                    table[q,t]=sum(w for _,_,w in self.choices(q,t,table,part))
        self.total=self.Z[N,m]
        # At deletion number i, zero-based, v <= N-i. Each extra
        # draw divides (N-i)! times 2^(3m/2). Leaves need no draw.
        self.reserve=1
        for j in range(2,N+1):
            self.reserve*=factorial(j)
        self.reserve<<=3*(m//2)*(N-1)
        self.space=self.total*self.reserve
        self.bits=(self.space-1).bit_length()

    def tag_counts(self,v,t):
        for h in range(2,t+1,2):
            c=self.C.get((v,t-h),0)
            if c:
                yield h,2*comb(t,h)*v**h*c

    def choices(self,q,t,table,part):
        for v in range(1,q+1):
            for u in range(0,t+1,2):
                w=part.get((v,u),0)*table.get((q-v,t-u),0)
                if w:
                    yield v,u,comb(q-1,v-1)*comb(t,u)*w

    def unpack(self,q,t,rank,tag):
        """Decode one component assembly, leaving a rank at every child."""
        table,part=(self.A,self.T) if tag else (self.Z,self.C)
        assert 0<=rank<table[q,t]
        labels,slots=tuple(range(q)),tuple(range(t))
        children=[]
        held=[]
        colors=0
        while q:
            for v,u,w in self.choices(q,t,table,part):
                if rank<w:
                    break
                rank-=w
            else:
                raise ArithmeticError('empty component interval')
            rank,local=divmod(rank,part[v,u])
            rank,k=divmod(rank,comb(t,u))
            rank,j=divmod(rank,comb(q-1,v-1))
            group=(labels[0],)+subset(labels[1:],v-1,j)
            where=subset(slots,u,k)
            labels=tuple(x for x in labels if x not in group)
            slots=tuple(x for x in slots if x not in where)
            q,t=q-v,t-u
            if tag:
                for h,w in self.tag_counts(v,u):
                    if local<w:
                        break
                    local-=w
                else:
                    raise ArithmeticError('empty marking interval')
                local,b=divmod(local,2)
                colors=2*colors+b
                local,j=divmod(local,comb(u,h))
                pos=subset(where,h,j)
                for i in pos:
                    local,a=divmod(local,v)
                    held.append((i,group[a]))
                where=tuple(i for i in where if i not in pos)
            assert local<self.C[v,len(where)]
            children.append((group,where,local))
        assert not t and not rank
        return children,held,colors

    def decode(self,rank,check=False,with_aux=False):
        if not 0<=rank<self.space:
            return None
        reservoir,r=divmod(rank,self.total)
        size=self.reserve
        marks=[]
        # Use an explicit postorder traversal. Every internal frame
        # removes one label. A tuple (output,group,where) is the caller.
        result=[None]*self.m
        todo=[('enter',self.N,self.m,r,None)]
        while todo:
            kind,v,t,i,caller=todo.pop()
            if kind=='enter':
                tag=caller is not None
                if tag and v==1:
                    assert t==i==0
                    continue
                q=v-int(tag)
                if tag:
                    base=shrink(v,t)
                    size,rem=divmod(size,base)
                    assert not rem
                    reservoir,extra=divmod(reservoir,base)
                    i,extra=divmod(i*base+extra,base//v)
                children,held,colors=self.unpack(q,t,i,tag)
                buf=[None]*t if tag else result
                for pos,a in held:
                    buf[pos]=(a,a)
                if tag:
                    todo.append(('lift',v,t,(buf,colors,len(children),extra,len(marks)),caller))
                    marks.append([base,None])
                for group,where,child in reversed(children):
                    todo.append(('enter',len(group),len(where),child,(buf,group,where)))
            else:
                buf,colors,c,extra,slot=i
                word,marks[slot][1]=promote(v,buf,colors,c,extra,check,True)
                out,group,where=caller
                for j,(a,b) in zip(where,word,strict=True):
                    out[j]=group[a],group[b]
        assert reservoir<size and None not in result
        if with_aux:
            for base,digit in reversed(marks):
                assert 0<=digit<base
                reservoir=reservoir*base+digit
            return tuple(result),reservoir
        return tuple(result)

    def trial(self,rng,check=False):
        return self.decode(rng.getrandbits(self.bits),check)

    def sample(self,rng,check=False):
        while True:
            w=self.trial(rng,check)
            if w is not None:
                return w
