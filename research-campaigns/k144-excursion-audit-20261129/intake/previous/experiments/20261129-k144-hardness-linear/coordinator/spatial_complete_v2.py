"""Author-only source repair with free trace neutral, all-copy native excursions."""
from itertools import product
from math import comb,isqrt
from secrets import randbits
import spatial_replacement_v1 as sr

am=sr.am
nt=sr.nt


def choose(seq,s,bits):
    return seq[am.lit.choice(len(seq),36*s+3,bits)]


def frame_at_axis(h,bad):
    g=next(g for g in sr.mats.high_words() if tuple(sorted(g)) not in bad)
    return tuple(am.lit.ID[h,i,j,"I"] for i,j in sr.mats.high_words()[g])


def highcolor(geo,c):
    return sr.mats.color(sr.mats.high(geo.reps[geo.trans[c]]))


def full_excursion(dec,left,right,bits):
    geo,s=dec.space,dec.space.s
    order=list(range(len(geo.trans)))
    for i in reversed(range(1,len(order))):
        j=am.lit.choice(i+1,36*s+3,bits)
        order[i],order[j]=order[j],order[i]
    last=left
    w=[]
    for c in order:
        rep=geo.reps[geo.trans[c]]
        options=[]
        for h in range(6):
            if dec.marks.axes.get(highcolor(geo,c))==h:
                continue
            i=am.lit.ID[h,1,2,"I"]
            p=geo.right[geo.trans[c],i]
            outer=geo.coord[p][0]
            if outer!=last:
                options.append((h,i,outer))
        h,i,last=choose(options,s,bits)
        b,d=am.lit.ID[h,0,1,"B"],am.lit.ID[h,0,2,"B"]
        f=rep+(i,)
        w.extend(f+(b,i,b,i,d)+f[::-1])
    # Place an arbitrarily long single D element around a protected neutral kernel.
    # Both outer syllables survive adjoining paths; the free-mark image cancels.
    f=frame_at_axis(5,{highcolor(geo,c)[5] for c in (last,right)})
    c=geo.coord[_phase(geo,f)][0]
    sep=sr.separator(dec,c,c)
    width=am.lit.choice(s.bit_length(),36*s+3,bits)+1
    if bits(1):
        arbitrary=tuple(choose(geo.bs,s,bits) for _ in range(6*width))
    else:
        arbitrary=tuple(a for _ in range(width) for h in range(6)
                        for a in (am.lit.ID[h,0,1,"B"],am.lit.ID[h,1,0,"B"]))
    if not geo.value(arbitrary)[0]:
        arbitrary=(am.lit.ID[0,0,1,"B"],)
    # Absolute path at the v slots has color fP. Insert separator at the neutral frame.
    opposite=matched_inverse(geo,arbitrary,bits)
    w.extend(f+arbitrary+f[::-1]+sep+f+opposite+f[::-1])
    return tuple(w)


def linear_signature(s,w):
    # X acts as the physical cyclic B shift; coefficients are residues mod X^s+1.
    mask=(1<<s)-1
    rows=[[[int(i==j) for j in range(3)] for i in range(3)] for _ in range(6)]
    parity=0
    for a in reversed(w):
        h,i,j,kind=am.lit.SYMBOLS[a]
        if kind!="B":
            raise ValueError("pure factor letters required")
        parity^=1<<h
        for col in range(3):
            x=rows[h][j][col]
            rows[h][i][col]^=((x<<1)&mask)|(x>>(s-1))
    return parity,rows


def matched_inverse(geo,v,bits):
    target=linear_signature(geo.s,v[::-1])
    def options():
        for w in product(geo.bs,repeat=len(v)):
            if linear_signature(geo.s,w)==target and geo.value(w)[0]:
                yield w
    size=sum(1 for _ in options())
    # v^-1 always has the required endpoint, parity, length and nonempty D value.
    rank=am.lit.choice(size,36*geo.s+3,bits)
    for w in options():
        if not rank:
            return w
        rank-=1
    raise ArithmeticError("inconsistent physical inverse rank")


def _phase(geo,w):
    p=0
    for a in w:
        p=geo.right[p,a]
    return p


def decorate(dec,raw,bits):
    geo=dec.space
    locations=[]
    p=0
    for pos,a in enumerate(raw):
        if a in geo.js:
            p=geo.right[p,a]
        else:
            locations.append((pos,p,geo.coord[p][0]))
    if p!=0:
        raise ArithmeticError("unexpected base polygon phase")
    joins={}
    for i,(pos,p,c) in enumerate(locations):
        other=locations[(i+1)%len(locations)][2]
        if c==other or bits(1):
            f=geo.reps[p]
            joins[pos]=f[::-1]+full_excursion(dec,c,other,bits)+f
    result=[]
    for pos,a in enumerate(raw):
        result.append(a)
        result.extend(joins.get(pos,()))
    return tuple(result)


def witness(dec,n,H,y,bits=randbits):
    geo,s,m=dec.space,dec.space.s,dec.m
    cap=sum(2*len(geo.reps[t])+7 for t in geo.trans)
    cap+=2*max(map(len,geo.reps))+32*s.bit_length()+1500
    L=m//(16*(2352+14*cap))
    if L<2:
        return sr.witness(dec,n,H,y,bits)
    raw=decorate(dec,sr.polygon(s,L,bits),bits)
    if n:
        field=nt.field.native_field.Field(n)
        pair=nt.field.encode(n,H,y,bits)
        correction=field.word_left(dec.marks.read(raw)[::-1],nt.field.native_field.companion(*pair))
        tail=tuple(a for token in field.navigate(correction) for a in dec.marks.menu(token))
        v,p=geo.value(raw)
        q,j=geo.value(tail)
        if p or j or not v or v[0][0]==v[-1][0]:
            raise ArithmeticError("constructed path must be cyclically separated")
        if q:
            raw+=sr.separator(dec,v[-1][0],q[0][0])+tail+sr.separator(dec,q[-1][0],v[0][0])
        else:
            raw+=tail
    if len(raw)%2:
        raw+=am.owner.short_menu()[0]
    if len(raw)>m:
        raise ArithmeticError("complete path budget exceeded")
    return raw+(0,)*(m-len(raw))


def sample(s,planted=True,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    geo=am.Geometry(s)
    dec=nt.NeutralTransport(nt.cyclic.whole.relative.Lift(geo,36*s))
    lim=dec.m//(8*29700*max(len(dec.marks.menu(h)) for h in range(6)))
    n=min(dec.degree(),1<<(lim.bit_length()-1)) if lim>=2 and dec.m//23520>=2 else 0
    k=isqrt(2*n//3)
    def source():
        H=tuple(bits(2*k) for _ in range(k))
        if planted and k:
            t=(2*k)//16
            e=nt.field.src.dsd.weight_mask(2*k,t,am.lit.choice(comb(2*k,t),36*s+3,bits))
            y=nt.field.src.dsd.syndrome(H,e)
        else:
            y=bits(k)
        w=witness(dec,n,H,y,bits)
        return dec.send(geo.value(w)[0],bits)
    out=dec.decode(source,bits)
    return witness(dec,0,(),0,bits) if out==(0,)*dec.m else out
