"""Ordered cycle graphs with integral flows, and their parity markings.

Labels are zero-based. Sources have names -1-i, sinks m+i.
A transposition (a,b), a<b, acts on the right, and (a,a) is a hold
tagged by a. Holds occur only on the lower side.
"""
from collections import defaultdict, Counter
from dataclasses import dataclass
from current import Wire, SOURCE, SINK, net, transport, validate


@dataclass(frozen=True)
class Graph:
    n: int
    m: int
    arcs: tuple


def cycle(p,a):
    c=[a]
    while p[c[-1]]!=a:
        c.append(p[c[-1]])
    i=c.index(min(c))
    return c[i:]+c[:i]


def graph(n,word,mask,sinks):
    m=len(word)
    assert sorted(sinks)==list(range(n))
    p=list(range(n))
    tail=[(-1-i,0) for i in range(n)]
    arcs=[]
    for j,(a,b) in enumerate(word):
        assert 0<=a<=b<n
        if a<b:
            if mask&1:
                a,b=b,a
            mask>>=1
        C=cycle(p,a)
        arcs.append(Wire(tail[a],(j,0),len(C),C.index(a)))
        join=b not in C
        if join:
            D=cycle(p,b)
            arcs.append(Wire(tail[b],(j,1),len(D),D.index(b)))
        p[a],p[b]=p[b],p[a]
        for x in cycle(p,b):
            tail[x]=(j,0)
        if not join and a!=b:
            for x in cycle(p,a):
                tail[x]=(j,1)
    assert p==list(range(n)) and mask==0
    arcs.extend(Wire(tail[x],(m+sinks[x],0),1,0) for x in range(n))
    return Graph(n,m,tuple(sorted(arcs)))


def adjacency(G):
    inc,out=defaultdict(list),defaultdict(list)
    for e in G.arcs:
        inc[e.head[0]].append(e)
        out[e.tail[0]].append(e)
    for row in inc.values():
        row.sort(key=lambda e:e.head[1])
    for row in out.values():
        row.sort(key=lambda e:e.tail[1])
    return inc,out


def read(G,check=False):
    """Inverse of graph, including both choices at every actual swap."""
    n,m=G.n,G.m
    inc,out=adjacency(G)
    current={(-x-1,0):[x] for x in range(n)}
    word=[]
    p=list(range(n))
    mask=l=0
    for j in range(m):
        ins=inc[j]
        outs=out[j]
        rings=[current.pop(e.tail) for e in ins]
        assert [len(row) for row in rings]==[e.w for e in ins]
        a=rings[0][ins[0].digit]
        if len(ins)==2:
            b=rings[1][ins[1].digit]
        elif len(outs)==2:
            b=rings[0][(ins[0].digit+outs[0].w)%len(rings[0])]
        else:
            b=a
        if a!=b:
            mask |= int(a>b)<<l
            l+=1
        word.append((min(a,b),max(a,b)))
        p[a],p[b]=p[b],p[a]
        current[j,0]=cycle(p,b)
        if len(outs)==2:
            current[j,1]=cycle(p,a)
    assert p==list(range(n))
    sinks=[None]*n
    for i in range(n):
        (e,)=inc[m+i]
        (x,)=current.pop(e.tail)
        sinks[x]=i
    assert not current
    if check:
        assert graph(n,word,mask,sinks)==G
    return tuple(word),mask,tuple(sinks)


def forest(G):
    """A fixed spanning forest, including isolated through strands."""
    parent={i:i for i in range(-G.n,G.m+G.n)}
    def find(i):
        while parent[i]!=i:
            i=parent[i]
        return i
    chords=[]
    tree=defaultdict(list)
    for e in G.arcs:
        x,y=e.tail[0],e.head[0]
        a,b=find(x),find(y)
        if a==b:
            chords.append(e)
        else:
            parent[a]=b
            tree[x].append((y,e))
            tree[y].append((x,e))
    return chords,tree


def marking(G,upper,choice):
    chords,tree=forest(G)
    active=set()
    inc,out=adjacency(G)
    odd={i for i in range(G.m) if len(inc[i])+len(out[i])==2}
    if upper:
        assert not odd
        odd={-G.n,G.m+G.n-1}
    def use(e):
        active.add(e)
        odd.symmetric_difference_update((e.tail[0],e.head[0]))
    for e in chords:
        if choice&1:
            use(e)
        choice>>=1
    assert not choice
    seen=set()
    for r in range(-G.n,G.m+G.n):
        if r in seen:
            continue
        seen.add(r)
        todo=[r]
        stack=[]
        while todo:
            v=todo.pop()
            for u,e in tree[v]:
                if u not in seen:
                    todo.append(u)
                    seen.add(u)
                    stack.append((u,e))
        for u,e in reversed(stack):
            if u in odd:
                use(e)
        assert r not in odd
    return frozenset(active)


def marking_index(G,active):
    chords,_=forest(G)
    return sum(int(e in active)<<j for j,e in enumerate(chords))


@dataclass(frozen=True)
class Decorated:
    G: Graph
    upper: bool
    active: frozenset
    dummy: int = 0
    bits: int = 0


def split(D):
    G,active=D.G,D.active
    inc,out=adjacency(G)
    dummy=D.dummy
    port={}
    charges=[]
    for i in range(G.m):
        marked=[e for e in inc[i]+out[i] if e in active]
        if not marked:
            continue
        other,=(e for e in inc[i]+out[i] if e not in active)
        q=other.w if other in inc[i] else -other.w
        charges.append((i,q))
        if len(marked)==1:
            assert not D.upper
            port[i,marked[0]]=dummy&1
            dummy>>=1
        else:
            assert len(marked)==2
            # At a through vertex take the marked port number from the
            # side with two wires and its complement on the other side.
            for e in marked:
                if e in inc[i] and len(inc[i])==2:
                    port[i,e]=e.head[1]
                if e in out[i] and len(out[i])==2:
                    port[i,e]=e.tail[1]
            for k,e in enumerate(marked):
                if (i,e) not in port:
                    port[i,e]=1-port[i,marked[1-k]]
    assert not dummy
    names=dict(charges)
    def end(e,p):
        i=p[0]
        if e not in active:
            return (i,0) if i in names else p
        if i in names:
            return i,port[i,e]
        if i==-G.n:
            return SOURCE
        assert i==G.m+G.n-1
        return SINK
    red,black=[],[]
    for e in G.arcs:
        arr=red if e in active else black
        arr.append(Wire(end(e,e.tail),end(e,e.head),e.w,e.digit))
    F=net(D.upper,charges,red,D.bits)
    validate(F)
    return (G.n-int(D.upper),G.m,tuple(sorted(black))),F


def assemble(skeleton,F):
    lower,m,black=skeleton
    n=lower+int(F.upper)
    q=dict(F.charges)
    inc,out=defaultdict(list),defaultdict(list)
    for e in F.arcs:
        out[e.tail[0]].append(e.tail[1])
        inc[e.head[0]].append(e.head[1])
    dummy=h=0
    pos={}
    for i in q:
        if len(inc[i])+len(out[i])==1:
            (p,)=inc[i]+out[i]
            dummy|=p<<h
            h+=1
        else:
            sharing=inc[i] if q[i]>0 else out[i]
            if sharing:
                (p,)=sharing
                pos[i]=1-p

    def red_end(p,head):
        i=p[0]
        if i<0:
            assert F.upper
            return (-n,0) if p==SOURCE else (m+n-1,0)
        size=len(inc[i] if head else out[i])+int((q[i]>0)==head)
        return p if size==2 else (i,0)
    def black_end(p):
        return (p[0],pos[p[0]]) if p[0] in pos else p
    active=frozenset(Wire(red_end(e.tail,False),red_end(e.head,True),e.w,e.digit)
                     for e in F.arcs)
    rest=[Wire(black_end(e.tail),black_end(e.head),e.w,e.digit) for e in black]
    G=Graph(n,m,tuple(sorted(rest+list(active))))
    return Decorated(G,F.upper,active,dummy,F.bits)


def convert(D,check=False):
    skeleton,F=split(D)
    if check:
        assert assemble(skeleton,F)==D
    H=transport(F,check)
    result=assemble(skeleton,H)
    if check:
        assert split(result)==(skeleton,H)
        x=marking_index(result.G,result.active)
        assert marking(result.G,result.upper,x)==result.active
        read(result.G,True)
    return result
