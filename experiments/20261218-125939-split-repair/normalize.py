"""Finite polynomial preprocessor. Products act rightmost first. No ancilla initialization."""
from collections import defaultdict
from itertools import permutations
from math import comb

def T(a,b,c):
    assert len({a,b,c})==3
    return (min(a,b),max(a,b),c)

def native(poly,t,wires):
    """Implement one square-free monomial of degree two or three on dirty wires."""
    if len(poly)==2:
        return (T(*poly,t),)
    x,y,z=poly
    r=next(i for i in wires if i!=t and i not in poly)
    return (T(x,y,r),T(z,r,t))*2

def toggles(poly,gate):
    """Pull a label back through a data gate or leave an obstructed cubic in place."""
    a,b,r=gate
    if r not in poly:
        return (poly,)
    if len(poly)==3:
        return None
    return poly,tuple(sorted((set(poly)-{r})|{a,b}))

def xor_in(s,x):
    if x in s:
        s.remove(x)
    else:
        s.add(x)

def segment(execution,t,wires):
    """A segment has no controls on t. Both input and result use execution order."""
    current=()
    labels=defaultdict(set)
    for a,b,c in execution:
        assert t not in (a,b)
        if c==t:
            xor_in(labels[current],(a,b))
        else:
            gate=(a,b,c)
            current=current[:-1] if current and current[-1]==gate else current+(gate,)
            # Close the visited nodes under parent. Parent always visited first.
            labels[current]
    for path in sorted(tuple(labels),key=len,reverse=True):
        if not path:
            break
        for term in tuple(labels[path]):
            pulled=toggles(term,path[-1])
            if pulled is None:
                continue
            labels[path].remove(term)
            for u in pulled:
                xor_in(labels[path[:-1]],u)
    # Depth-first traversal of only the nonzero vertices and their ancestors.
    # This never discloses an erased transient vertex.
    kids=defaultdict(set)
    for p,s in labels.items():
        if s and p:
            while p and p[-1] not in kids[p[:-1]]:
                kids[p[:-1]].add(p[-1])
                p=p[:-1]
    result=[]
    todo=[('enter',())]
    while todo:
        op,p=todo.pop()
        if op=='gate':
            result.append(p)
            continue
        for m in sorted(labels[p]):
            result.extend(reversed(native(m,t,wires)))
        for g in sorted(kids[p],reverse=True):
            todo.extend([('gate',g),('enter',p+(g,)),('gate',g)])
    return tuple(result)+current

def normalize(w,t,wires):
    """Returns a word, not execution order. Does not read the public H or its location."""
    assert t in wires and len(wires)>=5
    block=[]
    out=[]
    for g in reversed(w):
        if t in g[:2]:
            out.extend(segment(block,t,wires))
            out.append(g)
            block=[]
        else:
            block.append(g)
    out.extend(segment(block,t,wires))
    return tuple(reversed(out))

def bound(length,d):
    """Upper bound before padding for length input and d data wires including t."""
    return 3*length+comb(d-1,2)+length*4*comb(d-1,3)+length*comb(d-1,2)

def pad(w,size,wires):
    a,b,c,d=wires[:4]
    filler=T(a,b,c)
    space=size-len(w)
    assert space>=5
    five=(T(a,b,c),T(a,c,d))*2+(T(a,b,d),)
    if space%2:
        w=w+five
        space-=5
    return w+(filler,)*space

def conjugate(P,U,Q,V,D):
    return (P+U+Q)[::-1]+D+P+V+Q

def preprocess(w,t,wires):
    """Even input with two equal-length data halves and the fixed four-gate center."""
    L=(len(w)-4)//2
    assert len(w)==2*L+4
    m=bound(L,len(wires))+5
    l=pad(normalize(w[:L][::-1],t,wires),m,wires)
    r=pad(normalize(w[L+4:],t,wires),m,wires)
    return l[::-1]+w[L:L+4]+r

def family(controls,t,wires):
    out=set()
    for x,y,z in permutations(controls):
        for r in wires:
            if r==t or r in controls:
                continue
            a,b=T(x,y,r),T(z,r,t)
            out.update(((a,b,a,b),(b,a,b,a)))
    return sorted(out)
