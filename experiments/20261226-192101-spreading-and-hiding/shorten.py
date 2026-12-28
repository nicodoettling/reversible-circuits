"""Tighter reserve using two guarded conjugations instead of a moving ten-letter word."""
import sys
import pathlib
import json
from compose import w,Script,basic,central,truth,rename,check,first,second,source
from proof_paths import rows,unpack
import proof_paths as pf
from classify import words
from assemble import turn,small,pack
import itertools

def guarded(folder):
    # A two-gate linear transformation exchanges the two read/target roles on guard 4.
    A,C,D,E,B1=map(w,["120","140","021","342","041"])
    P=D+E+D
    Q=A+E+A
    S=B1+C
    reverse=[1,0,2,3,4,5]
    with open(folder/"nested.paths") as f:
        _,*nums=map(int,f.readline().split())
    p=basic([unpack(z) for z in nums])
    assert p[0]==P+E and p[-1]==w("451042235042235451042235042235")
    assert max(map(len,p))<=10
    check("nested",p)
    a=Script(S+P)
    a.step(S+P+E+E)
    a.use(p,2)
    a.swap(S+p[-1]+E)
    for i,x in enumerate(p[-1]+E):
        y=rename([(x,)],reverse)[0]
        a.use([S+(x,),y+S],i)
    a.use(rename(p[::-1],reverse))
    a.step(Q+S)
    return a.done(Q+S)

def short(first0,second0,j):
    A,B,C,D,E,J=map(w,["120","031","140","021","342","041"])
    P=D+E+D
    Q=A+E+A
    t=rename(second0,[1,0,2,3,4,5])
    a=Script(B+C+P)
    a.step(B+J+J+C+P)
    a.use(j,2)
    a.use(t)
    a.step(Q+B+C)
    q=rename(first0,[1,0,2,3,4,5])
    q=central(q,B+P+C,C+P+B)
    b=Script(B+C+B+C+D)
    b.step(B+C+B+C+D+E+E)
    b.step(B+C+B+C+P+D+E)
    b.step(B+C+B+C+P+B+B+D+E)
    b.use(q[::-1],3)
    b.step(B+C+P+C+B+D+E)
    b.step(B+J+J+C+P+C+B+D+E)
    b.use(j,2)
    b.step(B+J+Q+J+B+D+E)
    b.use(t)
    b.step(Q+B+B+D+E)
    b.step(Q+D+E)
    return a.done(Q+B+C),b.done(Q+D+E)

def main(folder,out):
    base=pathlib.Path(folder)
    jobs=list(rows(base/"relators.jsonl"))
    pieces=source(base/"macros.paths")
    p1=first(pieces,4)
    p2=first(pieces,7)
    p3=second(pieces)
    g=guarded(base)
    check("cross",g)
    p5,p6=short(p1,p3,g)
    q={14677:(2,p1[::-1]),24946:(2,p1[::-1]),37912:(0,p3),37945:(0,p3),41072:(1,p6),43092:(1,p5),46751:(1,p2[::-1])}
    with open(out,"w") as f:
        for i,(c,p) in q.items():
            n,r=jobs[i-1]
            a,b=words(r,c)
            q1=central(p,a,b)
            check(i,q1)
            for k in range(5):
                d=(k-c+2)%5-2
                t=turn(q1,d,r,k)
                assert all(small(a,b) for a,b in itertools.pairwise(t))
                pf.check(t,n)
                print(i,k,n,*map(pack,t),file=f)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    main(*sys.argv[1:])

