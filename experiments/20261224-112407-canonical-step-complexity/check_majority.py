"""Exact controls for the single-observation decision proof, Python stdlib."""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import permutations, product, combinations
from fractions import Fraction as Q
from math import comb, factorial
from check_posterior import recodings
from check_step import extensions, emit


def word_pairs(pairs):
    return [(*g,10000+i) for i,g in enumerate(pairs)]


def ratio(data):
    pairs, a, b = data
    z=max(i for i,g in enumerate(pairs) if a in g)
    return Q(extensions(word_pairs(pairs)),extensions(word_pairs(pairs[:z]+pairs[z+1:])))


def initial(extra):
    s=[(5+i,1) for i in range(extra)] + [(0,1)]*bool(extra)
    return s+[(0,2)]+[(1,3)]*3,0,1


def add(data,op):
    old,a,b=data
    e=max(map(max,old))+1
    r,s,k=op
    a1=[(b,e)]
    if not s:
        a1 += [(b,e+3+i) for i in range(r-1)]
    else:
        a1 += [(e,e+3+i) for i in range(r-1)]+[(e,e+1)]
        a1 += [(b,e+4+r+i) for i in range(s)]+[(b,e+1)]
    a1 += [(e,e+2),(b,a)] + [(b,e+200+i) for i in range(k-1)]
    return old+a1,e,b


def params(op):
    r,s,k=op
    a=r+s+2 if s else r
    return (a,2+Q(s,r+1) if s else Q(r),k)


def val(op,t):
    a,v,k=params(op)
    return k+v*(1+1/(Q(t)+a))


def maps():
    return [(r,s,k+i) for i in range(60)
            for r,s,k in [(10,10,1),(1,0,3),(3,0,1),(2,4,1),(1,3,1),(4,4,2)]]


def calibrate():
    m=maps()
    last=4
    for op in m:
        assert val(op,64)<=last
        last=val(op,4)
        a,v,k=params(op)
        assert v/(3+a)**2<=Q(1,2) and val(op,10**40)>=3 and 1+a+k<=100
    assert last>=64
    tests=0
    for i,op in enumerate(m[:6]):
        d=initial(i)
        assert ratio(d)==4
        for op1 in (op,m[(i+2)%6],m[(i+1)%6]):
            t=ratio(d)
            d=add(d,op1)
            assert ratio(d)==val(op1,t)
            tests+=1
    emit("interval cover",maps=len(m),composition_counts=tests,endpoint=str(last))
    for j in (8,44,128):
        maxerr=Q(0)
        for k in (1,9,151,1<<j,(1<<j)-1):
            t=target=4+Q(k,1<<j)
            path=[]
            for _ in range(3*j):
                op=next(op for op in m if val(op,64)<=t<=val(op,4))
                path.append(op)
                a,v,q=params(op)
                t=v/(t-q-v)-a
                assert 4<=t<=64
            approx=4
            for op in reversed(path):
                approx=val(op,approx)
            err=abs(approx-target)
            assert err<=60*Q(1,2)**(3*j)
            maxerr=max(maxerr,err)
        emit("dyadic mesh",s=j,examples=5,error_below_two_to_minus=3*j-6,
             strict=maxerr<60*Q(1,2)**(3*j))


def canon(w):
    mapping={}
    def f(i):
        return mapping.setdefault(i,len(mapping))
    out=[(*sorted((f(a),f(b))),f(t)) for a,b,t in w]
    return tuple(out),len(mapping)


def rigids(w):
    # Derive the target-control partial order in the four positions only.
    expected=set()
    for z in permutations(w):
        if all(z.index(g)<z.index(h) for i,g in enumerate(w)
               for h in w[i+1:] if g[2] in h[:2] or h[2] in g[:2]):
            expected.add(z)
    return expected


def real_windows():
    windows=set()
    for m in (1,2):
        data=[(0,1,i+5) for i in range(m)]
        j=[(5+i,11+i,10+i) for i in range(m)]
        x,y=(0,2,7),(1,3,8)
        for t in (1,3,10):
            L=[(20+i%7,10+m+(i+1)%7,10+m+i%7) for i in range(t)]
            # Choose arrays disjoint for wrap and the last u.
            L[-1]=(L[-1][0],30,L[-1][2])
            suffix=[(7,8,30),(30,41,40),(50,42,41),(51,43,42),(52,44,43)]
            for u in permutations(data+j):
                if not all(u.index(data[i])<u.index(j[i]) and
                           (not i or u.index(j[i-1])<u.index(j[i])) for i in range(m)):
                    continue
                z=list(u)+L
                for a,b in permutations(range(len(z)+2),2):
                    w=z.copy()
                    w.insert(min(a,b),x if a<b else y)
                    w.insert(max(a,b),y if a<b else x)
                    w+=suffix
                    for k in range(len(w)-3):
                        windows.add(canon(w[k:k+4]))
    sizes=Counter()
    for w,n in sorted(windows):
        real=recodings(w,n+1)
        assert real==rigids(w)
        sizes[len(real)]+=1
    emit("gate fibers",examples=len(windows),physical_equivalents=sizes)


def wire_poset(word):
    last={}
    pred={}
    for gate in word:
        pred[gate]=set()
        for wire in gate:
            if wire in last:
                x=last[wire]
                pred[gate].add(x)
                pred[gate]|=pred[x]
            last[wire]=gate
    return pred


def stats(word,x,y):
    # Count the coefficients of h(i_x)-h(i_y), for arbitrary h.
    pred=wire_poset(word)
    n=len(word)
    masks=[sum(1<<word.index(z) for z in pred[g]) for g in word]
    @lru_cache(None)
    def visit(A):
        if not A:
            return 1,[0]*n
        vec=[0]*n
        size=0
        for i,g in enumerate(word):
            if (A>>i)&1 and not (masks[i]&A):
                m,v=visit(A-(1<<i))
                size+=m
                vec=[a+b for a,b in zip(vec,v)]
                vec[n-A.bit_count()]+=m*((g==x)-(g==y))
        return size,vec
    return visit((1<<n)-1)


def records(p,az,aw):
    # Two chains of length p-1 and a remaining element after a prefix.
    def side(b,k,base):
        z=[(b,base+i,base+10+i) for i in range(p-1)]
        return z+[(b+1,base+k-1 if k else base+9,base+19)]
    P=side(0,az,40)
    Q0=side(2,aw,80)
    x,y,S,G,g1,g2=[(a,b,120+i) for i,(a,b) in enumerate(
        [(1,0),(3,2),(0,2),(1,3),(1,0),(3,2)])]
    U=P+Q0
    d=[G,g1,g2,S]+U
    jc=[(v[2],200+i+1,200+i) for i,v in enumerate(d)]
    last=200+len(d)
    R=jc+[(300,400,last),(x[2],y[2],400),(400,500,600)]
    a=[x,S,y,G,g1,g2]+U+R
    b=[y,S,x,G,g1,g2]+U+R
    c=U+[S,x,y,G,g1,g2]+R
    assert all(len(set(g))==3 for g in a)
    swap={x:y,y:x}
    rel=wire_poset(a)
    assert wire_poset(b)=={swap.get(k,k):{swap.get(z,z) for z in v} for k,v in rel.items()}
    A,h0=stats(a,x,y)
    B,h1=stats(b,x,y)
    assert A==B and h0==[-i for i in h1]
    assert sum((len(a)-i)*u for i,u in enumerate(h0))>0
    C,h2=stats(c,x,y)
    c0=extensions([G,g1,g2]+R)
    delta=extensions(P)*extensions(Q0[:-1])-extensions(P[:-1])*extensions(Q0)
    coeff=c0*comb(2*p-1,p)*delta
    e=[0]*len(a)
    e[2*p],e[2*p+2]=coeff,-coeff
    assert h2==e
    return (A,C,coeff)


def all_records():
    for p in (2,3,4):
        tests=[records(p,a,b) for a,b in product(range(p),repeat=2)]
        emit("projection identity",p=p,pairs=p*p,
             checks=tests if p<4 else [min(tests),max(tests)])
def interpolate(points,a,b,at_zero):
    # Homogeneous solve with one free coordinate set to one.
    rows=[[Q(x)**i for i in range(a+1)]+
          [-y*Q(x)**i for i in range(b+1)] for x,y in points]
    cols=a+b+2
    piv=[]
    for i in range(cols):
        j=next((k for k in range(len(piv),len(rows)) if rows[k][i]),None)
        if j is None:
            continue
        r=len(piv)
        rows[r],rows[j]=rows[j],rows[r]
        rows[r]=[q/rows[r][i] for q in rows[r]]
        for k in range(len(rows)):
            if k!=r and rows[k][i]:
                rows[k]=[x-rows[k][i]*y for x,y in zip(rows[k],rows[r])]
        piv.append(i)
    v=[Q(0)]*cols
    v[next(j for j in range(cols) if j not in piv)]=Q(1)
    for k,i in enumerate(piv):
        v[i]=-sum(x*y for x,y in zip(rows[k],v))
    x=v[:a+1]
    y=v[a+1:]
    if not at_zero:
        x=x[::-1]
        y=y[::-1]
    while not x[0] and not y[0]:
        x=x[1:]
        y=y[1:]
    return x[0]/y[0]


def double_fit():
    for tags in [[(0,5),(1,5),(2,6)],[(0,5),(0,6),(1,5),(1,6)],
                 [(0,5),(0,6),(1,5),(1,7),(2,6)]]:
        V=tags.copy()
        passed=0
        acc=1
        steps=[]
        while V:
            z=V[-1]
            l=len(V)
            h=[]
            for r in range(1,2*l+2):
                detached=V[:-1]+[(z[0],1000+t) for t in range(r-1)]+[(z[0],30),(30,z[1])]
                values=[]
                for j in range(2*(l+r)+1):
                    closed=detached+[(40,500+i) for i in range(j)]+[(40,v) for v in sorted(set(a for a,b in V))]
                    values.append((j,ratio((closed,30,40))))
                    passed+=1
                y=interpolate(values,l+r,l+r-1,False)*(l+r)
                assert y==Q(extensions(word_pairs(detached)),extensions(word_pairs(detached[:-1])))
                h.append((r,y))
            f=interpolate(h,l,l,True)
            steps.append(str(f))
            assert f==Q(extensions(word_pairs(V)),extensions(word_pairs(V[:-1])))
            acc*=f
            V.pop()
        assert acc==extensions(word_pairs(tags))
        emit("double interpolation",size=len(tags),ratios=steps,count=int(acc),samples=passed)


def positions():
    # Rectangle constants rescaled for this purely combinatorial routing test.
    for l in (16,32):
        pairs=list(combinations(range(l),2))
        corner=list(product(range(l//8,l//4),range(l-l//4,l-l//8)))
        allpaths=Counter()
        for (i,j),(a,b) in product(pairs,corner):
            u,v=i,j
            for k in ((1,0) if 2*i<l else (0,1)):
                while (u,v)[k]!=(a,b)[k]:
                    src=u,v
                    if k:
                        v+=int(v<b) or -1
                    else:
                        u+=int(u<a) or -1
                    assert 0<=u<v<l
                    assert v-u>=min(j-i,l//4)
                    assert any({src[k],(u,v)[k]}<=set(range(r,r+4))
                               and src[1-k] not in range(r,r+4) for r in range(l))
                    allpaths[src,(u,v)]+=1
            assert (u,v)==(a,b)
        assert max(allpaths.values())<=4*l**3
        emit("position routing",slots=l,paths=len(pairs)*len(corner),
             directed_edges=len(allpaths),max_use=max(allpaths.values()))


def reduced_sign():
    # Two sides of size 2. First is independent, second is a chain.
    # Test the sign without collector gates, forcing x,S,y at start.
    # z=0, g=1, w=2, g'=3, x=4, y=5, S=6.
    W=list(permutations(range(7)))
    groups=[]
    for j in range(7):
        part=defaultdict(list)
        for i,z in enumerate(W):
            part[z[:j]+z[j+4:]].append(i)
        groups.extend(part.values())
    def forward(y):
        x=[24*7*v for v in y]
        for group in groups:
            a=(24//len(group))*sum(y[i] for i in group)
            for i in group:
                x[i]+=a
        return x
    def accept(z):
        u,g,w,gp,x,y,s=map(z.index,range(7))
        return int(g<s and gp<s and gp<w<y and u<x and s<x and s<y)
    v=[accept(z) for z in W]
    initial=sum(v)
    lag=7**3
    a=W.index((4,6,5,0,1,2,3))
    b=W.index((5,6,4,0,1,2,3))
    for j in range(lag):
        v=forward(v)
    assert sum(v)==initial*(48*7)**lag
    assert v[a]>v[b]>0
    assert v[a]-v[b]<(v[a]+v[b])//100
    emit("late sign without collectors",slots=7,states=len(W),steps=lag,
         starts=[a,b],forward_more_likely=True,terminal_orders=initial,
         excess_order_bits=(v[a]+v[b]).bit_length()-(v[a]-v[b]).bit_length()+1)


def killed():
    # Small physical poset d_1<J_1<... and d_2<J_2. Both probes free.
    for l in (6,7):
        W=[z for z in permutations(range(l)) if z.index(2)<z.index(4)<z.index(5)
           and z.index(3)<z.index(5) and (l==6 or z.index(5)<z.index(6))]
        idx={z:i for i,z in enumerate(W)}
        H=[i*i+3*i for i in range(l)]
        d=defaultdict(int)
        for z in W:
            i,j=z.index(0),z.index(1)
            if i>=j:
                continue
            full=reduced=one=0
            for s in range(l):
                w=range(s,min(l,s+4))
                family=[z[:s]+p+z[s+4:] for p in permutations(z[s:s+4]) if z[:s]+p+z[s+4:] in idx]
                step=sum(H[u.index(0)]-H[u.index(1)] for u in family)*(24//len(family))
                full+=step
                if i in w and j in w:
                    assert step==0
                else:
                    reduced+=step
                    assert all(u.index(0)<u.index(1) for u in family)
                one+=sum((H[a] if i in w else H[i])-(H[a] if j in w else H[j]) for a in w)*(24//len(w))
                d[len(family)]+=1
            assert reduced==full==one
        emit("killed operator",slots=l,states=len(W),proposal_classes=d)


if __name__=="__main__":
    real_windows()
    all_records()
    calibrate()
    double_fit()
    positions()
    killed()
    reduced_sign()
