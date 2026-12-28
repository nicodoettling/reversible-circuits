"""Assemble the five-wire residual identities by explicit commutator calculations.

All equality chains are expanded again and checked as literal fixed-length paths.
"""
import json
import itertools
import sys
import pathlib
import proof_paths as pf
from proof_paths import rows,gates,number,truth,inputs,unpack
from classify import words,trace
from assemble import basic,swaps,turn,join,transport,pack,small

def w(digits):
    a=digits.replace(" ","")
    assert len(a)%3==0
    return tuple(number[tuple(map(int,a[i:i+3]))] for i in range(0,len(a),3))
def show(a):
    return " ".join("".join(map(str,gates[x])) for x in a)
def invert(a):
    return a[::-1]
def rename(path,p):
    def item(z):
        i,j,t=map(p.__getitem__,gates[z])
        return number[min(i,j),max(i,j),t]
    return [tuple(map(item,a)) for a in path]
def embed(left,path,right):
    return [left+t+right for t in path]
class Script(list):
    def __init__(self,a):
        super().__init__([a])
    @property
    def now(self):return self[-1]
    def step(self,a):
        assert small(self.now,a) and truth(self.now)==truth(a),(show(self.now),show(a))
        self.append(a)
    def use(self,p,i=0):
        before=self.now
        j=i+len(p[0])
        assert before[i:j]==p[0],(i,show(before),show(p[0]))
        self.extend(embed(before[:i],p[1:],before[j:]))
    def swap(self,a):
        self.use(swaps(self.now,a))
    def move(self,piece,to):
        u=self.now
        matches=[j for j in range(len(u)+1) if u[j:j+len(piece)]==piece]
        assert len(matches)==1
        self.use([piece,to],matches[0])
    def done(self,a):
        assert self.now==a,(show(self.now),show(a))
        return list(self)
def central(path,r,s):
    # Transport a five-by-five proof across permutations of commuting letters.
    return join(swaps(r,path[0]),path,swaps(path[-1],s))
def check(k,p):
    assert all(small(a,b) for a,b in itertools.pairwise(p))
    assert all(truth(t)==truth(p[0]) for t in p)
    if len(p[0])%2:
        size,loss=pf.check(p,5)
    else:
        size,loss=pf.check([a+w("120") for a in p],5)
    print(json.dumps(dict(relation=k,width=6,start=show(p[0]),end=show(p[-1]),
                          peak=max(map(len,p)),nodes=len(p),literal_moves=size,drop=loss)),flush=True)
def source(path):
    given={}
    for l in open("macros.in"):
        j,m,t,x,y=l.split()
        given[int(j)]=(w(x),w(y))
    ans={}
    for line in open(path):
        j,*nums=map(int,line.split())
        p=basic([unpack(z) for z in nums])
        assert (p[0],p[-1])==given[j]
        assert max(map(len,p))<=9
        check("piece"+str(j),p)
        ans[j]=p
    assert len(ans)==len(given)
    return ans
def first(p,j):
    # The five letters u v h v u of the middle conjugate are moved separately.
    W=p[j][0][:-1]
    g=w("041")
    r=w("450 045 451 045 450")
    a=Script(W+g)
    a.step(W+r)
    for i,k in enumerate([1,0,2,0,1]):
        a.use(p[j+k],i)
    a.step(g+W)
    return a.done(g+W)
def second(p):
    # Split the difference on controls 3 and 4 through an additional wire.
    A=w("130 140")
    b=w("021 342 021")
    U=w("350 450")
    V=w("135 145")
    P=U+V+U+V
    table=[t[:-1] for t in p[1]]
    assert all(t[-1:]==w("120") for t in p[1])
    a=Script(A+b)
    a.use(table)
    for j,k in enumerate([3,2,3,2]):a.use(p[k],6-2*j)
    a.use(table[::-1],3)
    return a.done(b+A)
def comm(p,first0):
    # Commute H = (041 230 041)(140 231 140) with X = 142.
    B,C,U,Y,X,D,u,v=map(w,["041","140","230","231","142","345","250","251"])
    H=B+U+B+C+Y+C
    ans=Script(H)
    ans.step(U+U+B+U+B+C+Y+C)
    ans.step(U+U+B+U+B+C+Y+C+Y+Y)
    ans.step(U+v+D+v+D+C+Y+C+Y+Y)
    ans.step(U+v+D+v+D+u+D+u+D+Y)
    ans.step(U+v+u+D+v+D+D+u+D+Y)
    ans.step(U+v+u+D+v+u+D+Y)
    ans.swap(U+u+v+D+u+v+D+Y)
    ans.step(U+u+v+D+u+D+D+v+D+Y)
    ans.step(U+u+D+u+D+v+D+v+D+Y)
    ans.swap(U+u+D+u+D+v+D+v+Y+D)
    A0=U+u+D+u
    A1=v+D+v+Y
    # Change the helper of the first relation by renaming.
    t=rename(first0,[1,2,5,3,4,0])
    t=central(t,A1+X,X+A1)
    b=Script(H+X)
    b.use(ans)
    b.swap(A0+D+A1+X+D)
    b.use(t,5)
    b.swap(A0+X+D+A1+D)
    b.use(p[10])
    b.use(ans[::-1],1)
    return b.done(X+H)
def third(p,first0,second0):
    A,B,C,D,E,B1=map(w,["120","031","140","021","342","041"])
    X,Y,U,X1=map(w,["042","231","230","142"])
    P=D+E+D
    Q=A+E+A
    S=B1+C
    R=S[::-1]
    W=S+Y+R
    H=B1+U+B1+C+Y+C
    # X' W X' W E = X' U X' U E.
    c=comm(p,first0)
    check("commutator H",c)
    a=Script(S+P+R)
    a.step(S+P+E+E+R)
    a.step(S+X+Y+X+Y+E+R)
    a.swap(S+X+Y+X+Y+R+E)
    a.step(X1+S+Y+X+Y+R+E)
    a.step(X1+S+Y+R+S+X+Y+R+E)
    a.step(X1+W+X1+W+E)
    a.use(p[0],1)
    a.use(c,2)
    a.step(X1+U+X1+U+U+H+W+E)
    a.use(p[0][::-1],4)
    # X' U X' U W W E, cancel the adjacent inverse copies of W.
    for j in range(5,0,-1):
        a.step(X1+U+X1+U+W[:j-1]+W[:j-1][::-1]+E)
    a.step(A+E+A+E+E)
    a.step(Q)
    check("swap on control 4",a)
    b=Script(B+C+P+C+B)
    b.step(B+B1+B1+C+P+C+B)
    b.step(B+B1+B1+C+P+C+B1+B1+B)
    b.use(a,2)
    b.use(rename(second0,[1,0,2,3,4,5]))
    b.step(Q+B+B)
    b.step(Q)
    return b.done(Q)
def last2(first0,third0):
    A,B,C,D,E=map(w,["120","031","140","021","342"])
    P=D+E+D
    Q=A+E+A
    a=Script(B+C+P)
    a.step(B+C+P+C+C)
    a.step(B+C+P+C+B+B+C)
    a.use(third0)
    a=a.done(Q+B+C)
    v=rename(first0,[1,0,2,3,4,5])
    v=central(v,B+P+C,C+P+B)
    # B C P = P C B since P B = B P and (P B) C = C (P B).
    t=Script(B+C+P)
    # B C P -> B C P B B -> B B P C B -> P C B.
    t.step(B+C+P+B+B)
    t.use(v[::-1],1)
    t.step(P+C+B)
    b=Script(B+C+B+C+D)
    b.step(B+C+B+C+D+E+E)
    b.step(B+C+B+C+P+D+E)
    b.use(t,2)
    b.use(third0)
    b=b.done(Q+D+E)
    return a,b

def main(folder,out):
    base=pathlib.Path(folder)
    jobs=list(rows(base/"relators.jsonl"))
    pieces=source(base/"macros.paths")
    p1=first(pieces,4)
    p2=first(pieces,7)
    p3=second(pieces)
    p4=third(pieces,p1,p3)
    p5,p6=last2(p1,p4)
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

