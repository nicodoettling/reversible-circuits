"""Position-independent preprocessing of a conjugator. Wires are arbitrary dirty bits."""
from normalize import T,native

def recognize(w):
    # Return the monomial target and controls for an alternating product of length four.
    if len(w)!=4 or w[:2]!=w[2:]:
        return None
    for a,b in (w[:2],w[:2][::-1]):
        if a[2] in b[:2] and len(set(a+b))==5:
            return b[2],tuple(sorted(set(a[:2])|(set(b[:2])-{a[2]})))
    return None

def commute(a,b):
    return a[0] not in b[1] and b[0] not in a[1]

def reduce_trace(tokens):
    # Cancel an equal pair if every intervening letter commutes with it.
    res=[]
    for a in tokens:
        for i in range(len(res)-1,-1,-1):
            if a==res[i]:
                del res[i]
                break
            if not commute(a,res[i]):
                res.append(a)
                break
        else:
            res.append(a)
    # Lexicographically minimal topological order subject to all dependencies.
    # Per-index predecessor counts avoid storing an explicit graph.
    deg=[sum(not commute(a,b) for b in res[:i]) for i,a in enumerate(res)]
    out=[]
    while len(out)<len(res):
        a,i=min((a,i) for i,a in enumerate(res) if not deg[i])
        out.append(a)
        deg[i]=-1
        for j in range(i+1,len(res)):
            if not commute(a,res[j]):
                deg[j]-=1
    return out

def compact(w,wires):
    """Scan left-to-right PRIOR to any reordering. No access to P,Q or H."""
    tokens=[]
    i=0
    while i<len(w):
        atom=recognize(w[i:i+4])
        if atom is not None:
            tokens.append(atom)
            i+=4
        else:
            a,b,c=w[i]
            tokens.append((c,(a,b)))
            i+=1
    out=[]
    for t,controls in reduce_trace(tokens):
        out.extend(native(controls,t,wires))
    r=len(w)-len(out)
    assert r>=0 and r%2==0
    return tuple(out)+(T(*wires[:3]),)*r

def repaired(w,wires):
    L=(len(w)-4)//2
    assert len(w)==2*L+4
    a=compact(w[:L][::-1],wires)
    b=compact(w[-L:],wires)
    return a[::-1]+w[L:L+4]+b

def triple(w,wires):
    """Recognize X Y X Y and its three-letter partial products before trace reduction."""
    tokens=[]
    i=0
    while i<len(w):
        f=w[i:i+4]
        atom=recognize(f)
        if atom is not None:
            tokens.append(atom)
            i+=4
        elif len(f)>=3 and f[0]==f[2] and (atom:=recognize(f[:3]+f[1:2])) is not None:
            # X Y X = G Y. The remaining monomial commutes with G.
            tokens.extend((atom,(f[1][2],f[1][:2])))
            i+=3
        else:
            a,b,c=f[0]
            tokens.append((c,(a,b)))
            i+=1
    out=[]
    for t,controls in reduce_trace(tokens):
        out.extend(native(controls,t,wires))
    r=len(w)+2*(len(w)//3)-len(out)
    assert r>=0 and r%2==0
    return tuple(out)+(T(*wires[:3]),)*r
