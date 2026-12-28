"""One deterministic bit of the number of plus proposals. Exact arithmetic."""
from fractions import Fraction as Q
import math
import json

def emit(**obj):
    print(json.dumps(obj))

def taps(k):
    s=[1]+[64*j*j for j in range(1,k+1)]
    w=[math.prod(Q(t,t-v) for t in s if t!=v) for v in s]
    assert sum(map(abs,w))<Q(9,8)
    return list(zip(s,w))

def filter_test():
    count=0
    for k in range(1,65):
        e=taps(k)
        for j in range(k+1):
            assert sum(a*s**j for s,a in e)==int(j==0)
            count+=1
        assert all(abs(a)<=Q(2,s-1) for s,a in e[1:])
    emit(check="rational Lagrange weights and signed moments",orders=[1,64],
         bound="9/8",moments=count)

def build(h,k,which):
    # The integer and rational operations are exact, even at ties.
    d=taps(k)
    rem=[Q(0)]*(h+1)
    bits=[0]*(h+1)
    a=[Q(2*x-h,2*h) if which==0 else Q((-1)**x,2) for x in range(h+1)]
    for x in range((h+1)//2,h+1):
        v=a[x]+sum(p*rem[x-s] for s,p in d if s<=x)
        assert abs(v)<2
        bits[x]=1 if v>=0 else -1
        rem[x]=v-bits[x]
        assert abs(rem[x])<=1
        bits[h-x]=-bits[x]
    assert sum(math.comb(h,x)*bits[x] for x in range(h+1))==0
    def error(x):
        return sum(p*rem[x-s] for s,p in d if s<=x)-rem[x]
    err=[error(x) for x in range(h+1)]
    assert all(bits[x]-a[x]==err[x]-err[h-x] for x in range(h+1))
    return a,bits,rem

def finite():
    checked=origins=0
    for h in list(range(1,42,2))+[131,257,519,1031]:
        k=1
        while (k+1)**3<=h:k+=1
        for which in range(2):
            a,b,u=build(h,k,which)
            checked+=h+1
            if h>41:continue
            # The signed kernel is applied to a binomial translated by a
            # count determined by nonholds. Compare both mirrored halves.
            for m in set([0,(h+3)//4,h]):
                raw=[Q(math.comb(m,v),2**m) for v in range(m+1)]
                for x in range(h-m+1):
                    direct=sum(p*(b[x+j]-a[x+j]) for j,p in enumerate(raw))
                    def act(t):
                        return sum((u[t+j] if 0<=t+j<=h else 0)*p for j,p in enumerate(raw))
                    def residual(t):
                        return sum(p*act(t-s) for s,p in taps(k))-act(t)
                    assert residual(x)-residual(h-x-m)==direct
                    origins+=1
    emit(check="exact mirrored bit on linear and parity inputs",small_odd=[1,41],
         large_odd=[131,257,519,1031],integer_entries=checked,shifted_laws=origins)
    # A sequence of even length has a middle count fixed by reflection.
    assert all(h-h//2==h//2 for h in range(0,200,2))
    emit(check="central fixed counts forbid an antisymmetric sign",even=[0,198])
if __name__=="__main__":
    filter_test()
    finite()
