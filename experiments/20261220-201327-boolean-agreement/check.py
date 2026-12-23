"""Fixed rational controls for the agreement proof. No asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod, lcm
import json
import sys


def report(**fields):
    print(json.dumps(fields,default=str,sort_keys=True),flush=True)


def check_sweep():
    # Two public groups. Conditional laws built by a latent choice then
    # a draw from the corresponding 3-state distribution, with unequal weights.
    laws = (((2,(2,1,1)),(1,(0,3,1))),((1,(3,1,0)),(3,(1,1,2))))
    public = (Q(1,3),Q(2,3))
    pairs = []
    means = {}
    for z, group in enumerate(laws):
        prior = sum(t[0] for t in group)
        for i in range(3):
            means[3*z+i] = sum(Q(w*a[i],4*prior) for w,a in group)
        for i,j in product(range(3),repeat=2):
            u,v = 3*z+i,3*z+j
            joint = sum(Q(w*a[i]*a[j],16*prior) for w,a in group)
            pairs.append((u,v,public[z]*joint,public[z]*means[u]*means[v]))
    assert sum(t[2] for t in pairs)==sum(t[3] for t in pairs)==1
    cuts = {}
    for h in product(range(2),repeat=6):
        cuts[h] = tuple(sum(row[col] for row in pairs if h[row[0]]!=h[row[1]])
                        for col in (2,3))
    n,levels,flat = 0,0,0
    for f in product((Q(0),Q(1,3),Q(1)),repeat=6):
        center = [sum(means[i]*f[i] for i in range(3*z,3*z+3)) for z in range(2)]
        x = [v-center[i//3] for i,v in enumerate(f)]
        y = [v*abs(v) for v in x]
        B,D = [sum(row[col]*(x[row[0]]-x[row[1]])**2 for row in pairs)/2
               for col in (2,3)]
        integral = [Q(0),Q(0)]
        a,eps = Q(3,4),Q(0)
        points = sorted(set(y+[Q(-1),Q(1)]))
        for lo,hi in zip(points,points[1:]):
            h = tuple(int(t>lo) for t in y)
            S,G = cuts[h]
            eps=max(eps,a*G-S)
            integral[0]+=(hi-lo)*S
            integral[1]+=(hi-lo)*G
            levels+=1
        exact = [sum(row[col]*abs(y[row[0]]-y[row[1]]) for row in pairs)
                 for col in (2,3)]
        assert integral==exact and integral[1]>=D
        assert integral[0]**2 <= 8*B*D
        assert B >= a*a*D/8-a*eps/2
        n+=1
        flat+=int(D==0)
    report(test="sweep",public_groups=2,cuts=len(cuts),vectors=n,
           thresholds=levels,zero_variance=flat)
    # Calculate parity disagreement by explicit summation over change flags.
    cases=0
    for S,G in cuts.values():
        for r in range(1,6):
            def parity(p):
                return sum(prod(p if b else 1-p for b in flips)
                           for flips in product((0,1),repeat=r) if sum(flips)%2)
            assert parity(S)==(1-(1-2*S)**r)/2<=r*S
            assert 1-2*parity(G)==(1-2*G)**r
            cases+=1
    report(test="parity",cases=cases)


def check_clocks():
    for a,Q0,N in ((4,1,33),(9,2,76),(20,4,111),(21,5,151)):
        m=a//2
        J=(N-a-1)//m
        prev=[a+1]
        entries=0
        for i in range(J):
            cur=list(range(a+2+i*m,a+2+(i+1)*m))
            for t in cur:
                assert a<t<=N and set(prev)<=set(range(t-a,t))
                entries+=1
            prev=cur
        assert m>=2*Q0
        report(test="overlap",a=a,Q=Q0,N=N,whole_blocks=J,entries=entries)
    for b,h,s in ((25,2,4),(48,4,8),(100,7,14)):
        H=h+s
        intervals=[range(b+j*H+1,b+(j+1)*H+1) for j in range(b//H)]
        flat=[t for u in intervals for t in u]
        assert len(flat)==len(set(flat)) and min(flat)==b+1 and max(flat)<=2*b
        report(test="two_block",b=b,h=h,s=s,entries=len(flat))


def check_swaps():
    gates=[(x,y,z) for x,y in combinations(range(6),2) for z in range(6)
           if z not in (x,y)]
    def apply(state,g):
        x,y,z=g
        if state>>x & state>>y & 1:
            state^=1<<z
        return state
    n=0
    for a,b in product(gates,repeat=2):
        if not set(a).isdisjoint(b):
            continue
        assert a!=b
        for v in range(64):
            assert apply(apply(v,b),a)==apply(apply(v,a),b)
            n+=1
    assert n==180*64
    report(test="native_commutation",wires=6,letters=len(gates),state_checks=n)


def check_spectrum(q,l):
    # Three disjoint native gate labels, with the third as reference.
    # Enumerate orientation distributions. Columns denote c_j-c_{j+1}.
    pairs = [(0,1),(1,2),(2,0)]*2
    cols = ([(1,0),(0,1),(1,1)]*2 if l==2 else [(1,)]*6)
    size=2*l
    # Cosines of 2 pi r/q, exactly rational on these four cyclic groups.
    cosine={2:[1,-1],3:[1,Q(-1,2),Q(-1,2)],
            4:[1,0,-1,0],6:[1,Q(1,2),Q(-1,2),-1,Q(-1,2),Q(1,2)]}[q]
    rows=list(product(range(q),repeat=size))
    cases=0
    zero=0
    for dropped in (None,*range(len(pairs))):
        counts=Counter()
        for flips in product(range(2),repeat=len(pairs)):
            if dropped is not None and flips[dropped]:
                continue
            word=[0]*size
            for j,(a,b) in enumerate(pairs):
                g=(a,b)[flips[j]]
                if g<2:
                    for k,u in enumerate(cols[j]):
                        word[l*g+k]+=u
            counts[tuple(v%q for v in word)]+=1
        den=sum(counts.values())
        mass=Q(0)
        for u in rows:
            hist=Counter()
            for word,c in counts.items():
                hist[sum(x*y for x,y in zip(word,u))%q]+=c
            square=sum(Q(h1*h2,den**2)*cosine[(a-b)%q]
                       for a,h1 in hist.items() for b,h2 in hist.items())
            factors=Q(1)
            coarse=Q(1)
            labels=u+(0,)*l
            for j,(a,b) in enumerate(pairs):
                angle=sum(x*(labels[l*a+k]-labels[l*b+k])
                          for k,x in enumerate(cols[j]))%q
                if j!=dropped:
                    factors*=(1+Q(cosine[angle]))/2
                if angle:
                    coarse*=1-Q(2,q*q)
            assert square==factors
            assert square<=coarse**2*(1 if dropped is None else 4)
            cases+=1
            zero+=int(square==0)
            mass+=square
        assert mass==len(rows)*sum(Q(c,den)**2 for c in counts.values())
    report(test="character_factors",modulus=q,columns=l,group=q**size,
           character_checks=cases,zeros=zero)


def check_tensor():
    for w,groups in [(3,(1,1)),(5,(2,1)),(8,(2,2,1)),(4,(0,1))]:
        n=sum(groups)
        offsets=[sum(groups[:i]) for i in range(len(groups))]
        erase=Counter()
        for choices in product(range(2*w),repeat=len(groups)):
            lost=tuple(offsets[i]+x for i,x in enumerate(choices) if x<groups[i])
            erase[lost]+=1
        for mask in range(1,1<<n):
            survive=sum(v for lost,v in erase.items()
                        if all((mask>>i)&1==0 for i in lost))
            assert Q(survive,(2*w)**len(groups))<=1-Q(1,2*w)
        report(test="tensorization",w=w,groups=groups,
               patterns=(2*w)**len(groups),products=(1<<n)-1)


def check_labels(d,q,l):
    choices=list(product(range(q),repeat=l))
    count=Counter()
    for tail in product(choices,repeat=d-1):
        a=((0,)*l,)+tail
        r=d-max(Counter(a).values())
        assert sum(x!=y for x,y in product(a,repeat=2))>=d*r
        count[r]+=1
    for r,num in count.items():
        assert num<=comb(d,r)*q**(l*r)
    report(test="label_counts",d=d,modulus=q,l=l,by_exceptions=dict(count))


def check_native_layer():
    # On three wires a target specifies both controls.
    def table(word):
        state=list(range(8))
        for t in reversed(word):
            mask=7^(1<<t)
            state=[x^(1<<t) if x&mask==mask else x for x in state]
        return tuple(state)
    m,w=8,5
    words=list(product(range(3),repeat=m))
    products={y:table(y) for y in product(range(3),repeat=4)}
    full=[table(x) for x in words]
    def partition(starts):
        uncovered=[i for i in range(m) if all(not j<=i<j+4 for j in starts)]
        cells=defaultdict(list)
        for i,x in enumerate(words):
            key=tuple(x[j] for j in uncovered),tuple(products[x[j:j+4]] for j in starts)
            cells[key].append(i)
        for cell in cells.values():
            assert len({full[i] for i in cell})==1
        return tuple(cells.values())
    singles=[partition([j]) for j in range(w)]
    layers=singles+[partition([0,4]),partition([])]
    den=lcm(*(len(c) for groups in singles for c in groups))
    scale=2*w*den
    count=0
    for f in [[1]*len(words),[i%7 for i in range(len(words))],
              [x[0]*2+x[4] for x in words]]:
        mean=[w*den*t for t in f]
        second=[w*den*t*t for t in f]
        for groups in singles:
            for c in groups:
                a=sum(f[i] for i in c)*(den//len(c))
                b=sum(f[i]**2 for i in c)*(den//len(c))
                for i in c:
                    mean[i]+=a
                    second[i]+=b
        var=[scale*y-x*x for x,y in zip(mean,second)]
        assert all((mean[i]-scale*f[i])**2<=var[i] for i in range(len(f)))
        for groups in layers:
            for c in groups:
                # Conditional on this complete cell the law is uniform.
                D=len(c)*sum(f[i]**2 for i in c)-sum(f[i] for i in c)**2
                B=len(c)*sum(var[i] for i in c)
                A=len(c)*sum(mean[i]**2 for i in c)-sum(mean[i] for i in c)**2
                assert D*scale**2<=2*w*B
                assert A<=2*D*scale**2+2*B
                count+=1
    report(test="native_erasure",wires=3,M=m,words=len(words),cells_times_vectors=count,
           layer_counts=[len(g) for g in layers])


if __name__=="__main__":
    report(test="metadata",version=sys.version.split()[0],seed=None,
           base_commit="2fd03c2d382715024983f6dbe1bc3a86f889259d")
    check_sweep()
    check_clocks()
    check_swaps()
    check_native_layer()
    for q,l in ((2,1),(2,2),(3,1),(3,2),(4,1),(6,1)):
        check_spectrum(q,l)
    check_tensor()
    for params in ((6,2,2),(5,3,2),(6,4,1),(5,6,1)):
        check_labels(*params)
