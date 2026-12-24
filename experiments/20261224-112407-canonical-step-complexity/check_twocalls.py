"""Exact checks with a mark-dependent first attempt."""
from fractions import Fraction as F
import itertools as it
import json
from check_selector import mm, dot, square, heat, avg


def check(layers,b,k,r):
    n=len(layers[0])
    w=len(layers)
    eye=heat(tuple(range(n)))
    rows=[heat(x) for x in layers]
    A=[avg([eye,R]) for R in rows]
    K=avg(A)
    paths=[eye]
    for _ in range(max(r*b+1, 2*k*b)):
        paths.append(mm(paths[-1],K))
    # A test whose score depends nontrivially on the displayed mark.
    test=lambda x,i:tuple(F(int((y-i)%n==x)) for y in range(n))
    masses=[[[F() for _ in range(n)] for _ in range(n)] for _ in A]
    d=[F()]*r
    gap=0
    score=0
    g=1+F(1,k)
    for i,op in enumerate(A):
        init=[eye]+[mm(op,L) for L in paths[:r*b+1]]
        for x in range(n):
            t=test(x,i)
            trial=tuple(dot(row,t) for row in paths[r*b])
            gap+=(trial[x]-dot(rows[i][x],trial))/(n*w)
            prev=dot(op[x],trial)**2
            for j in range(1,r+1):
                f=tuple(dot(row,t) for row in paths[(r-j)*b+1])
                cur=dot(init[j*b][x],square(f))
                d[j-1]+=(cur-prev)/(n*w)
                prev=cur
            for j in range(k+1,r+1):
                m=[dot(row,tuple(dot(y,t) for y in paths[(r-j)*b+1]))
                   for row in paths[b]]
                f=tuple(dot(y,t) for y in paths[(r-j)*b+1])
                h=[dot(row,square(f))-a*a for row,a in zip(paths[b],m)]
                if j==k+1:
                    start=eye[x]
                    walk=init[k*b]
                else:
                    start=init[(j-k-1)*b][x]
                    walk=paths[k*b]
                # Each side gives exactly the original B mixture, given x,i.
                assert mm(mm((start,),walk),paths[(r-j+1)*b+1])[0]==init[r*b+1][x]
                for u,v in it.product(range(n),repeat=2):
                    mass=sum(start[z]*walk[z][u]*walk[z][v] for z in range(n))/(n*w)
                    if j==k+1:
                        masses[i][u][v]+=mass
                    delta=m[u]-m[v]
                    score+=g**(k-j)/k*mass*(delta**2-F(k,2)*(h[u]+h[v]))
    for u,v in it.product(range(n),repeat=2):
        assert sum(m[u][v] for m in masses)<=w*paths[2*k*b][u][v]/n
    assert min(d)>=0 and d[0]>=gap**2/4
    expected=sum(g**(k-j)/k*(2*sum(d[j-k-1:j-1])-k*d[j-1])
                 for j in range(k+1,r+1))
    assert score==expected and score>=gap**2/(4*k)-g**(k-r)/4
    assert g**(k-r)+sum(g**(k-j)/k for j in range(k+1,r+1))==1
    print(json.dumps(dict(case="marked",alphabet=n,w=w,k=k,b=b,r=r,
                          gap=str(gap),gain=str(score)),sort_keys=True))


def response():
    for k in [1,2,8,16]:
        H=1+F(k,8)
        trials=0
        for a,b,c in it.product([F(i,8) for i in range(9)],repeat=3):
            m=(a,b)
            V=a*(1-a)+b*(1-b)
            L=(a-b)**2-k*V/2
            W=(a-b)*(c-(a+b)/2)
            es=sum((-1)**(x+y)*m[x]*(c if y==0 else (a+b)/2)/4
                   for x,y in it.product(range(2),repeat=2))
            assert es==W/4
            for label in range(2):
                p=m[label]
                excess=max(F(),c-H*p)+max(F(),1-c-H*(1-p))
                assert (-1)**label*W>=L/4-excess
                trials+=1
        print(json.dumps(dict(case="single score",k=k,trials=trials),sort_keys=True))


if __name__=="__main__":
    check([[0,0,1,1],[0,1,1,0]],2,2,7)
    check([[0,0,1,1],[0,1,2,3]],3,3,7)
    check([[0,1,2]],1,2,6)
    check([[0,0],[0,1],[0,1]],1,2,18)
    response()
