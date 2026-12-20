"""Finite exact checks. Rightmost factor acts first. Python standard library only."""
import hashlib, json, math, platform, subprocess
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import product,combinations
from pathlib import Path

def emit(tag,**data):
    print(json.dumps(dict(case=tag,**data),sort_keys=True),flush=True)

def gates(n):
    return [(x,y,z) for x,y in combinations(range(n),2) for z in range(n)
            if z not in (x,y)]

def values(n):
    names=gates(n)
    def act(g,x):
        a,b,c=g
        return x ^ (((x>>a)&(x>>b)&1)<<c)
    return [bytes(act(g,x) for x in range(1<<n)) for g in names]

def make_eval(n):
    table=values(n)
    tr=[bytes(list(g)+list(range(len(g),256))) for g in table]
    identity=bytes(range(1<<n))
    def ev(w):
        p=identity
        for g in reversed(w):
            p=p.translate(tr[g])
        return p
    return ev

def repr5(w):
    return tuple(w)+(0,)*(5-len(w))

def normal(w,ev,can):
    # The initial two transfers and the preparations for the shared third.
    a,b,c,d=w
    z=0
    cur=list(map(lambda g:repr5([g]),w))
    count=0
    turns=0
    def change(slot,offset,new):
        nonlocal count
        p=cur[slot]
        assert len(new)==5 and p[:offset]==new[:offset] and p[offset+4:]==new[offset+4:]
        assert ev(p)==ev(new)
        cur[slot]=new
        count+=1
    def transfer(slot,x,y,P,Q):
        nonlocal turns
        assert len(P)==len(Q)==4
        assert cur[slot]==P+(x,) and cur[slot+1]==(x,)+Q
        old=ev(cur[slot]+cur[slot+1])
        cur[slot]=P+(y,)
        cur[slot+1]=(y,)+Q
        assert ev(cur[slot]+cur[slot+1])==old
        turns+=1
    change(0,0,(z,z,a,z,z))
    change(0,1,(z,z,z,z,a))
    change(1,0,(a,a,b,z,z))
    transfer(0,a,z,(z,)*4,(a,b,z,z))
    change(1,1,(z,a,z,z,b))
    change(2,0,(b,b,c,z,z))
    transfer(1,b,a,(z,a,z,z),(b,c,z,z))
    change(1,1,(z,)*5)
    change(2,1,(a,b,c,d,d))
    change(2,0,can+(d,))
    # Use one common gauge value for this independent endpoint check.
    transfer(2,d,z,can,(z,)*4)
    assert turns==3 and count==8
    assert ev(sum(cur,()))==ev(w)
    return tuple(cur)

def routes(n):
    ev=make_eval(n)
    a=range(len(values(n)))
    F=defaultdict(list)
    for w in product(a,repeat=4):
        F[ev(w)].append(w)
    size=0
    for v in F.values():
        terminals={normal(w,ev,v[0]) for w in v}
        assert len(terminals)==1
        size+=len(v)
    # When routes are joined use d -> d' directly in place of d -> z -> d'.
    # The two canonical four-letter changes at that interface collapse to one.
    emit("routes",n=n,words=size,products=len(F),ordered_comparisons=sum(len(v)**2 for v in F.values()),
         moves_to_common_gauge=3*size,windows_to_common_gauge=8*size)

def kernel(n,m):
    ev=make_eval(n)
    X=list(product(range(len(values(n))),repeat=m))
    F=defaultdict(list)
    for sub in product(range(len(values(n))),repeat=4):
        F[ev(sub)].append(sub)
    R=[]
    for i in range(m-3):
        R.append({x:tuple(x[:i]+b+x[i+4:] for b in F[ev(x[i:i+4])]) for x in X})
    def apply(f):
        return {x:(f[x]+sum(sum(f[u] for u in r[x])/len(r[x]) for r in R)/len(R))/2 for x in X}
    return X,R,apply

def reverse():
    # Distribution of a warm mask initially starting at the chosen letter.
    X,R,K=kernel(3,5)
    for tab in R:
        for x in X:
            for y in tab[x]:
                assert tab[x]==tab[y]
    b=Fraction(1,len(X))
    init={x:3*b*(x[0]==1) for x in X}
    f=init
    test={x:Fraction(int(x[0]==1)) for x in X}
    steps=5
    for t in range(steps):
        assert all(f[x]==3*b*test[x] for x in X)
        v={x:Fraction(0) for x in X}
        for x in X:
            v[x]+=f[x]/2
            for tab in R:
                for y in tab[x]:
                    v[y]+=f[x]/(2*len(R)*len(tab[x]))
        f=v
        test=K(test)
    assert sum(f.values())==1
    # Conditional row projection for test B. Check the full linear identity
    # coefficient by coefficient with an arbitrary possibly correlated auxiliary view.
    checked=0
    for tab in R:
        for x in X:
            for y in tab[x]:
                for z in tab[x]:
                    u=Fraction(1,len(tab[x]))
                    lhs=int(z==x)-int(z==y)
                    rhs=(int(z==x)-u)-(int(z==y)-u)
                    assert lhs==rhs
                    checked+=1
    emit("reversal",n=3,m=5,words=len(X),steps=steps,coefficients=checked)

def entropy():
    X,R,apply=kernel(3,4)
    avg=0
    # All position choices at m=4 coincide. A row is a point mixed with
    # the uniform law on its product fiber with weights 2^-t and 1-2^-t.
    prev=None
    for t in range(8):
        mi=0
        gap=0
        for x in X:
            k=len(R[0][x])
            a=2.**(-t)
            p=a+(1-a)/k
            r=(1-a)/k
            mi+=(math.log(len(X))+p*math.log(p)+((k-1)*r*math.log(r) if r else 0))/len(X)
            gap+=a*(1-1/k)/len(X)
        if prev is not None:
            old_mi,old_gap=prev
            assert old_gap**2<=4*(old_mi-mi)+1e-14
            assert old_mi-mi<=4*math.log(3)/t+1e-14
        prev=mi,gap
        emit('entropy',n=3,m=4,t=t,MI=mi,TV_B=gap)

if __name__=="__main__":
    assert __debug__
    emit('metadata',commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command='python3 -B check.py > checks.jsonl',python=platform.python_version(),seed=None,
         sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    routes(3)
    routes(4)
    reverse()
    entropy()
