"""Six gates of incidence rank two. Count all ordered inputs. Keep traces in packed form."""
from extras import *
import struct,itertools,resource

def simple(w,n):
    # The tuple of roles and frequencies is equivariant under wire names and
    # invariant under reordering the word. Only reject at a commuting swap.
    deg=[0]*n
    for t,a,b in w:
        deg[t]+=32
        deg[a]+=1
        deg[b]+=1
    order=[]
    for i,(t,a,b) in enumerate(w):
        s,r=deg[a],deg[b]
        if s>r:s,r=r,s
        key=(deg[t],s,r)
        for j in range(i-1,-1,-1):
            u,v,z=w[j]
            if t==v or t==z or u==a or u==b:break
            if order[j]>key:return False
        order.append(key)
    return True

def pack(key):
    v=[(t<<11)+sum(1<<j for j in S) for t,S in key]
    return struct.pack('<'+'H'*len(v),*v)

def label(w):
    return bytes(chain.from_iterable(w))

def unpack(w):
    return tuple(tuple(w[i:i+3]) for i in range(0,len(w),3))

def flank(w,k):
    # Delete one available prefix or suffix at a time.
    if not k:
        yield (),()
        return
    for i,x in enumerate(w):
        L=all(commute(x,a) for a in w[:i])
        R=all(commute(x,a) for a in w[i+1:])
        if not (L or R):continue
        for p,q in flank(w[:i]+w[i+1:],k-1):
            if L:yield (x,)+p,q
            if R:yield p,q+(x,)

def components(v,slots):
    sides=[set(flank(w,max(0,len(w)-slots))) for w in v]
    t=[]
    remain=set(range(len(v)))
    while remain:
        seen=[min(remain)]
        remain.remove(seen[0])
        for i in seen:
            nb=[j for j in sorted(remain) if sides[j]&sides[i]]
            seen.extend(nb)
            remain.difference_update(nb)
        t.append([v[j] for j in sorted(seen)])
    return t

def search(n,budget):
    assert __debug__ and n in (7,9,11)
    seen={}
    begin=perf_counter()
    for m in ((n-1)//2,(n+1)//2):
        all_rows=actual=mass=cmass=red=kept=split=0
        for w in words(m,3*m-n):
            all_rows+=1
            q=mult(w)
            mass+=q
            if not connected(w):continue
            actual+=1
            cmass+=q
            if reducible(w):continue
            red+=1
            if red%250000==0:
                print(n,m,red,kept,len(seen),round(perf_counter()-begin,2),
                      resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                      file=sys.stderr,flush=True)
            if budget and red>budget:
                emit(truncated=True,n=n,m=m,budget=budget,kept=kept,seen=len(seen))
                return
            if not simple(w,n):continue
            kept+=1
            key,options=align(w,n)
            if key is None:
                split+=1
                if split<=10:emit(split=w)
                continue
            h=pack(key)
            for x in options:
                y=label(x)
                s=seen.get(h)
                if s is None:seen[h]=y
                elif isinstance(s,bytes):
                    if s!=y:seen[h]={s,y}
                else:s.add(y)
        assert mass==total(m,n) and cmass==whole(m,n)
        emit(names=n,m=m,all=all_rows,connected=actual,all_mass=mass,connected_mass=cmass,
             reduced=red,retained=kept,split=split,classes=len(seen))
    hist=Counter()
    for h,s in seen.items():
        if isinstance(s,bytes):continue
        v=sorted(map(unpack,s))
        assert all(pack(tuple(sorted(forms(x,n))))==h for x in v)
        if len({len(x) for x in v})!=1:
            hist['length_change']+=1
            if hist['length_change']<=10:emit(different_lengths=v)
            continue
        hist['multi']+=1
        hist['max']=max(hist['max'],len(v))
        a=components(v,4)
        b=components(v,5)
        if len(a)>1:
            hist['disconnected']+=1
            hist['parts4_max']=max(hist['parts4_max'],len(a))
            if len(b)>1:
                hist['disconnected5']+=1
                hist['parts5_max']=max(hist['parts5_max'],len(b))
            emit(groups4=a,parts5=len(b))
    emit(names=n,classes=len(seen),collisions=dict(hist))

if __name__=="__main__":search(*map(int,sys.argv[1:]))

