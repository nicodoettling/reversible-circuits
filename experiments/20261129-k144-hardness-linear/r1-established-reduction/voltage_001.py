"""An auxiliary even-lamp action and a short section on s-16 public point probes."""
from secrets import randbits

from quotient_001 import prior
import structural_001 as kernel

I=kernel.INDEX
TARGET=0
OTHER=1


def color(s,point):
    def row_present(x):
        return int(any((x>>(b*s+15))&1 for b in range(3)))
    return row_present(point[TARGET])*row_present(point[OTHER])


def lifted(s,word,point):
    if s<17:
        raise ValueError("high-row voltage uses s>=17")
    bit=0
    for a in reversed(word):
        out=prior.native.apply(s,prior.literal.SYMBOLS[a],point)
        if a%4==2 and a//24==TARGET:
            bit^=color(s,point)^color(s,out)
        point=out
    return point,bit


def square():
    b=I[TARGET,0,1,"B"]
    c=I[OTHER,0,1,"B"]
    return (b,c,b,c)


def tick():
    # In ordered work blocks (1,0), M=U(B)L(I).
    return (I[TARGET,1,0,"B"],I[TARGET,0,1,"I"])


def probes(s):
    if s<17:
        return ()
    result=[]
    for k in range(s-16):
        fields=[1]*6
        fields[TARGET]=1<<(s+16+k)
        fields[OTHER]=1<<(s+16)
        result.append(tuple(fields))
    return tuple(result)


def readout(s,word):
    return tuple(lifted(s,word,p)[1] for p in probes(s))


def feature_columns(s):
    drive=tick()
    rel=square()
    current=list(probes(s))
    cols=[]
    for _ in range(len(current)):
        cols.append(tuple(lifted(s,rel,p)[1] for p in current))
        current=[prior.apply_point(s,drive,p) for p in current]
    return tuple(cols)


def coefficients(s,target):
    d=max(0,s-16)
    if len(target)!=d or any(x not in (0,1) for x in target):
        raise ValueError("one prescribed bit per public probe required")
    cols=feature_columns(s)
    chosen=[0]*d
    for i in reversed(range(d)):
        if cols[i][i]!=1 or any(cols[j][i] for j in range(i)):
            raise ArithmeticError("public feature matrix lost triangularity")
        chosen[i]=target[i]^(sum(chosen[j]*cols[j][i] for j in range(i+1,d))&1)
    return tuple(chosen)


def witness(s,target):
    selected=coefficients(s,target)
    d=len(selected)
    if not d:
        return ()
    drive=tick()
    rel=square()
    w=[]
    for j,b in enumerate(selected):
        if j:
            w.extend(drive[::-1])
        if b:
            w.extend(rel)
    w.extend(drive*(d-1))
    return tuple(w)


def prescribed(s,target):
    if s<15:
        raise ValueError("s must be M1-admissible")
    w=witness(s,target)
    if len(w)>36*s or len(w)%2:
        raise AssertionError("bad clock parity/budget")
    return w+(0,)*(36*s-len(w))


def from_challenge(s,h,y,bits=randbits):
    from math import isqrt
    d=max(0,s-16)
    k=isqrt(d//3)
    if len(h)!=k or not 0<=y<1<<k or any(not 0<=row<1<<(2*k) for row in h):
        raise ValueError("incorrect binary syndrome dimensions")
    target=[(row>>j)&1 for row in h for j in range(2*k)]+[(y>>i)&1 for i in range(k)]
    target.extend(bits(1) for _ in range(d-len(target)))
    return prescribed(s,target)
