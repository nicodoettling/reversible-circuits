"""Exact single-query prototype for the replacement mask, no external packages."""
from itertools import product
from masks import ident,toff,value
import json


def synth(rows,pivot):
    """Emit a word for an invertible binary matrix on all other wires."""
    a=list(rows)
    d=len(a)
    others=[i for i in range(d+1) if i!=pivot]
    word=[]
    def add(i,j):
        a[j]^=a[i]
        word.append(toff(d+1,pivot,others[i],others[j]))
    for j in range(d):
        i=next((i for i in range(j,d) if (a[i]>>j)&1),None)
        if i is None:
            return None
        if i!=j:
            add(i,j)
            add(j,i)
            add(i,j)
        for i in range(d):
            if i!=j and (a[i]>>j)&1:
                add(j,i)
    assert a==[1<<i for i in range(d)]
    assert len(word)<=d*(d+2)
    return word


def matrix_check(d):
    n=d+1
    e=ident(n)
    num=0
    longest=0
    for p in range(n):
        S=[x for x in e if (x>>p)&1 and x.bit_count()>=2]
        tally={x:{z:0 for z in S} for x in S}
        others=[i for i in range(n) if i!=p]
        for rows in product(range(1<<d),repeat=d):
            w=synth(rows,p)
            if w is None:
                continue
            num+=1
            longest=max(longest,len(w))
            perm=value(w,e)
            for x in e:
                if x>>p&1:
                    y=sum(((x>>i)&1)<<j for j,i in enumerate(others))
                    ans=(1<<p)+sum(((r&y).bit_count()%2)<<i for r,i in zip(rows,others))
                    if x in tally:
                        tally[x][ans]+=1
                else:
                    ans=x
                assert ans==perm[x]
        assert len({k for m in tally.values() for k in m.values()})==1
    assert num==n*(6 if d==2 else 168)
    print(json.dumps(dict(case='controlled_gl',n=n,matrix_pivot_pairs=num,max_gates=longest)))


def max_distance(n,r):
    m=(1<<(n-1))-1
    S=[x for x in ident(n) if x.bit_count()>=2]
    taps=[tuple(j for j,x in enumerate(S) if (x>>i)&1) for i in range(n)]
    def tv(x,y):
        return sum(abs(a-b) for a,b in zip(x,y))//2
    for rev in [False,True]:
        rows=[]
        for x in S:
            v=[int(x==y) for y in S]
            for _ in range(r):
                for tap in (reversed(taps) if rev else taps):
                    z=sum(v[j] for j in tap)
                    v=[a*m for a in v]
                    for j in tap:
                        v[j]=z
            rows.append(v)
        den=m**(r*n)
        assert all(sum(a)==den for a in rows)
        assert all(sum(a)==den for a in zip(*rows))
        num=max(tv(a,b) for i,a in enumerate(rows) for b in rows[:i])
        assert (num<<r)<=den
        print(json.dumps(dict(case='sweep',n=n,r=r,reverse=rev,diameter=num/den,
                              num=num,den=den)))


for d in [2,3]:
    matrix_check(d)
for n in range(3,8):
    for r in (1,2):
        max_distance(n,r)
