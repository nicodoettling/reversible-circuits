"""Small checks of guarded zero-preserving formulas and reversal."""
from itertools import permutations
from collections import Counter
import json
from masks import value,ident,toff,inverse

# Formula syntax. Negative integers are constants false (-1) and true (-2).
def lower(f):
    if type(f)==int:
        return (int(f==-2),None if f<0 else f)
    op,a,b=f
    c,x=lower(a)
    d,y=lower(b)
    def add(x,y):
        if x is None: return y
        if y is None: return x
        return ('+',x,y)
    if op=='+':
        return c^d,add(x,y)
    assert op=='*'
    z=None if x is None or y is None else ('*',x,y)
    return c*d,add(z,add(y if c else None,x if d else None))

def implement(f,i,j):
    if f is None: return ()
    if type(f)==int:
        return (toff(6,i,f,j),)
    op,x,y=f
    if op=='+':
        return implement(x,i,j)+implement(y,i,j)
    k=next(t for t in (3,4,5) if t!=i and t!=j)
    return (implement(x,i,k)+implement(y,k,j))*2

def decision(table,m):
    if m==0: return -1-(table&1)
    a=decision(table,m-1)
    b=decision(table>>(1<<(m-1)),m-1)
    return ('+',a,('*',m-1,('+',a,b)))

peak=0
for table in range(256):
    b,f=lower(decision(table,3))
    assert b==table&1
    w=implement(f,3,4)
    peak=max(peak,len(w))
    perm=value(w,ident(6))
    for x,z in enumerate(perm):
        change=((x>>3)&1) & ((table>>(x&7))^b)
        assert z==x^(change<<4)
print(json.dumps(dict(case='guarded_formula',tables=256,states=64,peak=peak)))

for n in [3,4]:
    I=tuple(range(n))
    pairs=list(permutations(I,2))
    support=list(permutations(I))+[I,I[::-1]]*2
    P=len(pairs)
    m=len(support)
    def act(a,w): return tuple(w[x] for x in a)
    K=[Counter(act(a,w) for w in support) for a in pairs]
    for i,x in enumerate(pairs):
        for j,y in enumerate(pairs):
            val=sum(K[i][z]*K[j][z] for z in pairs)
            assert val==sum(act(act(x,w),inverse(v))==y for w in support for v in support)
            loss=sum(abs(k[z]*P-m) for z in pairs for k in (K[i],K[j]))
            assert 2*P*val >= 2*m*m-m*loss
    print(json.dumps(dict(case='reversal',degree=n,ordered_entry_checks=P*P)))
