"""Weighted stem grammar for hyperbolic conjugacy classes in the path-lift group."""
from collections import Counter, defaultdict

from relative_001 import Decoder


def mult(space,*states):
    return space.value(tuple(a for q in states for a in space.spelling(q)))


def inv(space,q):
    return space.value(space.spelling(q)[::-1])


def conjugate(space,z,q):
    return mult(space,z,q,inv(space,z))


def cyclic_reps(space,q):
    if q==((),0):
        return (q,)
    while q[0]:
        reverse=inv(space,q)
        if q[0][0]!=reverse[0][0]:
            break
        edge=((q[0][0],),0)
        new=conjugate(space,inv(space,edge),q)
        if len(new[0])!=len(q[0])-2:
            raise ValueError("input is elliptic or outside the hyperbolic promise")
        q=new
    if not q[0]:
        raise ValueError("nontrivial finite isotropy is outside true-kernel inputs")
    result=set()
    for length in range(len(q[0])):
        for phase in space.states:
            place=(q[0][:length],phase)
            result.add(conjugate(space,inv(space,place),q))
    return tuple(sorted(result))


def normal_class(space,q):
    return cyclic_reps(space,q)[0]


class ClassDecoder:
    def __init__(self,space,limit):
        self.space=space
        self.limit=limit
        self.local=Decoder(space)
        self.green=self.block(())
        self.first={}
        for edge in space.tops[1:]:
            full=self.block((edge,))
            f={}
            for n in range(1,limit+1):
                for i in space.states:
                    for j in space.states:
                        v=full.get((n,i,j),0)
                        for a in range(1,n):
                            for k in space.states:
                                v-=f.get((a,i,k),0)*self.green.get((n-a,k,j),0)
                        if v<0:
                            raise ArithmeticError("negative first-passage coefficient")
                        if v:
                            f[n,i,j]=v
            self.first[edge]=f

    def block(self,stack):
        s=self.space
        values={}
        for i in s.states:
            for j in s.states:
                q=mult(s,((),s.inv[i]),(stack,j))
                for n in range(self.limit+1):
                    c=self.local.count(n,q)
                    if c:
                        values[n,i,j]=c
        return values

    def product(self,left,right):
        byrow=defaultdict(list)
        for (m,k,j),b in right.items():
            byrow[k].append((m,j,b))
        result=Counter()
        for (n,i,k),a in left.items():
            for m,j,b in byrow[k]:
                if n+m<=self.limit:
                    result[n+m,i,j]+=a*b
        return dict(result)

    def path_matrix(self,stack):
        value={(0,i,i):1 for i in self.space.states}
        for e in stack:
            value=self.product(value,self.first[e])
        return value

    def grammar(self,classrep):
        return Grammar(self,classrep)


class Grammar:
    def __init__(self,decoder,classrep):
        self.d=decoder
        self.s=decoder.space
        self.base=defaultdict(list)
        self.layers=[]
        self.rules=[]
        self.trivial=classrep==((),0)
        if self.trivial:
            return
        initial=defaultdict(Counter)
        for q in cyclic_reps(self.s,classrep):
            stack,p=q
            key=(stack[0],stack[-1],p)
            val=self.d.path_matrix(stack)
            if val:
                self.base[key].append((q,val))
                initial[key].update(val)
        layer=initial
        self.layers.append(layer)
        while layer:
            nextlayer=defaultdict(Counter)
            rules=defaultdict(list)
            for (f,l,p),mat in layer.items():
                for e in self.s.tops[1:]:
                    t,r=e
                    if f==(0,r):
                        continue
                    t2,theta=self.s.split[r][p]
                    if l[1]==r and t2==0:
                        continue
                    e2=(t2,r)
                    p2=self.s.mul[theta][self.s.inv[t]]
                    key=(e,e2,p2)
                    mid=self.d.product(self.d.first[e],mat)
                    image=self.d.product(mid,self.d.first[e2])
                    if image:
                        nextlayer[key].update(image)
                        rules[key].append((e,(f,l,p),e2))
            if not nextlayer:
                break
            self.rules.append(rules)
            self.layers.append(nextlayer)
            layer=nextlayer

    def roots(self,n):
        for depth,layer in enumerate(self.layers):
            for key,mat in layer.items():
                p=key[2]
                for (l,i,j),v in mat.items():
                    if i==0 and l<=n:
                        tail=self.d.green.get((n-l,j,p),0)
                        if tail:
                            yield v*tail,(depth,key,(l,i,j),tail)

    def count(self,n):
        if self.trivial:
            return self.d.green.get((n,0,0),0)
        return sum(c for c,_ in self.roots(n))

    @staticmethod
    def choose(choices,rank):
        for weight,item in choices:
            if rank<weight:
                return item,rank
            rank-=weight
        raise ValueError("rank outside grammar")

    def wrap_choices(self,depth,key,trip):
        total,i,j=trip
        for e,middle,e2 in self.rules[depth-1][key]:
            mat=self.layers[depth-1][middle]
            for (a,i0,u),p in self.d.first[e].items():
                if i!=i0:
                    continue
                for (b,u0,v),c in mat.items():
                    if u!=u0 or a+b>total:
                        continue
                    q=self.d.first[e2].get((total-a-b,v,j),0)
                    if q:
                        yield p*c*q,(e,middle,(b,u,v),p*q)

    def target(self,n,rank):
        """Every q in the class occurs at exactly κ_n(q) ranks."""
        if rank<0:
            raise ValueError("negative rank")
        if self.trivial:
            if rank>=self.count(n):
                raise ValueError("empty identity fiber or high rank")
            return ((),0)
        (depth,key,trip,multiplicity),rank=self.choose(self.roots(n),rank)
        rank//=multiplicity
        outer=[]
        while depth:
            (e,key,trip,multiplicity),rank=self.choose(self.wrap_choices(depth,key,trip),rank)
            rank//=multiplicity
            outer.append(e)
            depth-=1
        q,_=self.choose(((m.get(trip,0),q) for q,m in self.base[key]),rank)
        for e in reversed(outer):
            q=conjugate(self.s,((e,),0),q)
        return q
