"""Deterministic small replays of the two extraction arguments."""
import itertools
from math import comb
from fractions import Fraction as Q
import functools
from collections import Counter
import json

def tower(r):
    if r==1:return lambda a,b:a&b
    h=r//2
    mul=tower(h)
    def trace(a):
        s=0
        for _ in range(h):
            s^=a
            a=mul(a,a)
        assert s in (0,1)
        return s
    c=next(1<<j for j in range(h) if trace(1<<j))
    mask=(1<<h)-1
    @functools.lru_cache(maxsize=65536)
    def product(a,b):
        u,v=a&mask,a>>h
        x,y=b&mask,b>>h
        z=mul(v,y)
        return (mul(u,x)^mul(c,z))|((mul(u,y)^mul(v,x)^z)<<h)
    return product

def test_fields():
    for r in (1,2,4,8):
        F=tower(r)
        q=1<<r
        for x in range(q):
            a=[F(x,y) for y in range(q)]
            if x:assert len(set(a))==q and a[1]==x
            else:assert set(a)=={0}
            for y in range(q):
                assert a[y]==F(y,x)
                for k in range(r):
                    z=1<<k
                    assert F(x,y^z)==a[y]^a[z]
                    assert F(a[y],z)==F(x,F(y,z))
        print(json.dumps(dict(kind="binary fields",degree=r,products=q*q,triples=q*q*r)))
def onebit():
    for r,q in ((2,4),(4,6),(4,7)):
        F=tower(r)
        count=1<<r
        def value(x,a):
            v=0
            for _ in range((q+r-1)//r):
                v=F(a,v)^(x&(count-1))
                x>>=r
            return v
        def bit(x,a,b):
            return (value(x,a)&b).bit_count()%2
        maxratio=Q(0)
        pairs=0
        for a,b in itertools.product(range(count),repeat=2):
            rows=[bit(x,a,b) for x in range(1<<q)]
            assert all(rows[x^(1<<k)]==rows[x]^rows[1<<k] for k in range(q) for x in range(1<<q))
        for x in range(1<<q):
            for y in range(x):
                a=sum(value(x,i)==value(y,i) for i in range(count))
                assert a<=(q-1)//r
                maxratio=max(maxratio,Q(a,count))
                pairs+=1
        print(json.dumps(dict(kind="one bit",degree=r,input=q,rows=count*count,pairs=pairs,max_collision=str(maxratio))))
def tier(s,num):
    w=4*s*s
    sets=[]
    def expect(i,chosen):
        n=w-i
        t=s-len(chosen)
        assert 0<=t<=n
        a=0
        for prev in sets:
            u=len(prev&chosen)
            v=sum(x>=i for x in prev)
            a+=sum((1<<(u+j))*comb(v,j)*comb(n-v,t-j) for j in range(min(t,v)+1))
        return Q(a,comb(n,t))
    for j in range(num):
        chosen=set()
        old=expect(0,chosen)
        assert old<=2*j
        for i in range(w):
            if len(chosen)==s:break
            yes=expect(i+1,chosen|{i})
            rem=s-len(chosen)
            if w-i>rem:
                no=expect(i+1,chosen)
                assert old==(rem*yes+(w-i-rem)*no)/(w-i)
                if no<yes:
                    old=no
                    continue
            assert yes<=old
            chosen.add(i)
            old=yes
        assert len(chosen)==s
        sets.append(chosen)
    return sets
def design(r,l):
    s=r*2
    h=l
    sets=[]
    base=0
    while h:
        for x in tier(s,(h+1)//2):
            sets.append({j+base for j in x})
        base+=4*s*s
        h//=2
    assert len(sets)==l
    a=[sum(1<<len(x&y) for y in sets[:i]) for i,x in enumerate(sets)]
    assert max(a)<=l
    return base,max(a)
def linrank(rows):
    basis={}
    for x in rows:
        while x:
            t=x.bit_length()-1
            if t not in basis:
                basis[t]=x
                break
            x^=basis[t]
    return len(basis)
def completion():
    sizes=Counter()
    for q,l in ((2,2),(3,2),(4,3)):
        for rows in itertools.product(range(1<<q),repeat=l):
            b=linrank(rows)
            sizes[b]+=1
            if b<l:rows=[1<<i for i in range(l)]
            else:rows=list(rows)
            for i in range(q):
                z=1<<i
                if linrank(rows+[z])>len(rows):rows.append(z)
            seen={tuple((x&k).bit_count()%2 for k in rows) for x in range(1<<q)}
            assert len(rows)==q and len(seen)==1<<q
    print(json.dumps(dict(kind="rank completion",initial=sizes)))
def normalize():
    # Physical words of two disjoint four-gate blocks, simultaneous wire action.
    n=4
    alphabet=[(a,b,t) for t in range(n) for a,b in itertools.combinations(range(n),2) if t not in (a,b)]
    def rename(W,p):
        return tuple((min(p[a],p[b]),max(p[a],p[b]),p[t]) for a,b,t in W)
    def product(W):
        out=[]
        for x in range(1<<n):
            for a,b,t in W[::-1]:
                if (x>>a)&(x>>b)&1:x^=1<<t
            out.append(x)
        return tuple(out)
    classes={}
    for W in itertools.product(alphabet,repeat=4):
        classes.setdefault(product(W),[]).append(W)
    profile={}
    for i,Y in classes.items():
        p=tuple(any(((u^v)>>j)&1 for u,v in enumerate(i)) for j in range(n))
        if p not in profile or len(profile[p])<len(Y):
            profile[p]=Y
    # Two distinct bits of profile suffice to name all four wires.
    a=profile[False,False,True,True]
    b=profile[False,True,False,True]
    cases=0
    pairs=Counter()
    for A in a:
        for B in b:
            for perm in itertools.permutations(range(4)):
                Y=rename(A+B,perm)
                z=[product(Y[:4]),product(Y[4:])]
                names=[tuple(any(((u^v)>>i)&1 for u,v in enumerate(w)) for w in z) for i in range(n)]
                assert len(set(names))==n
                to=tuple(sorted(names).index(k) for k in names)
                x=rename(Y,to)
                assert x==A+B
                rank=a.index(x[:4])+len(a)*b.index(x[4:])
                pairs[to,rank]+=1
                cases+=1
    assert set(pairs.values())=={1} and cases==24*len(a)*len(b)
    print(json.dumps(dict(kind="normalization",n=n,alphabet=len(alphabet),permutations=24,
                          sizes=[len(a),len(b)],ranks=cases)))
def moment():
    mul=tower(2)
    def ev(coeff,z):
        x=0
        for a in coeff:x=mul(x,z)^a
        return x
    for k in (2,4):
        table=list(itertools.product(range(4),repeat=k))
        for args in itertools.combinations(range(4),k):
            assert len({tuple(ev(c,t) for t in args) for c in table})==len(table)
        trials=0
        for v in itertools.product(range(1,5),repeat=4):
            w=[Q(x,16) for x in v]
            a=Q(1,4)
            m=sum((sum(p for p,z in zip(w,range(4)) if ev(c,z)==0)-sum(w)*a)**k for c in table)/len(table)
            assert m<=k**k*(a*max(w))**(k//2)
            trials+=1
        print(json.dumps(dict(kind="moment",independence=k,field=4,distributions=trials)))
def main():
    test_fields()
    onebit()
    completion()
    for r,l in [(1,8),(2,31),(4,64),(8,73)]:
        base,w=design(r,l)
        print(json.dumps(dict(kind="weak design",length=l,degree=r,pool=base,max_advice=w)))
    normalize()
    moment()
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    main()

