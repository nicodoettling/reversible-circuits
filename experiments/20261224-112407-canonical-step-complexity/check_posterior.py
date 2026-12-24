"""Exact finite controls for the native posterior proof. No random instances."""
from itertools import combinations, permutations
from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from math import comb, factorial
from check_step import emit, extensions, gates


def bit_tables(n):
    rows=1<<n
    return tuple(int.from_bytes(bytes([sum(int((8*k+i)>>j&1)<<i for i in range(8))
                                       for k in range(rows//8)]),"little")
                 for j in range(n))


def eval_word(w,inputs):
    z=list(inputs)
    for a,b,t in reversed(w):
        z[t]^=z[a]&z[b]
    return tuple(z)


def recodings(w,n):
    # Enumerate first-executed gates consistent with outputs. Every differing
    # target must be used at least once, so once in this check. Remove it
    # by composing on the right, by permuting the input table columns.
    inputs=bit_tables(n)
    out=eval_word(w,inputs)
    def visit(suffix,remaining):
        rows=eval_word(w+suffix,inputs)
        diff={i for i,(x,y) in enumerate(zip(inputs,rows)) if x!=y}
        assert len(diff)==remaining
        if not remaining:
            return [tuple(reversed(suffix))]
        words=[]
        for t in diff:
            delta=rows[t]^inputs[t]
            for a,b in combinations(range(n),2):
                if t in (a,b) or delta!=inputs[a]&inputs[b]:
                    continue
                words.extend(visit(suffix+((a,b,t),),remaining-1))
        return words
    possible=visit((),len(w))
    assert all(eval_word(z,inputs)==out for z in possible)
    return set(possible)


def windows():
    for k in range(5):
        # Wraparound padding segment relabeled bijectively to k+1 cyclic p's.
        pad=tuple((i+1,5+i,i) for i in range(k))
        data=tuple((9,10,11+i) for i in range(4-k))
        w=pad+data
        possible=recodings(w,15)
        assert possible=={s for s in permutations(w) if tuple(t for t in s if t in pad)==pad}
        emit("actual four-letter fiber",padding=k,representatives=len(possible))


def scaffold():
    for v,edges,t,s in [(2,[(0,1)],1,0),(3,[(0,2),(1,2)],2,0),
                        (3,[(0,1),(0,2)],2,1)]:
        L=v*(t+s)
        profile=[]
        for j in range(L+1):
            letters=gates(v,edges,t,s)
            # Construct the prescribed chain markers with fresh private targets.
            def build(data):
                b=100
                D=[(b,120+a,200+a) for a in range(j)]
                H=[(u,b,300+u) for u in range(v)]
                return data+D+H
            naked=build(gates(v,[],t,s))
            base=1
            r=j
            for _ in range(v):
                base*=comb(r+t+s,t+s)
                r+=t+s+1
            assert base==extensions(naked)
            actual=build(letters)
            E=extensions(actual)
            for u,z in edges:
                assert extensions(actual+[(u,100,401),(u,z,402),(u,z,403)])==E
            profile.append(E)
        raw=sum((-1)**(L-j)*comb(L,j)*p for j,p in enumerate(profile))
        assert raw==extensions(letters)
        emit("scaffold",vertices=v,edges=edges,s=s,t=t,profile=profile,count=raw)


def reduced_kernel(m,lag):
    # Seven data labels. At m=8 one is an additional blank.
    # x=0, y=1, H1=2, H2=3, H*=4, S=5, F=6
    W=list(permutations(range(m)))
    index={z:i for i,z in enumerate(W)}
    @lru_cache(None)
    def visible(w,fine):
        return tuple(tuple(i for i in w if i in a)
                     for a in ((0,2,4,5,6),(1,3,5,6),(2,3,4))+(((0,1),) if fine else ()))
    classes=({}, {})
    for fine in (0,1):
        for i,z in enumerate(W):
            classes[fine].setdefault(visible(z,fine),[]).append(i)
    groups=[]
    for j in range(m-3):
        part=defaultdict(list)
        for i,z in enumerate(W):
            part[z[:j]+z[j+4:]].append(i)
        assert all(len(A)==24 for A in part.values())
        groups.extend(part.values())
    def forward(y):
        x=[24*(m-3)*v for v in y]
        for group in groups:
            a=sum(y[i] for i in group)
            for i in group:
                x[i]+=a
        return x
    def cell(w,fine):
        return classes[fine][visible(w,fine)]
    def path(source,target):
        cur=list(source)
        yield tuple(cur)
        for j,a in enumerate(target):
            u=cur.index(a)
            while u>j:
                cur[u-1],cur[u]=cur[u],cur[u-1]
                u-=1
                yield tuple(cur)
    tail=tuple(range(7,m))
    a=(0,1,2,3,4,5,6)+tail
    b=(1,0,2,3,4,5,6)+tail
    assert len(cell(a,0))==len(cell(a,1))+len(cell(b,1))
    ratio=Q(len(cell(a,1)),len(cell(a,0)))
    assert ratio==Q(2,3)
    answers=[]
    for left,right in ((0,1),(1,0)):
        c=(2,3,4,5,left,6,right)+tail
        assert cell(c,0)==cell(c,1)
        y=[0]*len(W)
        for i in cell(c,0):
            y[i]=1
        for _ in range(lag):
            y=forward(y)
        assert sum(y)==len(cell(c,0))*(48*(m-3))**lag
        def value(w,fine):
            A=cell(w,fine)
            return Q(sum(y[i] for i in A),len(A))
        r=[]
        for root,fine in ((a,0),(a,1),(b,1)):
            prod=Q(1)
            prev=root
            for z in path(root,c):
                if visible(z,fine)!=visible(prev,fine):
                    l1,l2=value(prev,fine),value(z,fine)
                    assert l1>0 and l2>0
                    psi=l1/(l1+l2)
                    prod*=psi/(1-psi)
                prev=z
            assert value(root,fine)==prod*value(c,fine)
            r.append(prod)
        if r[1]!=r[2]:
            assert (r[0]-r[2])/(r[1]-r[2])==ratio
        answers.append((value(a,1),value(b,1)))
    assert answers[0][0]>answers[1][0] and answers[0][1]<answers[1][1]
    emit("posterior by odds",labels=m,states=len(W),lag=lag,
         coarse=len(classes[0]),fine=len(classes[1]),ratio=str(ratio),
         comparisons=[(x>y)-(x<y) for x,y in answers])


if __name__=="__main__":
    windows()
    scaffold()
    reduced_kernel(7,7**3)
    reduced_kernel(8,16)
