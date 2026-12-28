"""Early chronological subsequences for the projected boundary estimate."""
from collections import Counter
import itertools as it
import json
from fractions import Fraction as Q
from pad import action,apply,lookup
from records import blocks
from erasure import eye,projects,product
def divide(steps,lo):
    near=set(range(lo,lo+4))
    tagged=[]
    ordinary=[]
    for j,(i,x) in enumerate(steps):
        if i<0:continue
        pos=set(range(i,i+4))
        if pos&near:
            tagged.append(j)
            near|=pos
        else:ordinary.append(j)
    return tagged,ordinary,near
def schedules(size,location,length,options):
    t=Counter()
    for steps in it.product(options,repeat=length):
        tagged,ordinary,near=divide(steps,location)
        t["schedules"]+=1
        for j in range(len(tagged)+1):
            keep=set(tagged[:j]+ordinary)
            for s in range(len(steps)):
                if s in keep or steps[s][0]<0:continue
                i=steps[s][0]
                assert set(range(i,i+4))<=near
            # Every inversion between the chronological and commuting orders is legal.
            for e in ordinary:
                for a in tagged[:j]:
                    if e>a:assert abs(steps[e][0]-steps[a][0])>=4
            word=tuple((s*s+s+1)%3 for s in range(size))
            left=[steps[q] for q in ordinary+tagged[:j]]
            padded=[x if z in keep else (-1,0) for z,x in enumerate(steps)]
            a=apply(word,left)
            b=apply(word,padded)
            assert a==b
            assert apply(b,[(i,-k) for i,k in reversed(padded)])==word
            assert action(a)==action(word)
            if set(range(size))-near:
                full=apply(word,steps)
                assert all(a[r]==full[r] for r in range(size) if r not in near)
                t["remote_comparisons"]+=1
            t["subsequences"]+=1
    print(json.dumps(dict(width=3,size=size,location=location,length=length,**t)))
def law():
    # Conditional on each selective schedule check all transition probabilities.
    words=list(it.product(range(3),repeat=5))
    cells=blocks(map(action,words))
    stats=Counter()
    for cell in cells:
        n=len(cell)
        I=eye(n)
        local=[(words[j][:i],action(words[j][i:i+4]),words[j][i+4:]) for i in range(2) for j in cell]
        operators=[projects(blocks(local[i*n:(i+1)*n])) for i in range(2)]+[I]
        for u in it.product(range(-1,2),repeat=4):
            seq=[(p,0) for p in u]
            tagged,outside,_=divide(seq,0)
            for j in range(len(tagged)+1):
                keep=set(tagged[:j]+outside)
                selected=[p if k in keep else -1 for k,p in enumerate(u)]
                A=B=I
                for a,b in zip(selected,selected[::-1]):
                    A=product(A,operators[a])
                    B=product(B,operators[b])
                assert A==tuple(zip(*B))
                assert all(sum(x)==1 for x in A)
                stats["entries"]+=n*n
                if A!=B:stats["asymmetric"]+=1
    print(json.dumps(dict(width=3,size=5,length=4,classes=len(cells),**stats)))
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    schedules(8,0,4,[(-1,0)]+[(s,t) for s in range(5) for t in (1,3)])
    schedules(25,10,5,[(-1,0)]+[(j,1) for j in (0,3,6,9,10,13,16,19,21)])
    law()
