"""Exact controls for quantitative projection and source transfer."""
from itertools import product
from fractions import Fraction as Q
from math import comb
from check_step import emit, extensions
from check_majority import stats


def guarded(p,az,aw):
    # Systems with two maximal elements, one after a prefix of the main chain.
    def side(b,k,base):
        z=[(b,base+i,base+10+i) for i in range(p-1)]
        return z+[(b+1,base+k-1 if k else base+9,base+19)]
    P=side(0,az,40)
    Q0=side(2,aw,80)
    x,y,S,G,g1,g2=[(a,b,120+i) for i,(a,b) in enumerate(
        [(1,0),(3,2),(0,2),(1,3),(1,0),(3,2)])]
    U=P+Q0
    controls=sorted(set(a for v in U for a in v[:2])-{0})
    guards=[(0,t,700+i) for i,t in enumerate(controls+[900+j for j in range(4*p-len(controls))])]
    d=[G,g1,g2,S]+U+guards
    jc=[(v[2],200+i+1,200+i) for i,v in enumerate(d)]
    last=200+len(d)
    R=jc+[(300,400,last),(x[2],y[2],400),(400,500,600)]
    a=[x,S,y,G,g1,g2]+guards+U+R
    b=[y,S,x,G,g1,g2]+guards+U+R
    c=U+[S,x,y,G,g1,g2]+guards+R
    A,h0=stats(a,x,y)
    B,h1=stats(b,x,y)
    assert h0[:3]==[A,0,-A] and not any(h0[3:])
    assert A==B and h1==[-i for i in h0]
    C,h2=stats(c,x,y)
    X,Y=[Q(extensions(w),extensions(w[:-1])) for w in (P,Q0)]
    D=2*X*Y+Q(3,2)*(X+Y)+Q(6*p,2*(2*p-1))
    e=[0]*len(c)
    z=C*(X-Y)/(2*D)
    e[2*p],e[2*p+2]=z,-z
    assert h2==e
    completion=extensions([G,g1,g2]+guards+R)
    assert C==completion*comb(2*p,p)*extensions(P[:-1])*extensions(Q0[:-1])*D
    return (X>Y)-(X<Y)


def channel():
    for m in (2,3):
        n=1<<m
        # The two laws have collisions, unequal masses, TV strictly below one.
        g1=[Q(1,n)]*n
        g0=[Q(2,n) if i%2==0 else Q(0) for i in range(n)]
        g1[0]+=g1[-1]
        g1[-1]=0
        delta=sum(abs(x-y) for x,y in zip(g1,g0))/2
        scale=Q(1,1<<35)
        probabilities=[Q(1,2)+scale*(a-b) for a,b in zip(g1,g0)]
        for i in range(n):
            assert sum(g1[j]*g0[k]*(Q(1,2)+scale*((i==j)-(i==k)))
                       for j,k in product(range(n),repeat=2))==probabilities[i]
        opt=0
        for sign in product((-1,1),repeat=n):
            test=sum((x-y)*int(s>0) for x,y,s in zip(g1,g0,sign))
            adv=sum((q-Q(1,2))*s for q,s in zip(probabilities,sign))/n
            assert adv==2*scale*test/n
            opt=max(opt,adv)
        assert opt==2*scale*delta/n
        emit("channel advantage",bits=m,predictors=1<<n,tv=str(delta),scale=str(scale))


def polynomial():
    tests=0
    for a,b in ((1,1),(3,4),(1,100),(3,245),(1,720)):
        v=Q(a,b)
        for t,degree in product((Q(2,3),Q(1),Q(6,5),Q(3,2)),(10,30,70)):
            center=v*t
            poly=sum((1-v/(2*center))**i for i in range(degree))/(2*center)
            assert abs(1-v*poly)<=Q(3,4)**degree
            tests+=1
    emit("coarse inverse",evaluations=tests)



def onekernel(l):
    # Native clipping convention. Freeze a suffix of length four.
    M=l+4
    denom=24*(M-3)
    J=[]
    for i in range(l):
        x=[0]*l
        x[i]=denom
        for r in range(M-3):
            block=range(r,min(l,r+4))
            if i in block:
                x[i]-=12
                for j in block:
                    x[j]+=12//len(block)
        J.append(x)
    assert all(sum(x)==denom for x in J) and list(map(list,zip(*J)))==J
    return J,denom


def scale_test(l,k):
    J,d=onekernel(l)
    lag=k*l**3
    x=[0]*l
    x[-3],x[-1]=1,-1
    y=x
    def coeff(v):
        return v[0]-v[2]
    values=[]
    for t in range(2*lag+2):
        if t in (lag,2*lag,2*lag+1):
            values.append(Q(coeff(y),d**t))
        y=[sum(a*b for a,b in zip(z,y)) for z in J]
    r=values[2]/values[1]
    # Check relative error by intervals to avoid powering huge rational data.
    den=1<<180
    rlo=(r*den).__floor__()
    lo=values[1]/Q(rlo+1,den)**lag
    hi=values[1]/Q(rlo,den)**lag
    assert values[0]>0
    best=max(j for j in range(50) if (1-Q(1,10**j))*values[0]<lo<=hi<(1+Q(1,10**j))*values[0])
    if k==4:
        assert best>=18
    emit("one-coordinate scale",l=l,time=lag,relative_error_below="1e-"+str(best),meets_1e_minus_18=best>=18)


def mask():
    # Exhaustive affine zero tests in dimension two, all nonempty subsets.
    hist=[]
    for B in range(1,16):
        S=[i for i in range(4) if (B>>i)&1]
        h=(len(S)-1).bit_length()+1
        maps=list(product(range(1<<h),repeat=3))
        good=0
        for a,b,c in maps:
            good+=sum((c^(a if v&1 else 0)^(b if v&2 else 0))==0 for v in S)==1
        p=Q(good,len(maps))
        assert p>=Q(1,8)
        hist.append(p)
    emit("affine isolation",nonempty=len(hist),minimum=str(min(hist)))


if __name__=="__main__":
    for p in (2,3,4):
        cases=[guarded(p,a,b) for a,b in product(range(p),repeat=2)]
        emit("guarded projection",p=p,total=len(cases),positive=cases.count(1),negative=cases.count(-1))
    polynomial()
    channel()
    for l,k in product((6,8),(2,4)):
        scale_test(l,k)
    mask()
