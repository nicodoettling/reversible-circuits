"""Direct checks of the controlled swaps and parity projection."""
import itertools as it
import json
from functools import lru_cache


def log(**fields):
    print(json.dumps(fields,sort_keys=True))


def gate(i,j,k):
    return (*sorted((i,j)),k)


def run(w,x):
    for i,j,t in reversed(w):
        x^=((x>>i)&(x>>j)&1)<<t
    return x


@lru_cache(maxsize=None)
def image(w):
    return tuple(run(w,x) for x in range(128))


def S(i,j):
    a=gate(0,i+2,j+2)
    b=gate(0,j+2,i+2)
    return [a,b,a]


def g(i):
    return gate(0,1,i+2)


def switch(i,j,a):
    return i if j==a else j if i==a else a


def allgates():
    moves=0
    for i,j in it.permutations(range(5),2):
        s=S(i,j)
        for a in range(5):
            expected=[g(switch(i,j,a))]+s
            assert image(tuple(s+[g(a)]))==image(tuple(expected))
            moves+=1
        for x in range(128):
            y=run(s,x)
            flip=(x&1) and ((x>>(2+i))^(x>>(2+j)))&1
            assert y==x^(flip*((1<<(2+i))+(1<<(2+j))))
    log(case="slides",moves=moves,word_inputs=128)


def edit(w,i,lhs,rhs):
    assert len(lhs)==len(rhs) and w[i:i+len(lhs)]==lhs
    j=min(i,len(w)-4)
    before=image(tuple(w[j:j+4]))
    w[i:i+len(lhs)]=rhs
    assert image(tuple(w[j:j+4]))==before


def collapse(program):
    U=sum((S(i,j) for i,j in program),[])
    w=U+[g(0)]+U[::-1]+[g(2)]*2
    m=len(w)
    start=image(tuple(w))
    a=steps=0
    for r in reversed(range(len(program))):
        i,j=program[r]
        b=switch(i,j,a)
        edit(w,3*r,S(i,j)+[g(a)],[g(b)]+S(i,j))
        a=b
        steps+=1
    for t in range(len(U)):
        mid=len(U)-t
        assert w[mid]==w[mid+1]
        for x in range(mid,m-2-2*t):
            p,q,u=w[x:x+3]
            edit(w,x,[p,q,u],[u,p,q])
            steps+=1
        i=m-2-2*t
        edit(w,i,w[i:i+2],[g(2)]*2)
        steps+=1
    assert w==[g(a)]+[g(2)]*(m-1) and image(tuple(w))==start
    assert steps<=2*m*m
    return a,steps


def checks():
    for k in (1,2,4,8):
        tot=0
        for bits in it.product(range(2),repeat=k):
            p=[(0,1) if b else (2,3) for b in bits]
            a,steps=collapse(p)
            assert a==sum(bits)%2
            tot+=steps
        log(case="parity",bits=k,count=2**k,steps=tot)


def compose(a,b):
    return tuple(a[j] for j in b)


def inv(a):
    return tuple(a.index(j) for j in range(len(a)))


def trans(a):
    return tuple(switch(*a,j) for j in range(5))


def program(c):
    return [(c[0],x) for x in c[1:][::-1]]


def value(c):
    v=tuple(range(5))
    for a in c:
        v=compose(v,trans(a))
    return v


def group():
    p=(0,1,2,3,4)
    q=(0,1,3,4,2)
    target=(0,4,1,3,2)
    assert value(program(p)+program(q)+program(p)[::-1]+program(q)[::-1])==value(program(target))
    cases=0
    for g_ in it.permutations(range(5)):
        rename=lambda a:tuple(g_[i] for i in a)
        for x,y in it.product(range(2),repeat=2):
            a=program(rename(p)) if x else [(0,1)]*4
            b=program(rename(q)) if y else [(2,3)]*4
            h=a+b+a[::-1]+b[::-1]
            assert value(h)==(value(program(rename(target))) if x*y else tuple(range(5)))
            cases+=1
    log(case="commutators",cases=cases)
    for x,y in it.product(range(2),repeat=2):
        g_=(0,3,4,2,1)
        rename=lambda a:tuple(g_[i] for i in a)
        a=program(rename(p)) if x else [(0,1)]*4
        b=program(rename(q)) if y else [(2,3)]*4
        bit,steps=collapse(a+b+a[::-1]+b[::-1])
        assert bit==x*y
        log(case="AND",x=x,y=y,steps=steps)


if __name__=="__main__":
    allgates()
    checks()
    group()
