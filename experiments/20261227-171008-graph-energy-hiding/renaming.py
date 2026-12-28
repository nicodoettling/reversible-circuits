"""Audit independent injections and the eight-slot forced join.
Test the worst overlap permitted by the design on both sides.
"""
from fabric import layers
from count import options,letter,graph_orders,emit
from itertools import permutations

def forced(entry,n,first):
    out=[]
    for i in range(n):
        target=first+2*i
        out.append(letter(target,entry,target+1))
        entry=target
    return tuple(out)

def join(left,right,k):
    steps=forced(left,7,k)
    return steps+(letter(right,steps[-1][0],k+14),)

def bridges(w,d):
    sec,_=layers(w,d,1)
    g,levels=sec[0]
    entry=g[0]
    W=tuple(u for a in levels for u in a)
    end=W[-1][0]
    assert end!=entry
    perms=list(graph_orders(W))
    starts=set(p[:3] for p in perms)
    ends=set(p[-3:] for p in perms)
    checks=branches=0
    for identify in (False,True):
        def replace(x):
            if identify and x in (end,entry):return end+entry-x
            return x
        J=join(end,replace(entry),10000)
        for t in range(5):assert options(J[t:t+4])==(J[t:t+4],)
        for a in ends:
            for n in range(1,4):
                z=a[-n:]+J[:4-n]
                for alt in options(z):
                    assert alt[n:]==z[n:]
                    branches+=1
                checks+=1
        for a in starts:
            for n in range(1,4):
                z=J[-(4-n):]+tuple(letter(*map(replace,b)) for b in a[:n])
                for alt in options(z):
                    assert alt[:4-n]==z[:4-n]
                    branches+=1
                checks+=1
    emit(test="two_layers",w=w,d=d,extensions=len(perms),checks=checks,branches=branches,
         starts=len(starts),ends=len(ends),exit_equal_entry_included=True)

def chain(size,last):
    mobile=letter(0,1,2)
    U=forced(3,size,5)
    V=forced(U[-1][0],last,5)
    # Reuse target labels on the second side and fully identify
    # the exit on the first side with the entry on the second side.
    k=len(U)+8+last-6
    W=list(U+join(U[-1][0],U[-1][0],20000)+V)
    W[k]=letter(W[k][0],W[k-1][0],mobile[0])
    count=0
    for j in range(k+1):
        X=W[:j]+[mobile]+W[j:]
        for i in range(len(X)-3):
            block=tuple(X[i:i+4])
            expected=set()
            for a in options(block):
                Y=X[:i]+list(a)+X[i+4:]
                h=Y.index(mobile)
                assert h<=k and Y[:h]+Y[h+1:]==W
                expected.add(h)
            if i<=j<i+4:assert expected==set(range(i,min(k+1,i+4)))
            else:assert expected=={j}
            count+=1
    emit(test="two_forced",left=size,right=last,positions=k+1,checks=count)
if __name__=="__main__":
    for w,d in [(2,3),(3,3),(2,8)]:bridges(w,d)
    for k in (16,20,39):chain(16,k)
