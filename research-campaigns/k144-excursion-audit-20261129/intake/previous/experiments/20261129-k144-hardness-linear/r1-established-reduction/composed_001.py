"""Compose all-short literal erasure with an unbased genuine coset-path decoder."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
import sys

from conjugacy_001 import cyclic_reps
from necklace_001 import add,mul
from relative_001 import Relative
from quotient_001 import prior


def inc(count,key,weight):
    count[key]=count.get(key,0)+weight


class Balanced:
    """An acyclic weighted pushdown. Times/vertices strictly increase on every step."""
    def __init__(self,transition,vertices):
        self.step=transition
        # Recursive code follows a strictly decreasing residual time budget.
        sys.setrecursionlimit(max(sys.getrecursionlimit(),10*vertices+1000))

    @lru_cache(maxsize=None)
    def stayed(self,i,p,top):
        out={(i,p):1}
        for v,kind,p1,y,w in self.step(i,p,top):
            if kind<0:
                continue
            returns={(v,p1):1} if kind==0 else self.popped(v,p1,y)
            for (q,p2),x in returns.items():
                for key,z in self.stayed(q,p2,top).items():
                    inc(out,key,w*x*z)
        return out

    @lru_cache(maxsize=None)
    def popped(self,i,p,top):
        out={}
        for (j,c),x in self.stayed(i,p,top).items():
            for v,kind,c1,_,w in self.step(j,c,top):
                if kind<0:
                    inc(out,(v,c1),w*x)
        return out


def short_table(s,k,alphabet):
    return frozenset(w for l in range(1,k+1) for w in product(alphabet,repeat=l)
                     if prior.short.identity(s,w))


def erase(w,table,k):
    stack=()
    for a in w:
        new=stack+(a,)
        l=next((j for j in range(min(len(new),k),0,-1) if new[-j:] in table),0)
        stack=new[:-l] if l else new
    return stack


class Residual:
    """Regular weighted language over first-stack output, with a residual-length cap."""
    def __init__(self,slots,table,k,cap):
        if k<1 or cap<0:
            raise ValueError("positive deletion order and nonnegative cap required")
        slots=tuple(tuple(row) for row in slots)
        stop=len(slots)*k
        def nextstep(i,p,top):
            if i==stop:
                return ()
            tail,pops=p
            col,sub=divmod(i,k)
            if sub:
                if pops:
                    if top is None:
                        return ()
                    return ((i+1,-1,(top[1],pops-1),None,1),)
                return ((i+1,0,p,None,1),)
            if pops:
                raise AssertionError("undepleted pending micro-pop")
            ret=[]
            for a in slots[col]:
                new=(tail+(a,))[-k:]
                l=next((u for u in range(len(new),0,-1) if new[-u:] in table),0)
                if l:
                    ret.append((i+1,0,(tail,l-1),None,1))
                else:
                    ret.append((i+1,1,(new,0),(a,tail),1))
            return ret
        machine=Balanced(nextstep,stop+1)
        initial=(0,((),0),None,0)
        pending=[initial]
        seen={initial}
        arcs={}
        final={}
        while pending:
            state=pending.pop()
            i,p,top,depth=state
            row={}
            for (j,q),n in machine.stayed(i,p,top).items():
                if j==stop:
                    if q[1]==0:
                        inc(final,state,n)
                elif depth<cap:
                    for v,kind,q1,y,w in nextstep(j,q,top):
                        if kind==1:
                            dest=(v,q1,y,depth+1)
                            inc(row,(y[0],dest),n*w)
                            if dest not in seen:
                                seen.add(dest)
                                pending.append(dest)
            arcs[state]=row
        order=sorted(seen,key=lambda x:(x[0],x[3]))
        idx={p:i for i,p in enumerate(order)}
        self.edges=[tuple((a,idx[q],w) for (a,q),w in arcs[p].items()) for p in order]
        self.finals={idx[p]:w for p,w in final.items()}
        self.cap=cap
        self.start=idx[initial]


class Geometric:
    """Lift arbitrary positive acyclic residual edges into the finite-phase tree."""
    def __init__(self,space,source):
        self.s=space
        self.z=source
        def step(i,p,top):
            ans=[]
            for a,v,w in source.edges[i]:
                kind,y,q=space.step(p,top,a)
                ans.append((v,kind,q,y,w))
            return ans
        machine=Balanced(step,len(source.edges))
        self.eye={((i,p),(i,p)):1 for i in range(len(source.edges)) for p in space.states}
        self.G={}
        for i,p in (x[0] for x in self.eye):
            for j,count in machine.stayed(i,p,None).items():
                self.G[(i,p),j]=count

        @lru_cache(maxsize=None)
        def hit(e,i,p):
            count={}
            for v,kind,p1,y,w in step(i,p,None):
                if kind==1 and y==e:
                    inc(count,(v,p1),w)
                    continue
                back={(v,p1):1} if kind==0 else machine.popped(v,p1,y)
                for (j,p2),b in back.items():
                    for end,c in hit(e,j,p2).items():
                        inc(count,end,w*b*c)
            return count
        self.F={}
        for e in space.tops[1:]:
            self.F[e]={((i,p),end):n for (i,p),_ in self.eye for end,n in hit(e,i,p).items()}

    def close(self,mat,p,any_phase):
        joined=mul(mat,self.G)
        return sum(n*self.z.finals.get(j,0) for (i,(j,q)),n in joined.items()
                   if i==(self.z.start,0) and (any_phase or q==p))

    def count(self,representative,any_phase=False):
        if representative==((),0):
            return self.close(self.eye,0,any_phase)
        s=self.s
        layer={}
        for stack,p in cyclic_reps(s,representative):
            mat=self.eye
            for e in stack:
                mat=mul(mat,self.F[e])
            if mat:
                add(layer.setdefault((stack[0],stack[-1],p),{}),mat)
        total=0
        while layer:
            future={}
            for (left,right,p),mat in layer.items():
                total+=self.close(mat,p,any_phase)
                for t,r in s.tops[1:]:
                    if left==(0,r):
                        continue
                    t2,x=s.split[r][p]
                    if t2==0 and right[1]==r:
                        continue
                    y=s.mul[x][s.inv[t]]
                    e,f=(t,r),(t2,r)
                    wrapped=mul(self.F[e],mul(mat,self.F[f]))
                    if wrapped:
                        add(future.setdefault((e,f,y),{}),wrapped)
            layer=future
        return total


def masked_count(space,table,k,cap,slots,representative,any_phase=False):
    source=Residual(slots,table,k,cap)
    return Geometric(space,source).count(representative,any_phase)


def unrank(space,table,k,cap,n,representative,rank):
    slots=[space.alphabet]*n
    for i in range(n):
        for a in space.alphabet:
            slots[i]=(a,)
            mass=masked_count(space,table,k,cap,slots,representative)
            if rank<mass:
                break
            rank-=mass
        else:
            raise ValueError("rank exceeds composed true fiber")
    return tuple(x[0] for x in slots)
