"""Exact finite check of the record compiler reduction in a restricted alphabet."""
from collections import defaultdict, Counter
from itertools import product
from fractions import Fraction as Q
from math import lcm
from check_short import coded, ALPH
from check_step import emit


def parity(z):
    return tuple(z.count(i)%2 for i in range(len(ALPH)))


def check(M):
    W=tuple(product(range(3),repeat=M))
    R={z:coded(z)[1] for z in W}
    count=Counter(R.values())
    fibers=defaultdict(list)
    for word in product(range(3),repeat=4):
        fibers[parity(word)].append(word)
    w=M-3
    c=lcm(*(len(g) for g in fibers.values()))
    den=2*w*c
    jumps={}
    coarse=defaultdict(list)
    # Component includes both proposal and position, even for equal records.
    for z in W:
        K=Counter({z:w*c})
        coarse[R[z],R[z]].append((z,z,None,w*c))
        for i in range(w):
            cls=fibers[parity(z[i:i+4])]
            for v in cls:
                zp=z[:i]+v+z[i+4:]
                K[zp]+=c//len(cls)
                coarse[R[z],R[zp]].append((z,zp,i,c//len(cls)))
        assert sum(K.values())==den
        jumps[z]=K
    weights={k:sum(z[-1] for z in edges) for k,edges in coarse.items()}
    for (a,b),flow in weights.items():
        assert flow==weights[b,a]

    examples=[((0,0,1,1),(2,2,2,2),0),((0,1,0,1),(1,0,0,1),0),
              ((1,0,0,1,1),(1,2,2,2,2),1),
              ((0,1,2,0,2,2),(0,1,1,0,1,2),2)]
    # The test accepts based on the guard-free positions and public pads.
    # Its endpoint component asks whether at least one of the first two
    # gates on wire 0 in the remote record is gate 2.
    for lag in (0,1,7):
        a0={z:int(any(g[0]==2 for g in R[z][0][:2])) for z in W}
        for step in range(lag):
            a0={z:sum(v*a0[y] for y,v in jumps[z].items()) for z in W}
        conditional=Counter()
        for z,x in a0.items():
            conditional[R[z]]+=x
        mean={k:2*Q(conditional[k],den**lag*count[k])-1 for k in count}
        for u,v,j in examples:
            m=len(u)
            if M<m:
                continue
            assert u[:j]==v[:j] and u[j+4:]==v[j+4:] and parity(u)==parity(v)
            L=M-m+1
            r={u:0,v:0}
            for first in (u,v):
                for i in range(L):
                    for z in product(range(3),repeat=M-m):
                        full=z[:i]+first+z[i:]
                        r[first]+=mean[R[full]]*(-1)**(z.count(2)+i)
                r[first]/=(L*3**(M-m))
            gap=(r[u]-r[v])/2
            # Expected signed response conditioned only on displayed records.
            pred={}
            matching=0
            for key,edges in coarse.items():
                total=0
                for x,y,h,val in edges:
                    if h is None or h<j or h-j>=L:
                        continue
                    i=h-j
                    U,V=x[i:i+m],y[i:i+m]
                    if (U,V) in ((u,v),(v,u)):
                        total+=val*(1 if U==u else -1)*(-1)**((x[:i]+x[i+m:]).count(2)+i)
                        matching+=val
                if total:
                    pred[key]=Q(total,weights[key])
            assert all(-s==pred.get((b,a),0) for (a,b),s in pred.items())
            actual=sum((Q(weights[a,b],den*len(W))*s*(mean[a]-mean[b])/4
                        for (a,b),s in pred.items()),Q(0))
            C=len(fibers[parity(u[j:j+4])])
            expected=Q(L,2*w*C*3**m)
            assert actual==gap*expected
            assert Q(matching,den*len(W))==2*expected
            emit("canonical release",slots=M,lag=lag,m=m,j=j,word=u,other=v,
                 pairs=len(coarse),directions=len(pred),ratio=str(expected),
                 nonzero=bool(actual),sign=(gap>0)-(gap<0))


if __name__=="__main__":
    check(4)
    check(6)
