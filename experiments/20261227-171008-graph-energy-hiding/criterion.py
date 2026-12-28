"""Cross-check every disconnected reduced product at five and six gates.
Use the side constraints and the cubic crossing terms, not the refill graph.
"""
from sparse import trace, commute, forms, emit
from collections import Counter
from itertools import product, permutations
import sys,json
sys.path.insert(0,"../20261226-192101-spreading-and-hiding")
from island import truth

def groups():
    for path in ['extras.jsonl','eleven.jsonl']:
        for row in map(json.loads,open(path)):
            if 'disconnected' in row:
                yield [[tuple(map(tuple,w))] for w in row['disconnected']],1
            if 'groups4' in row:
                yield [[tuple(map(tuple,w)) for w in g] for g in row['groups4']],row['parts5']

def criterion(w):
    s=2*len(w)-1
    R,=[a for a,t in Counter(w).items() if t==2]
    i=w.index(R);j=w.index(R,i+1)
    Q=tuple(a for a in w if a!=R)
    N={a for a in Q if not commute(R,a)}
    I=N.intersection(w[i+1:j])
    assert I
    t,c,d=R
    # Compute crossing cubic terms and recover I.
    z=set(forms(w,s))
    assert { (a,b,f) for a,(b,f) in ((a,e) for a,e in z if len(e)==2) }==set(Q)
    K={}
    for a in N:
        (K[a],)=set(a).intersection(R)
        u,b,f=a
        if K[a]==t:
            term=u,tuple(sorted([c,d,b if t==f else f]))
        else:
            term=t,tuple(sorted([d if c==u else c,b,f]))
        assert (term in z)==(a in I)
    U=set()
    for b in Q:
        U.add((b,b))
        for a in Q[:Q.index(b)]:
            if not commute(a,b):
                U.update((h,b) for h in Q if (h,a) in U)
    D={a for a in Q if any((b,a) in U for b in I)
        and any((a,b) in U for b in I)}
    forced={a for a in N-I if any(K[b]!=K[a] for b in I)}
    flexible=sorted(N-I-forced)
    out=set()
    for choice in product([0,2],repeat=len(flexible)):
        p={a:1 for a in I}
        p.update({a:0 if a in w[:i] else 2 for a in forced})
        p.update(zip(flexible,choice))
        if any(p[a]>p[b] for a,b in U if a in N and b in N):continue
        side={a:max([0]+[p[h] for h in N if (h,a) in U]) for a in Q}
        x,y,v=[tuple(a for a in Q if side[a]==r) for r in range(3)]
        u=x+(R,)+y+(R,)+v
        out.add(trace(u))
    # Independent reference, direct truth columns for every list of the multiset.
    pw=truth(w,s)
    assert out=={trace(u) for u in set(permutations(w)) if truth(u,s)==pw}
    return out, len(D)+3, len(I),len(flexible)

if __name__=="__main__":
    counts=Counter()
    for num,(G,p5) in enumerate(groups(),1):
        assert all(len(g)==1 for g in G)
        ts={trace(g[0]) for g in G}
        p,h,r,f=criterion(G[0][0])
        assert p==ts and len(ts)==len(G) and h>4
        assert p5==(1 if h<=5 else len(ts))
        m=len(G[0][0])
        counts[m,len(ts),h]+=1
        emit(row=num,m=m,traces=len(ts),threshold=h,inside=r,flexible=f,parts5=p5)
    assert sum(counts.values())==37
    emit(counts=[[m,q,h,v] for (m,q,h),v in sorted(counts.items())])
