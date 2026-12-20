"""One changing board of circuit instructions, no integer word indexing."""
from dataclasses import dataclass
from math import comb
from menu import Menu,Shapes
from cycles import graph,read,marking,marking_index,convert,Decorated,forest


def shuffle(N,digits):
    """First len(digits) wires of an N-wire switching network, sparse storage."""
    pool={}
    order=[]
    for i,d in enumerate(digits):
        j=i+d
        assert i<=j<N
        order.append(pool.get(j,j))
        pool[j]=pool.get(i,i)
    return order


def switches(N,order):
    """Set one interchange at each stage to realize a prescribed wire order."""
    pool={}
    index={}
    digits=[]
    for i,y in enumerate(order):
        j=index.get(y,y)
        assert i<=j<N
        x=pool.get(i,i)
        pool[j]=x
        index[x]=j
        digits.append(j-i)
    assert shuffle(N,digits)==list(order)
    return digits


def put_bits(n,values):
    return sum(int(z)<<i for i,z in enumerate(values[:n]))


def wire_graph(lower,n,ports,sinks,check=False):
    """Replace tagged holds by a connected word with one extra root wire."""
    m=len(lower)
    h=sum(x==y for x,y in lower)
    mask=put_bits(m-h,ports)
    dummy=put_bits(h,ports[m-h:])
    path_bits=put_bits(h//2,ports[m:])
    G=graph(n-1,lower,mask,sinks)
    r=len(forest(G)[0])
    assert len(ports)==m+h//2+r
    marks=put_bits(r,ports[m+h//2:])
    lower_graph=Decorated(G,False,marking(G,False,marks),dummy,path_bits)
    upper=convert(lower_graph,check)
    word,_,_=read(upper.G,check)
    return word


@dataclass
class Node:
    root: int
    address: int
    members: list
    holds: list
    children: list
    slots: list
    child_slots: list


def draw(bound,rng):
    x=rng.getrandbits((bound-1).bit_length())
    return x if x<bound else None


class Board:
    def __init__(self,N,m,table=None):
        self.S=S=table or Shapes(N,m)
        assert (S.N,S.m)==(N,m)
        self.N,self.m,self.Q=N,m,S.Q
        self.front=(S.front.top,0)
        self.cells={}
        self.groups=[[],[],[]]
        self.kinds={}
        def add(group,key,kind):
            self.cells[key]=(kind.top,0) if isinstance(kind,Menu) else 0
            self.groups[group].append((key,kind))
            self.kinds[key]=kind
        for i in range(S.Q):
            add(0,('wire',i),N-i)
        for j in range(m):
            add(1,('time',j),m-j)
        for i in range(S.Q):
            for key,menu in S.menus.items():
                if i+key[1]<=S.Q and len(menu.choices)>1:
                    add(2,('choice',i,*key),menu)
            for j in range(S.Q):
                add(2,('sink',i,j),S.Q-j)
            for j in range(2*m):
                add(2,('port',i,j),2)
        for pos in range(m):
            for k in range(2,S.Q+1):
                add(2,('tag',pos,k),k)
        self.names=list(self.cells)

    def profile(self):
        return self.S.front.label(self.front)

    def choose(self,i,mode,n,t):
        menu=self.S.menus[mode,n,t]
        if len(menu.choices)==1:
            return menu.choices[0][0]
        return menu.label(self.cells['choice',i,mode,n,t])

    def set_choice(self,i,mode,n,t,outcome):
        menu=self.S.menus[mode,n,t]
        if len(menu.choices)==1:
            assert outcome==menu.choices[0][0]
        else:
            self.cells['choice',i,mode,n,t]=menu.first[outcome]

    def step(self,rng):
        """Half hold. Otherwise update the front, wires, slots or branch controls."""
        if self.m==0 or self.N==2 or not rng.getrandbits(1):
            return
        which=rng.getrandbits(2)
        if which==0:
            self.front=self.S.front.step(self.front,rng)
            return
        group=self.groups[which-1]
        j=draw(len(group),rng)
        if j is None:
            return
        key,kind=group[j]
        if isinstance(kind,Menu):
            self.cells[key]=kind.step(self.cells[key],rng)
        else:
            a=draw(kind,rng)
            if a is not None:
                self.cells[key]=a

    def orders(self):
        wire=shuffle(self.N,[self.cells['wire',i] for i in range(self.Q)])
        time=shuffle(self.m,[self.cells['time',j] for j in range(self.m)])
        return wire,time

    def set_orders(self,wire,time):
        for kind,n,order in [('wire',self.N,wire),('time',self.m,time)]:
            for j,d in enumerate(switches(n,order)):
                self.cells[kind,j]=d

    def diagram(self):
        """Construct only the forest and tagged holds, before any conversion."""
        q,v=self.profile()
        wire,time=self.orders()
        free=[(wire[i:i+2],time[i:i+2]) for i in range(0,2*q,2)]
        roots=[]
        todo=[(2*q,v-2*q,2*q,self.m-2*q,False,roots)]
        while todo:
            i,n,j,t,tag,out=todo.pop()
            if n==0:
                assert t==0
                continue
            mode='tagged' if tag else 'ordinary'
            a,k,h=self.choose(i,mode,n,t)
            group=wire[i:i+a]
            slots=time[j:j+k]
            marks=[(time[r],wire[i+(self.cells['tag',r,a] if a>1 else 0)]) for r in range(j,j+h)]
            node=Node(wire[i],i,group,marks,[],sorted(slots),sorted(slots[h:]))
            out.append(node)
            todo.append((i+a,n-a,j+k,t-k,tag,out))
            if a>1:
                todo.append((i+1,a-1,j+h,k-h,True,node.children))
            else:
                assert k==h
        return free,roots

    def word(self,check=False):
        if self.N==2 or self.m==0:
            return ((0,1),)*self.m
        free,roots=self.diagram()
        out=[None]*self.m
        for group,slots in free:
            for pos in slots:
                out[pos]=tuple(sorted(group))
        order=roots.copy()
        for node in order:
            order.extend(node.children)
        for node in reversed(order):
            n=len(node.members)
            i=node.address
            if n>1:
                labels=sorted(set(node.members)-{node.root})+[node.root]
                inv={v:j for j,v in enumerate(labels)}
                sub=[(inv[out[j][0]],inv[out[j][1]]) for j in node.child_slots]
                count=len(node.children)+len(sub)*3//2-n+1
                ports=[self.cells['port',i,j] for j in range(count)]
                sinks=shuffle(self.Q,[self.cells['sink',i,j] for j in range(self.Q)])
                sinks=tuple(x for x in sinks if x<n-1)
                merged=wire_graph(sub,n,ports,sinks,check)
                for pos,(a,b) in zip(node.child_slots,merged,strict=True):
                    out[pos]=tuple(sorted((labels[a],labels[b])))
            for pos,a in node.holds:
                out[pos]=(a,a)
        assert all(g and g[0]<g[1] for g in out)
        return tuple(out)
