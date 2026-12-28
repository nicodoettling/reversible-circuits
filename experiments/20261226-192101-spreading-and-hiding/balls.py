"""Independent finite presentation verification by expanding partial balls.

Build all as-yet unnamed neighbors at once, then compare known paths of up to
four steps out of each vertex. No coset row is filled using a relator scan.
Only congruence and actual equalities at parity-compatible lengths are used.
"""
from collections import Counter
import itertools as it
import sys
import json

def letters(n):
    if n==4:
        # First use the six gates sharing control 3, then the extra 3 avoiding target 3.
        words=[]
        for t in (0,1,2,3):
            for i,j in it.combinations([a for a in range(4) if a!=t],2):
                words.append((i,j,t))
        return sorted(words,key=lambda g:(g[2]==3,3 not in g[:2],g[2],g[0],g[1]))
    assert n==5
    i,a,b,c,d=range(n)
    return [(i,c,d),(i,d,c),(b,c,d),(b,d,c),(a,b,c),(a,b,d),(i,a,c),(i,a,d)]

def transforms(n,letters):
    shifts=[]
    for a,b,t in letters:
        shifts.append(bytes(x^(1<<t) if (x>>a)&(x>>b)&1 else x for x in range(1<<n)))
    return shifts

def path_codes(n,alphabet):
    # A prefix tree, with a code for each parity and physical action. Evaluating
    # inverses left-to-right gives the same equality classes.
    letters=transforms(n,alphabet)
    rep={}
    cnt=Counter()
    def tree(last,perm,depth):
        key=perm,depth%2
        code=rep.setdefault(key,len(rep))
        cnt[code]+=1
        if depth==4:return (code,[])
        ch=[(g,tree(g,bytes(tr[i] for i in perm),depth+1)) for g,tr in enumerate(letters) if g!=last]
        return code,ch
    x=tree(-1,bytes(range(1<<n)),0)
    def compress(x):
        v,B=x
        sub=[]
        for g,child in B:
            node=compress(child)
            if node is not None:sub.append((g,*node))
        if cnt[v]==1:
            if not sub:return None
            v=-1
        return (v,sub)
    return compress(x),len(rep)

def walk(edges,word):
    v=0
    for g in word:
        v=edges[v][g]
        if v<0:return v
    return v

def audit(n,d,k,limit):
    alphabet=letters(n)[:d]
    codes,products=path_codes(n,alphabet)
    edges=[[0 if g<k else -1 for g in range(d)]]
    checked=0
    for radius in range(1,21):
        # Start from the compacted table and attach only genuine new endpoints.
        old=len(edges)
        for v in range(old):
            for g,w in enumerate(edges[v]):
                if w>=0:continue
                if len(edges)>=limit:raise RuntimeError("partial-ball cap")
                edge=[-1]*d
                edge[g]=v
                edges[v][g]=len(edges)
                edges.append(edge)
        pre=len(edges)
        rounds=0
        while True:
            rounds+=1
            size=len(edges)
            parent=list(range(size))
            constraints=[]
            def root(i):
                while i!=parent[i]:
                    parent[i]=parent[parent[i]]
                    i=parent[i]
                return i
            def join(i,j):
                constraints.append((i,j))
                while constraints:
                    p,q=constraints.pop()
                    p,q=root(p),root(q)
                    if p==q:continue
                    p,q=min(p,q),max(p,q)
                    parent[q]=p
                    for a,w in enumerate(edges[q]):
                        if w<0:continue
                        if edges[p][a]<0:edges[p][a]=w
                        elif edges[p][a]!=w:constraints.append((edges[p][a],w))

            # A coincidence only needs equality between endpoints of visible paths.
            # Group the observed endpoints by the complete truth-table code.
            stamp=[-1]*products
            val=[-1]*products
            for u in range(len(edges)):
                if parent[u]!=u:continue
                checked+=1
                todo=[(u,*codes)]
                while todo:
                    v,z,arcs=todo.pop()
                    v=root(v)
                    if z>=0:
                        if stamp[z]!=u:
                            stamp[z]=u
                            val[z]=v
                        elif val[z]!=v:join(val[z],v)
                    e=edges[root(v)]
                    for a,c,down in arcs:
                        if e[a]>=0:todo.append((e[a],c,down))
            good=[j for j in range(len(parent)) if j==parent[j]]
            index={old:i for i,old in enumerate(good)}
            edges=[[index[root(j)] if j>=0 else -1 for j in edges[i]] for i in good]
            assert all(j==-1 or edges[j][a]==i for i,line in enumerate(edges) for a,j in enumerate(line))
            if len(edges)==size:break
        filled=all(min(x)>=0 for x in edges)
        goal=None
        if n==5:
            # C X U = X U C with U = [t_ia;d, t_bd;c].
            v=walk(edges,(0,4,7,3,7,3))
            w=walk(edges,(4,7,3,7,3,0))
            goal=v>=0 and v==w
        print(json.dumps(dict(width=n,alphabet=d,subgroup=k,radius=radius,start=old,
            expanded=pre,names=len(edges),rounds=rounds,centers=checked,
            all_steps=filled,identity=goal)),flush=True)
        if goal or filled:
            if n==4:assert len(edges)=={6:336,9:360,12:330}[d]
            else:assert goal
            return len(edges)
    raise RuntimeError("radius cap")

if __name__=="__main__":
    assert __debug__
    for part in sys.argv[1:]:
        if part=="four":
            total=1
            for d in (6,9,12):
                total*=audit(4,d,d-3 if d!=6 else 0,160000)
            assert total==39916800
        elif part=="five":
            audit(5,8,0,180000)
        else:raise ValueError(part)
