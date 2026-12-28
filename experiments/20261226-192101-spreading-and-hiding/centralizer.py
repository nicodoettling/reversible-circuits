"""Explore factorizations through maps centralizing a named word on six wires."""
from compose import show,w
from proof_paths import gates
from collections import Counter
import itertools as it
import json
from pathlib import Path

N=6
alphabet=[j for j,x in enumerate(gates) if j and max(x)<N]
unit=tuple(sum(1<<j for j in range(1<<N) if j>>i&1) for i in range(N))
def act(x,z=unit):
    v=list(z)
    for j in x[::-1]:
        a,b,t=gates[j]
        v[t]^=v[a]&v[b]
    return tuple(v)
def emit(**row):
    print(json.dumps(row),flush=True)

def factor(A,P,peak,maxfactor):
    def commutes(x):
        return act(x+P)==act(P+x)
    assert commutes(A)
    seen={unit:()}
    cores={0:[()]}
    for i in range(1,4):
        cores[i]=[]
        for x in it.product(alphabet,repeat=i):
            effect=act(x)
            if effect not in seen:
                seen[effect]=x
                if commutes(x):cores[i].append(x)
    emit(target=show(A),centralizing=show(P),minimal={k:len(v) for k,v in cores.items()})
    for size in range(len(A)+2,peak+1,2):
        counter=Counter()
        ideals={}
        tasks={}
        for i in range(max(1,size-maxfactor),min(3,size//2)+1):
            j=size-i
            for b in cores[i]:
                tail=b[::-1]+A
                if act(b)==act(A) or act(tail)==unit or act(tail)==act(A):continue
                if j<=3:
                    v=seen.get(act(tail))
                    if v is None or len(v)!=j:continue
                    options=[v]
                else:
                    if act(tail) in seen:continue
                    options=[]
                    for z in it.product(alphabet,repeat=j-2):
                        if seen.get(act(z))!=z:continue
                        u=seen.get(act(z[::-1]+tail))
                        if u is not None and len(u)==2:
                            options.append(z+u)
                            if all(act(A+q)!=act(z+u) and act(q+A)!=act(z+u)
                                   for q in ([b,b[::-1]])):break
                    if not options:continue
                counter[str(i)+"+"+str(j)]+=1
                for c in options:
                    assert act(b+c)==act(A) and commutes(c)
                    # Reject the direct cancellation b b^{-1} A using commuting letter moves.
                    if any(act(b[s:s+len(A)])==act(A) for s in range(len(b)-len(A)+1)):continue
                    if i==1 and sum(act((g,)+A)==act(c) or act(A+(g,))==act(c) for g in alphabet):
                        continue
                    if i==2 and j>=len(A)+2 and any(
                        act(z)==act(c) for v in (b,b[::-1]) for z in (v+A,A+v)):
                        continue
                    ideals[show(b)] = show(c)
                    for d in (b,c):
                        if len(d)>1:tasks[show(d)]=d
                    break
        emit(target=show(A),length=size,binary_splits=counter,filtered=len(ideals),sample=list(ideals.items()),tasks=len(tasks))
        if size==7:
            with Path("custody.in").open("w") as out:
                def post(x,y,slots):
                    assert act(x)==act(y)
                    print(idx,slots,39,show(x).replace(" ",""),show(y).replace(" ",""),file=out)
                for pos,(first,last) in enumerate(ideals.items()):
                    b,c=w(first),w(last)
                    idx=3*pos
                    post(A,b+c,11)
                    idx+=1
                    post(P+b,b+P,9)
                    idx+=1
                    post(P+c,c+P,10)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    A,P=w("130140"),w("021342021")
    factor(A,P,6,4)
    factor(P,A,7,4)
