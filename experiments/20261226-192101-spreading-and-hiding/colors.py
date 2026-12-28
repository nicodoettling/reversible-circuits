"""Deterministic checks for trajectory recoloring. Python standard library only."""
import cmath
from collections import Counter, defaultdict
from fractions import Fraction as Q
import itertools as it
import json
import math

def emit(**obj):
    print(json.dumps(obj))

def gate(a,b,t):
    assert len({a,b,t})==3
    return (min(a,b),max(a,b),t)

def gates(n):
    return [gate(a,b,t) for t in range(n) for a,b in it.combinations(range(n),2) if t not in (a,b)]

def support(word):
    return set(i for g in word for i in g)

def table(word, names=None):
    """Bit plane evaluation, in rightmost-first convention."""
    names=sorted(support(word)) if names is None else list(names)
    m={x:i for i,x in enumerate(names)}
    q=1<<len(names)
    z=(1<<q)-1
    bits=[(z//((1<<(2<<i))-1))*(((1<<(1<<i))-1)<<(1<<i)) for i in range(len(names))]
    for a,b,t in reversed(word):
        bits[m[t]]^=bits[m[a]]&bits[m[b]]
    return tuple(bits)

def low(word,n):
    out=[]
    for a,b in it.combinations(range(n),2):
        u=(1<<a)|(1<<b)
        x=u
        for c,d,t in reversed(word):
            if (x>>c)&(x>>d)&1:x^=1<<t
        for t in range(n):
            if ((u^x)>>t)&1:
                out.append(gate(a,b,t))
    return sorted(out)

def local():
    counts=Counter()
    for i,j in [(0,0)]+[(i,j) for i,j in it.combinations(range(12),2) if i//3!=j//3]:
        x=list(range(12))
        x[j]=i
        word=tuple(gate(*x[k:k+3]) for k in range(0,12,3))
        classes=defaultdict(list)
        for perm in it.permutations(word):
            assert low(perm,12)==sorted(word)
            classes[table(perm)].append(perm)
            counts["orders"]+=1
        counts["patterns"]+=1
        for eq in classes.values():
            counts["classes"]+=1
            for tag in word:
                rest=[g for g in word if g!=tag]
                if support(rest).intersection(tag):continue
                laws=Counter((p.index(tag),tuple(g for g in p if g!=tag)) for p in eq)
                assert len(laws)==len(eq)
                for k,r in laws:
                    assert all((i,r) in laws for i in range(4))
                counts["tag_insertions"]+=len(laws)
    emit(check="all patterns with 11 or 12 wires",**counts)

def colorings():
    b=gate(0,1,2)
    c=gate(3,4,5)
    d=gate(6,7,8)
    good=[]
    # One single-tag reverse update then a fixed output of the joint update.
    for a in gates(15):
        if set(a)&support((b,c,d)):continue
        terminal=(a,b,c,d,a)
        pre=(b,c,a,d,a)
        root=(b,c,d,b,b)
        assert sorted(terminal[:4])==sorted(pre[:4])
        assert table(terminal[:4])==table(pre[:4])
        names=set(a)|set(b)|set(c)|set(d)
        assert table(pre[1:],names)==table(root[1:],names)
        assert sorted(g for g,n in Counter(terminal).items() if n%2)==sorted((b,c,d))
        assert low(terminal[:4],15)==sorted(terminal[:4])
        good.append(a)
    assert len(good)==60
    # Conditional on the erased trajectory, 60^2 equally likely choices in two cells.
    counts=Counter(tuple(sorted((a,b))) for a,b in it.product(good,repeat=2))
    assert max(counts.values())==math.factorial(2)
    emit(check="two disjoint cells",eligible=len(good),assignments=len(good)**2,
         histograms=len(counts),maximum_multiplicity=max(counts.values()))

def stationary():
    # Exhaustive two-marker reflecting toy on six slots, binary background.
    # This tests the process identity, not a physical Toffoli walk.
    letters=("a","b")
    states=[tuple(x) for x in it.product(("0","1","a","b"),repeat=6)
             if all(x.count(t)==1 and 1<=x.index(t)<=4 for t in letters)]
    f={x:min([abs(i-2) for i,g in enumerate(x) if g=="1"]+[3]) for x in states}
    p={}
    for x in states:
        p[x]=Counter()
        for i in range(3):
            block=x[i:i+4]
            marked=set(block)&set(letters)
            if marked:
                words=set(it.permutations(block))
            else:
                words=set(it.product(("0","1"),repeat=4))
            for w in words:
                y=x[:i]+w+x[i+4:]
                if not all(1<=y.index(t)<=4 for t in letters) or (("1" in w)!=("1" in block)):
                    y=x
                p[x][y]+=Q(1,3*len(words))
        assert sum(p[x].values())==1
    assert all(p[x][y]==p[y][x] for x in p for y in p[x])
    G={x:sum(prob*(f[y]-f[x]) for y,prob in p[x].items()) for x in p}
    v=max(sum(prob*(f[y]-f[x])**2 for y,prob in p[x].items()) for x in p)
    m=0
    # Compare martingales by exact integer scaling.
    d=math.lcm(*(g.denominator for g in G.values()))
    l={x:int(d*g) for x,g in G.items()}
    for x in p:
        for y in p[x]:
            for z in p[y]:
                path=[x,y,z]
                for j in (1,2):
                    a=path[j]
                    F=(f[a]-f[x])*d-sum(l[t] for t in path[:j])
                    B=(f[x]-f[a])*d-sum(l[t] for t in path[1:j+1])
                    assert 2*(f[a]-f[x])*d==F-B+l[x]-l[a]
                    m+=1
    emit(check="reversible displacement",states=len(p),trajectories_with_index=m,
         max_increment_variance=str(v))

def fourier():
    total=0
    worst=0
    for k in (2,3,4):
        for q in (2,3,4,5):
            letter=tuple(range(2*k))
            A=[letter]+[tuple(i for i in letter if i!=x) for x in letter]
            # Convolve on the exact residue group.
            law={tuple([0]*(k-1)):Q(1)}
            for space in A:
                new=Counter()
                for r,prob in law.items():
                    for x in space:
                        new[tuple((v+(i==x%k))%q for i,v in enumerate(r))]+=prob/len(space)
                law=new
            assert sum(law.values())==1
            cov=min(sum(i in a and j in a for a in A) for i,j in it.product(letter,repeat=2))
            err=sum(abs(law.get(r,0)-Q(1,q**(k-1))) for r in it.product(range(q),repeat=k-1))/2
            bound=0.
            for vec in it.product(range(q),repeat=k-1):
                if not any(vec):continue
                v=vec+(0,)
                unit=2j*math.pi/q
                phis=[sum(cmath.exp(unit*v[i%k]) for i in a)/len(a) for a in A]
                coeff=sum(float(prob)*cmath.exp(unit*sum(x*y for x,y in zip(r,vec)))
                          for r,prob in law.items())
                assert abs(math.prod(phis)-coeff)<1e-10
                s=k-max(Counter(v).values())
                assert sum(1-abs(a)**2 for a in phis)+1e-10>=8*cov*s/(q*q*k)
                bound+=abs(coeff)*.5
                total+=1
            assert float(err)<=bound+1e-10
            worst=max(worst,float(err))
    emit(check="residue Fourier identities",frequencies=total,buckets=[2,3,4],
         q=[2,3,4,5],maximum_small_tv=round(worst,8))

if __name__=="__main__":
    local()
    colorings()
    stationary()
    fourier()
