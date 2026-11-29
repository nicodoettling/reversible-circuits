"""Exact rooted return counts and unranking on a finite inverse graph with free trees."""
from collections import deque
from secrets import randbits

import carry_bank_v1 as bank
import currents_v1 as literals
from owner_voltage_v1 import short_menu


def folded_core(alphabet,relators):
    """Fold a bouquet of explicitly supplied true relator loops and retain its root."""
    parent=[0]
    edges=[]
    def add():
        parent.append(len(parent))
        return len(parent)-1
    def rep(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    for w in relators:
        u=0
        for i,a in enumerate(w):
            if not 0<=a<alphabet:
                raise ValueError("letter out of the alphabet")
            v=0 if i+1==len(w) else add()
            edges.extend(((u,a,v),(v,a,u)))
            u=v
    while True:
        nxt={}
        changed=False
        for x,a,y in edges:
            x,y=rep(x),rep(y)
            z=nxt.setdefault((x,a),y)
            z=rep(z)
            if z!=y:
                parent[max(z,y)]=min(z,y)
                changed=True
        if not changed:
            break
    names={rep(0):0}
    for i in range(len(parent)):
        names.setdefault(rep(i),len(names))
    table=[[None]*alphabet for _ in names]
    for x,a,y in edges:
        table[names[rep(x)]][a]=names[rep(y)]
    return tuple(map(tuple,table))


class Chart:
    def __init__(self,table,m,root=0):
        if not table or m<0 or not 0<=root<len(table):
            raise ValueError("invalid core or length")
        self.table=tuple(map(tuple,table))
        self.m,self.root=m,root
        self.d=len(table[0])
        if self.d<2 or any(len(row)!=self.d for row in table):
            raise ValueError("invalid alphabet or row widths")
        for v,row in enumerate(table):
            for a,w in enumerate(row):
                if w is not None and (not 0<=w<len(table) or table[w][a]!=v):
                    raise ValueError("the core must have inverse transitions")
        self.core_counts=[tuple(int(v==root) for v in range(len(table)))]
        # outside[length][v][r] counts suffixes from depth r at attachment v.
        self.outside=[tuple((int(v==root),) for v in range(len(table)))]
        for ell in range(1,m+1):
            prev=self.core_counts[-1]
            old=self.outside[-1]
            core=tuple(sum(prev[w] if w is not None else self.depth_value(old[v],1)
                           for w in row) for v,row in enumerate(table))
            new=tuple((core[v],)+tuple(self.depth_value(old[v],r-1)
                                      +(self.d-1)*self.depth_value(old[v],r+1)
                                      for r in range(1,ell+1)) for v in range(len(table)))
            self.core_counts.append(core)
            self.outside.append(new)

    @staticmethod
    def depth_value(counts,r):
        return counts[r] if r<len(counts) else 0

    def step(self,v,path,a):
        if not 0<=a<self.d:
            raise ValueError("letter outside alphabet")
        if path:
            return (v,path[:-1] if a==path[-1] else path+(a,))
        w=self.table[v][a]
        return (v,(a,)) if w is None else (w,())

    def accepts(self,word):
        if len(word)!=self.m:
            return False
        v,path=self.root,()
        for a in word:
            v,path=self.step(v,path,a)
        return v==self.root and not path

    @property
    def count(self):
        return self.core_counts[self.m][self.root]

    def unrank(self,rank):
        if not 0<=rank<self.count:
            raise ValueError("rank outside bridge")
        v,path=self.root,()
        work=[]
        for rem in range(self.m-1,-1,-1):
            for a in range(self.d):
                nxt,stack=self.step(v,path,a)
                size=self.depth_value(self.outside[rem][nxt],len(stack))
                if rank<size:
                    work.append(a)
                    v,path=nxt,stack
                    break
                rank-=size
            else:
                raise ArithmeticError("continuation table inconsistent")
        return tuple(work)

    def sample(self,s,bits=randbits):
        return self.unrank(literals.choice(self.count,3*18*s+4,bits))


def conjugates(k,z):
    w=bank.bank(k,z)
    a=literals.ID[3,0,1,"I"]
    marker=short_menu()[a]*2
    return w+marker+w[::-1]


def native_sample(s,bits=randbits):
    """Concrete R2.28 instance, using actual no-B and mixed relators and guards."""
    if s<15:
        raise ValueError("s must be at least 15")
    import cosets_v2 as cosets
    j=cosets.Subgroup(s)
    right=j.right if hasattr(j,"right") else None
    if right is None:
        raise TypeError("use a no-B Cayley table constructor")
    tags=tuple(i for i,x in enumerate(literals.SYMBOLS) if x[3]!="B")
    # A relator per Schreier edge gives the finite 108-letter J Cayley core.
    relators=[]
    for i,rep in enumerate(j.reps):
        for a in tags:
            v=right[i,a]
            relators.append(tuple(rep)+(a,)+tuple(j.reps[v])[::-1])
    relators.extend(short_menu())
    relators.extend((literals.w464(),literals.b174()))
    for mask in range(2):
        relators.append(conjugates(0,mask))
    return Chart(folded_core(144,relators),36*s).sample(s,bits)
