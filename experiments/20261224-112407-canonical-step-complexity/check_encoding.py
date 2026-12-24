"""Exact finite checks for reversible masks, polynomial evaluations and moments."""
from check_roots import emit
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations

def mul(a,b):
    # GF(8) with x^3=x+1.
    z=0
    while b:
        if b&1:
            z^=a
        a<<=1
        if a&8:
            a^=11
        b>>=1
    return z


def table(c,x):
    val=0
    for v in reversed(c):
        val=mul(val,x)^v
    return val


def field():
    for a in range(1,8):
        assert len({mul(a,b) for b in range(8)})==8
    for k in (1,2,3,4):
        rows=[tuple(table(c,x) for x in range(6))
              for c in product(range(8),repeat=k)]
        count=0
        for indices in combinations(range(6),k):
            values=Counter(tuple(row[i] for i in indices) for row in rows)
            assert len(values)==8**k and set(values.values())=={1}
            count+=1
        emit("independent evaluations",entries=k,points=6,polynomials=len(rows),groups=count)


def moments():
    for q in (1,2):
        N=4
        F0=lambda a,b: ((a|b)+3*((a*b)^b))%3
        base=Counter(F0(a,b) for a,b in product(range(N),range(8)))
        values=[]
        checks=0
        for c in product(range(8),repeat=2*q):
            h=[table(c,a) for a in range(N)]
            def mask(x):
                a,b=x
                return a,b^h[a]
            outputs=Counter()
            for a,b in product(range(N),range(8)):
                assert mask(mask((a,b)))==(a,b)
                outputs[F0(*mask((a,b)))]+=1
            assert outputs==base
            # Deliberately nonuniform G, one seed maps to the
            # same point as another. Moment preservation still holds.
            image=(0,0,1,7)
            counts=Counter(F0(a,g^h[a]) for a,g in product(range(N),image))
            values.append([F(counts[i],len(image)*N) for i in range(3)])
            checks+=1
        for y in range(3):
            p=F(base[y],8*N)
            assert sum(v[y] for v in values)==len(values)*p
            value=sum((N*(v[y]-p))**(2*q) for v in values)/len(values)
            assert value<=N**q*q**(2*q)
        emit("mask and moments",order=2*q,output_letters=3,masks=checks)


def indexing():
    # Bound tuples using each label at least twice.
    for q in (1,2,3,4):
        N=4
        k=sum(min(Counter(x).values())>=2 for x in product(range(N),repeat=2*q))
        assert k<=N**q*q**(2*q)
        emit("no singleton",q=q,tuples=k,bound=N**q*q**(2*q))


if __name__=="__main__":
    field()
    moments()
    indexing()
