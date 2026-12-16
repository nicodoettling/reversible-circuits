"""Small signed-path checks including multiplicity at both boundaries."""
from seam import *
from math import factorial
from random import Random
from itertools import permutations,product
from rooted import emit, connected_exact
from check import identities,profile
from statistics import median


def decode_end(n,state,r,policy,check=True):
    z,t,f=walk(n,r,state,policy,check=check)
    assert z is not None
    a,b,M,colors,s=z
    assert not a and not s and M[r]<0
    assert perm(n,b)==list(range(2*n-1))
    return z,t,f


def exhaustive(n,m,policy,all_names=False):
    words=[w for w in sorted(identities(n,m))
           if len(set(groups(n,w)[:n]))==1]
    direct=[i+n for i in range(n-1)]
    seen=set()
    times=[]
    prefixes=Counter()
    for w in words:
        for missing in (range(n) if all_names else [0]):
            for b in (permutations(direct) if all_names else [direct]):
                M=[-1]*(2*n-1)
                for x,y in zip((i for i in range(n) if i!=missing),b):
                    M[x]=y
                    M[y]=x
                for r in range(n):
                    for bit in (0,1):
                        z,t,f=decode_end(n,(w,(),tuple(M),bit,0),r,policy)
                        assert (r,z) not in seen
                        seen.add((r,z))
                        times.append(t)
                        prefixes[tuple(a==b for a,b in z[1])]+=1
    choices=0
    E=tuple(combinations(range(n,2*n-1),2))+tuple((i,i) for i in range(n,2*n-1))
    for w in product(E,repeat=m):
        if perm(n,w)!=list(range(2*n-1)):
            continue
        c=groups(n,w)
        tags=Counter(c[a] for a,b in w if a==b)
        if all(tags[i] and tags[i]%2==0 for i in set(c[n:])):
            choices+=2**(1+len(tags))
    assert choices==2*n*len(words)
    assert len(seen)==choices*(factorial(n) if all_names else 1)
    emit('seam_boundary',n=n,m=m,policy=policy,all_names=all_names,
         words=len(words),decorated=choices,checked=len(seen),longest=max(times),
         total=sum(times),mask_types=len(prefixes))


def sample(n,m,rng):
    # Diagnostic endpoints only. No claim that these words are uniform.
    w=[(rng.randrange(i),i) for i in range(1,n)]
    w+= [tuple(sorted(rng.sample(range(n),2))) for _ in range(m//2-len(w))]
    w+=w[::-1]
    for _ in range(5*m*m):
        i=rng.randrange(m-1)
        a,b=w[i:i+2]
        w[i]=b
        w[i+1]=tuple(sorted(sum(b)-x if x in b else x for x in a))
    return tuple(w)


def timing(n,m,seed,count=5):
    rng=Random(seed)
    W=[(sample(n,m,rng),rng.randrange(n),rng.randrange(2)) for _ in range(count)]
    for mode in ('plain','straight','point'):
        out=[walk(n,r,start(n,w,col=bit),mode,limit=25000,check=False)[1]
             for w,r,bit in W]
        emit('seam_length',n=n,m=m,seed=seed,policy=mode,steps=out,
             censored=sum(v>25000 for v in out))


if __name__=='__main__':
    for n,m,all_names in [(2,2,True),(2,6,True),(3,4,True),(3,6,False),(4,6,False)]:
        exhaustive(n,m,'point',all_names)
    for n in (6,12,24,36):
        for m in (2*n-2,4*n):
            for seed in [71,991,1543]:
                timing(n,m,seed)
