"""One fixed-length chain, exact certificate, and a slower exact draw.

All lengths are even. Stored words are mutable lists, output copies cost
extra. The bound is on expected work. A success can cost much more.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, ceil
from long_refresh import direct, count_table, bridge
from stack import stack_step
from linear_refresh import linear_bridge
from jump import choose


def parts(p):
    seen=set()
    out=[]
    for i in range(len(p)):
        if i not in seen:
            row=[]
            while i not in seen:
                row.append(i)
                seen.add(i)
                i=p[i]
            out.append(tuple(row))
    return out


def partitions(n):
    p=[1]+[0]*n
    for i in range(1,n+1):
        for j in range(i,n+1):
            p[j]+=p[j-i]
    return p


class ConnectedRanks:
    """Last-edge recursion on connected endpoint fibers, by cycle type."""
    def __init__(self):
        self.table={}

    @staticmethod
    def feasible(shape,t):
        least=sum(shape)+len(shape)-2
        return t>=least and (t-least)%2==0 and (sum(shape)>1 or t==0)

    @staticmethod
    def children(g,t):
        for a,b in combinations(range(len(g)),2):
            h=list(g)
            h[a],h[b]=h[b],h[a]
            h=tuple(h)
            shape=direct.cycle_type(h)
            if ConnectedRanks.feasible(shape,t-1):
                yield (a,b),h,1,(shape,t-1),None,None
            cc=parts(h)
            A=next(c for c in cc if a in c)
            if b in A:
                continue
            B=next(c for c in cc if b in c)
            free={}
            for c in cc:
                if c!=A and c!=B:
                    free.setdefault(len(c),[]).append(c)
            for vec in product(*(range(len(r)+1) for r in free.values())):
                x,y=[len(A)],[len(B)]
                mul=1
                for (j,r),k in zip(free.items(),vec):
                    x+=[j]*k
                    y+=[j]*(len(r)-k)
                    mul*=comb(len(r),k)
                x,y=tuple(sorted(x)),tuple(sorted(y))
                for u in range(sum(x)+len(x)-2,t,2):
                    if ConnectedRanks.feasible(y,t-1-u):
                        yield (a,b),h,mul*comb(t-1,u),(x,u),(y,t-1-u),(A,free,vec)

    def count(self,shape,t):
        key=(shape,t)
        # Iterative postorder. A suspended frame keeps its branch generator.
        frames=[]
        def start(k):
            a,r=k
            if not self.feasible(a,r) or not r:
                self.table[k]=int(a==(1,) and r==0)
            else:
                frames.append([k,self.children(direct.canonical(a),r),0,None])
        if key not in self.table:
            start(key)
        while frames:
            f=frames[-1]
            if f[3] is None:
                f[3]=next(f[1],None)
                if f[3] is None:
                    self.table[f[0]]=f[2]
                    frames.pop()
                    continue
            _,_,mul,x,y,_=f[3]
            if x not in self.table:
                start(x)
            elif y and y not in self.table:
                start(y)
            else:
                f[2]+=mul*self.table[x]*(self.table[y] if y else 1)
                f[3]=None
        return self.table[key]

    def decode(self,labels,g,t,rank):
        if not 0<=rank<self.count(direct.cycle_type(g),t):
            raise IndexError('bad connected rank')
        slots=tuple(range(t))
        out=[None]*t
        todo=[(labels,g,slots,rank)]
        while todo:
            labels,g,slots,rank=todo.pop()
            t=len(slots)
            if not t:
                assert len(labels)==1 and rank==0
                continue
            for (a,b),h,mul,x,y,data in self.children(g,t):
                cx,cy=self.count(*x),self.count(*y) if y else 1
                if rank<mul*cx*cy:
                    break
                rank-=mul*cx*cy
            else:
                raise ArithmeticError('bad child sum')
            out[slots[-1]]=tuple(sorted((labels[a],labels[b])))
            if not y:
                todo.append((labels,h,slots[:-1],rank))
                continue
            rank,iy=divmod(rank,cy)
            rank,ix=divmod(rank,cx)
            rank,shuffle=divmod(rank,comb(t-1,x[1]))
            A,free,vec=data
            left=set(A)
            for row,k in zip(free.values(),vec):
                rank,digit=divmod(rank,comb(len(row),k))
                for c in choose(tuple(row),k,digit):
                    left.update(c)
            assert rank==0
            P=choose(slots[:-1],x[1],shuffle)
            Q=tuple(i for i in slots[:-1] if i not in P)
            for subset,S,i in [(left,P,ix),(set(range(len(g)))-left,Q,iy)]:
                order=sorted(subset)
                inv={z:j for j,z in enumerate(order)}
                todo.append((tuple(labels[z] for z in order),
                             tuple(inv[h[z]] for z in order),S,i))
        return out


class ComponentSource:
    """Exact counts for all supports and an explicit certificate E."""
    def __init__(self,n,m):
        if n<2 or m<0 or m%2:
            raise ValueError('infeasible identity parameters')
        self.n,self.m=n,m
        h=m//2
        C,Z=count_table(n,m)
        self.C,self.Z=C,Z
        self.total=Z[n][h]
        cutoff=min(n,h+1)
        p=partitions(cutoff)
        self.weight=[ceil(F(p[j],n+m+2)**4) for j in range(cutoff+1)]
        last=int(m==0)
        self.maximum={0:last}
        for v in range(2,cutoff+1):
            table=[[1]+[0]*h for _ in range(n+1)]
            for j in range(1,h+1):
                for i in range(2,n+1):
                    table[i][j]=sum(comb(2*j-1,2*k-1)*comb(i,q)*C[q][k]*table[i-q][j-k]
                                    for k in range(1,j+1) for q in range(2,min(k+1,v,i)+1))
            self.maximum[v]=table[n][h]-last
            last=table[n][h]
        assert last==self.total
        self.E=F(sum(self.weight[v]*a for v,a in self.maximum.items()),last)
        self.bits=(ceil(self.E)-1).bit_length()

    def decode(self,rank):
        if not 0<=rank<self.total:
            raise IndexError('bad word index')
        decoder=ConnectedRanks()
        positions=tuple(range(self.m))
        labels=tuple(range(self.n))
        out=[None]*self.m
        while positions:
            n,h=len(labels),len(positions)//2
            def cases():
                for k in range(1,h+1):
                    for v in range(2,min(k+1,n)+1):
                        z=comb(2*h-1,2*k-1)*comb(n,v)*self.C[v][k]*self.Z[n-v][h-k]
                        if z:
                            yield z,v,k
            for width,v,k in cases():
                if rank<width:
                    break
                rank-=width
            else:
                raise ArithmeticError('bad component sum')
            code,rank=divmod(rank,self.Z[n-v][h-k])
            code,c=divmod(code,self.C[v][k])
            slot,a=divmod(code,comb(n,v))
            A=choose(labels,v,a)
            slots=(positions[0],)+choose(positions[1:],2*k-1,slot)
            word=decoder.decode(A,tuple(range(v)),2*k,c)
            for j,t in zip(slots,word,strict=True):
                out[j]=t
            positions=tuple(i for i in positions if i not in slots)
            labels=tuple(i for i in labels if i not in A)
        return out

    def draw(self,rng):
        return self.decode(rng.randrange(self.total))


class FixedWalk:
    """Uniform identity. Quarter global attempt, quarter local kernel, half hold.

    extra_bits slows refresh by another dyadic factor. When the analytical
    dense design would select a full cycle-type fallback at a small input,
    the code still samples exactly. Its tables can be large.
    """
    def __init__(self,n,m,extra_bits=0):
        if n<2 or m<0 or m%2 or extra_bits<0:
            raise ValueError('require n>=2, nonnegative even m, nonnegative thinning')
        self.n,self.m=n,m
        u=sum(F(1,i) for i in range(1,n+1))
        v=sum(F(1,i) for i in range(1,ceil(u)+1))
        self.old=8*n*n.bit_length()
        self.new=ceil(n*u+40*n*v)
        self.linear=ceil(n*u+4*10**6*n)
        self.source=(ComponentSource(n,m) if m<min(self.old,self.new,self.linear) else None)
        self.bits=extra_bits+(self.source.bits if self.source else 0)
        self.refresh_probability=F(1,1<<(self.bits+2))
        self.word=[(0,1)]*m

    def draw(self,rng):
        if self.source:
            return self.source.draw(rng)
        g=tuple(range(self.n))
        if self.m>=self.old:
            return list(direct.bridge(self.n,self.m,g,rng))
        if self.m>=self.new:
            return list(bridge(self.n,self.m,g,rng))
        return list(linear_bridge(self.n,self.m,g,rng))

    def step(self,rng):
        k=rng.getrandbits(2)
        if k==2:
            stack_step(self.word,self.n,self.m,rng,fixed=True)
        elif k==3 and not any(rng.getrandbits(1) for _ in range(self.bits)):
            self.word=self.draw(rng)
        return self.word
