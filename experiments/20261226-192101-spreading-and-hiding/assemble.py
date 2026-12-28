"""Produce raw paths joining the remaining centered pairs. proof_paths.py rechecks."""
import collections
import itertools
import functools
import json
import sys
import proof_paths as pf
from proof_paths import rows,gates,number,commute,truth,inputs,unpack
from classify import words,trace,data,split

def pack(x):
    return int.from_bytes(bytes(x),"little")
def small(u,v):
    i=j=0
    while i<min(len(u),len(v)) and u[i]==v[i]:
        i+=1
    while i+j<min(len(u),len(v)) and u[-j-1]==v[-j-1]:
        j+=1
    return len(u)+len(v)-2*(i+j)<=8
def basic(p):
    # Break simultaneous cancellations up before putting them in a context.
    a=[p[0]]
    for u,v in itertools.pairwise(p):
        if not small(u,v):
            pf.slots=max(len(u),len(v))
            m=pf.lift(u,v)
            a.extend(u+pf.free*k for k in range(1,(pf.slots-len(u))//2))
            a.extend(m)
            a.extend(v+pf.free*k for k in range((pf.slots-len(v))//2-1,0,-1))
        a.append(v)
    assert all(small(x,y) for x,y in itertools.pairwise(a))
    return a
def join(*paths):
    w=[]
    for p in paths:
        if w:assert p[0]==w[-1]
        w.extend(p[bool(w):])
    return w
def swaps(u,v):
    p=[u]
    for j,y in enumerate(v):
        k=u.index(y,j)
        while k>j:
            assert commute(u[k-1],u[k])
            u=u[:k-1]+(y,u[k-1])+u[k+1:]
            p.append(u)
            k-=1
    assert u==v
    return p
def transport(p,u,v):
    old,a,r,s=trace(p[0],p[-1])
    new,b,x,y=trace(u,v)
    assert old==new
    e=a+tuple(j for j in range(9) if j not in a)
    f=b+tuple(j for j in range(9) if j not in b)
    d=dict(zip(e,f))
    def label(l):
        g,h,t=map(d.get,gates[l])
        return number[min(g,h),max(g,h),t]
    if s!=y:p=p[::-1]
    if r!=x:p=[t[::-1] for t in p]
    q=[tuple(map(label,t)) for t in p]
    return join(swaps(u,q[0]),q,swaps(q[-1],v))

def turn(p,shift,r,c):
    for _ in range(abs(shift)):
        a,b=p[0],p[-1]
        if shift>0:
            s=(a[0],)
            t=(b[-1],)
            p=[a[1:]+t]+[s+w+t for w in p]+[s+b[:-1]]
        else:
            s=(b[0],)
            t=(a[-1],)
            p=[s+a[:-1]]+[s+w+t for w in p]+[b[1:]+t]
    if (p[0],p[-1])!=words(r,c):
        p=[x[::-1] for x in reversed(p)]
    assert (p[0],p[-1])==words(r,c)
    return p

@functools.cache
def anchors(n):
    adj=collections.defaultdict(dict)
    for k,(i,j,t) in enumerate(gates[1:],1):
        if max(i,j,t)>=n:continue
        for g in range(n):
            if g in (i,j,t):continue
            for z in (i,j):
                b=number[min(z,g),max(z,g),t]
                c=number[i,j,g]
                for h in [(k,b,c,b,c),(k,c,b,c,b)]:
                    assert truth(h)==inputs
                    l=0,h[0]
                    r=1,h[-1]
                    adj[l][r]=h
                    adj[r][l]=h
    return adj
def odd(u,v,n):
    assert len(u)==len(v)==5 and truth(u)==truth(v)==inputs
    adj=anchors(max(5,n))
    start=(0,u[0])
    to=(0,v[0])
    queue=[start]
    prior={start:None}
    for l in queue:
        if l==to:
            break
        for r in adj[l]:
            if r not in prior:
                queue.append(r)
                prior[r]=l
    a=[v]
    q=to
    while q!=start:
        a.append(adj[q][prior[q]])
        q=prior[q]
    a.append(u)
    return a[::-1]

def disjoint(u,v,indices,n):
    a=tuple(u[k] for k in indices if k<5)
    b=tuple(v[k-5] for k in indices if k>=5)
    h=tuple(u[k] for k in range(5) if k not in indices)
    k=tuple(v[l] for l in range(5) if l+5 not in indices)
    assert len(h)==len(b)<=2 and truth(a)==truth(b) and truth(h)==truth(k)
    left=a+b[::-1]
    right=k+h[::-1]
    ins=[a+b[:i][::-1]+b[:i]+h for i in range(len(b)+1)]
    move=[left+t for t in swaps(b+h,h+b)]
    bridge=[t+h+b for t in odd(left,right,n)]
    end=[k+h[:i][::-1]+h[:i]+b for i in reversed(range(len(h)+1))]
    return join(swaps(u,a+h),ins,move,bridge,end,swaps(k+b,v))

def readpaths(files,last_witness=False):
    table={}
    for file in files:
        with open(file) as f:
            for line in f:
                i,c,w,*nums=map(int,line.split())
                if not nums:continue
                q=basic([unpack(z) for z in nums])
                key=trace(q[0],q[-1])[0]
                if last_witness or key not in table or (max(map(len,q)),len(q))<(max(map(len,table[key])),len(table[key])):
                    table[key]=q
    return table

def main(relators,paths,target,unproved,*more,last_witness=False):
    book=readpaths(more,last_witness)
    hist=collections.Counter()
    residual=set()
    with open(target,"w") as out,open(unproved,"w") as missing:
        for i,n,r,q in data(relators,paths):
            todo=[]
            for c,p in enumerate(q):
                if p:continue
                u,v=words(r,c)
                z=split(u+v)
                if z:
                    p=disjoint(u,v,z,n)
                    hist["split"]+=1
                else:
                    key=trace(u,v)[0]
                    if key in book:
                        p=transport(book[key],u,v)
                        hist["relabel"]+=1
                if p:q[c]=p
                todo.append(c)
            for c in todo:
                p=q[c]
                if not p:
                    choices=[]
                    for shift in (-1,1,-2,2):
                        f=q[(c-shift)%5]
                        if f:
                            bound=max(map(len,f))+2*abs(shift)
                            if bound<=11:choices.append((bound,len(f),shift))
                    if not choices and len(more)>1:
                        for shift in (-1,1,-2,2):
                            f=q[(c-shift)%5]
                            if f:
                                bound=max(map(len,f))+2*abs(shift)
                                if bound<=37:choices.append((bound,len(f),shift))
                    if choices:
                        shift=min(choices)[2]
                        hist["rotate"]+=1
                        p=turn(basic(q[(c-shift)%5]),shift,r,c)
                    else:
                        hist["left"]+=1
                        key=trace(*words(r,c))[0]
                        if key not in residual:
                            residual.add(key)
                            print(i,c,n,file=missing,flush=True)
                        continue
                assert (p[0],p[-1])==words(r,c)
                assert all(small(u,v) for u,v in itertools.pairwise(p))
                assert max(map(len,p))<=37
                hist["length_"+str(max(map(len,p)))]+=1
                print(i,c,n,*map(pack,p),file=out)
    print(json.dumps(dict(kind="assembly",counts=hist,left=len(residual))))
if __name__=="__main__":
    # The first 37-slot proof took the last witness for a trace.
    # Later proofs prefer the smallest peak, then the shorter transcript.
    legacy=sys.argv[1]=="--last-witness"
    main(*sys.argv[1+int(legacy):],last_witness=legacy)
