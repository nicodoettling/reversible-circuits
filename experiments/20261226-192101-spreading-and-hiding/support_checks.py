"""Independent finite checks of the structural arguments, fixed word order."""
from collections import Counter
import itertools as it
import json
import re
import math
from pathlib import Path

def emit(**obj):
    print(json.dumps(obj),flush=True)

def apply(g,x):
    i,j,k=g
    assert len(set(g))==3
    return x^(((x>>i)&(x>>j)&1)<<k)

def act(word,x):
    for g in reversed(word):
        x=apply(g,x)
    return x

def verify_path(path,table,n):
    assert all(len(u)==len(path[0]) for u in path)
    for u,v in it.pairwise(path):
        start=min(next(i for i in range(len(u)) if u[i]!=v[i]),len(u)-4)
        assert u[:start]+u[start+4:]==v[:start]+v[start+4:]
        w=[table[c] for c in u[start:start+4]]
        x=[table[c] for c in v[start:start+4]]
        assert all(act(w,i)==act(x,i) for i in range(1<<n))
    emit(check="published paths, direct state tests",width=n,gates=len(path[0]),moves=len(path)-1,
         input_assignments=(1<<n)*(len(path)-1))
def published():
    text=Path("seven.tex").read_text().split("Seventeen moves and a rotation")[1]
    core=text.split("c@{"+chr(92)+"qquad}c}")[1].split(chr(92)+"end{array}")[0]
    rows=[line.replace(" ","").strip(chr(92)).split("&") for line in core.strip().splitlines()]
    words=[u for col in zip(*rows,strict=True) for u in col]
    assert len(words)==18 and words[0]=="abcabaaaa" and words[-1]=="hbcbhaaaa"
    verify_path(words,dict(zip("abchdefg",[(2,3,0),(1,4,0),(0,4,1),(2,3,1),
                                             (1,5,0),(4,5,1),(2,3,5),(4,5,0)])),6)
    text=Path("presentation.tex").read_text()
    pairs=re.findall(r"(\d+)&\\texttt\{([aUdXVbSY]{10})\}",text)
    ws=dict((int(i),w) for i,w in pairs)
    words=[ws[i] for i in range(53)]
    assert len(ws)==53 and words==json.loads(Path("faceproof.jsonl").read_text().splitlines()[-1])["path"]
    verify_path(words,dict(zip("aUdXVbSY",[(0,3,4),(0,4,3),(2,3,4),(2,4,3),
                                           (1,2,3),(1,2,4),(0,1,3),(0,1,4)])),5)
def signs():
    a=(1,2,0)
    b=(3,4,1)
    c=(5,6,1)
    q=(3,4,5)
    for n,w in [(5,[a,b,a,b]),(6,[a,q]),(7,[a,b,a,c])]:
        p=[act(w,x) for x in range(1<<n)]
        assert all(p[y]==x for x,y in enumerate(p))
        trans=sum(i<j for i,j in enumerate(p))
        assert trans=={5:2,6:14,7:26}[n]
        if n==7:
            for x in range(128):
                a0=((x>>2)&(x>>3)&(x>>4)&1)
                a1=(((x>>3)&(x>>4))^((x>>5)&(x>>6)))&1
                assert p[x]==x^a0^(a1<<1)
        emit(check="exceptional involution",width=n,transpositions=trans,lift_square=(-1)**(trans//2))

def span(B):
    s={0}
    for v in B:s|={x^v for x in s}
    return s
def connected(neighbors,permitted):
    unseen=set(permitted)
    start=unseen.pop()
    todo=[start]
    while todo:
        x=todo.pop()
        more=neighbors[x]&unseen
        todo.extend(more)
        unseen-=more
    return not unseen

def bases():
    Z=range(1,16)
    bases=[frozenset(x) for x in it.combinations(Z,4) if len(span(x))==16]
    assert len(bases)==840
    neighbors={s:{s.difference((x,)).union((x^y,)) for x,y in it.permutations(s,2)} for s in bases}
    checks=0
    for f in it.combinations(Z,3):
        keep=[B for B in bases if not B.intersection(f)]
        assert connected(neighbors,keep)
        checks+=1
    assert all(len(span(set(Z)-set(w)))==16 for w in it.combinations(Z,6))
    emit(check="dimension four, exchanges avoiding forbidden triples, simultaneous coverage",
         bases=len(bases),forbidden_triples=checks,six_vectors=math.comb(15,6))
def gluing():
    checks=parts=0
    for n in (5,6):
        physical={x for x in range(1<<n) if x.bit_count()>=2}
        low=100
        for i,k in it.permutations(range(n),2):
            for side in (0,1):
                allone=(1<<n)-1
                point=[allone^(j<<i) for j in (1,0)]
                model={*point,point[side]^(1<<k)}
                assert model<=physical
                for e in (0,1):
                    half={x for x in physical if x>>i&1==e}
                    regions=[]
                    for j in range(n):
                        if j in (i,k):continue
                        for z in range(1-e,2):
                            full={x for x in half if x>>j&1==z}
                            assert len(full)>=7
                            core=full-model
                            low=min(low,len(core))
                            assert len(core)>=4
                            regions.append(core)
                    assert set.union(*regions)==half-model
                    graph={r:{s for s,S in enumerate(regions) if R&S} for r,R in enumerate(regions)}
                    assert connected(graph,range(len(regions)))
                    checks+=1
                    parts+=len(regions)
        emit(check="minimum stabilizer part and connected coverage",width=n,
             choices=checks,parts=parts,minimum_remaining=low)
        checks=parts=0
def perm_mul(*ps):
    p=list(range(len(ps[0])))
    for q in reversed(ps):
        p=[q[j] for j in p]
    return tuple(p)
def anchors():
    tests=contexts=0
    for n in range(4,17):
        u=tuple(range(n))
        def cyc(j):
            p=list(u)
            p[0],p[1],p[j]=1,j,0
            return tuple(p)
        gens=[cyc(j) for j in range(2,n)]
        x=gens[-1]
        inv=lambda a:perm_mul(a,a)
        mul=perm_mul
        reps=[u,x,inv(x)]+[mul(inv(x),a) for a in gens[:-1]]
        assert len({r.index(n-1) for r in reps})==n
        prev=[u]+gens[:-1]+list(map(inv,gens[:-1]))
        normal={mul(a,b,r) for a,b,r in it.product(prev,prev,reps)}
        for r,q in it.product(reps,gens):
            assert mul(r,q) in normal
            contexts+=1
        for a in gens[:-1]:
            assert mul(inv(x),a,a)==mul(a,x)
            assert mul(inv(x),a,x)==mul(inv(a),inv(x),a)
            tests+=2
            for b in gens[:-1]:
                if a==b:continue
                assert mul(inv(x),a,b)==mul(b,inv(a),inv(x),a)
                tests+=1
    emit(check="anchor formulas modulo the sign",widths=[4,16],identities=tests,contexts=contexts)

def split():
    count=0
    for i,a,b,c,d in it.permutations(range(5)):
        G=lambda u,v,t:(u,v,t)
        L=lambda p,q:G(i,p,q)
        def U(a,b,c,d):
            return [L(a,d),G(b,d,c)]*2
        w=U(a,b,c,d)
        v=[G(a,b,c)]+w
        assert all(act(w,x)==x^(((x>>i)&(x>>a)&(x>>b)&1)<<c) for x in range(32))
        for p,q in it.permutations([a,b,c,d],2):
            assert all(act([L(p,q)]+v,x)==act(v+[L(p,q)],x) for x in range(32))
            count+=1
        cross=U(b,d,c,a)
        assert all(act([L(d,a)]+w+[L(d,a)],x)==act(w+cross,x) for x in range(32))
    emit(check="physical half actions and control changes",selectors=120,commutations=count)
def tree_cuts():
    # Normalized path of leaf increments. Every actual addition is a block of
    # consecutive increments of one sign, which can be grouped in all compositions.
    for r in range(1,8):
        count=worst=0
        def visit(L,R,path):
            nonlocal count,worst
            if (L,R)==(r,r):
                ds=[v-u for u,v in path]
                j=ds.index(max(ds))
                left,right=path[j]
                assert ds[0]==ds[-1]==0
                for t,(u,v) in enumerate(path):
                    other=(r-u)+(v-right)+left if t>=j else (r-right)+(left-u)+v
                    assert other==r+ds[t]-ds[j] and 0<=other<=r
                count+=1
                worst=max(worst,max(ds))
                return
            for k in range(1,r-L+1):visit(L+k,R,path+[(L+k,R)])
            for k in range(1,r-R+1):visit(L,R+k,path+[(L,R+k)])
        visit(0,0,[(0,0)])
        emit(check="two passes at a maximizing cut",length=r,signed_compositions=count,largest_imbalance=worst)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    published()
    signs()
    anchors()
    bases()
    gluing()
    split()
    tree_cuts()
