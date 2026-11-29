"""After-cutoff constructive research draft. No new numerical experiment."""
from functools import lru_cache
from math import comb,isqrt
from secrets import randbits

import neutral_transport_v1 as nt
mats=nt.orbit
am=nt.am


@lru_cache(maxsize=1)
def phases():
    group=mats.high_words()
    return tuple(g for g in group
                 if g[0]&2 and tuple(sorted(g))!=mats.E
                 and next(x for x in group if mats.mult(x,g)==mats.E)[0]&2)


def tick(h,g):
    return (am.lit.ID[h,0,1,"B"],)+tuple(am.lit.ID[h,i,j,"I"] for i,j in mats.high_words()[g])


def polygon(s,L,bits):
    menu=phases()
    rows=[tuple(tick(h,menu[am.lit.choice(len(menu),36*s+3,bits)]) for h in range(6))
          for _ in range(L)]
    X=tuple(a for row in rows for q in row for a in q)
    Y=tuple(a for row in rows for a in row[3])
    w=X+Y+X[::-1]+Y[::-1]
    # Move the cut away from the one unavoidable same-copy pair.
    k=len(rows[0][0])
    return w[k:]+w[:k]


def separator(dec,left,right):
    geo=dec.space
    bad={mats.color(mats.high(geo.reps[geo.trans[c]]))[5] for c in (left,right)}
    bad.update(x[5] for x in dec.marks.axes)
    g=next(g for g in mats.high_words() if tuple(sorted(g)) not in bad)
    iword=tuple(am.lit.ID[5,i,j,"I"] for i,j in mats.high_words()[g])
    b,i,d=am.lit.ID[0,0,1,"B"],am.lit.ID[0,1,2,"I"],am.lit.ID[0,0,2,"B"]
    return iword+(b,i,b,i,d)+iword[::-1]


def witness(dec,n,H,y,bits=randbits):
    s,m=dec.space.s,dec.m
    L=m//23520
    if L<2 or m<2000:
        # Same honest finite fallback. Field is declared inactive in this range.
        return (0,)*m
    raw=polygon(s,L,bits)
    if n:
        f=nt.field.native_field.Field(n)
        pair=nt.field.encode(n,H,y,bits)
        correction=f.word_left(dec.marks.read(raw)[::-1],nt.field.native_field.companion(*pair))
        marks=f.navigate(correction)
        tail=tuple(a for h in marks for a in dec.marks.menu(h))
        left,p=dec.space.value(raw)
        right,q=dec.space.value(tail)
        if p or q or not left or left[0][0]==left[-1][0]:
            raise ArithmeticError("nonseparated six-axis polygon")
        if right:
            a=separator(dec,left[-1][0],right[0][0])
            b=separator(dec,right[-1][0],left[0][0])
            raw=raw+a+tail+b
        else:
            raw+=tail
    if len(raw)%2:
        raw+=am.owner.short_menu()[0]
    if len(raw)>m:
        raise ArithmeticError("invalid trajectory budget")
    return raw+(0,)*(m-len(raw))


def sample(s,planted=True,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    geo=am.Geometry(s)
    decoder=nt.NeutralTransport(nt.cyclic.whole.relative.Lift(geo,36*s))
    n=decoder.degree()
    lim=decoder.m//(8*29700*max(len(decoder.marks.menu(h)) for h in range(6)))
    n=min(n,1<<(lim.bit_length()-1)) if lim>=2 and decoder.m//23520>=2 else 0
    k=isqrt(2*n//3)
    def source():
        H=tuple(bits(2*k) for _ in range(k))
        if planted and k:
            t=(2*k)//16
            e=nt.field.src.dsd.weight_mask(2*k,t,am.lit.choice(comb(2*k,t),36*s+3,bits))
            y=nt.field.src.dsd.syndrome(H,e)
        else:
            y=bits(k)
        w=witness(decoder,n,H,y,bits)
        return decoder.send(geo.value(w)[0],bits)
    w=decoder.decode(source,bits)
    if w==(0,)*decoder.m:
        return witness(decoder,0,(),0,bits)
    return w
