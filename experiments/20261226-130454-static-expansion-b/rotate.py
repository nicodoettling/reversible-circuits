"""Literal short-block multiplication, two involutions, local product counts and affine refill comparison."""
from collections import Counter
import itertools
import json


def all_words(m):
    return [k for k in itertools.product(range(m),repeat=4)]


def fields(x,u,s,v,m):
    return (x,u,(s*s+1)%m,s,0,v,0,0)


def rot(b,j):
    k=(2*j)%8
    return b[k:]+b[:k]


def add(x,y,m):
    return tuple((a+b)%m for a,b in zip(x,y))


def neg(x,m):
    return tuple((-a)%m for a in x)


def step(z,b,m):
    w,j=z
    return add(b,rot(w,1),m),(j+1)%4


def inv(z,b,m):
    w,j=z
    return rot(add(w,neg(b,m),m),-1),(j-1)%4


def flip(z,b,m):
    w,j=z
    for _ in range(j):
        z=inv(z,b,m)
    w,j0=z
    assert j0==0
    z=(neg(w,m),0)
    for _ in range(3-j):
        z=step(z,b,m)
    return z


def check(m):
    labels=[fields(*v,m) for v in all_words(m)]
    assert len(set(labels))==m**4
    states=itertools.product(range(m),repeat=8)
    if m>2:
        states=itertools.islice(states,0,None,37)
    tested=0
    for w in states:
        for j in range(4):
            for b in labels:
                z=(w,j)
                y=step(z,b,m)
                other=lambda z:step(flip(z,b,m),b,m)
                assert inv(y,b,m)==z
                assert flip(flip(z,b,m),b,m)==z
                assert other(other(z))==z
                assert other(flip(z,b,m))==y
                tested+=1
    print(json.dumps(dict(test="two_involutions",size=m,cases=tested,
                          stride=1 if m==2 else 37,labels=len(labels))))
    if m==2:
        hist=Counter()
        for w in itertools.product(labels,repeat=4):
            z=((0,)*8,0)
            for x in reversed(w):
                z=step(z,x,m)
            hist[z]+=1
        assert len(hist)==m**8 and set(hist.values())=={m**8}
        print(json.dumps(dict(test="four_blocks",words=sum(hist.values()),products=len(hist),per=m**8)))


if __name__=="__main__":
    for m in (2,3):
        check(m)
