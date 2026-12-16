"""Independent cycle-type walk computed by explicit swaps of positions."""
from math import comb,factorial
from collections import Counter
from itertools import combinations
from functools import lru_cache
from check_sampler import cycle_type,emit
from compact import Compact
from all_length import Tables


@lru_cache(None)
def neighbors(parts):
    p=[]
    for a in parts:
        i=len(p)
        p.extend(list(range(i+1,i+a))+[i])
    out=Counter()
    for x,y in combinations(range(len(p)),2):
        p[x],p[y]=p[y],p[x]
        out[cycle_type(p)]+=1
        p[x],p[y]=p[y],p[x]
    assert sum(out.values())==comb(len(p),2)
    return out


def check(limit,t):
    T=Tables(limit,t)
    U=Compact(limit,t)
    Z={(0,j):int(j==0) for j in range(t+1)}
    C={}
    for n in range(1,limit+1):
        origin=(1,)*n
        pool=Counter({origin:1})
        for j in range(t+1):
            assert sum(pool.values())==comb(n,2)**j
            Z[n,j]=pool[origin]
            C[n,j]=Z[n,j]-sum(comb(n-1,v-1)*comb(j,u)*C[v,u]*Z[n-v,j-u]
                              for v in range(1,n) for u in range(j+1))
            plus=sum((-1)**(n-v)*comb(n,v)*Z[v,j] for v in range(n+1))
            assert Z[n,j]==T.Z.get((n,j),0)
            assert C[n,j]==T.C.get((n,j),0)
            assert plus==U.Z.get((n,j),0)
            assert (C[n,j]>0)==(j==0 if n==1 else j%2==0 and j>=2*n-2)
            if j==2*n-2:
                assert C[n,j]*n**3==factorial(j)*n**n
            nextpool=Counter()
            for u,mass in pool.items():
                for v,mult in neighbors(u).items():
                    nextpool[v]+=mass*mult
            pool=nextpool
        emit('cycle_oracle',n=n,through=t,checked=j+1,connected=C[n,t],
             global_words=Z[n,t],active=plus)


if __name__=='__main__':
    check(14,50)
