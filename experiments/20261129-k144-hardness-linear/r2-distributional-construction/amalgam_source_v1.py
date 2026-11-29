"""Growing DSD matrix and bounded low-phase section inside the normal amalgam."""
from collections import deque
from itertools import product
from math import comb
from secrets import randbits
import amalgam_v1 as am
import matrix_section_001 as matrix
import structural_001 as kernel
import syndrome_001 as dsd

lit=am.lit


def phase(space,w):
    p=0
    for a in w:
        if a in space.js:
            p=space.right[p,a]
    return p


def rel(h):
    return am.owner.short_menu()[lit.ID[h,0,1,"B"]]


def phase_marker(h,i,j):
    return lit.shear(h,i,j,(("A","B"),"A"))+(lit.ID[h,i,j,"A"],)


def observable(space):
    selected={}
    for h in range(6):
        tag=lit.ID[h,0,2,"B"]
        j=space.right[0,lit.ID[h,2,1,"I"]]
        c,_=space.coord[j]
        if c in selected or c==space.coord[0][0]:
            raise ArithmeticError("phase marker did not separate its coset")
        selected[c]=(h,am.hx.tag(space.twist[j,tag]))
    def output(state):
        marks=[]
        for c,d in state[0]:
            if c in selected:
                h,x=selected[c]
                if d[h].count(x)%2:
                    marks.append(h)
        return tuple(marks)
    return output


def image_rows(t,marks):
    n=3*t
    cols=[matrix.image(t,marks,1<<i) for i in range(n)]
    return tuple(sum(((x>>i)&1)<<j for j,x in enumerate(cols)) for i in range(n))


def multiply(a,b):
    result=[]
    for row in a:
        value=0
        for i,r in enumerate(b):
            if row>>i&1:
                value^=r
        result.append(value)
    return tuple(result)


def sections(space):
    """BFS in actual bounded J using all no-B conjugates of the ABA marker."""
    generators={}
    for old in space.reps:
        for h,i,j in ((h,i,j) for h in range(6) for i,j in am.hx.ROOTS):
            w=old+phase_marker(h,i,j)+old[::-1]
            generators.setdefault(phase(space,w),w)
    routes={0:()}
    seen=deque([0])
    while seen:
        l=seen.popleft()
        for p,w in generators.items():
            nxt=l
            for a in space.reps[p]:
                nxt=space.right[nxt,a]
            if nxt not in routes:
                routes[nxt]=routes[l]+w
                seen.append(nxt)
    odd=am.owner.short_menu()[0]
    return {p:w+(odd if len(w)%2 else ()) for p,w in routes.items()}


def parameter(s,reserve=0):
    if s<15:
        raise ValueError("s must be at least 15")
    lo,hi=0,s+1
    while hi-lo>1:
        x=(lo+hi)//2
        if x**3<=s and 5*225792*x*x+reserve+5<=36*s:
            lo=x
        else:
            hi=x
    return lo if lo>=15 else 0


def from_rows(s,t,rows,tail=(),tail_marks=()):
    if not t:
        if tail or rows:
            raise ValueError("nonempty data supplied on trivial branch")
        w=lit.batched(0,0,1)
        return w+(0,)*(36*s-len(w))
    before=multiply(rows,image_rows(t,tail_marks[::-1]))
    w=tuple(a for h in matrix.navigate(t,before) for a in rel(h))+tuple(tail)
    if len(w)%2:
        w+=am.owner.short_menu()[0]
    if len(w)>36*s:
        raise ValueError("selected native section exceeds m")
    return w+(0,)*(36*s-len(w))


def supplied(s,mat,y,space=None,requested_phase=0,bits=randbits):
    if space is None and requested_phase:
        raise ValueError("a nontrivial phase requires the exact native J table")
    if space is None:
        tail=marks=()
        t=parameter(s)
    else:
        routes=sections(space)
        bound=max(map(len,routes.values()))
        t=parameter(s,bound)
        if not t:
            return from_rows(s,0,())
        tail=routes[requested_phase]
        marks=observable(space)(space.value(tail))
    if not t:
        return from_rows(s,0,())
    if len(mat)!=t//4:
        raise ValueError("incorrect syndrome payload length")
    return from_rows(s,t,matrix.programmed(t,mat,y,18*s,bits),tail,marks)


def sample(s,planted=True,low_phase=True,bits=randbits):
    space=am.Geometry(s) if low_phase else None
    routes=sections(space) if space is not None else {0:()}
    t=parameter(s,max(map(len,routes.values())))
    if not t:
        return from_rows(s,0,())
    k=t//4
    rows=tuple(bits(2*k) for _ in range(k))
    if planted:
        wt=(2*k)//16
        mask=dsd.weight_mask(2*k,wt,kernel.bounded(comb(2*k,wt),s,bits))
        y=dsd.syndrome(rows,mask)
    else:
        y=bits(k)
    keys=tuple(routes)
    p=keys[lit.choice(len(keys),36*s+2,bits)]
    tail=routes[p]
    marks=observable(space)(space.value(tail)) if space is not None else ()
    return from_rows(s,t,matrix.programmed(t,rows,y,18*s,bits),tail,marks)
