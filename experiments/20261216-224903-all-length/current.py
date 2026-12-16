"""Positive transport of marked cycle graphs.

Marked edges use ports (event,0/1) in chronological order. SOURCE and
SINK are the special boundary ports. The first model has one unit at
each end. The second has a bit per open path with two one-port ends.
The ordinary graph stays frozen throughout.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass

SOURCE,SINK = (-1,0),(-2,0)
ROOT = -1


@dataclass(frozen=True,order=True)
class Wire:
    tail: tuple
    head: tuple
    w: int
    digit: int


@dataclass(frozen=True)
class Net:
    upper: bool
    charges: tuple   # (event name, signed increment) in the chosen order
    arcs: tuple
    bits: int = 0


def net(upper,charges,arcs,bits=0):
    return Net(upper,tuple(charges),tuple(sorted(arcs)),bits)


def blank(upper):
    return net(upper,(),[Wire(SOURCE,SINK,1,0)] if upper else [])


def validate(g):
    idx={v:j for j,(v,_) in enumerate(g.charges)}
    assert len(idx)==len(g.charges) and all(v>=0 for v in idx)
    idx[SOURCE[0]],idx[SINK[0]]=-1,len(idx)
    charge=Counter()
    ports=set()
    for e in g.arcs:
        assert idx[e.tail[0]]<idx[e.head[0]]
        assert 0<=e.digit<e.w
        for p,s in [(e.tail,1),(e.head,-1)]:
            assert p not in ports and p[1] in (0,1)
            ports.add(p)
            charge[p[0]]+=s*e.w
    if g.upper:
        assert charge.pop(SOURCE[0])==1 and charge.pop(SINK[0])==-1
        assert SOURCE in ports and SINK in ports
    else:
        assert not any(p[0]<0 for p in ports)
    assert dict(charge)==dict(g.charges) and all(charge.values())
    deg=Counter(p[0] for p in ports if p[0]>=0)
    h=sum(x==1 for x in deg.values())
    assert not h%2 and (not g.upper or not h)
    assert 0<=g.bits<(1<<(h//2))


def labels(g):
    """Distinguish the root block even when it contains no events."""
    adj=defaultdict(list)
    for e in g.arcs:
        x,y=e.tail[0],e.head[0]
        adj[x].append(y)
        adj[y].append(x)
    block={}
    for v in adj:
        if v in block:
            continue
        seen={v}
        todo=[v]
        while todo:
            for u in adj[todo.pop()]:
                if u not in seen:
                    todo.append(u)
                    seen.add(u)
        key=ROOT if any(len(adj[u])==1 for u in seen) else min(seen)
        block.update(dict.fromkeys(seen,key))
    return block


def partition(g):
    b=labels(g)
    return {i:b[i] for i,_ in g.charges}


def crossing(g,j):
    """One indexed unit per crossing weight, plus a lower root unit."""
    left={v for v,_ in g.charges[:j]}|{SOURCE[0]}
    b=labels(g)
    table=defaultdict(list)
    if not g.upper:
        table[ROOT].append((None,0))
    for e in g.arcs:
        if e.tail[0] in left and e.head[0] not in left:
            table[b[e.tail[0]]].extend((e,u) for u in range(e.w))
    return table


def separate(g,i,j):
    """External stubs are distinguished by their remote port."""
    rest,stubs,direct=[],[],[]
    for e in g.arcs:
        x,y=e.tail[0],e.head[0]
        if x in (i,j) and y in (i,j):
            direct.append(e)
        elif x in (i,j):
            stubs.append((e.head,e.w,e.digit,e.tail))
        elif y in (i,j):
            stubs.append((e.tail,-e.w,e.digit,e.head))
        else:
            rest.append(e)
    return rest,sorted(stubs),sorted(direct)


def attach(stub,port):
    remote,q,d=stub[:3]
    return Wire(port,remote,q,d) if q>0 else Wire(remote,port,-q,d)


def options(a,b,stubs,swapped):
    # A missing second stub represents a unary vertex, with port choice.
    x=stubs[0][1]
    y=stubs[1][1] if len(stubs)==2 else 0
    assert a-b==x+y
    for side,w in enumerate((a-x,a-y)):
        if w==0 or (w<0)!=swapped:
            continue
        for pi in range(2):
            for pj in range(2):
                for digit in range(abs(w)):
                    yield side,pi,pj,abs(w),digit


def pair(rest,stubs,i,j,option,swapped):
    side,pi,pj,w,d=option
    u,v=(i,pi),(j,pj)
    result=rest+[Wire(v,u,w,d) if swapped else Wire(u,v,w,d)]
    pos=[(i,1-pi),(j,1-pj)]
    return result+[attach(e,pos[k^side]) for k,e in enumerate(stubs)]


def code(direct,stubs,i,j):
    e=direct[0]
    v,u=(e.tail,e.head) if e.tail[0]==i else (e.head,e.tail)
    assert v[0]==i and u[0]==j
    return int(stubs[0][-1][0]!=i),v[1],u[1],e.w,e.digit


def pair_info(charges,k):
    (i,a),(j,neg)=charges[k:k+2]
    assert a>0>neg
    return i,j,a,-neg


def reduce_one(g,k):
    """Return a strictly smaller inversion count and a common token."""
    i,j,a,b=pair_info(g.charges,k)
    rest,stubs,direct=separate(g,i,j)
    left,right=g.charges[:k],g.charges[k+2:]
    swapped=left+((j,-b),(i,a))+right
    if not direct:
        return net(g.upper,swapped,g.arcs,g.bits),('swap',)
    if len(direct)==2:
        assert not stubs and a==b
        return net(g.upper,left+right,rest,g.bits),('loop',tuple(direct))
    if not stubs:
        assert not g.upper and a==b
        e=direct[0]
        r=4*e.digit+2*e.tail[1]+e.head[1]+4*a*(g.bits&1)
        return net(False,left+right,rest,g.bits>>1),('zero',ROOT,0,r)
    forward=list(options(a,b,stubs,False))
    backward=list(options(a,b,stubs,True))
    assert len(forward)==len(backward)+4*(a+b)
    rank=forward.index(code(direct,stubs,i,j))
    if rank<len(backward):
        arcs=pair(rest,stubs,i,j,backward[rank],True)
        return net(g.upper,swapped,arcs,g.bits),('swap',)
    r=rank-len(backward)
    if a!=b:
        fused=left+((i,a-b),)+right
        arcs=rest+[attach(e,(i,t^(r&1))) for t,e in enumerate(stubs)]
        return net(g.upper,fused,arcs,g.bits),('fuse',r//2)
    incoming,leaving=sorted(stubs,key=lambda z:z[1])
    wire=Wire(incoming[0],leaving[0],leaving[1],incoming[2])
    child=net(g.upper,left+right,rest+[wire],g.bits)
    key=labels(child)[wire.tail[0]]
    unit=crossing(child,k)[key].index((wire,leaving[2]))
    return child,('zero',key,unit,r)


def restore_one(g,charges,k,token):
    i,j,a,b=pair_info(charges,k)
    kind=token[0]
    bits=g.bits
    if kind=='loop':
        arcs=list(g.arcs)+list(token[1])
    elif kind=='swap':
        rest,stubs,direct=separate(g,i,j)
        if not direct:
            arcs=g.arcs
        else:
            r=list(options(a,b,stubs,True)).index(code(direct,stubs,i,j))
            arcs=pair(rest,stubs,i,j,list(options(a,b,stubs,False))[r],False)
    elif kind=='fuse':
        rest,stubs,direct=separate(g,i,j)
        assert not direct
        r=2*token[1]+stubs[0][-1][1]
        r+=len(list(options(a,b,stubs,True)))
        arcs=pair(rest,stubs,i,j,list(options(a,b,stubs,False))[r],False)
    else:
        _,key,unit,r=token
        wire,u=crossing(g,k)[key][unit]
        if wire is None:
            assert not g.upper and key==ROOT
            bit,z=divmod(r,4*a)
            d,port=divmod(z,4)
            bits=2*g.bits+bit
            arcs=list(g.arcs)+[Wire((i,port//2),(j,port%2),a,d)]
        else:
            stubs=sorted([(wire.tail,-wire.w,wire.digit),(wire.head,wire.w,u)])
            rest=[e for e in g.arcs if e!=wire]
            r+=len(list(options(a,b,stubs,True)))
            arcs=pair(rest,stubs,i,j,list(options(a,b,stubs,False))[r],False)
    return net(g.upper,charges,arcs,bits)


def transport(g,check=False):
    """An involution. No search or random choices during transport."""
    original=g
    trace=[]
    if check:
        validate(g)
    while g.charges:
        k=next(k for k in range(len(g.charges)-1)
               if g.charges[k][1]>0>g.charges[k+1][1])
        new,token=reduce_one(g,k)
        if check:
            validate(new)
            assert restore_one(new,g.charges,k,token)==g
        trace.append((g.charges,k,token))
        g=new
    assert g==blank(g.upper)
    assert len(trace)<=len(original.charges)**2//4
    h=blank(not g.upper)
    for charges,k,token in reversed(trace):
        new=restore_one(h,charges,k,token)
        if check:
            validate(new)
            assert reduce_one(new,k)==(h,token)
        h=new
    assert h.charges==original.charges
    assert partition(h)==partition(original)
    return h
