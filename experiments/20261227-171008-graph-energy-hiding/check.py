"""Independent finite calculations for the graph reductions. Python standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product, permutations, combinations
from functools import lru_cache
import json

def emit(**kwargs):
    print(json.dumps(kwargs, sort_keys=True), flush=True)

@lru_cache(None)
def action(word):
    # Three wires. Each target has the other two wires as its controls.
    def evaluate(x):
        for t in reversed(word):
            m = 7 ^ (1 << t)
            if x & m == m:
                x ^= 1 << t
        return x
    return tuple(map(evaluate,range(8)))

def walk():
    words=list(product(range(3), repeat=5))
    buckets=defaultdict(list)
    for u in product(range(3),repeat=4):
        buckets[action(u)].append(u)
    nextstep={}
    for x,i in product(words,range(2)):
        pool=buckets[action(x[i:i+4])]
        law=Counter({x:Q(1,2)})
        for u in pool:
            y=x[:i]+u+x[i+4:]
            assert action(y)==action(x)
            law[y]+=Q(1,2*len(pool))
        assert sum(law.values())==1
        nextstep[x,i]=law
    # Conditional on the first sign. Subsequent locations are uniform.
    laws=[Counter(),Counter()]
    for x,i in product(words,range(2)):
        dist=nextstep[x,i]
        for t in range(1,5):
            out=Counter()
            for y,q in dist.items():
                for j in (0,1):
                    for z,p in nextstep[y,j].items():
                        out[z]+=q*p/2
            dist=out
        for y,q in dist.items():
            laws[i][x,y]=q/len(words)
    assert all(sum(p.values())==1 for p in laws)
    keys=set(laws[0])|set(laws[1])
    d=sum(abs(laws[0][u]-laws[1][u]) for u in keys)/2
    assert 0<d<1
    for x,y in keys:
        assert action(x)==action(y)
        assert laws[0][x,y]==laws[1][x[::-1],y[::-1]]
    # Odd-width toy. Double it by an independent balanced wire marker to split ties.
    def spin(x,y,marker):
        diff=laws[0][x,y]-laws[1][x,y]
        return (1 if diff>0 else -1) if diff else (-1)**marker
    p,q=[sum(m for (x,y),m in law.items() for marker in (0,1)
             if spin(x,y,marker)==1)/2 for law in laws]
    assert p+q==1 and p-q==d
    value=p*(1-q)+q*(1-p)
    assert value==(1+d*d)/2
    emit(test="two opposite first locations",width=3,length=5,attempts=5,approximation="none",
         vertices=len(keys),words=len(words),TV=str(d),max_cut_with_tie_marker=str(value))

def even():
    # A finite even-width sign experiment on actual Toffoli words using two attempts
    # would require large tables. Test fixed-orbit tie splitting on a symmetric synthetic law.
    n=4
    gates=[(a,b,t) for a,b in combinations(range(n),2) for t in range(n) if t not in (a,b)]
    weights=Counter()
    for a,b,c in product(gates,repeat=3):
        weights[(a,b,a),(b,c,b)]=1+(a[2]==c[2])
    assert sum(v*(1 if x[0][-1]<n//2 else -1) for (x,y),v in weights.items())==0
    emit(test="wire-symmetric fixed ties",width=n,fixed=len(weights))

def edges(cycle):
    return frozenset(tuple(sorted(e)) for e in zip(cycle,cycle[1:]+cycle[:1]))

def cycles():
    hexes={edges((0,)+s) for s in permutations(range(1,6))}
    pairs={edges(s[:3])|edges(s[3:]) for s in permutations(range(6))}
    assert (len(hexes),len(pairs))==(60,10)
    compatible=[g for g in hexes if all((i<3)!=(j<3) for i,j in g)]
    assert len(compatible)==6
    configs=list(product((0,1),repeat=6))
    for g in hexes|pairs:
        matches=[sum(x[i]!=x[j] for i,j in g) for x in configs]
        assert max(matches)==(4 if g in pairs else 6)
        tri=any(all(tuple(sorted(t)) in g for t in combinations(u,2)) for u in combinations(range(6),3))
        assert tri==(g in pairs)
    checked=0
    for p,q in product((Q(i,4) for i in range(5)),repeat=2):
        c=p+q-2*p*q
        w=p*(1-p)+q*(1-q)
        assert c-w==(p-q)**2
        masses=[]
        for x in configs:
            a,b=sum(x[:3]),sum(x[3:])
            masses.append(p**a*(1-p)**(3-a)*q**b*(1-q)**(3-b))
        assert sum(masses)==1
        for g in hexes|pairs:
            j=Q(sum((i<3)==(l<3) for i,l in g),6)
            val=sum(m*sum(x[i]!=x[l] for i,l in g) for m,x in zip(masses,configs))/6
            assert val==c-j*(p-q)**2
            if g in pairs or g in compatible:
                me=Q(1,2)+(val-(5*c+w)/6)/2
                assert (1-me if g in pairs else me)>=Q(1,2)+(p-q)**2/12
            checked+=1
    emit(test="all six-vertex cycles and triangle pairs",hexagons=len(hexes),alternating=len(compatible),
         triangle_pairs=len(pairs),spin_assignments=len(configs),expectations=checked)

def group():
    # The nonabelian group of all bijections of three symbols, and its even subgroup.
    G=list(permutations(range(3)))
    def mul(g,h):return tuple(g[j] for j in h)
    def sign(g):return sum(g[i]>g[j] for i,j in combinations(range(3),2))%2
    H=list(filter(lambda g:not sign(g),G))
    rep=[G[0],(1,0,2)]
    def chart(b,h):return mul(rep[b],h)
    assert {chart(b,h) for b,h in product(range(2),H)}==set(G)
    def v(i,b,y,z):
        a,k=sign(y),sign(z)
        return i,b^(k,k^a^1,k^1)[i],y,z
    checked=0
    for u in G:
        pattern=Counter()
        sampled=Counter()
        for i,b,y,z in product(range(3),range(2),G,G):
            pattern[v(i,b,y,z),v((i+1)%3,b^(1,sign(u),1)[i],y,z)]+=1
        for i,b,d,h,z in product(range(3),range(2),range(2),H,G):
            y=chart(d,h)
            if i==1:y=mul(u,y)
            sampled[(i,b,y,z),((i+1)%3,b^(d if i!=2 else 0),y,z)]+=1
        assert sampled==pattern and all(r==1 for r in pattern.values())
        checked+=len(pattern)
    emit(test="group chart, exact public edges",group="S3",subgroup="A3",enumerated_edges=checked)

def penalties():
    for x,y,z in product((0,1),repeat=3):
        e=x*y-2*x*z-2*y*z+3*z
        assert (e==0)==(z==x*y) and e>=0
        assert ((x+z-1)**2==0)==(z==1-x)
        assert ((x-y)**2==0)==(x==y)
    emit(test="quadratic gate penalties",binary_triples=8)

if __name__=="__main__":
    walk()
    even()
    cycles()
    group()
    penalties()
