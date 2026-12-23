"""Exact interpolation bounds, exponent margins and a nonstationary pair check."""
from fractions import Fraction as Q
import json


def lagrange(r,b,a):
    nodes=[a+1024*b*r*i*i for i in range(r)]
    co=[]
    for i,di in enumerate(nodes):
        factor=Q(1)
        for j,dj in enumerate(nodes):
            if i!=j:
                factor*=Q(dj,dj-di)
        co.append(factor)
    for k in range(r):
        assert sum(c*d**k for d,c in zip(nodes,co))==int(k==0)
    assert 1<=co[0]<=1+Q(1,128*r)
    assert sum(map(abs,co[1:]))<=Q(1,128*r)
    assert sum(map(abs,co))<=1+Q(1,64*r)
    return sum(map(abs,co))


for r in (2,3,7,12,24):
    vals=[lagrange(r,2048,a) for a in (1,1024,2048)]
    print(json.dumps(dict(r=r,max_weight=float(max(vals)),delays=[1,1024,2048]),
                     sort_keys=True))

for rho in map(Q,("1/128","1/64","1/33")):
    rr=4*rho
    q=6+rho/2
    D=q+3*rr
    small=rr+D+(rr+4)/2-12
    large=(rho+q+4)+(rr+4)/2-12-rr
    assert small < 0 and large < 0 and D < 10
    print(json.dumps(dict(rho=str(rho),initial=str(small),late=str(large),
                          max_delay_exponent=str(D)),sort_keys=True))

# Uniform path with three states. A mixes two of them.
P=((Q(3,4),Q(1,4),Q(0)),(Q(1,4),Q(1,2),Q(1,4)),(Q(0),Q(1,4),Q(3,4)))
A=((Q(1,2),Q(1,2),0),(Q(1,2),Q(1,2),0),(0,0,Q(1)))
def power(z,m):
    return [sum(x*y for x,y in zip(row,z)) for row in m]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def norm(x,w):
    return dot([a*a for a in x],w)
w=[[Q(1),Q(0),Q(0)]]
for _ in range(32):
    w.append(power(w[-1],P))
for t in (8,16,24,32):
    h=[Q(5),-Q(7),Q(1)]
    center=power(h,A)
    assert norm(center,w[t])==norm(center,power(w[t],A))
    mu=dot(w[t],h)
    p=norm(h,w[t])
    for j in range(1,t+1):
        h=power(h,P)
        assert dot(h,w[t-j])==mu
        current=norm(h,w[t-j])
        assert current<=p
        p=current
    print(json.dumps(dict(lag=t,mean=str(mu),backward_square=str(p)),sort_keys=True))
