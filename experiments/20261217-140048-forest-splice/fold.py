"""Fold and unfold isolated pairs on actual words. No forest or sampler imports."""
from math import perm


def edge(x,y):
    return (x,y) if x<y else (y,x)


def groups(w):
    # Connected components as chronological slot sets, ignoring unused names.
    root={}
    def find(x):
        root.setdefault(x,x)
        while root[x]!=x:
            root[x]=root[root[x]]
            x=root[x]
        return x
    for a,b in w:
        root[find(a)]=find(b)
    ans={}
    for i,(a,b) in enumerate(w):
        ans.setdefault(find(a),[]).append(i)
    return list(ans.values())


def unpack(w,I):
    """Recognize the single active cycle and recover the matched slots."""
    if len(I)<4 or len(I)%2:
        return None
    r=w[I[0]][0]
    names=[r]
    seen={r}
    nxt={r:r}
    opened={}
    pairs=[]
    H=1
    for i in I:
        a,b=w[i]
        if a not in seen or b not in seen:
            if b in seen:
                a,b=b,a
            if a not in nxt or b in seen:
                return None
            H*=len(nxt)
            nxt[a],nxt[b]=b,nxt[a]
            seen.add(b)
            names.append(b)
            opened[b]=i
        else:
            if nxt.get(a)==b and b!=r:
                p,x=a,b
            elif nxt.get(b)==a and a!=r:
                p,x=b,a
            else:
                return None
            nxt[p]=nxt.pop(x)
            pairs.append((opened.pop(x),i))
    if opened or nxt!={r:r}:
        return None
    return sorted(pairs),names,H


def setup(N,w):
    """Return one or more channels (direction, pairs, first names, H, L, R)."""
    blocks=groups(w)
    pairs=[tuple(I) for I in blocks if len(I)==2]
    k=len(pairs)
    used={a for e in w for a in e}
    if k==1:
        return []
    if k:
        active=1
        H=1
        for i,op in sorted((slot,1-2*j) for I in pairs for j,slot in enumerate(I)):
            if op==1:
                H*=active
            active+=op
        return [(True,pairs,[],H,2**(k-1)*H,perm(N-len(used)+k-1,k-1))]
    ans=[]
    for I in blocks:
        v=unpack(w,I)
        if v is None:
            continue
        pairs,names,H=v
        k=len(pairs)
        if N-len(used)>=k-1:
            ans.append((False,pairs,names,H,2**(k-1)*H,perm(N-len(used),k-1)))
    return ans


def insert(w,pairs,orientation,anchors):
    """Join all k pairs. The unused tail is implicit in orientation."""
    names=[]
    for j,(i,t) in enumerate(pairs):
        a,b=w[i]
        if j>0 and orientation>>(j-1)&1:
            a,b=b,a
        names.extend((a,b))
    r=names[0]
    nxt={r:r}
    pred={r:r}
    out=list(w)
    for i,j,opening in sorted((i,j,h==0) for j,I in enumerate(pairs)
                              for h,i in enumerate(I)):
        x=names[1+j]
        if opening:
            anchors,s=divmod(anchors,len(nxt))
            p=list(nxt)[s]
            y=nxt[p]
            nxt[p]=x
            pred[x]=p
            nxt[x]=y
            pred[y]=x
        else:
            p=pred.pop(x)
            y=nxt.pop(x)
            nxt[p]=y
            pred[y]=p
        out[i]=edge(p,x)
    assert not anchors and nxt=={r:r}
    return tuple(out)


def release(w,pairs,names,extra):
    out=list(w)
    wires=names+list(extra)
    for j,(a,b) in enumerate(pairs):
        out[a]=out[b]=edge(*wires[2*j:2*j+2])
    return tuple(out)


def step(N,w,rng):
    """Half-lazy step on a valid ordered identity word of sorted transpositions."""
    if not w or not rng.getrandbits(1):
        return w
    slot=rng.randrange(len(w))
    for join,pairs,names,H,L,R in setup(N,w):
        if not any(slot in I for I in pairs):
            continue
        if rng.randrange(max(L,R))>=(L if join else R):
            return w
        if join:
            return insert(w,pairs,rng.getrandbits(len(pairs)-1),rng.randrange(H))
        used={a for e in w for a in e}
        extra=[]
        for _ in range(len(pairs)-1):
            x=rng.randrange(N-len(used))
            for z in sorted(used):
                if z>x:
                    break
                x+=1
            extra.append(x)
            used.add(x)
        return release(w,pairs,names,extra)
    return w
