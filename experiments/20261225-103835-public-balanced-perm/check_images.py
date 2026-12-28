"""Finite checks for images.tex, tables.tex and aggregate.tex."""
import json
from itertools import permutations, product, combinations
from collections import Counter
from fractions import Fraction as F


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def check_pairs():
    # A two-cell toy with one point of each sign retained from each cell.
    D=range(8)
    def balanced(A):
        return all(sum((-1)**(x%2) for x in A if x//4==z)==0 for z in range(2))
    n=0
    for A in permutations(D):
        if not balanced(A[:4]): continue
        for i in range(2):
            for G in permutations(A[4*i:4*i+4]):
                w0=sum(y==G[0] for y in A[:4])
                w1=sum(y==G[0] for y in A[4:])
                assert (w0,w1)==(1-i,i)
                both=A[:4]+G
                assert (len(set(both))==8)==bool(i)
                if i==0:assert set(Counter(both).values())=={2} and balanced(set(both))
                assert len(set(A[4*(1-i):4*(1-i)+4]+G))==8
                n+=1
    row("complementary_enumerations", triples=n)


def check_mixture():
    # Every family of two permutations on a four-point active tape.
    # B is the first input bit. The last two bits are an idle key and
    # a two-bit pad state. Every XOR key mask and every pad permutation.
    cases=0
    perm=list(permutations(range(4)))
    for A,B in product(perm,repeat=2):
        sv=sum((-1)**(x&1) for x in A[:2]+B[:2])
        for h in range(16):
            Q=perm[(A[0]+4*B[0]+h)%len(perm)]
            all_outputs=set()
            sg=0
            for b,u,k,t in product(range(2),range(2),range(2),range(4)):
                y=(A,B)[k][2*b+u]
                all_outputs.add((y,k^((h>>t)&1),Q[t]))
                if b==0:sg+=(-1)**(y&1)
            assert len(all_outputs)==32 and sg==4*sv
            cases+=1
    row("masked_tag", permutation_pairs=len(perm)**2, cases=cases)


def check_keys():
    for m in (1,2,3,4):
        count=0
        for R in product(range(2),repeat=2*m):
            counts=Counter(R)
            v=[Counter(),Counter()]
            for a,r in product(range(2),range(m)):
                for key in range(2):
                    for e in ([3,0,2] if a==key else [3]):
                        v[key][R[a*m+r]]+=(-1)**(a+(e==3))
            assert v[0]==counts and all(v[1][x]==-counts[x] for x in counts)
            count+=1
        row("two_keys", domain=m, cases=count)


def check_rounding():
    # All fractional four-point cells at grid denominator 4 with integer mass.
    def walk(q,wt):
        frac=[i for i,x in enumerate(q) if x not in (0,4)]
        if not frac:
            yield q,wt
            return
        i,j=frac[:2]
        plus,minus=min(q[j],4-q[i]),min(q[i],4-q[j])
        for t,p in [(plus,minus),(-minus,plus)]:
            v=list(q)
            v[i]+=t
            v[j]-=t
            yield from walk(tuple(v),wt*F(p,plus+minus))
    n=0
    for q in product(range(5),repeat=4):
        if sum(q)%4:continue
        terms=list(walk(q,F(1)))
        assert all(sum(out)==sum(q) for out,p in terms)
        for i in range(4):
            assert sum(p*out[i] for out,p in terms)==q[i]
        for k in range(5):
            for idx in combinations(range(4),k):
                target=F(1)
                for i in idx:target*=F(q[i],4)
                actual=sum(p for out,p in terms if all(out[i]==4 for i in idx))
                assert actual<=target
        n+=1
    row("pair_rounding", cells=n)


if __name__=="__main__":
    check_pairs()
    check_mixture()
    check_keys()
    check_rounding()
