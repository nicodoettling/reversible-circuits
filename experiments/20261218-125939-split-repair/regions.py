"""Oblivious, fixed-length preprocessing for the split challenge. Written order."""
from collections import deque
from functools import lru_cache
from compact import recognize,compact
from normalize import family

@lru_cache(maxsize=4096)
def orbit(atom,wires):
    target,controls=atom
    return tuple(family(controls,target,wires))

def explore(w,wires,cap):
    """Return one whole connected component, or None once size exceeds cap."""
    seen={w}
    todo=deque([w])
    fibers=set()
    while todo:
        v=todo.popleft()
        for j in range(len(v)-3):
            atom=recognize(v[j:j+4])
            if atom is None:
                continue
            key=(j,atom,v[:j],v[j+4:])
            if key in fibers:
                continue
            fibers.add(key)
            for block in orbit(atom,wires):
                x=v[:j]+block+v[j+4:]
                if x not in seen:
                    seen.add(x)
                    if len(seen)>cap:
                        return None
                    todo.append(x)
    return seen

def crossing(pieces,j):
    """Can four consecutive positions from multiple parts be a relay?"""
    choices=[]
    for a,b,vertices in pieces:
        if b<=j: continue
        if a>=j+4: break
        if a<=j and b>=j+4:return None
        first=max(0,j-a);last=min(b-a,j+4-a)
        if vertices is None: return None
        choices.append((a,b,{u[first:last] for u in vertices}))
    if len(choices)<=1:return None
    # A crossing uses only four symbols. Retain correlations inside a part.
    from itertools import product
    for chunks in product(*(x[2] for x in choices)):
        if recognize(sum(chunks,())) is not None:
            return choices[0][0],choices[-1][1]
    return None

def regions(w,wires,cap):
    """Exact regional closure. Freeze a merged part once it exceeds the budget."""
    pieces=[(i,i+1,{(x,)}) for i,x in enumerate(w)]
    while True:
        for j in range(len(w)-3):
            block=crossing(pieces,j)
            if block is None:continue
            i,h=block
            v=explore(w[i:h],wires,cap)
            pieces=[a for a in pieces if a[1]<=i]+[(i,h,v)]+[a for a in pieces if a[0]>=h]
            break
        else:return pieces

def canonical(w,wires,stats=None,cap=None):
    if cap is None:cap=(6*(len(wires)-4))**2
    z=list(w)
    for i,j,component in regions(w,wires,cap):
        if component is not None:
            z[i:j]=min(component)
        if stats is not None and j-i>=4:
            stats.append((i,j,len(component) if component is not None else -1))
    return tuple(z)

def clean(w,wires):
    return compact(canonical(w,wires),wires)

def repaired(w,wires):
    L=(len(w)-4)//2
    assert len(w)==2*L+4 and L>0
    return clean(w[:L][::-1],wires)[::-1]+w[L:L+4]+clean(w[-L:],wires)

def symmetric_start(w,wires,side):
    """side is the private fair coin. Input satisfies the split promise."""
    L=(len(w)-4)//2
    assert len(w)==2*L+4 and L>0 and side in (0,1)
    leg=w[:L][::-1] if side==0 else w[-L:]
    b=clean(leg,wires)
    return b[::-1]+w[L:L+4]+b
